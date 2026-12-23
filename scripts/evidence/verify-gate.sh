#!/usr/bin/env bash
# Purpose: verify one gate's tracked evidence record against this tree.
#
# This is the CI entry point, and it verifies only. CI never executes a gate:
# gates are verified once, on the pull request into staging, from a record the
# steward produced locally. A record applies when its recorded input digests,
# its proof profile and its approved command set all match this tree, and a
# catch-all gate's composed dependencies still apply too. A missing, stale,
# mismatched or failed record fails the job with the command that produces one
# locally.
#
# Fork pull requests are not special-cased: a fork cannot carry a record
# produced here, so it fails closed like any other untrusted origin. External
# contributions arrive through a pre-arranged branch negotiated with CODEOWNERS,
# and a code owner carries the change into staging with local evidence.
#
# Shell floor: bash 3.2, the macOS /bin/bash, through bash 5.x. This script uses
# only what those shells share -- `[[ ]]`, arrays and `${BASH_SOURCE[0]}` -- and
# it never expands an optional array unguarded, because bash 3.2 treats an empty
# array as unset under `set -u`: `${args[@]}` aborted the whole run, and the EXIT
# trap handed that abort to the shell as status 0, so the verifier printed a
# portability error and then reported the gate as verified. A shell below the
# floor is now refused by name, and every case here is proved on the interpreters
# the environment provides by scripts/evidence/check-shell-portability.py.
#
# Exit codes: 0 the record applies to this tree; 1 no applicable record.
#
# Usage: scripts/evidence/verify-gate.sh --gate <gate-id> [--profile <id>]
set -euo pipefail

# --- shell floor: bash 3.2 (macOS /bin/bash) ---------------------------------
# scripts/evidence/check-shell-portability.py extracts this block and proves it
# against a table of version pairs, so the refusal below is tested rather than
# assumed. It runs before anything reads the tree: a shell under the floor is
# named here instead of failing later with an unbound-variable error.
shell_major="${BASH_VERSINFO[0]:-0}"
shell_minor="${BASH_VERSINFO[1]:-0}"
if [[ "${shell_major}" -lt 3 ]] ||
  { [[ "${shell_major}" -eq 3 ]] && [[ "${shell_minor}" -lt 2 ]]; }; then
  echo "verify-gate: FAIL (bash 3.2 or newer is required; this is ${BASH_VERSION:-an unnamed shell})" >&2
  exit 1
fi
# --- end shell floor ---------------------------------------------------------

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "${repo_root}"

gate=""
profile=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --gate)
      if [[ $# -lt 2 ]]; then
        echo "verify-gate: FAIL (--gate needs a value)" >&2
        exit 1
      fi
      gate="$2"
      shift 2
      ;;
    --profile)
      if [[ $# -lt 2 ]]; then
        echo "verify-gate: FAIL (--profile needs a value)" >&2
        exit 1
      fi
      profile="$2"
      shift 2
      ;;
    --help|-h)
      cat <<'USAGE'
usage: scripts/evidence/verify-gate.sh --gate <gate-id> [--profile <id>]

Verifies the gate's reviewed evidence record for the requested proof profile.
Nothing is executed: when no record applies, this prints the local collection
command and exits 1.
USAGE
      exit 0
      ;;
    *)
      echo "verify-gate: FAIL (unknown argument: $1)" >&2
      exit 1
      ;;
  esac
done

if [[ -z "${gate}" ]]; then
  echo "verify-gate: FAIL (--gate is required)" >&2
  exit 1
fi

# The optional argv is expanded only through the guarded form below. On bash 3.2
# an empty array is unset under `set -u`, so `${forward_args[@]+"${forward_args[@]}"}`
# contributes no words instead of aborting the run; with one pair it contributes
# both words. The words keep their boundaries, so a profile value with a space or
# a glob character reaches the verifier as one argument.
forward_args=()
if [[ -n "${profile}" ]]; then
  forward_args=(--profile "${profile}")
fi

summary_line() {
  if [[ -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
    printf '%s\n' "$1" >>"${GITHUB_STEP_SUMMARY}"
  fi
}

verify_stderr="$(mktemp)"

# Fail closed. bash 3.2 hands a `set -u` or `set -e` abort to an EXIT trap with
# status 0, so a trap that simply returns the status it was given turns a fatal
# error into a passing gate. Until an outcome is decided this script reports
# failure, and only the verified path sets verify_status to 0.
verify_status=1

finish() {
  local status=$?
  rm -f -- "${verify_stderr}"
  if [[ "${status}" -ne 0 ]]; then
    exit "${status}"
  fi
  exit "${verify_status}"
}
trap finish EXIT

if python3 scripts/evidence/validation_evidence.py verify --gate "${gate}" ${forward_args[@]+"${forward_args[@]}"} 2>"${verify_stderr}"; then
  cat "${verify_stderr}" >&2 || true
  echo "gate ${gate}: evidence-verified (no command executed in this run)"
  summary_line "- \`${gate}\`: evidence-verified from the reviewed local record (not executed in this run)"
  verify_status=0
  exit 0
fi

cat "${verify_stderr}" >&2 || true
reason="$(grep -m1 'validation-evidence: FAIL' "${verify_stderr}" || true)"
echo "gate ${gate}: no applicable evidence record (${reason:-no applicable record})" >&2
echo "produce evidence locally: run 'make rubric' on this tree and commit the record it writes; CI verifies records and never executes a gate" >&2
summary_line "- \`${gate}\`: FAILED, no applicable evidence record; produce evidence locally"
exit 1
