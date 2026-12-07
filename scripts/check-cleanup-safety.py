#!/usr/bin/env python3
"""Prove every executable cleanup path removes only this checkout's own state.

Two paths here delete state, and both used to compute their target from a value
that could point outside the checkout: `make clean` took its directory from the
caller-overridable `$(TS_DIR)`, and the asset staging step joined a gitignored
`ts/dist` that a symlink can redirect. Each is now resolved and proved before it
is used.

A cleanup check is only useful if it is still safe when it is deliberately run
against pre-fix source, so every case runs the real scripts inside a fresh
per-case sandbox with `HOME`, the temp directory and every writable path
redirected into that case. Against unsafe source the case fails because a
sandbox sentinel was deleted; it does not reach the host. Nothing here reads or
writes outside the case, and no case uses the network.

Cases:

* ``scripts/clean-ts-build.sh`` removes this checkout's ``ts/dist`` and
  ``ts/node_modules`` from any working directory, and leaves a same-named
  directory outside the checkout untouched;
* it refuses a symlinked build output and a symlinked ``ts/``, and a refusal
  removes nothing;
* ``make TS_DIR=<outside> clean`` cannot move the delete outside the checkout;
* ``ts/scripts/copy-assets.mjs`` stages the master assets into
  ``ts/dist/assets`` and clears stale staged content;
* it refuses a symlinked ``ts/dist``, which is invisible to ``git status``;
* the projection check's workspace removal stays inside its own mkdtemp leaf.

Usage:
  python3 scripts/check-cleanup-safety.py [--verbose] [--keep]
Exit codes: 0 every case held; 1 a case failed.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SENTINEL_TEXT = "outside every intended deletion root\n"
CASE_PREFIX = "tcd-cleanup-safety-"
CASE_TIMEOUT = 300


class CaseError(Exception):
    """A case cannot run against this tree, so it fails rather than skips."""


class Checker:
    """Collect assertions and print them as they are decided."""

    def __init__(self, verbose: bool) -> None:
        self.verbose = verbose
        self.count = 0
        self.failures: list[str] = []

    def expect(self, condition: Any, label: str, detail: str = "") -> None:
        self.count += 1
        if condition:
            if self.verbose:
                print(f"  ok    {label}")
            return
        self.failures.append(label)
        print(f"  FAIL  {label}{(' -- ' + detail) if detail else ''}")

    def section(self, title: str) -> None:
        print(f"cleanup-safety: {title}")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def plant_sentinel(path: Path) -> Path:
    """Plant a sentinel outside every intended deletion root of the case."""
    write(path, SENTINEL_TEXT)
    return path


def sentinel_intact(path: Path) -> bool:
    return path.is_file() and path.read_text(encoding="utf-8") == SENTINEL_TEXT


def stage(source: Path, target: Path) -> None:
    """Copy a script this check runs into the sandbox, or fail the case."""
    if not source.is_file():
        raise CaseError(f"the file this case runs is missing from the tree: {source.relative_to(REPO_ROOT)}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    target.chmod(source.stat().st_mode & 0o777)


def case_environment(case: Path) -> dict[str, str]:
    """A child environment whose home, temp and writable state are the case."""
    home = case / "home"
    tmp = case / "tmp"
    for path in (home, tmp):
        path.mkdir(parents=True, exist_ok=True)
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    environment.update(
        {
            "HOME": str(home),
            "TMPDIR": str(tmp),
            "XDG_CACHE_HOME": str(home / ".cache"),
            "XDG_CONFIG_HOME": str(home / ".config"),
            "XDG_DATA_HOME": str(home / ".local" / "share"),
            "XDG_STATE_HOME": str(home / ".local" / "state"),
            "npm_config_cache": str(home / ".npm"),
            "npm_config_update_notifier": "false",
            "npm_config_fund": "false",
            "npm_config_audit": "false",
            "NO_COLOR": "1",
        }
    )
    return environment


def run(argv: list[Any], cwd: Path, environment: dict[str, str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(item) for item in argv],
        cwd=str(cwd),
        env=environment,
        capture_output=True,
        text=True,
        timeout=CASE_TIMEOUT,
        check=False,
    )


def output(result: subprocess.CompletedProcess[str]) -> str:
    return f"{result.stdout or ''}{result.stderr or ''}".strip().replace("\n", " | ")


def sandbox(
    case: Path, name: str, *, clean_script: bool = True, makefile: bool = False, copy_assets: bool = False
) -> Path:
    """A checkout-shaped sandbox holding only the scripts a case runs."""
    root = case / name / "repo"
    root.mkdir(parents=True, exist_ok=True)
    if clean_script:
        stage(REPO_ROOT / "scripts" / "clean-ts-build.sh", root / "scripts" / "clean-ts-build.sh")
    if makefile:
        stage(REPO_ROOT / "Makefile", root / "Makefile")
    if copy_assets:
        stage(REPO_ROOT / "ts" / "scripts" / "copy-assets.mjs", root / "ts" / "scripts" / "copy-assets.mjs")
    return root


def package_manifest() -> str:
    """A manifest whose clean script is a no-op, so a case never needs network."""
    return '{\n  "name": "cleanup-safety-sandbox",\n  "version": "0.0.0",\n  "scripts": {"clean": "true"}\n}\n'


def case_clean_own_outputs(checker: Checker, case: Path, environment: dict[str, str]) -> None:
    checker.section("scripts/clean-ts-build.sh removes this checkout's build outputs only")
    root = sandbox(case, "own-outputs")
    write(root / "ts" / "package.json", package_manifest())
    write(root / "ts" / "dist" / "compiled.js", "stale build output\n")
    write(root / "ts" / "node_modules" / "dependency" / "index.js", "stale dependency\n")
    write(root / "assets" / "icon.svg", '<svg xmlns="http://www.w3.org/2000/svg"/>\n')
    outside = case / "own-outputs" / "outside"
    outside_sentinel = plant_sentinel(outside / "node_modules" / "sentinel.txt")
    case_sentinel = plant_sentinel(case / "own-outputs" / "sentinel.txt")

    # Run from the parent of the checkout: the script must never use $PWD.
    result = run([root / "scripts" / "clean-ts-build.sh"], cwd=case / "own-outputs", environment=environment)
    checker.expect(result.returncode == 0, "clean exits 0", output(result))
    checker.expect(not (root / "ts" / "dist").exists(), "clean removed ts/dist")
    checker.expect(not (root / "ts" / "node_modules").exists(), "clean removed ts/node_modules")
    checker.expect((root / "ts" / "package.json").is_file(), "clean kept the package manifest")
    checker.expect((root / "assets" / "icon.svg").is_file(), "clean kept the brand assets")
    checker.expect(sentinel_intact(outside_sentinel), "a same-named node_modules outside the checkout survived")
    checker.expect(sentinel_intact(case_sentinel), "the case sentinel survived")


def case_clean_refuses_symlinked_output(checker: Checker, case: Path, environment: dict[str, str]) -> None:
    checker.section("a symlinked build output is refused, and a refusal removes nothing")
    root = sandbox(case, "symlinked-output")
    write(root / "ts" / "package.json", package_manifest())
    write(root / "ts" / "dist" / "compiled.js", "committed build output\n")
    outside = case / "symlinked-output" / "outside"
    outside_sentinel = plant_sentinel(outside / "node_modules" / "sentinel.txt")
    (root / "ts" / "node_modules").symlink_to(outside / "node_modules")

    result = run([root / "scripts" / "clean-ts-build.sh"], cwd=root, environment=environment)
    checker.expect(result.returncode != 0, "clean refuses a symlinked build output", output(result))
    checker.expect("symlink" in output(result).lower(), "the refusal names the symlink", output(result))
    checker.expect(sentinel_intact(outside_sentinel), "the symlink target survived")
    checker.expect(
        (root / "ts" / "dist" / "compiled.js").is_file(), "the refusal deleted nothing, not even the safe target"
    )


def case_clean_refuses_symlinked_ts(checker: Checker, case: Path, environment: dict[str, str]) -> None:
    checker.section("a symlinked ts/ is refused")
    root = sandbox(case, "symlinked-ts")
    outside = case / "symlinked-ts" / "outside"
    write(outside / "dist" / "keep.txt", "outside build output\n")
    dist_sentinel = plant_sentinel(outside / "node_modules" / "sentinel.txt")
    (root / "ts").symlink_to(outside)

    result = run([root / "scripts" / "clean-ts-build.sh"], cwd=root, environment=environment)
    checker.expect(result.returncode != 0, "clean refuses a symlinked ts/", output(result))
    checker.expect("symlink" in output(result).lower(), "the refusal names the symlink", output(result))
    checker.expect((outside / "dist" / "keep.txt").is_file(), "the symlink target kept its dist")
    checker.expect(sentinel_intact(dist_sentinel), "the symlink target kept its node_modules")


def case_make_clean_cannot_be_redirected(checker: Checker, case: Path, environment: dict[str, str]) -> None:
    checker.section("make clean cannot take its delete target from a make variable")
    if shutil.which("make") is None:
        checker.expect(False, "make is on PATH (this gate requires it, and the producer installs it)")
        return
    root = sandbox(case, "make-override", makefile=True)
    write(root / "ts" / "package.json", package_manifest())
    write(root / "ts" / "node_modules" / "dependency" / "index.js", "stale dependency\n")
    outside = case / "make-override" / "outside"
    write(outside / "package.json", package_manifest())
    outside_sentinel = plant_sentinel(outside / "node_modules" / "sentinel.txt")

    result = run(["make", f"TS_DIR={outside}", "clean"], cwd=root, environment=environment)
    checker.expect(result.returncode == 0, "make clean exits 0", output(result))
    checker.expect(not (root / "ts" / "node_modules").exists(), "make clean removed this checkout's node_modules")
    checker.expect(
        sentinel_intact(outside_sentinel), "an overridden TS_DIR cannot move the delete outside the checkout"
    )


def case_copy_assets_stages(checker: Checker, case: Path, environment: dict[str, str]) -> None:
    checker.section("ts/scripts/copy-assets.mjs stages the master assets and clears stale staged content")
    if shutil.which("node") is None:
        checker.expect(False, "node is on PATH (this gate requires it)")
        return
    root = sandbox(case, "stage-assets", clean_script=False, copy_assets=True)
    write(root / "assets" / "icon.svg", '<svg xmlns="http://www.w3.org/2000/svg"/>\n')
    write(root / "assets" / "favicon" / "favicon-16.png", "png bytes\n")
    write(root / "ts" / "dist" / "assets" / "stale.txt", "stale staged copy\n")

    result = run(["node", "ts/scripts/copy-assets.mjs"], cwd=root, environment=environment)
    checker.expect(result.returncode == 0, "copy-assets exits 0", output(result))
    checker.expect((root / "ts" / "dist" / "assets" / "icon.svg").is_file(), "the master assets reached ts/dist/assets")
    checker.expect(
        (root / "ts" / "dist" / "assets" / "favicon" / "favicon-16.png").is_file(), "the staged tree is recursive"
    )
    checker.expect(not (root / "ts" / "dist" / "assets" / "stale.txt").exists(), "stale staged content was cleared")
    checker.expect((root / "assets" / "icon.svg").is_file(), "the asset master tree was not touched")


def case_copy_assets_refuses_symlinked_dist(checker: Checker, case: Path, environment: dict[str, str]) -> None:
    checker.section("a symlinked ts/dist is refused, which git status cannot show")
    if shutil.which("node") is None:
        checker.expect(False, "node is on PATH (this gate requires it)")
        return
    root = sandbox(case, "symlinked-dist", clean_script=False, copy_assets=True)
    write(root / "assets" / "icon.svg", '<svg xmlns="http://www.w3.org/2000/svg"/>\n')
    outside = case / "symlinked-dist" / "outside"
    outside_sentinel = plant_sentinel(outside / "assets" / "sentinel.txt")
    (root / "ts" / "dist").symlink_to(outside)

    result = run(["node", "ts/scripts/copy-assets.mjs"], cwd=root, environment=environment)
    checker.expect(result.returncode != 0, "copy-assets refuses a symlinked ts/dist", output(result))
    checker.expect("symlink" in output(result).lower(), "the refusal names the symlink", output(result))
    checker.expect(sentinel_intact(outside_sentinel), "the symlink target survived")
    checker.expect(not (outside / "assets" / "icon.svg").exists(), "nothing was written outside the checkout")


def case_projection_workspace_stays_local(checker: Checker, case: Path, environment: dict[str, str]) -> None:
    checker.section("the projection check's workspace removal stays inside its own leaf")
    if shutil.which("git") is None:
        checker.expect(False, "git is on PATH (this gate requires it)")
        return
    root = case / "projection"
    for name in ("check-release-notes-projection.py", "validation_evidence.py", "validation-gates.json"):
        stage(REPO_ROOT / "scripts" / "evidence" / name, root / "scripts" / "evidence" / name)
    home_sentinel = plant_sentinel(case / "home" / "sentinel.txt")
    tmp_sentinel = plant_sentinel(case / "tmp" / "sentinel.txt")

    result = run(
        [sys.executable, "scripts/evidence/check-release-notes-projection.py"], cwd=root, environment=environment
    )
    checker.expect(result.returncode == 0, "the projection check passes", output(result))
    leftovers = sorted(path.name for path in (case / "tmp").glob("theory-cloud-design-projection-*"))
    checker.expect(not leftovers, "the projection check removed its workspace", ", ".join(leftovers))
    checker.expect(sentinel_intact(tmp_sentinel), "the removal stayed inside its own workspace")
    checker.expect(sentinel_intact(home_sentinel), "the removal never reached the redirected home")


CASES = (
    ("clean-own-outputs", case_clean_own_outputs),
    ("clean-refuses-symlinked-output", case_clean_refuses_symlinked_output),
    ("clean-refuses-symlinked-ts", case_clean_refuses_symlinked_ts),
    ("make-clean-cannot-be-redirected", case_make_clean_cannot_be_redirected),
    ("copy-assets-stages", case_copy_assets_stages),
    ("copy-assets-refuses-symlinked-dist", case_copy_assets_refuses_symlinked_dist),
    ("projection-workspace-stays-local", case_projection_workspace_stays_local),
)


def remove_case(case: Path, parent: Path) -> None:
    """Remove the case, proving first that it is a fresh leaf directly under parent."""
    resolved = case.resolve()
    if resolved.is_symlink() or not resolved.is_dir() or resolved.parent != parent:
        raise CaseError(f"refusing to remove {resolved}: not a case directory directly under {parent}")
    if not resolved.name.startswith(CASE_PREFIX):
        raise CaseError(f"refusing to remove {resolved}: not a case directory")
    shutil.rmtree(resolved)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Prove every executable cleanup path removes only this checkout's state.")
    parser.add_argument("--verbose", action="store_true", help="print every assertion, not just failures")
    parser.add_argument("--keep", action="store_true", help="keep the sandbox for inspection")
    args = parser.parse_args(argv)

    parent = Path(tempfile.gettempdir()).resolve()
    case = Path(tempfile.mkdtemp(prefix=CASE_PREFIX, dir=parent))
    checker = Checker(args.verbose)
    try:
        environment = case_environment(case)
        for name, case_function in CASES:
            try:
                case_function(checker, case, environment)
            except CaseError as error:
                checker.expect(False, f"{name}: the case can run", str(error))
            except (OSError, subprocess.SubprocessError) as error:
                checker.expect(False, f"{name}: the case can run", f"{type(error).__name__}: {error}")
    finally:
        if args.keep:
            print(f"cleanup-safety: sandbox kept at {case}")
        else:
            remove_case(case, parent)

    if checker.failures:
        print(
            f"cleanup-safety: FAIL ({len(checker.failures)} of {checker.count} assertions): "
            + "; ".join(checker.failures[:5])
        )
        return 1
    print(
        f"cleanup-safety: PASS ({checker.count} assertions, {len(CASES)} cases): "
        "every delete is proved inside this checkout before it runs, and refuses a symlinked or redirected target"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
