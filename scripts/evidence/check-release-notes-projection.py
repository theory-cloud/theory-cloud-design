#!/usr/bin/env python3
"""Prove the release-notes projection: a release back-merge stays release-only.

A premain -> staging back-merge carries release-please output. ``VERSION``, the
README version example and the two package files are only version stamps, so
``normalize_release_bytes`` folds them. A changelog is different: every release
appends a whole generated section of prose that no version substitution can
fold, and the catch-all gate's scope is every tracked path, so before the
``releaseNotes`` class existed every back-merge stale the rubric record and
needed a records commit.

This check builds a synthetic tree shaped like this repository's release
surfaces, writes one PASS record per approved gate through the same functions
``collect`` uses, then applies a synthetic release transform (version bump in
``VERSION``/README/package files, a new changelog section, both manifests
bumped) and requires every record -- the catch-all ``rubric`` record included --
to still apply, with no re-collection.

It then proves the projection cannot hide content, by requiring each of these
changes to stale exactly the records that bind it and no others:

* a prose edit to a release-only file outside the class (README.md);
* a structural edit to a release-please manifest (a second package entry);
* a product source edit (``ts/src/index.ts``);
* a product asset edit (``assets/icon-theory-cloud.svg``).

A plain changelog edit is asserted to stale nothing: that is the deliberate
decision the class encodes, and the assertion is what keeps a future accidental
binding of the changelog from landing quietly.

No approved gate command is executed: the records are synthesized from the
registry's approved command set, so this exercises the verifier rather than the
npm or raster toolchain. The repository's ``projection`` gate runs this script.

Usage:
  python3 scripts/evidence/check-release-notes-projection.py [--verbose]
  python3 scripts/evidence/check-release-notes-projection.py --registry <path>
Exit codes: 0 every assertion held; 1 an assertion failed.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import validation_evidence as ve  # noqa: E402 - the module under test lives beside this script

PROFILE = "linux-arm64"
OLD_VERSION = "1.2.3"
NEW_VERSION = "1.2.4"
PINNED_FACETHEORY = "5.3.1"


TREE: dict[str, str] = {
    "VERSION": f"{OLD_VERSION} # x-release-please-version\n",
    "README.md": (
        "# theory-cloud-design\n\n"
        "```bash\n"
        f"export THEORY_CLOUD_DESIGN_VERSION={OLD_VERSION} # x-release-please-version\n"
        "```\n\n"
        "```bash\n"
        f"export THEORY_CLOUD_FACETHEORY_VERSION={PINNED_FACETHEORY}\n"
        "```\n"
    ),
    "CHANGELOG.md": (
        "# Changelog\n\n"
        "All notable changes to `theory-cloud-design` are recorded here.\n\n"
        f"## [{OLD_VERSION}](https://example.invalid/compare/v1.2.2...v{OLD_VERSION}) (2026-01-01)\n\n\n"
        "### Bug Fixes\n\n"
        "* **tokens:** align the MCP surface accent "
        "([abc1234](https://example.invalid/commit/abc1234))\n"
    ),
    ".release-please-manifest.json": '{\n  ".": "' + OLD_VERSION + '"\n}\n',
    ".release-please-manifest.premain.json": '{\n  ".": "' + OLD_VERSION + '-rc.1"\n}\n',
    "ts/package.json": (
        "{\n"
        '  "name": "@theory-cloud/design",\n'
        f'  "version": "{OLD_VERSION}",\n'
        '  "private": false,\n'
        '  "scripts": {\n'
        '    "check": "tsc --noEmit"\n'
        "  },\n"
        '  "devDependencies": {\n'
        '    "@theory-cloud/facetheory": "https://example.invalid/'
        f'theory-cloud-facetheory-{PINNED_FACETHEORY}.tgz"\n'
        "  }\n"
        "}\n"
    ),
    "ts/package-lock.json": (
        "{\n"
        '  "name": "@theory-cloud/design",\n'
        f'  "version": "{OLD_VERSION}",\n'
        '  "lockfileVersion": 3,\n'
        '  "packages": {\n'
        '    "": {\n'
        f'      "version": "{OLD_VERSION}"\n'
        "    }\n"
        "  }\n"
        "}\n"
    ),
    "ts/src/index.ts": 'export const BRAND = "Theory Cloud";\n',
    "assets/icon-theory-cloud.svg": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64"/></svg>\n'
    ),
    "scripts/build-assets.py": 'print("raster build")\n',
    "scripts/requirements.txt": "cairocffi==1.6.1\n",
    "scripts/evidence/README.md": "# Evidence and rubric\n",
}


class Checker:
    """Collect assertions and print them as they are decided."""

    def __init__(self, verbose: bool) -> None:
        self.verbose = verbose
        self.count = 0
        self.failures: list[str] = []

    def expect(self, condition: bool, label: str, detail: str = "") -> None:
        self.count += 1
        if condition:
            if self.verbose:
                print(f"  ok    {label}")
            return
        self.failures.append(label)
        print(f"  FAIL  {label}{(' -- ' + detail) if detail else ''}")

    def section(self, title: str) -> None:
        print(f"projection-check: {title}")


def git(root: Path, *args: str) -> None:
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    completed = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=False, env=environment
    )
    if completed.returncode != 0:
        raise SystemExit(f"projection-check: FAIL (git {' '.join(args)}: {completed.stderr.strip()})")


def build_tree(root: Path) -> None:
    for relative, text in TREE.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    git(root, "init", "-q")
    git(root, "add", "-A")


def git_add_all(root: Path) -> None:
    git(root, "add", "-A")


def write(root: Path, relative: str, text: str) -> None:
    (root / relative).write_text(text, encoding="utf-8")
    git_add_all(root)


def read(root: Path, relative: str) -> str:
    return (root / relative).read_text(encoding="utf-8")


def synthesize_records(root: Path, registry: ve.Registry) -> None:
    """Write one PASS record per approved gate, exactly as ``collect`` shapes one.

    The digests and command inputs come from the live functions; the commands
    themselves are not executed, so the record is marked synthetic and the
    fixture claims nothing about the toolchain.
    """
    snapshot = ve.load_snapshot(root, registry)
    for gate_id, gate in registry.gates.items():
        profile_id = ve.resolve_profile(registry, gate_id, PROFILE)
        environment = ve.profile_environment(registry, profile_id)
        scope, scope_count = ve.scope_digest(snapshot, ve.gate_paths(gate, gate_id))
        stamped = ve.format_timestamp(ve.utc_now())
        commands = []
        for command in ve.gate_commands(gate, gate_id):
            entry = {
                "id": str(command["id"]),
                "argv": [str(item) for item in command["argv"]],
                "exitCode": 0,
                "durationSeconds": 0.0,
                "startedAt": stamped,
                "finishedAt": stamped,
                "executed": False,
                "synthetic": True,
                "inputsDigest": ve.command_inputs_digest(command, scope, environment, gate),
            }
            if ve.command_cwd(command):
                entry["cwd"] = ve.command_cwd(command)
            commands.append(entry)
        consumed = []
        for dependency in ve.gate_dependencies(gate, gate_id):
            dependency_gate = registry.gates[dependency]
            dependency_scope, _ = ve.scope_digest(snapshot, ve.gate_paths(dependency_gate, dependency))
            consumed.append(
                {
                    "gate": dependency,
                    "profile": ve.resolve_profile(registry, dependency, PROFILE),
                    "digest": dependency_scope,
                }
            )
        record = ve.build_record(
            registry,
            gate_id,
            gate,
            profile_id,
            environment,
            snapshot,
            scope,
            scope_count,
            commands,
            consumed,
            "PASS",
            "",
        )
        ve.write_record(root, registry, record)


def applicability(root: Path, registry: ve.Registry) -> dict[str, tuple[bool, str]]:
    snapshot = ve.load_snapshot(root, registry)
    results: dict[str, tuple[bool, str]] = {}
    for gate_id in registry.gates:
        profile_id = ve.resolve_profile(registry, gate_id, PROFILE)
        results[gate_id] = ve.record_applicable(root, registry, gate_id, profile_id, snapshot)
    return results


def expect_stale(
    checker: Checker, label: str, results: dict[str, tuple[bool, str]], stale: set[str]
) -> None:
    for gate_id in sorted(results):
        applies, reason = results[gate_id]
        if gate_id in stale:
            checker.expect(
                not applies,
                f"{label}: {gate_id} record staled",
                "the record still applies to a tree it must not cover",
            )
        else:
            checker.expect(
                applies,
                f"{label}: {gate_id} record still applies",
                reason or "record does not apply",
            )


def expect_all_applicable(checker: Checker, label: str, results: dict[str, tuple[bool, str]]) -> None:
    for gate_id in sorted(results):
        applies, reason = results[gate_id]
        checker.expect(applies, f"{label}: {gate_id} record applies", reason or "record does not apply")


def release_transform(root: Path) -> None:
    """The release-please output a premain -> staging back-merge carries."""
    for relative in ("VERSION", "README.md", "ts/package.json", "ts/package-lock.json"):
        write(root, relative, read(root, relative).replace(OLD_VERSION, NEW_VERSION))
    section = (
        f"## [{NEW_VERSION}](https://example.invalid/compare/v{OLD_VERSION}...v{NEW_VERSION}) (2026-02-02)\n\n\n"
        "### Features\n\n"
        "* **tokens:** expose the Auth surface chip emphasis "
        "([def5678](https://example.invalid/commit/def5678))\n"
        "* **evidence:** re-collect the records the release stales "
        "([fedcba9](https://example.invalid/commit/fedcba9))\n\n"
    )
    changelog = read(root, "CHANGELOG.md")
    head, _, body = changelog.partition("\n\n")
    write(root, "CHANGELOG.md", head + "\n\n" + section + body)
    write(root, ".release-please-manifest.json", read(root, ".release-please-manifest.json").replace(OLD_VERSION, NEW_VERSION))
    write(
        root,
        ".release-please-manifest.premain.json",
        read(root, ".release-please-manifest.premain.json").replace(
            f"{OLD_VERSION}-rc.1", f"{NEW_VERSION}-rc.1"
        ),
    )


def scenario_release_transform(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("synthetic release transform (version bump + changelog section + manifest bump)")
    build_tree(root)
    synthesize_records(root, registry)
    before = applicability(root, registry)
    expect_all_applicable(checker, "baseline", before)

    snapshot_before = ve.load_snapshot(root, registry)
    raw_changelog_before = snapshot_before.files["CHANGELOG.md"].data
    raw_version_before = snapshot_before.files["VERSION"].data

    release_transform(root)

    snapshot_after = ve.load_snapshot(root, registry)
    checker.expect(
        snapshot_after.files["CHANGELOG.md"].data != raw_changelog_before,
        "transform changed the changelog bytes",
    )
    checker.expect(
        snapshot_after.files["VERSION"].data != raw_version_before,
        "transform changed the VERSION bytes",
    )
    checker.expect(
        snapshot_after.release_version == NEW_VERSION,
        "transform moved the recorded release version",
        snapshot_after.release_version,
    )
    checker.expect(
        snapshot_after.source_digest == snapshot_before.source_digest,
        "transform left the source projection untouched",
        "a release back-merge must not reach the product inputs",
    )
    checker.expect(
        snapshot_after.release_normalized_digest == snapshot_before.release_normalized_digest,
        "transform left the normalized release projection untouched",
    )
    after = applicability(root, registry)
    expect_all_applicable(checker, "after release transform", after)
    checker.expect(
        after["rubric"][0],
        "after release transform: rubric (catch-all) applies without re-collection",
        after["rubric"][1],
    )


def scenario_changelog_prose(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("changelog prose edit (the class's whole purpose)")
    build_tree(root)
    synthesize_records(root, registry)
    write(
        root,
        "CHANGELOG.md",
        read(root, "CHANGELOG.md")
        + "\n### Maintenance\n\n* ignore materialized host config "
        "([0123456](https://example.invalid/commit/0123456))\n",
    )
    expect_stale(checker, "changelog prose edit", applicability(root, registry), set())


def scenario_readme_prose(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("prose edit to a release-only file outside the class (README.md)")
    build_tree(root)
    synthesize_records(root, registry)
    write(root, "README.md", read(root, "README.md") + "\nAn unreviewed prose paragraph.\n")
    expect_stale(checker, "readme prose edit", applicability(root, registry), {"rubric"})


def scenario_manifest_structure(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("structural edit to a release-please manifest")
    build_tree(root)
    synthesize_records(root, registry)
    write(root, ".release-please-manifest.json", '{\n  ".": "' + OLD_VERSION + '",\n  "ts": "' + OLD_VERSION + '"\n}\n')
    expect_stale(checker, "manifest structure edit", applicability(root, registry), {"rubric"})


def scenario_manifest_respelling(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("canonicalized manifest: spelling folds, structure and duplicates do not")
    build_tree(root)
    synthesize_records(root, registry)
    write(root, ".release-please-manifest.json", '{".":"' + OLD_VERSION + '"}\n')
    results = applicability(root, registry)
    checker.expect(
        results["rubric"][0],
        "re-spelled but semantically identical manifest still applies",
        results["rubric"][1],
    )
    write(root, ".release-please-manifest.json", '{".":"' + OLD_VERSION + '",".": "' + NEW_VERSION + '"}')
    try:
        applicability(root, registry)
        checker.expect(False, "a manifest with a repeated key fails closed")
    except ve.EvidenceError as exc:
        checker.expect("repeats the key" in str(exc), "a manifest with a repeated key fails closed", str(exc))


def scenario_product_source(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("product source edit (ts/src/index.ts)")
    build_tree(root)
    synthesize_records(root, registry)
    write(root, "ts/src/index.ts", 'export const BRAND = "Theory Cloud Core";\n')
    expect_stale(checker, "source edit", applicability(root, registry), {"checks", "package", "rubric"})


def scenario_product_asset(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("product asset edit (assets/icon-theory-cloud.svg)")
    build_tree(root)
    synthesize_records(root, registry)
    write(
        root,
        "assets/icon-theory-cloud.svg",
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="31"/></svg>\n',
    )
    expect_stale(checker, "asset edit", applicability(root, registry), {"raster", "package", "rubric"})


def scenario_release_notes_member_is_refused(checker: Checker, registry: ve.Registry, root: Path) -> None:
    checker.section("the class cannot claim a file outside the release-only set")
    build_tree(root)
    data = dict(registry.data)
    data["releaseNotes"] = {"exact": ["CHANGELOG.md", "ts/src/index.ts"]}
    tampered = ve.Registry(path=registry.path, data=data)
    try:
        ve.validate_release_notes(tampered)
        checker.expect(False, "a release-notes member outside releaseOnly is refused")
    except ve.EvidenceError as exc:
        checker.expect(
            "releaseOnly" in str(exc),
            "a release-notes member outside releaseOnly is refused",
            str(exc),
        )
    data["releaseNotes"] = {"exact": ["CHANGELOG.md", ".release-please-manifest*.json"]}
    tampered = ve.Registry(path=registry.path, data=data)
    try:
        ve.validate_release_notes(tampered)
        checker.expect(False, "a release-notes pattern is refused")
    except ve.EvidenceError as exc:
        checker.expect(True, "a release-notes pattern is refused", str(exc))


SCENARIOS = (
    scenario_release_transform,
    scenario_changelog_prose,
    scenario_readme_prose,
    scenario_manifest_structure,
    scenario_manifest_respelling,
    scenario_product_source,
    scenario_product_asset,
    scenario_release_notes_member_is_refused,
)


def main(argv: list[str]) -> int:
    default_registry = Path(__file__).resolve().parent / "validation-gates.json"
    parser = argparse.ArgumentParser(description="Prove the release-notes projection.")
    parser.add_argument("--registry", type=Path, default=default_registry, help="path to validation-gates.json")
    parser.add_argument("--verbose", action="store_true", help="print every assertion, not just failures")
    args = parser.parse_args(argv)

    registry = ve.load_registry(args.registry)
    if not ve.matches_release_notes("CHANGELOG.md", registry):
        print("projection-check: FAIL (the registry declares no releaseNotes class for CHANGELOG.md)")
        return 1

    checker = Checker(args.verbose)
    workspace = Path(tempfile.mkdtemp(prefix="theory-cloud-design-projection-"))
    try:
        for index, scenario in enumerate(SCENARIOS):
            root = workspace / f"{index:02d}-{scenario.__name__}"
            root.mkdir(parents=True)
            scenario(checker, registry, root)
    finally:
        shutil.rmtree(workspace, ignore_errors=True)

    if checker.failures:
        print(
            f"projection-check: FAIL ({len(checker.failures)} of {checker.count} assertions): "
            + "; ".join(checker.failures[:5])
        )
        return 1
    print(
        f"projection-check: PASS ({checker.count} assertions, {len(SCENARIOS)} scenarios): "
        "a release transform keeps every record applicable, and every content change "
        "outside the release-notes class stales the records that bind it"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
