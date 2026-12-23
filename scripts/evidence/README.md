# Evidence and rubric

This repository has one rubric entry point and one record set. `make rubric`
runs every gate locally and writes the records under `evidence/`; CI runs only
the verification, on pull requests to `staging`.

## What "passing" means

- An item passes when its verifier result is in a locally produced, input-bound
  record that CI verifies on pull requests to `staging`.
- The record binds the exact tracked inputs the verifier ran against. CI
  recomputes those projections and checks the record still applies to the pull
  request tree. It never executes a gate.
- A missing, stale or non-`PASS` record fails the pull request with "produce
  evidence locally" and the command that produces one.
- No gate runs on a push, and no gate runs on a release-branch pull request: the
  merged tree is the tree the pull request already verified.

## The rubric

| Gate | Scope | Commands | Profile |
| --- | --- | --- | --- |
| `raster` | `assets/`, `scripts/build-assets.py`, `scripts/requirements.txt` | `python3 scripts/build-assets.py`, `git diff --exit-code -- assets/` | `linux-arm64` |
| `checks` | `ts/` | `npm ci`, `npm run check` (`typecheck` + `typecheck:facetheory`) | `linux-arm64` |
| `package` | `ts/`, `assets/` | `npm run build`, `npm pack --dry-run` | `linux-arm64` |
| `projection` | `scripts/evidence/` | `python3 scripts/evidence/check-release-notes-projection.py` | `linux-arm64` |
| `cleanup-safety` | `Makefile`, `scripts/check-cleanup-safety.py`, `scripts/clean-ts-build.sh`, `scripts/evidence/`, `ts/scripts/` | `python3 scripts/check-cleanup-safety.py` | `linux-arm64` |
| `shell-portability` | `scripts/` | `python3 scripts/evidence/check-shell-portability.py` | `linux-arm64` |
| `rubric` | `**` | none; composes `raster`, `checks`, `package`, `projection`, `cleanup-safety` and `shell-portability` | `linux-arm64` |

The npm commands run with `ts/` as their working directory, matching the
Makefile.

`rubric` is the catch-all gate. Its scope is every tracked path, so an edit to
the evidence tooling, the registry, a workflow or this document stales it and
forces a fresh local run. It is the gate CI verifies.

## The release-notes class

A premain → staging back-merge carries release-please output, and it must be a
release-only change. `VERSION`, the README version example and the two `ts/`
package files are only version stamps, so the release-only projection folds the
version literal in them. A changelog is not: every release appends a whole
generated prose section that no version substitution can fold, so the catch-all
gate staled on every back-merge and each one needed a records commit.

The registry's `releaseNotes` class closes that gap for exactly the release
history, and nothing else:

| Path | Projection |
| --- | --- |
| `CHANGELOG.md` | presence and mode only; release history prose that no gate reads contributes no bytes |
| `.release-please-manifest.json` | canonicalized JSON, then each semver-shaped version value becomes one token |
| `.release-please-manifest.premain.json` | same; it carries the prerelease track the `VERSION` literal does not name |

What keeps the class from hiding anything:

- It is an exact-path allowlist with no prefixes and no patterns, and
  `load_registry` refuses a member that is not also declared `releaseOnly`. The
  class narrows the release projection; it never mutes a product input.
- Every path outside it keeps the treatment it had, so a real edit to `README.md`
  (release-only but not release-notes) or to any product input still stales the
  records that bind it.
- A manifest keeps its keys, its structure and every non-version value bound, and
  a repeated key or an unparseable document is a hard error rather than a
  projection, so both fail closed.
- The registry is inside the catch-all gate's scope, so adding a path stales the
  `rubric` record and has to be re-collected in the pull request that adds it.
- The `projection` gate runs `check-release-notes-projection.py`, which fails if
  the class is removed or weakened: dropping `CHANGELOG.md` fails the release
  transform, dropping a manifest fails the canonicalization assertions, and
  removing the class fails outright. Deleting the class therefore cannot land
  green.

## Cleanup safety

Two paths in this repository delete state: `make clean` (via
`scripts/clean-ts-build.sh`) and the asset staging step (`ts/scripts/copy-assets.mjs`,
which clears `ts/dist/assets` before copying). Both used to compute the target
from a value that could point outside the checkout — a caller-overridable
`$(TS_DIR)`, and a gitignored `ts/dist` that a symlink can redirect — so
`make TS_DIR=/somewhere clean` deleted a `node_modules` outside the checkout and
a symlinked `ts/dist` pointed the staging delete at whatever the link named.

Both now resolve their target and prove it before use: the checkout is the
script's own location, never `$PWD` and never a variable; every path is proved
to resolve strictly inside `ts/`; a symlinked `ts/`, `ts/dist` or `ts/node_modules`
is refused; and a refusal exits non-zero having removed nothing.

`cleanup-safety` is the gate that keeps that true, and it is written to stay
safe when it is deliberately run against pre-fix source: each case runs the real
scripts inside a fresh per-case sandbox with `HOME`, the temp directory and every
writable path redirected into that case, so unsafe source deletes a sandbox
sentinel and fails the assertion instead of reaching the host. It also proves the
projection check's workspace removal stays inside its own `mkdtemp` leaf. It
needs `make`, `node` and `git`, which the producer installs.

Any new path that deletes state belongs in this gate with the same shape: an
owned root derived from the file's own location, a resolved target proved to sit
strictly inside it, a refusal instead of a silent skip, and a sentinel outside
the intended deletion root.

## The shell floor

`verify-gate.sh` is the CI entry point and it also runs on the steward host, where
`/bin/bash` is 3.2. Two defects there reported a gate as verified without
checking anything. On 3.2 an empty array is unset under `set -u`, so expanding the
optional `--profile` argv with `"${profile_args[@]}"` aborted the run; and an
`EXIT` trap handed that abort to the shell as status 0, so the abort looked like
a pass. A dangling option value (`--profile` with nothing after it) reached the
same masked abort through `shift`.

The floor is now 3.2 through 5.x, and it is stated rather than assumed. The
optional argv is expanded only as `${forward_args[@]+"${forward_args[@]}"}`, which
contributes no words when the array is empty and both words when it holds a pair,
keeping every word boundary. A shell under 3.2 is refused by name before anything
reads the tree, a missing option value is refused by name, and the script fails
closed: until an outcome is decided it reports failure, so no fatal error can be
read as success on any shell.

`shell-portability` is the gate that keeps that true. It drives the real script
with zero, one and two optional words, compares its status and its
`validation-evidence: FAIL` line against a direct verifier call, proves a
single-word value keeps its boundary, and proves the shell-floor block by
extracting it from the script's own source and running it against a table of
version pairs. A lint rejects any tracked shell script that expands a
possibly-empty array outside the guarded idiom, so the defect cannot come back by
edit.

Interpreters are discovered, never downloaded: `/bin/bash`, the usual Homebrew and
`/usr/local` paths, and `bash` on `PATH`. Every interpreter found is exercised and
named. The producer image ships bash 5 only, so a producer run proves the 5.x
class and the static lint and says which class it did not exercise; on a host with
`/bin/bash` 3.2 the same gate proves the 3.2 class:

```bash
python3 scripts/evidence/check-shell-portability.py --verbose
python3 scripts/evidence/check-shell-portability.py --require-bash-3   # steward host run
```

`--require-bash-3` refuses to pass when no bash 3.x interpreter was found, so a
host run cannot quietly claim a class it never exercised.

## Producing a record

```bash
make rubric            # every gate, in the pinned producer
make rubric-force      # re-execute even when a record already applies
```

Both targets run `scripts/evidence/linux-producer.sh`, which starts the pinned
producer image (`node:24-slim` by digest, arm64 under colima) and collects the
gates inside it. The record must be produced there: the favicon ICO frames are
zlib-compressed, so only the Linux raster toolchain reproduces the committed
bytes, and the macOS host produces a different ICO. Collecting on the host fails
the profile's environment check on purpose.

Then:

1. Commit the record **records-only**. The commit touches nothing outside
   `evidence/`. A paired reviewer checks that commit's diff.
2. CI verifies it: `bash scripts/evidence/verify-gate.sh --gate rubric`.

## Verifying locally

```bash
make verify-evidence   # what CI runs
```

The `projection` gate's check is also runnable on its own; it is pure Python and
touches no network:

```bash
python3 scripts/evidence/check-release-notes-projection.py --verbose
```

## Changing the gate set

Edit `scripts/evidence/validation-gates.json`. Pin tools; never use `latest`. A
gate's scope must name every tracked input its commands read, and its record must
be re-produced in the same pull request. Do not add a second CI command set: a
gate that runs in CI as well as locally is verified twice, and the second run is
the one that flakes.
