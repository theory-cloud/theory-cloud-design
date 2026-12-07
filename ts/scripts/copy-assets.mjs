#!/usr/bin/env node
/**
 * Stage the repo-root `assets/` tree into `ts/dist/assets/` so the
 * published package tarball carries the brand assets next to the
 * compiled `dist/assets.js` module.
 *
 * Runs as part of `npm run build` after `tsc` emits the compiled JS.
 *
 * Ownership proof. `ts/dist` is a gitignored build output, so a symlinked
 * `ts/dist` is invisible in `git status`. The old code joined `ts/dist` and
 * deleted the result with `rmSync(dest, { recursive: true, force: true })`, so
 * a symlinked build directory redirected both the delete and the copy outside
 * this checkout -- `$HOME/assets`, for example. Every path this script deletes
 * or writes is now resolved and proved to sit exactly in `<repo>/ts/dist`, with
 * no symlink between the checkout and the target, and a refusal exits non-zero
 * before anything is removed.
 */

import { cpSync, existsSync, lstatSync, mkdirSync, realpathSync, rmSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join, sep } from "node:path";
import { fileURLToPath } from "node:url";

const refuse = (reason) => {
  console.error(`copy-assets: refusing to build (${reason})`);
  process.exit(1);
};

const realpath = (path, label) => {
  try {
    return realpathSync(path);
  } catch (error) {
    return refuse(`cannot resolve ${label} ${path}: ${error.message}`);
  }
};

const here = realpath(dirname(fileURLToPath(import.meta.url)), "this script's directory");
const tsDir = join(here, "..");
const repoRoot = join(tsDir, "..");

const repoReal = realpath(repoRoot, "the repository root");
if (repoReal === "/") refuse("the repository root is the filesystem root");
let homeReal = "";
try {
  homeReal = realpathSync(homedir());
} catch {
  homeReal = "";
}
if (homeReal && repoReal === homeReal) refuse("the repository root is $HOME");

const tsReal = realpath(tsDir, "ts");
if (tsReal !== join(repoReal, "ts")) refuse(`ts resolves outside this checkout: ${tsReal}`);

const distDir = join(tsReal, "dist");
if (existsSync(distDir) && lstatSync(distDir).isSymbolicLink()) {
  refuse(`the build directory is a symlink, not a directory: ${distDir}`);
}
mkdirSync(distDir, { recursive: true });

const distReal = realpath(distDir, "the build directory");
if (distReal !== join(tsReal, "dist")) {
  refuse(`the build directory resolves outside this checkout: ${distReal}`);
}
if (!distReal.startsWith(tsReal + sep) || !tsReal.startsWith(repoReal + sep)) {
  refuse(`the staged assets directory is not inside ${join(tsReal, "dist")}: ${distReal}`);
}

const src = join(repoReal, "assets");
if (!existsSync(src)) {
  console.error(`copy-assets: source missing: ${src}`);
  process.exit(1);
}
const srcReal = realpath(src, "the asset master directory");
if (srcReal !== join(repoReal, "assets")) {
  refuse(`the asset master directory resolves outside this checkout: ${srcReal}`);
}

const dest = join(distReal, "assets");
if (existsSync(dest) && lstatSync(dest).isSymbolicLink()) {
  refuse(`the staged assets directory is a symlink: ${dest}`);
}

rmSync(dest, { recursive: true, force: true });
cpSync(srcReal, dest, { recursive: true });

console.log(`copy-assets: ${srcReal} -> ${dest}`);
