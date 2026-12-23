# Interaction refinement measurements (THE-4020)

Four candidate refinements were evaluated against this pack's tokens, FaceTheory
`v6.1.0` and the Phase 1 homepage build. One was adopted as a token change (the
focus ring), one as a §11 geometry rule (the action height), and two were
recorded as evaluated and not adopted.

This file is the measurement record. §11 of
`theory_cloud_branding_package.md` is the rule.

## What was measured, and how

**Proof class: local deterministic measurement.** Every number below comes from
arithmetic over committed token hex values, from the text of two stylesheets, or
from the FaceTheory `v6.1.0` release source. No browser ran, no pixel was
sampled, no server was started and no Docker image was used. Nothing here is a
screen-reader result, a rendered-pixel measurement or a WCAG conformance claim:
a ratio computed from a token pair says what the tokens allow, not what a
consumer paints.

Inputs

| Input | Ref |
| --- | --- |
| Token sets | `ts/src/tokens/base.ts`, `core.ts`, `mcp.ts`, `auth.ts` at this branch |
| Contract type | `@theory-cloud/facetheory` `v6.1.0`, `dist/stitch-tokens/types.d.ts` |
| Framework CSS | FaceTheory `v6.1.0` tag, `ts/src/responsive-primitives/index.ts` |
| Framework a11y harness | FaceTheory `v6.1.0` tag, `ts/test/unit/a11y-patterns.test.ts` |
| Phase 1 homepage | `theorycloud-handoffs/p1-2-3ca11a5/site/_site/index.html` and `assets/css/site.css` (read-only) |
| Contrast arithmetic | `ts/scripts/verify-contrast.mjs` (WCAG 2.2 relative luminance) |

## What the pack can express

The token set is `mode`, `palette`, `typography` (three font stacks — no sizes),
`roundness`, `spacing.baseUnit` (4 px). FaceTheory `v6.1.0` widened
`StitchTokenSet` with three optional fields: `surface?`, `focus?`
(`ringWidth`, `ringColor`, `ringOffset`) and `motion?`.

So of the four refinements, only the focus ring has a token slot. Action
height, target size and a display type scale are composition decisions a
consuming surface makes in its own stylesheet; the pack can state a rule for
them, and cannot ship a value for them. That is the difference between the
refinement that was adopted as a token and the two that were recorded.

## Measured baseline

FaceTheory `v6.1.0` (framework defaults a consumer app inherits):

| Surface | Value |
| --- | --- |
| Focus ring | `outline: var(--stitch-focus-ring-width, 2px) solid var(--stitch-focus-ring-color, #1b1b1f); outline-offset: var(--stitch-focus-ring-offset, 2px)` |
| Focus ring contrast, unset tokens | `#1b1b1f` on Midnight 1.09:1, on `surfaceContainer` 1.04:1 — below the 3:1 non-text floor |
| Buttons | `--sm` 2 rem (32 px), `--md` 2.5 rem (40 px), `--lg` 3 rem (48 px) `min-block-size` |
| Disabled | `[disabled]` / `[aria-disabled="true"]` uses `opacity: 0.62`; the `--blocked` button keeps full contrast because its reason text stays readable |
| a11y harness assertions | `a11y-patterns.test.ts` asserts `focus-visible` exists in the shipped stylesheet, plus skip-link, status-region and reduced-motion structure; no ring-contrast, target-size or type-scale assertion |

Phase 1 homepage (`index.html`, `site.css`), body 18 px / line-height 1.5 →
27 px line box, `.wrap` padding 20 px a side (280 px column at 320 px):

| Element | Measured |
| --- | --- |
| `.action-primary` "Try an example" | 45 px tall (27 + 2×8 padding + 2×1 border) |
| `.action-secondary` "I have an existing app" | 45 px tall |
| `.action-tertiary` "Download the original file" (ethos page) | 35 px tall (27 + 2×4 padding, no border) |
| `.site-nav a` | 30 px tall (27 + 2 padding-bottom + 1 border-bottom) |
| `.skip-link`, focused | 43 px tall |
| `:focus-visible` | `outline: 3px solid var(--core-blue); outline-offset: 2px` |
| `h1` | 2.25 rem (36 px) phone, 2.75 rem (44 px) ≥ 720 px, 4 rem (64 px) ≥ 1120 px |
| `h1` longest word "software" | 4.48 em in a conservative advance model = 161 px at 36 px; 1.74× headroom in the 280 px column; a 62.5 px `h1` would still fit one word |

## Framework harness run (item 19)

FaceTheory `v6.1.0` was taken read-only into a temp directory outside every
repository (`git clone --filter=blob:none --no-checkout --depth 1 --branch
v6.1.0`, sparse-checkout `ts/`), installed there with `npm ci`, and the two
harness files named by item 19 were run with the repository's own runner form:

```bash
node --import tsx --test --test-concurrency=1 \
  test/unit/a11y-patterns.test.ts test/unit/journey-keyboard-g1-g10.test.ts
```

Result: 18 tests, 18 pass, 0 fail, ~10.3 s. No browser, no Docker, no sibling
checkout touched, and the temp copy was removed afterwards.

What that run does and does not say: it proves the framework's own a11y harness
is green at the pin this pack validates against. It does not measure this
pack's tokens — the harness asserts the focus treatment structurally ("the
stylesheet must define a focus-visible ring") and computes one contrast ratio
from FaceTheory's own granted-consent fallback colours. So the focus token
addition cannot break it, and it provides no evidence for the refinements
beyond that. No screen-reader, rendered-pixel or zoom claim is made from it.

## Per-refinement table

| # | Candidate | Current token / value | Baseline metric | Candidate metric | Adopted | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| a | 48–52 px primary actions | No token; Phase 1 `.action-primary` / `.action-secondary` = 45 px; FaceTheory `--lg` button = 48 px | 45 px, off the 4 px grid (27 px line box + 16 px padding + 2 px border) | 48 px = 12 × `spacing.baseUnit`, inside the band | **Yes, as a §11 rule (not a token)** | 45 px is 3 px short of the band and off the 4 px grid; 48 px is the framework's own `--lg` button and stays on the grid. No WCAG criterion is crossed between the two (both exceed 2.5.5's 44 px), so this is a geometry rule, and the pack has no token to carry it. |
| b | 44 px targets | No token; measured targets 30 px (nav link), 35 px (tertiary action), 43 px (skip link), 45 px (primary/secondary) | Smallest measured target 30 px tall | 44 px is WCAG 2.5.5 (AAA); AA 2.5.8 asks 24 px | **No** | Every measured target already clears the AA floor the pack targets (2.5.8, 24 px). 44 px is AAA, and imposing it on every control across three consumer apps is a cascade with no AA gain; the pack records the numbers and leaves the call to the consuming stylesheet. §11 states the AA floor and the 2.5.5 inline exception. |
| c | 3 px focus ring with a gap | No `focus` token in any of the four token sets, so FaceTheory falls back to 2 px `#1b1b1f` | Fallback ring 1.09:1 on Midnight, 1.04:1 on `surfaceContainer` — fails 1.4.11's 3:1 | `ringWidth: "3px"`, `ringColor: "#2EA7FF"` (Core Blue), `ringOffset: "2px"` | **Yes, as a token** | The baseline fails the 3:1 non-text floor on every surface. The candidate measures 7.19:1 on Midnight, 6.88:1 on `surfaceContainerLow`, 6.39:1, 5.73:1, 5.06:1 on `surfaceBright`, and at least 5.26:1 on the tinted overlays; 3 px clears 2.4.13's 2 px thickness floor, and the 2 px gap is what keeps the ring off a Core Blue fill it is 1.00:1 against. FaceTheory `v6.1.0` already reads `--stitch-focus-ring-*`, so the token reaches consumers with no framework change. |
| d | Narrow display scale | No type-scale token (the typography tokens are three font stacks) | `h1` 36 px at the phone composition; longest heading word 161 px in a 280 px column (1.74× headroom; 62.5 px would still fit one word) | A reduced narrow display size | **No** | The narrow composition already fits: 320 px leaves a 280 px column and the widest heading word needs 161 px conservatively. A 400 % zoom of a 1280 px viewport is the same 320 px column, and the ≥ 1120 px size (4 rem) only applies where the column is ≥ 1072 px. Nothing overflows, so there is nothing to reduce. |

## The adopted change

`focus` is added to the base token set (and inherited by the Core, MCP and Auth
variants through the base spread):

```ts
focus: {
  ringWidth: "3px",
  ringColor: brandCoreBlue, // #2EA7FF
  ringOffset: "2px",
}
```

- `ts/src/tokens/types.ts` gains `TheoryCloudFocusTokens` and an optional
  `focus?` on `TheoryCloudTokenSet`, mirroring FaceTheory `v6.1.0`'s
  `StitchFocusTokens`. The field is optional there, so this is additive for
  consumer type imports: no exported name changes, nothing breaks.
- `ts/scripts/verify-contrast.mjs` asserts the block exists, that
  `ringWidth ≥ 3 px`, that `ringOffset ≥ 2 px`, and that `ringColor` reaches
  3:1 on every ramp ground and on the 8 % and 12 % tinted overlays of each
  surface's own `surfaceTint`.
- Failing-first: the rule was added to the script in its own commit, where
  `npm run check` fails with `no focus token block — FaceTheory's primitives
  then fall back to a 2 px #1b1b1f ring, which measures 1.09:1 on #081226` for
  each of the four token sets; the token commit turns it green.

### Cascade

Additive and forward-only. Consumers see the new ring only when they pin the
release that carries it: `autheory` (`hub-admin-portal`), `theory-mcp-server`
(`control-plane`) and the documentation site — which already ships 3 px Core
Blue at a 2 px offset, so the token names what that stylesheet already does.
No FaceTheory primitive change is required; the framework's CSS variables are
already in `v6.1.0`. The three assertions FaceTheory's harness makes about the
focus treatment are structural and stay satisfied.

## Recorded, not adopted

- `onError` Ice White on the error fill measures 2.86:1 — below the 3:1
  large-text floor as well as the 4.5:1 body floor. Recorded in §11 and in
  `verify-contrast.mjs` as an open token decision (THE-4019); error surfaces
  carry text through `errorContainer` with `onErrorContainer` (13.74:1).
- A blocked/explained control keeps full contrast (`--blocked` in FaceTheory
  `v6.1.0`), while a genuinely inactive one may dim (`opacity: 0.62`). §11
  states the rule; the pack ships no dimmed text colour, so a consumer has no
  sanctioned token to mislabel as "disabled".
