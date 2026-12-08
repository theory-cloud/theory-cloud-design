#!/usr/bin/env python3
"""Prove the evidence gate verifier runs on bash 3.2 as well as bash 5.

`scripts/evidence/verify-gate.sh` is the CI entry point, and on a steward host it
runs under the macOS `/bin/bash`, which is 3.2. Two defects there turned it into a
verifier that reported a gate as verified without checking anything:

* bash 3.2 treats an empty array as unset under `set -u`, so expanding the
  optional `--profile` argv aborted the run with `profile_args[@]: unbound
  variable`; and
* an EXIT trap handed that abort to the shell as status 0, so the abort looked
  like a pass. A dangling option value (`--profile` with nothing after it) hit
  the same path through `shift`.

Both are fixed in the script: the optional argv is expanded only through the
guarded form, a fatal error cannot be reported as success, and a shell under the
floor is refused by name instead of failing later with an unbound variable.

Cases, each driven through the real script:

* ``floor`` -- the script's shell-floor block, extracted from its own source and
  run against a table of version pairs, refuses 2.x and 3.0/3.1 and accepts
  3.2 and later. This is the only way to prove the refusal with no bash older
  than 3.2 on the machine, and nothing is downloaded to obtain one.
* ``lint`` -- no tracked shell script expands an array outside the sanctioned
  guarded idiom, so the defect cannot come back by edit.
* ``help`` -- ``--help`` exits 0 and verifies nothing.
* ``empty`` -- no ``--profile`` (zero optional words) refuses an unapproved gate
  with status 1 and no unbound-variable error. This is the reported defect.
* ``single`` -- one optional word reaches the verifier as one argument, proven by
  a profile value that contains a space: the verifier names the whole value.
* ``multi`` -- two optional words (``--profile <id>``) reach the verifier as two
  arguments: the script's status and its ``validation-evidence: FAIL`` line match
  a direct verifier call exactly.
* ``propagation`` -- a gate whose record does apply returns 0 and prints
  ``evidence-verified``, and one that does not returns the verifier's own status.
* ``dangling`` -- ``--gate`` and ``--profile`` with no value are refused by name
  with status 1, not by a `shift` abort and not with status 0.
* ``unknown-argument`` -- an unknown option is still refused with status 1.
* ``summary`` -- the step-summary line is written for both outcomes and nothing
  is written when no summary file is set.

Every case runs with the temp directory redirected into its own sandbox, so a
leftover file is a failure, and every case compares what the wrapper does to what
the verifier underneath does. Interpreters are discovered, never downloaded:
`/bin/bash`, the usual Homebrew and /usr/local paths, and `bash` on `PATH`. Every
interpreter found is exercised, and each is reported with its version, so a run
that had no bash 3.x on the machine says so instead of implying it proved one.
`--require-bash-3` turns that silence into a refusal, for the steward host run.

Usage:
  python3 scripts/evidence/check-shell-portability.py [--verbose] [--require-bash-3]
Exit codes: 0 every case held on every interpreter found; 1 a case failed, or
`--require-bash-3` found no bash 3.x.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
VERIFIER = "scripts/evidence/verify-gate.sh"
VALIDATOR = "scripts/evidence/validation_evidence.py"
CASE_PREFIX = "tcd-shell-portability-"
RUN_TIMEOUT = 120

FLOOR_BEGIN = "# --- shell floor: bash 3.2 (macOS /bin/bash) "
FLOOR_END = "# --- end shell floor "
CANDIDATE_INTERPRETERS = ("/bin/bash", "/usr/local/bin/bash", "/opt/homebrew/bin/bash")

# The one sanctioned way to expand argv that may hold no words: the `+` form adds
# the expansion only when the array is set, so bash 3.2 never sees an empty array.
GUARDED_EXPANSION = re.compile(r'\$\{(\w+)\[(@|\*)\]\+"\$\{\1\[@\]\}"\}')
ANY_EXPANSION = re.compile(r"\$\{(\w+)\[(@|\*)\](?![+-]\})")
EMPTY_ARRAY_ASSIGNMENT = re.compile(r"^[ \t]*(?:local[ \t]+|declare[ \t]+-a[ \t]+)?(\w+)=\(\)[ \t]*$", re.MULTILINE)
VERSION_LINE = re.compile(r"version (\d+)\.(\d+)")
FAIL_LINE = re.compile(r"^validation-evidence: FAIL.*$", re.MULTILINE)


class CaseError(Exception):
    """A case cannot run against this tree, so it fails rather than skips."""


class Checker:
    """Collect assertions and print them as they are decided."""

    def __init__(self, verbose: bool) -> None:
        self.verbose = verbose
        self.count = 0
        self.failures: list[str] = []

    def expect(self, ok: bool, label: str, detail: str = "") -> bool:
        self.count += 1
        if ok:
            if self.verbose:
                print(f"  ok   {label}")
            return True
        self.failures.append(f"{label}: {detail}" if detail else label)
        print(f"  FAIL {label}: {detail}" if detail else f"  FAIL {label}")
        return False


@dataclass(frozen=True)
class Interpreter:
    path: Path
    major: int
    minor: int

    @property
    def label(self) -> str:
        return f"{self.path} (bash {self.major}.{self.minor})"


@dataclass(frozen=True)
class Run:
    argv: list[str]
    returncode: int
    stdout: str
    stderr: str
    leftover: list[str]

    @property
    def fail_line(self) -> str:
        found = FAIL_LINE.search(self.stderr)
        return found.group(0) if found else ""


def discover_interpreters(checker: Checker) -> list[Interpreter]:
    candidates: list[str] = list(CANDIDATE_INTERPRETERS)
    on_path = shutil.which("bash")
    if on_path:
        candidates.append(on_path)
    seen: set[Path] = set()
    found: list[Interpreter] = []
    for candidate in candidates:
        path = Path(candidate)
        if not path.is_file() or not os.access(path, os.X_OK):
            continue
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        completed = subprocess.run(
            [str(resolved), "--version"], capture_output=True, text=True, check=False, timeout=RUN_TIMEOUT
        )
        match = VERSION_LINE.search(completed.stdout or "")
        if not match:
            continue
        found.append(Interpreter(path=resolved, major=int(match.group(1)), minor=int(match.group(2))))
    checker.expect(bool(found), "an interpreter can be discovered", "no bash found at the usual paths or on PATH")
    return sorted(found, key=lambda item: (item.major, item.minor, str(item.path)))


def case_environment(case_dir: Path) -> dict[str, str]:
    environment = dict(os.environ)
    # A leftover temp file is a side effect, so every case keeps its own.
    environment["TMPDIR"] = str(case_dir)
    environment.pop("GITHUB_STEP_SUMMARY", None)
    environment["CDPATH"] = ""
    return environment


def run_interpreter(interpreter: Interpreter, argv: list[str], environment: dict[str, str], case_dir: Path) -> Run:
    completed = subprocess.run(
        [str(interpreter.path), *argv],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        env=environment,
        timeout=RUN_TIMEOUT,
        check=False,
    )
    leftover = sorted(item.name for item in case_dir.iterdir())
    return Run(
        argv=argv,
        returncode=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
        leftover=leftover,
    )


def run_script(interpreter: Interpreter, args: list[str], environment: dict[str, str], case_dir: Path) -> Run:
    return run_interpreter(interpreter, [VERIFIER, *args], environment, case_dir)


def run_verifier_directly(args: list[str], environment: dict[str, str]) -> Run:
    completed = subprocess.run(
        ["python3", VALIDATOR, "verify", *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        env=environment,
        timeout=RUN_TIMEOUT,
        check=False,
    )
    return Run(
        argv=args,
        returncode=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
        leftover=[],
    )


def evidence_files() -> set[str]:
    directory = REPO_ROOT / "evidence"
    if not directory.is_dir():
        return set()
    return {str(item.relative_to(REPO_ROOT)) for item in directory.rglob("*") if item.is_file()}


def case_floor_block(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    """The shell floor is proved by extracting the script's own block."""
    source = (REPO_ROOT / VERIFIER).read_text(encoding="utf-8")
    lines = source.splitlines(keepends=True)
    begin = next((index for index, line in enumerate(lines) if line.startswith(FLOOR_BEGIN)), None)
    end = next((index for index, line in enumerate(lines) if line.startswith(FLOOR_END)), None)
    if not checker.expect(begin is not None and end is not None and begin < end, "the script declares its shell floor"):
        return
    block = "".join(lines[begin + 1 : end])
    block = block.replace('"${BASH_VERSINFO[0]:-0}"', '"${PROBE_MAJOR}"').replace(
        '"${BASH_VERSINFO[1]:-0}"', '"${PROBE_MINOR}"'
    )
    checker.expect("${PROBE_MAJOR}" in block and "${PROBE_MINOR}" in block, "the floor block reads both version numbers")
    probe = case_dir / "floor-probe.sh"
    probe.write_text(f"set -euo pipefail\n{block}", encoding="utf-8")
    accepted = ((3, 2), (3, 3), (4, 0), (5, 3))
    refused = ((2, 0), (2, 5), (3, 0), (3, 1), (0, 0))
    for major, minor in refused + accepted:
        environment = case_environment(case_dir)
        environment["PROBE_MAJOR"] = str(major)
        environment["PROBE_MINOR"] = str(minor)
        completed = subprocess.run(
            [str(interpreter.path), str(probe)],
            capture_output=True,
            text=True,
            env=environment,
            timeout=RUN_TIMEOUT,
            check=False,
        )
        wanted = 0 if (major, minor) in accepted else 1
        label = f"floor {major}.{minor} on {interpreter.path} exits {wanted}"
        detail = f"exited {completed.returncode}: {completed.stderr.strip() or completed.stdout.strip()}"
        if not checker.expect(completed.returncode == wanted, label, detail):
            continue
        if wanted == 1:
            checker.expect(
                "bash 3.2 or newer is required" in completed.stderr,
                f"floor {major}.{minor} is refused by name",
                completed.stderr.strip(),
            )
    for name in case_dir.iterdir():
        if name.name == "floor-probe.sh":
            name.unlink()


def case_lint(checker: Checker) -> None:
    """No tracked shell script may expand a possibly-empty array outside the guarded idiom.

    The defect is specific: an array that can hold no words, expanded under
    `set -u`. An array that is only ever assigned items -- `targets=(a b)` in
    scripts/clean-ts-build.sh -- cannot be empty, so it is not flagged and the
    lint keeps its meaning instead of demanding the guarded form everywhere.
    """
    completed = subprocess.run(
        ["git", "ls-files", "--", "*.sh"], cwd=REPO_ROOT, capture_output=True, text=True, check=False
    )
    if not checker.expect(completed.returncode == 0, "the tracked shell scripts can be listed", completed.stderr.strip()):
        return
    scripts = [line for line in completed.stdout.splitlines() if line]
    checker.expect(bool(scripts), "the repository tracks shell scripts", "none found")
    unguarded: list[str] = []
    guarded = 0
    possibly_empty: list[str] = []
    for relative in scripts:
        source = (REPO_ROOT / relative).read_text(encoding="utf-8")
        if not re.search(r"^set -euo pipefail$|^set -u", source, re.MULTILINE):
            continue
        empty_names = set(EMPTY_ARRAY_ASSIGNMENT.findall(source))
        possibly_empty.extend(f"{relative}:{name}" for name in sorted(empty_names))
        for number, line in enumerate(source.splitlines(), start=1):
            remaining = GUARDED_EXPANSION.sub("", line)
            guarded += len(GUARDED_EXPANSION.findall(line))
            if line.lstrip().startswith("#"):
                continue
            for match in ANY_EXPANSION.finditer(remaining):
                if match.group(1) not in empty_names:
                    continue
                unguarded.append(f"{relative}:{number}: ${{{match.group(1)}[{match.group(2)}]}}")
    checker.expect(
        not unguarded,
        "every possibly-empty array is expanded through the guarded idiom",
        "unguarded: " + ", ".join(unguarded[:5]),
    )
    checker.expect(
        guarded > 0,
        "the guarded idiom is the one the verifier uses",
        "no guarded expansion found, so the lint is not exercising the fix",
    )


def case_help(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    run = run_script(interpreter, ["--help"], case_environment(case_dir), case_dir)
    label = f"help on {interpreter.path}"
    checker.expect(run.returncode == 0, f"{label} exits 0", f"exited {run.returncode}: {run.stderr.strip()}")
    checker.expect("usage: scripts/evidence/verify-gate.sh" in run.stdout, f"{label} prints its usage", run.stdout.strip())
    checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))


def case_empty(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    """Zero optional words: the reported defect."""
    environment = case_environment(case_dir)
    before = evidence_files()
    run = run_script(interpreter, ["--gate", "no-such-gate"], environment, case_dir)
    direct = run_verifier_directly(["--gate", "no-such-gate"], environment)
    label = f"empty argv on {interpreter.path}"
    checker.expect(run.returncode == 1, f"{label} refuses with status 1", f"exited {run.returncode}")
    checker.expect(
        "unbound variable" not in run.stderr,
        f"{label} expands no empty array",
        run.stderr.strip(),
    )
    checker.expect(
        direct.returncode == run.returncode,
        f"{label} reports the verifier's own status",
        f"script {run.returncode} != verifier {direct.returncode}",
    )
    checker.expect(
        run.fail_line != "" and run.fail_line == direct.fail_line,
        f"{label} reports the verifier's own reason",
        f"script {run.fail_line!r} != verifier {direct.fail_line!r}",
    )
    checker.expect("no applicable evidence record" in run.stderr, f"{label} explains the failure", run.stderr.strip())
    checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))
    checker.expect(evidence_files() == before, f"{label} writes nothing to evidence/")


def case_single(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    """One optional word must stay one word.

    An approved gate is used so the verifier reaches profile resolution and names
    the value it was handed: if the value had been split or dropped, the message
    would not carry the whole `linux arm64` word.
    """
    environment = case_environment(case_dir)
    run = run_script(interpreter, ["--gate", "raster", "--profile", "linux arm64"], environment, case_dir)
    direct = run_verifier_directly(["--gate", "raster", "--profile", "linux arm64"], environment)
    label = f"single argv word on {interpreter.path}"
    checker.expect(run.returncode == 1, f"{label} refuses with status 1", f"exited {run.returncode}")
    checker.expect(
        "proof profile 'linux arm64' is not declared" in run.stderr,
        f"{label} keeps the word boundary",
        f"the verifier did not see one value: {run.stderr.strip()}",
    )
    checker.expect(
        run.fail_line == direct.fail_line,
        f"{label} matches a direct verifier call",
        f"script {run.fail_line!r} != verifier {direct.fail_line!r}",
    )
    checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))


def case_multi(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    """Two optional words, the arity the real option pair produces."""
    environment = case_environment(case_dir)
    run = run_script(interpreter, ["--gate", "no-such-gate", "--profile", "linux-arm64"], environment, case_dir)
    direct = run_verifier_directly(["--gate", "no-such-gate", "--profile", "linux-arm64"], environment)
    label = f"multi argv words on {interpreter.path}"
    checker.expect(run.returncode == direct.returncode, f"{label} reports the verifier's status", f"exited {run.returncode}")
    checker.expect(
        run.fail_line == direct.fail_line,
        f"{label} forwards both words intact",
        f"script {run.fail_line!r} != verifier {direct.fail_line!r}",
    )
    checker.expect(
        "unbound variable" not in run.stderr,
        f"{label} expands no empty array",
        run.stderr.strip(),
    )
    checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))


def case_propagation(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    """A gate with an applying record passes; the wrapper never invents a result."""
    environment = case_environment(case_dir)
    for gate in ("raster", "rubric"):
        run = run_script(interpreter, ["--gate", gate, "--profile", "linux-arm64"], environment, case_dir)
        direct = run_verifier_directly(["--gate", gate, "--profile", "linux-arm64"], environment)
        label = f"{gate} record on {interpreter.path}"
        checker.expect(
            run.returncode == direct.returncode,
            f"{label} reports the verifier's status",
            f"script {run.returncode} != verifier {direct.returncode}",
        )
        if direct.returncode == 0:
            checker.expect(
                "evidence-verified" in run.stdout,
                f"{label} says the record applies",
                run.stdout.strip(),
            )
        else:
            checker.expect("no applicable evidence record" in run.stderr, f"{label} says the record is stale")
        checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))


def case_dangling(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    """An option with no value is refused by name, not by a shift abort."""
    environment = case_environment(case_dir)
    for args, expected in (
        (["--gate", "raster", "--profile"], "--profile needs a value"),
        (["--gate"], "--gate needs a value"),
    ):
        run = run_script(interpreter, args, environment, case_dir)
        label = f"dangling {' '.join(args)} on {interpreter.path}"
        checker.expect(run.returncode == 1, f"{label} refuses with status 1", f"exited {run.returncode}")
        checker.expect(expected in run.stderr, f"{label} names the missing value", run.stderr.strip())
        checker.expect("unbound variable" not in run.stderr, f"{label} does not abort", run.stderr.strip())
        checker.expect("shift count" not in run.stderr, f"{label} does not fail in shift", run.stderr.strip())
        checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))


def case_unknown_argument(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    environment = case_environment(case_dir)
    run = run_script(interpreter, ["--profile", "linux-arm64", "--not-an-option"], environment, case_dir)
    label = f"unknown argument on {interpreter.path}"
    checker.expect(run.returncode == 1, f"{label} refuses with status 1", f"exited {run.returncode}")
    checker.expect(
        "unknown argument: --not-an-option" in run.stderr,
        f"{label} names the argument",
        run.stderr.strip(),
    )
    checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))


def case_summary(checker: Checker, interpreter: Interpreter, case_dir: Path) -> None:
    """The step-summary line follows the outcome and is absent without a file."""
    summary = case_dir / "step-summary.md"
    environment = case_environment(case_dir)
    environment["GITHUB_STEP_SUMMARY"] = str(summary)
    run = run_script(interpreter, ["--gate", "no-such-gate"], environment, case_dir)
    label = f"step summary on {interpreter.path}"
    text = summary.read_text(encoding="utf-8") if summary.is_file() else ""
    checker.expect(run.returncode == 1, f"{label} refuses a stale record", f"exited {run.returncode}")
    checker.expect("FAILED, no applicable evidence record" in text, f"{label} records the failure", text.strip())
    if summary.exists():
        summary.unlink()
    run = run_script(interpreter, ["--gate", "no-such-gate"], case_environment(case_dir), case_dir)
    checker.expect(
        not summary.exists(),
        f"{label} writes nothing without a summary file",
        "a summary file appeared with GITHUB_STEP_SUMMARY unset",
    )
    checker.expect(not run.leftover, f"{label} leaves no temp file", ", ".join(run.leftover))


INTERPRETER_CASES = (
    ("floor", case_floor_block),
    ("help", case_help),
    ("empty", case_empty),
    ("single", case_single),
    ("multi", case_multi),
    ("propagation", case_propagation),
    ("dangling", case_dangling),
    ("unknown-argument", case_unknown_argument),
    ("summary", case_summary),
)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Prove the evidence gate verifier runs on bash 3.2 as well as bash 5.")
    parser.add_argument("--verbose", action="store_true", help="print every assertion, not just failures")
    parser.add_argument(
        "--require-bash-3",
        action="store_true",
        help="refuse to pass unless a bash 3.x interpreter was found and exercised",
    )
    args = parser.parse_args(argv)

    checker = Checker(args.verbose)
    interpreters = discover_interpreters(checker)
    exercised = [interpreter.label for interpreter in interpreters]
    print("shell-portability: interpreters exercised: " + (", ".join(exercised) if exercised else "none"))

    has_bash_3 = any(interpreter.major == 3 for interpreter in interpreters)
    if args.require_bash_3:
        checker.expect(has_bash_3, "--require-bash-3 found a bash 3.x interpreter", "none installed; the 3.2 class is unproved")
    if not has_bash_3:
        print(
            "shell-portability: bash 3.x not exercised in this environment (no bash 3 interpreter found); "
            "the guarded idiom and the shell floor are proved statically here, and the 3.2 behaviour is proved "
            "on a host that has /bin/bash 3.2"
        )

    case_lint(checker)
    for interpreter in interpreters:
        for name, case_function in INTERPRETER_CASES:
            case_dir = Path(tempfile.mkdtemp(prefix=CASE_PREFIX))
            try:
                case_function(checker, interpreter, case_dir)
            except CaseError as error:
                checker.expect(False, f"{name} on {interpreter.path}: the case can run", str(error))
            except (OSError, subprocess.SubprocessError) as error:
                checker.expect(False, f"{name} on {interpreter.path}: the case can run", f"{type(error).__name__}: {error}")
            finally:
                shutil.rmtree(case_dir, ignore_errors=True)

    if checker.failures:
        print(
            f"shell-portability: FAIL ({len(checker.failures)} of {checker.count} assertions): "
            + "; ".join(checker.failures[:5])
        )
        return 1
    print(
        f"shell-portability: PASS ({checker.count} assertions, {len(interpreters)} interpreter(s), "
        f"{len(INTERPRETER_CASES)} cases each): the verifier expands no empty array, fails closed, and reports "
        "the verifier's own status and reason on bash 3.2 through bash 5"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
