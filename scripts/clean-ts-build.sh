#!/usr/bin/env bash
# Purpose: remove this checkout's `ts/` build outputs, and nothing else.
#
# `make clean` used to run `cd $(TS_DIR) && npm run clean && rm -rf node_modules`
# with `TS_DIR` a make variable any caller can override, so
# `make TS_DIR=/somewhere/else clean` deleted a `node_modules` directory outside
# this checkout. The target is now derived from this script's own location, and
# every deletion is proved before it happens:
#
#   * the repository root is the parent of this script's directory -- never
#     $PWD, never a caller variable;
#   * `ts/` must be a real directory, not a symlink, and must resolve to exactly
#     `<repo>/ts`;
#   * `ts/dist` and `ts/node_modules` must not be symlinks, and their resolved
#     parent must still be `<repo>/ts`, so a symlinked build output cannot
#     redirect the delete outside the checkout.
#
# Every target is proved before the first deletion, so a refusal removes
# nothing and exits non-zero: a skipped cleanup can never read as a completed
# one.
#
# Usage: scripts/clean-ts-build.sh
set -euo pipefail

refuse() {
  printf 'clean-ts-build: FAIL (%s)\n' "$1" >&2
  exit 1
}

# The physical path of an existing directory: `pwd -P` resolves every symlink
# on the way, and the subshell means a failure cannot leave us in a new cwd.
physical_dir() {
  ( cd -- "$1" 2>/dev/null && pwd -P )
}

script_dir="$(physical_dir "$(dirname -- "${BASH_SOURCE[0]}")")" ||
  refuse "cannot resolve this script's directory"
repo_root="$(physical_dir "${script_dir}/..")" ||
  refuse "cannot resolve the repository root"

[[ -n "${repo_root}" ]] || refuse "the repository root resolved empty"
[[ "${repo_root}" != "/" ]] || refuse "the repository root is the filesystem root"
if [[ -n "${HOME:-}" ]]; then
  home_real="$(physical_dir "${HOME}")" || home_real=""
  [[ "${home_real}" != "${repo_root}" ]] || refuse "the repository root is \$HOME"
fi

ts_entry="${repo_root}/ts"
[[ ! -L "${ts_entry}" ]] || refuse "ts is a symlink, not a directory: ${ts_entry}"
ts_dir="$(physical_dir "${ts_entry}")" || refuse "ts is not an existing directory: ${ts_entry}"
[[ "${ts_dir}" == "${repo_root}/ts" ]] ||
  refuse "ts resolves outside this checkout: ${ts_dir}"

targets=("${ts_dir}/dist" "${ts_dir}/node_modules")

# Prove every target before deleting any of them, so a refusal is a no-op.
for target in "${targets[@]}"; do
  [[ ! -L "${target}" ]] || refuse "build output is a symlink: ${target}"
  [[ "${target}" == "${ts_dir}/"* ]] || refuse "target is not inside ${ts_dir}: ${target}"
  [[ -e "${target}" ]] || continue
  parent="$(physical_dir "$(dirname -- "${target}")")" ||
    refuse "cannot resolve the parent of ${target}"
  [[ "${parent}" != "/" ]] || refuse "the parent of ${target} is the filesystem root"
  [[ "${parent}" == "${ts_dir}" ]] ||
    refuse "the parent of ${target} resolves outside ${ts_dir}: ${parent}"
done

for target in "${targets[@]}"; do
  [[ -e "${target}" ]] || continue
  rm -rf -- "${target}"
  printf 'clean-ts-build: removed %s\n' "${target#"${repo_root}/"}"
done
