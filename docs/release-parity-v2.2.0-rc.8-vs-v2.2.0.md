# Release parity — `@theory-cloud/design` 2.2.0 against the `v2.2.0-rc.8` reference (THE-4021, parity half)

**Question.** The portal pins the published release tarball
`theory-cloud-design-2.2.0.tgz`; the brand boards were drawn against the
`v2.2.0-rc.8` reference. Do the two carry the same tokens?

**Answer: yes — token for token identical.** All 224 token leaves (four token
sets) match, the compiled token modules are byte-identical, and the twelve
brand assets are byte-identical. The only differences between the two tarballs
are the `version` literal and the FaceTheory dev-dependency pin inside
`package.json`, neither of which reaches `dist/`.

This record closes the parity half of THE-4021 only. No release, tag, package
publish or promotion is part of it; the release train that carries THE-4019 and
THE-4020 follows after this branch merges to `staging`, on operator approvals,
and THE-4021 stays open until that release is published.

## What was compared

| Side | Source | Identity |
| --- | --- | --- |
| Portal pin (release) | `theory-cloud-design-2.2.0.tgz` from GitHub Release `v2.2.0` | `sha256:b5213df6fb85394ac1a8a9f9836a2dac33bd3daa1c56bb23aa73ac02cf46e9a9`, 57,473 bytes, published 2026-11-18T02:17:59Z |
| Boards' reference (prerelease) | `theory-cloud-design-2.2.0-rc.8.tgz` from GitHub Release `v2.2.0-rc.8` | `sha256:6c15aec0d92ea22e41b82c533ee1f17eb5392fbdefcaba4921104ec2aae0fa2f`, 57,479 bytes, published 2026-11-30T04:51:30Z |
| Reference sources | tags in this repository: `v2.2.0` = `22c14c1a4d5b6f86e208834635221d19dc2a5661`, `v2.2.0-rc.8` = `3398a53b8885adfeff5fd588a23c750bebce1f0c` | read with `git show` only; no checkout |

`v2.2.0-rc.8` was published twelve days **after** `v2.2.0`, as the prerelease
track continuing on `premain` after the stable release. Both releases carry one
asset — the tarball — and no `SHA256SUMS.txt`, no board or reference file:

```
v2.2.0       : [theory-cloud-design-2.2.0.tgz]           (57,473 bytes)
v2.2.0-rc.8  : [theory-cloud-design-2.2.0-rc.8.tgz]      (57,479 bytes)
```

So the download was verified against the GitHub-attested asset digest
(`gh api /repos/theory-cloud/theory-cloud-design/releases/tags/<tag>` →
`assets[].digest`), which matched `shasum -a 256` of each downloaded tarball
exactly, as listed above. Both tarballs were downloaded into a temp directory
outside every repository and removed afterwards.

## Method

1. Extracted both tarballs and imported each `dist/tokens/index.js` directly,
   so the comparison is over the compiled token objects a consumer receives.
2. Flattened each of the four token sets (`base`, `core`, `mcp`, `auth`) to
   leaf paths and compared them: **224 identical leaves, 0 differences**.
3. Compared the tarball contents file by file: identical file lists (45 files
   each, 12 of them assets), `diff -r` over `dist/assets` reports no
   difference, and all six compiled token modules hash the same:

| Module | sha256 (both tarballs) |
| --- | --- |
| `dist/tokens/index.js` | `fc3fe4211a8d93f1aea444270e0c3aa6d267dbdc27f9d5d08e1dec7f67d524c5` |
| `dist/tokens/base.js` | `95a2f58bb06bd76a31872121f6d780e8a43cee2037abc6b82ca3adae023219de` |
| `dist/tokens/core.js` | `7f3c67de1db31f5a0e432e23edefc93c4d38d7a4f53ca9749ee14d989f090ee1` |
| `dist/tokens/mcp.js` | `bc83b6fdec5aa83fdbc1dd9cb048a4c2e734964652f53ae5a32033f94e380a66` |
| `dist/tokens/auth.js` | `5b9ee22845944547dfb7e2201d9f99bd27239359368e15f8bd0ef522f41d63d3` |
| `dist/tokens/types.js` | `aec28d631eea6465207d634df472014fdb1244c71659d40bcf44d4165812d1bb` |

4. Grounded the reference in the repository: `git diff v2.2.0 v2.2.0-rc.8 -- ts/src`
   is empty, so the token sources of the `v2.2.0-rc.8` tag are the same sources
   as the `v2.2.0` tag's. Across all paths the two tags differ in ten files —
   `.gitignore`, `.release-please-manifest.premain.json`, `CHANGELOG.md`,
   `README.md`, `VERSION`, three `evidence/` records, and `ts/package.json`
   with `ts/package-lock.json`. Nothing under `ts/src`, nothing under
   `assets/`.

## Token family parity

| Family | Leaves per set | 2.2.0 | v2.2.0-rc.8 | Verdict |
| --- | --- | --- | --- | --- |
| `mode` | 1 | `dark` | `dark` | match |
| `palette` | 47 | see the table below | identical | match |
| `typography` | 3 | Geist display stack, Inter body stack, Inter label stack | identical | match |
| `roundness` | 4 | `sm 2`, `md 4`, `lg 8`, `xl 14` | identical | match |
| `spacing` | 1 | `baseUnit 4` | identical | match |

Surface variants, both releases (each variant overrides only `palette`; the
other four sections are the base's):

| Set | Palette overrides against base |
| --- | --- |
| `core` | none |
| `mcp` | `surfaceTint` `#7A5CFF` (Violet Signal), `inversePrimary` `#5A3FDB` |
| `auth` | `surfaceTint` `#6F7D95` (Steel) |

## Palette values (base set, identical in both releases)

| Slot | Value | Slot | Value |
| --- | --- | --- | --- |
| `primary` | `#2EA7FF` | `secondary` | `#7A5CFF` |
| `primaryContainer` | `#143B5C` | `secondaryContainer` | `#2C1F6B` |
| `primaryFixed` | `#7FC7FF` | `secondaryFixed` | `#B6A4FF` |
| `primaryFixedDim` | `#5CB5FF` | `secondaryFixedDim` | `#9B85FF` |
| `onPrimary` | `#081226` | `onSecondary` | `#F4F8FF` |
| `onPrimaryContainer` | `#F4F8FF` | `onSecondaryContainer` | `#F4F8FF` |
| `onPrimaryFixed` | `#081226` | `onSecondaryFixed` | `#081226` |
| `onPrimaryFixedVariant` | `#1C2433` | `onSecondaryFixedVariant` | `#1C2433` |
| `inversePrimary` | `#1274BF` | `tertiary` | `#C9A96B` |
| `surfaceTint` | `#2EA7FF` | `tertiaryContainer` | `#3B2F16` |
| `tertiaryFixed` | `#E6D09A` | `tertiaryFixedDim` | `#D8BF85` |
| `onTertiary` | `#081226` | `onTertiaryContainer` | `#F4F8FF` |
| `onTertiaryFixed` | `#081226` | `onTertiaryFixedVariant` | `#1C2433` |
| `background` | `#081226` | `surface` | `#081226` |
| `surfaceBright` | `#1D2E5C` | `surfaceDim` | `#050A1A` |
| `surfaceContainerLowest` | `#050A1A` | `surfaceContainerLow` | `#0B172D` |
| `surfaceContainer` | `#111E38` | `surfaceContainerHigh` | `#17264A` |
| `surfaceContainerHighest` | `#1D2E5C` | `surfaceVariant` | `#17264A` |
| `inverseSurface` | `#F4F8FF` | `inverseOnSurface` | `#1C2433` |
| `onBackground` | `#F4F8FF` | `onSurface` | `#F4F8FF` |
| `onSurfaceVariant` | `#DCE6F5` | `outline` | `#6F7D95` |
| `outlineVariant` | `#3B465C` | `error` | `#FF5A65` |
| `errorContainer` | `#4A1720` | `onError` | `#F4F8FF` |
| `onErrorContainer` | `#F4F8FF` | | |

## Every difference between the two tarballs

| Path | 2.2.0 | v2.2.0-rc.8 | Reaches a consumer? |
| --- | --- | --- | --- |
| `package.json` `version` | `"2.2.0"` | `"2.2.0-rc.8"` | Yes — it is the installed version string |
| `package.json` `devDependencies["@theory-cloud/facetheory"]` | `…/download/v5.2.0/theory-cloud-facetheory-5.2.0.tgz` | `…/download/v5.3.1/theory-cloud-facetheory-5.3.1.tgz` | No — a dev-only validation input, not shipped in `dist/` |

Those are the only two differences. No palette, typography, roundness or
spacing value differs, and no asset differs.

## Version literals on `staging` and at the release

| Surface | Value on `origin/staging` (`597183a`) | Value at tag `v2.2.0` |
| --- | --- | --- |
| `VERSION` | `2.2.0 # x-release-please-version` | `2.2.0 # x-release-please-version` |
| `.release-please-manifest.json` (stable) | `{"." : "2.2.0"}` | — |
| `.release-please-manifest.premain.json` (prerelease) | `{"." : "2.2.0-rc.8"}` | — |
| `ts/package.json` `version` | `2.2.0-rc.8` | `2.2.0` |
| `ts/package-lock.json` `version` | `2.2.0-rc.8` | `2.2.0` |

`staging` therefore carries the stable manifest at `2.2.0` and the prerelease
track at `2.2.0-rc.8`: the prerelease lane is still on the rc.8 line after the
stable 2.2.0 release, which is why the next release train from this branch will
produce a new prerelease from `premain` before any new stable. These literals
are release-please's to write on release (`releaseOnly` projection);
they are recorded here, not edited.

## Outcome

- Parity confirmed: the portal's pinned `2.2.0` tarball carries exactly the
  tokens and assets of the `v2.2.0-rc.8` reference. No consumer pin change is
  needed for parity, and the boards' swatches stand for the pinned release.
- The next release — carrying THE-4019 (contrast guidance and the executable
  contrast contract) and THE-4020 (the `focus` token block) — runs
  `staging → premain → main` on operator approvals after this branch merges to
  `staging`. That release will add `focus` to each token set, which is the one
  token difference consumers will see; no `premain` or `main` pull request and
  no publish is opened by this work.
