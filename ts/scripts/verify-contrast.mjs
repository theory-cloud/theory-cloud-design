#!/usr/bin/env node
/**
 * Theory Cloud — the contrast contract verifier.
 *
 * Reads the compiled token sets from `ts/dist/tokens/index.js` (so it checks
 * what the published tarball actually ships) and executes the contrast rules
 * that `theory_cloud_branding_package.md` §6 and §11 state in prose.
 *
 * The floors are the standards, not an opinion:
 *
 *   WCAG 2.2 SC 1.4.3 Contrast (Minimum), AA  — 4.5:1 normal text, 3:1 large text
 *   WCAG 2.2 SC 1.4.11 Non-text Contrast, AA  — 3:1 for UI component states and
 *                                               meaningful graphical objects
 *   WCAG 2.2 SC 2.4.7 Focus Visible, AA       — a visible focus indicator (no ratio)
 *   WCAG 2.2 SC 2.4.13 Focus Appearance, AAA  — >= 2 CSS px thick indicator, >= 3:1
 *                                               against its adjacent colours
 *
 * Ratios use the WCAG relative-luminance formula on the sRGB hex values the
 * token modules lock (§27.C). Nothing here samples a screenshot or reads a
 * rendered pixel: a rule this script passes is a token-pair measurement. A
 * rendered-state measurement — a focus ring over a real control, a tint over a
 * real photograph, a chart mark on a real chart — stays a consumer-side check.
 *
 * Outcome classes:
 *
 *   FAIL     a rule with a floor is below its floor
 *   FINDING  a pair §11 documents as below a floor no longer measures inside the
 *            band it is classified in — the documentation drifted from the
 *            colours, in either direction
 *
 * Run: node scripts/verify-contrast.mjs   (after `npm run build`)
 */

import {
  brandCoreBlue,
  brandIceWhite,
  brandMidnight,
  brandMist,
  brandSteel,
  brandVioletSignal,
  theoryCloudAuthTokens,
  theoryCloudBaseTokens,
  theoryCloudCoreTokens,
  theoryCloudMcpTokens,
} from "../dist/tokens/index.js";

/* -------------------------------------------------------------------------- */
/* WCAG arithmetic                                                            */
/* -------------------------------------------------------------------------- */

const TOKEN_SETS = [
  ["base", theoryCloudBaseTokens],
  ["core", theoryCloudCoreTokens],
  ["mcp", theoryCloudMcpTokens],
  ["auth", theoryCloudAuthTokens],
];

/** The Midnight elevation ramp, darkest to brightest (§11, dark-first). */
const RAMP = [
  "background",
  "surfaceDim",
  "surfaceContainerLow",
  "surfaceContainer",
  "surfaceContainerHigh",
  "surfaceBright",
];

const parseHex = (value) => {
  const hex = String(value).replace("#", "");
  if (!/^[0-9a-fA-F]{6}$/.test(hex)) {
    throw new Error(`not a six-digit hex colour: ${JSON.stringify(value)}`);
  }
  return [0, 2, 4].map((offset) => parseInt(hex.slice(offset, offset + 2), 16));
};

const channel = (c) => {
  const v = c / 255;
  return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
};

const luminance = (hex) => {
  const [r, g, b] = parseHex(hex).map(channel);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};

/** WCAG contrast ratio between two opaque colours. */
const contrast = (a, b) => {
  const la = luminance(a);
  const lb = luminance(b);
  return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
};

/** Composite a translucent tint over an opaque ground, per sRGB channel. */
const composite = (tint, ground, alpha) => {
  const t = parseHex(tint);
  const g = parseHex(ground);
  const mixed = t.map((c, i) => Math.round(alpha * c + (1 - alpha) * g[i]));
  return `#${mixed.map((c) => c.toString(16).padStart(2, "0")).join("")}`;
};

const px = (value) => {
  const match = /^([0-9.]+)px$/.exec(String(value).trim());
  return match ? Number(match[1]) : Number.NaN;
};

const ratio = (n) => `${n.toFixed(2)}:1`;

/* -------------------------------------------------------------------------- */
/* The rule tables                                                            */
/* -------------------------------------------------------------------------- */

/**
 * Body-text rules: a pair a reader may read normal-size text through, so each
 * one stays at or above AA 4.5:1.
 */
const BODY_TEXT = [
  { id: "onSurface on the Midnight ramp", fg: "onSurface", bg: RAMP },
  { id: "onBackground on background", fg: "onBackground", bg: ["background"] },
  { id: "onSurfaceVariant (the quiet-but-enabled tone) on the ramp", fg: "onSurfaceVariant", bg: RAMP },
  { id: "inverseOnSurface on inverseSurface", fg: "inverseOnSurface", bg: ["inverseSurface"] },
  { id: "onPrimary (dark ink) on the Core Blue fill", fg: "onPrimary", bg: ["primary"] },
  { id: "onPrimaryContainer on primaryContainer", fg: "onPrimaryContainer", bg: ["primaryContainer"] },
  { id: "onPrimaryFixed on primaryFixed", fg: "onPrimaryFixed", bg: ["primaryFixed"] },
  { id: "onPrimaryFixedVariant on primaryFixedDim", fg: "onPrimaryFixedVariant", bg: ["primaryFixedDim"] },
  { id: "onSecondaryFixed on secondaryFixed", fg: "onSecondaryFixed", bg: ["secondaryFixed"] },
  { id: "onSecondaryFixedVariant on secondaryFixedDim", fg: "onSecondaryFixedVariant", bg: ["secondaryFixedDim"] },
  { id: "onSecondaryContainer on secondaryContainer", fg: "onSecondaryContainer", bg: ["secondaryContainer"] },
  { id: "onTertiary on the Phi Gold fill", fg: "onTertiary", bg: ["tertiary"] },
  { id: "onTertiaryContainer on tertiaryContainer", fg: "onTertiaryContainer", bg: ["tertiaryContainer"] },
  { id: "onTertiaryFixed on tertiaryFixed", fg: "onTertiaryFixed", bg: ["tertiaryFixed"] },
  { id: "onTertiaryFixedVariant on tertiaryFixedDim", fg: "onTertiaryFixedVariant", bg: ["tertiaryFixedDim"] },
  { id: "onErrorContainer on errorContainer", fg: "onErrorContainer", bg: ["errorContainer"] },
  { id: "secondaryFixed (the body-text violet role) on the ramp", fg: "secondaryFixed", bg: RAMP },
  { id: "secondaryFixedDim on the ramp", fg: "secondaryFixedDim", bg: RAMP },
  { id: "primaryFixed (the text-role blue) on the ramp", fg: "primaryFixed", bg: RAMP },
  { id: "primaryFixedDim (the text-role blue) on the ramp", fg: "primaryFixedDim", bg: RAMP },
  { id: "primary (Core Blue) as link and action text on the ramp", fg: "primary", bg: RAMP },
  { id: "tertiary (Phi Gold) as text on the ramp", fg: "tertiary", bg: RAMP },
  { id: "tertiaryFixed as text on the ramp", fg: "tertiaryFixed", bg: RAMP },
  { id: "tertiaryFixedDim as text on the ramp", fg: "tertiaryFixedDim", bg: RAMP },
  {
    id: "error as text on the ramp through surfaceContainerHigh",
    fg: "error",
    bg: ["background", "surfaceDim", "surfaceContainerLow", "surfaceContainer", "surfaceContainerHigh"],
  },
  { id: "inversePrimary on inverseSurface (light inverse surfaces)", fg: "inversePrimary", bg: ["inverseSurface"] },
];

/**
 * Non-text rules: control boundaries, the edge of a filled control against its
 * surface, and meaningful graphical marks. WCAG 1.4.11 puts these at 3:1.
 */
const NON_TEXT = [
  { id: "outline (Steel linework) on the ramp", fg: "outline", bg: RAMP },
  { id: "outline on inverseSurface", fg: "outline", bg: ["inverseSurface"] },
  { id: "secondary (Violet Signal) as a graphical mark on the ramp", fg: "secondary", bg: RAMP },
  { id: "primary (Core Blue) as a control boundary on the ramp", fg: "primary", bg: RAMP },
  { id: "tertiary (Phi Gold) as a graphical mark on the ramp", fg: "tertiary", bg: RAMP },
];

/**
 * Pairs §11 names as below a floor. Each entry records the classification and
 * the band the measured value must stay inside, so the documentation cannot
 * drift away from the colours in either direction: an improvement has to move
 * the pair into the passing table on purpose.
 */
const DOCUMENTED_BELOW_FLOOR = [
  {
    id: "brandSteel as normal text on Midnight",
    fg: brandSteel,
    bg: brandMidnight,
    min: 4.0,
    max: 4.5,
    classification: "non-body-text: Steel is a boundary and linework colour (3:1, WCAG 1.4.11), never a text colour",
    followUp: "none — the body-text roles carry Mist (10.44:1 worst case) and Ice White (12.34:1)",
  },
  {
    id: "brandVioletSignal as normal text on Midnight",
    fg: brandVioletSignal,
    bg: brandMidnight,
    min: 3.0,
    max: 4.5,
    classification: "non-body-text: Violet Signal is an accent and graphical-mark colour; text-role violet is secondaryFixed",
    followUp: "none — secondaryFixed measures 8.66:1 on Midnight and 6.10:1 on surfaceBright",
  },
  {
    id: "onSecondary (Ice White) on the Violet Signal fill",
    fg: "onSecondary",
    bg: "secondary",
    min: 3.0,
    max: 4.5,
    classification: "large text only (>= 18.66 px bold or >= 24 px): the 3:1 floor",
    followUp:
      "body-size text on a violet ground uses secondaryFixed with Midnight ink (8.66:1) or secondaryContainer with Ice White (13.01:1)",
  },
  {
    id: "onError (Ice White) on the error fill",
    fg: "onError",
    bg: "error",
    min: 2.0,
    max: 3.0,
    classification: "never text on the error fill: below the 4.5:1 body floor and the 3:1 large-text floor",
    followUp:
      "recorded open token decision (THE-4019): error surfaces use errorContainer with onErrorContainer (13.74:1); error as text on Midnight measures 6.14:1",
  },
  {
    id: "error as text on surfaceBright",
    fg: "error",
    bg: "surfaceBright",
    min: 3.0,
    max: 4.5,
    classification: "large text only on surfaceBright: error text is >= 4.5:1 through surfaceContainerHigh and 4.32:1 on surfaceBright",
    followUp: "keep error text off the brightest container at normal size",
  },
];

/**
 * Decoration-only: must stay below the non-text floor, so a meaningful role
 * cannot quietly adopt it. A separator drawn in these colours is exempt from
 * 1.4.11 as pure decoration; it may never be the only carrier of a control
 * boundary or a state.
 */
const DECORATION_ONLY = [
  { id: "outlineVariant (the dim Steel derivative) on the ramp", fg: "outlineVariant", bg: RAMP, max: 3.0 },
];

/**
 * The non-body-text register: a colour listed here may never be assigned to a
 * body-text role. Steel and Violet Signal are the two §11 names; the dimmer
 * Steel derivative goes with Steel.
 */
const NON_BODY_TEXT_COLOURS = new Set([brandSteel, brandVioletSignal, "#3B465C"]);

const BODY_TEXT_SLOTS = [
  "onSurface",
  "onSurfaceVariant",
  "onBackground",
  "onPrimary",
  "onPrimaryContainer",
  "onPrimaryFixed",
  "onPrimaryFixedVariant",
  "onSecondaryContainer",
  "onSecondaryFixed",
  "onSecondaryFixedVariant",
  "onTertiary",
  "onTertiaryContainer",
  "onTertiaryFixed",
  "onTertiaryFixedVariant",
  "onErrorContainer",
  "inverseOnSurface",
];

/** The brand hex locks the guidance quotes verbatim (§27.C). */
const BRAND_LOCKS = [
  ["brandMidnight", brandMidnight, "#081226"],
  ["brandCoreBlue", brandCoreBlue, "#2EA7FF"],
  ["brandVioletSignal", brandVioletSignal, "#7A5CFF"],
  ["brandIceWhite", brandIceWhite, "#F4F8FF"],
  ["brandSteel", brandSteel, "#6F7D95"],
  ["brandMist", brandMist, "#DCE6F5"],
];

/**
 * The elevation-tint alphas the pack bounds: a tint over at most 12% may never
 * push body text below AA, and a tint is never the only carrier of state.
 */
const OVERLAY_ALPHAS = [0.08, 0.12];

/** FaceTheory's own focus-ring fallback, the pre-token baseline for a ring. */
const FACETHEORY_FALLBACK_RING = "#1b1b1f";

/**
 * Focus-ring floors (§11 "Focus indicator"). 2 px is the WCAG 2.4.13 floor and
 * the pack ships 3 px; the gap keeps the ring off a fill it cannot reach 3:1
 * against, so it is asserted rather than assumed.
 */
const MIN_RING_WIDTH_PX = 3;
const MIN_RING_OFFSET_PX = 2;
const MIN_RING_CONTRAST = 3;

/* -------------------------------------------------------------------------- */
/* Evaluation                                                                 */
/* -------------------------------------------------------------------------- */

const failures = [];
const findings = [];
const measurements = [];

const fail = (message) => failures.push(message);

/** Resolve a colour reference: a palette slot of this token set, or a hex. */
const resolve = (tokenSet, reference) => {
  if (typeof reference === "string" && reference.startsWith("#")) {
    return { label: reference, hex: reference };
  }
  const value = tokenSet.palette[reference];
  if (typeof value !== "string") {
    throw new Error(`unknown palette slot: ${reference}`);
  }
  return { label: reference, hex: value };
};

/** Contrast of one foreground against a list of grounds, at or above `min`. */
const assertAtLeast = (setLabel, tokenSet, rule, min) => {
  const fg = resolve(tokenSet, rule.fg);
  let worst = Number.POSITIVE_INFINITY;
  let worstGround = "";
  for (const ground of rule.bg) {
    const bg = resolve(tokenSet, ground);
    const measured = contrast(fg.hex, bg.hex);
    if (measured < worst) {
      worst = measured;
      worstGround = bg.label;
    }
    if (measured < min) {
      fail(`${setLabel}: ${rule.id} — ${fg.hex} on ${bg.label} ${bg.hex} measures ${ratio(measured)}, below the ${min}:1 floor`);
    }
  }
  measurements.push({ set: setLabel, id: rule.id, worst, worstGround, bound: `>= ${min}:1` });
};

/** Contrast of one foreground against a list of grounds, strictly below `max`. */
const assertBelow = (setLabel, tokenSet, rule, max) => {
  const fg = resolve(tokenSet, rule.fg);
  let highest = 0;
  let highestGround = "";
  for (const ground of rule.bg) {
    const bg = resolve(tokenSet, ground);
    const measured = contrast(fg.hex, bg.hex);
    if (measured > highest) {
      highest = measured;
      highestGround = bg.label;
    }
    if (measured >= max) {
      fail(
        `${setLabel}: ${rule.id} — ${fg.hex} on ${bg.label} ${bg.hex} measures ${ratio(measured)}, at or above ${max}:1. It is classified decoration-only: reclassify it in §11 and in this script before raising it`,
      );
    }
  }
  measurements.push({ set: setLabel, id: rule.id, worst: highest, worstGround: highestGround, bound: `< ${max}:1` });
};

/**
 * The focus ring is measured against what it is adjacent to: the ramp it is
 * drawn on, and the tinted overlay it can sit on. The ring is separated from
 * the control by `ringOffset`, so the control's own fill is not an adjacent
 * colour — no single colour reaches 3:1 against both Midnight and a Core Blue
 * fill (§11).
 */
const checkRingContrast = (setLabel, tokenSet, ringColor) => {
  let worst = Number.POSITIVE_INFINITY;
  let worstGround = "";
  for (const slot of RAMP) {
    const ground = tokenSet.palette[slot];
    const measured = contrast(ringColor, ground);
    if (measured < worst) {
      worst = measured;
      worstGround = slot;
    }
    if (measured < MIN_RING_CONTRAST) {
      fail(`${setLabel}: focus ring ${ringColor} on ${slot} ${ground} measures ${ratio(measured)}, below ${MIN_RING_CONTRAST}:1`);
    }
  }
  for (const groundSlot of ["background", "surfaceContainer"]) {
    for (const alpha of OVERLAY_ALPHAS) {
      const tinted = composite(tokenSet.palette.surfaceTint, tokenSet.palette[groundSlot], alpha);
      const measured = contrast(ringColor, tinted);
      if (measured < worst) {
        worst = measured;
        worstGround = `${tokenSet.palette.surfaceTint}@${alpha} over ${groundSlot} (${tinted})`;
      }
      if (measured < MIN_RING_CONTRAST) {
        fail(
          `${setLabel}: focus ring ${ringColor} on the tinted overlay ${tinted} (${tokenSet.palette.surfaceTint}@${alpha} over ${groundSlot}) measures ${ratio(measured)}, below ${MIN_RING_CONTRAST}:1`,
        );
      }
    }
  }
  measurements.push({ set: setLabel, id: "focus ring on the ramp and on the tinted overlays", worst, worstGround, bound: `>= ${MIN_RING_CONTRAST}:1` });
};

/* -------------------------------------------------------------------------- */
/* Self-test: the checker must reject what it exists to reject                */
/* -------------------------------------------------------------------------- */

const selfTest = () => {
  const rejected = [];
  const accepted = [];

  const expectReject = (name, fg, bg, min) => {
    const measured = contrast(fg, bg);
    if (measured >= min) {
      fail(`self-test: ${name} (${fg} on ${bg} = ${ratio(measured)}) was NOT rejected at ${min}:1`);
    } else {
      rejected.push(`${name} ${fg} on ${bg} = ${ratio(measured)} < ${min}:1`);
    }
  };

  const expectAccept = (name, fg, bg, min) => {
    const measured = contrast(fg, bg);
    if (measured < min) {
      fail(`self-test: ${name} (${fg} on ${bg} = ${ratio(measured)}) was rejected at ${min}:1`);
    } else {
      accepted.push(`${name} ${fg} on ${bg} = ${ratio(measured)} >= ${min}:1`);
    }
  };

  // Body text below 4.5:1 is rejected — Steel and Violet Signal are the two
  // pairs the guidance names as non-body-text.
  expectReject("body text below AA", brandSteel, brandMidnight, 4.5);
  expectReject("body text below AA", brandVioletSignal, brandMidnight, 4.5);
  expectReject("large text below AA", brandIceWhite, "#FF5A65", 3.0);
  // Non-text below 3:1 is rejected — the decoration-only Steel derivative and
  // FaceTheory's own focus-ring fallback, which is the pre-change baseline.
  expectReject("non-text below AA", "#3B465C", brandMidnight, 3.0);
  expectReject("focus ring below AA", FACETHEORY_FALLBACK_RING, brandMidnight, 3.0);
  expectReject("focus ring below AA on an elevated container", FACETHEORY_FALLBACK_RING, "#111E38", 3.0);
  // ...and pairs above their floor are accepted, so the self-test cannot pass
  // by rejecting everything.
  expectAccept("body text above AA", brandIceWhite, brandMidnight, 4.5);
  expectAccept("body text above AA", "#B6A4FF", brandMidnight, 4.5);
  expectAccept("focus ring above AA", brandCoreBlue, brandMidnight, 3.0);

  // A token set that mislabels Steel or Violet Signal as body text is rejected
  // by the register.
  const mislabelled = { onSurface: brandSteel, onSurfaceVariant: brandVioletSignal };
  const mislabels = Object.entries(mislabelled).filter(([, value]) => NON_BODY_TEXT_COLOURS.has(value));
  if (mislabels.length !== 2) {
    fail("self-test: a token set with Steel in onSurface was not rejected by the non-body-text register");
  } else {
    rejected.push(`mislabel: onSurface=${brandSteel} and onSurfaceVariant=${brandVioletSignal} sit in the non-body-text register`);
  }

  return { rejected, accepted };
};

/* -------------------------------------------------------------------------- */
/* The run                                                                    */
/* -------------------------------------------------------------------------- */

const run = () => {
  const { rejected, accepted } = selfTest();

  for (const [name, value, lock] of BRAND_LOCKS) {
    if (value !== lock) fail(`${name} drifted from its §27.C lock: expected ${lock}, got ${value}`);
  }

  for (const [setLabel, tokenSet] of TOKEN_SETS) {
    const palette = tokenSet.palette;

    for (const rule of BODY_TEXT) assertAtLeast(setLabel, tokenSet, rule, 4.5);
    for (const rule of NON_TEXT) assertAtLeast(setLabel, tokenSet, rule, 3.0);
    for (const rule of DECORATION_ONLY) assertBelow(setLabel, tokenSet, rule, rule.max);

    // Documented below-floor pairs: the classification must still be true.
    for (const rule of DOCUMENTED_BELOW_FLOOR) {
      const fg = resolve(tokenSet, rule.fg);
      const bg = resolve(tokenSet, rule.bg);
      const measured = contrast(fg.hex, bg.hex);
      if (measured < rule.min || measured > rule.max) {
        findings.push(
          `${setLabel}: ${rule.id} now measures ${ratio(measured)} (${fg.hex} on ${bg.hex}); §11 classifies it "${rule.classification}" in the ${rule.min}-${rule.max}:1 band — move §11 and this script together (follow-up: ${rule.followUp})`,
        );
      }
    }

    // The non-body-text register.
    for (const slot of BODY_TEXT_SLOTS) {
      const value = palette[slot];
      if (value === undefined) {
        fail(`${setLabel}: body-text slot ${slot} is missing from the palette`);
        continue;
      }
      if (NON_BODY_TEXT_COLOURS.has(value)) {
        fail(`${setLabel}: ${slot} is ${value}, a registered non-body-text colour — Steel and Violet Signal may not carry body text (§11)`);
      }
    }

    // Focus ring: presence, geometry (the gap), contrast against the ramp and
    // against the tinted overlays it can sit on.
    const focus = tokenSet.focus;
    if (focus === undefined) {
      fail(
        `${setLabel}: no focus token block — FaceTheory's primitives then fall back to a 2 px ${FACETHEORY_FALLBACK_RING} ring, which measures ${ratio(contrast(FACETHEORY_FALLBACK_RING, palette.background))} on ${palette.background}`,
      );
    } else {
      const width = px(focus.ringWidth);
      const offset = px(focus.ringOffset);
      if (!(width >= MIN_RING_WIDTH_PX)) {
        fail(`${setLabel}: focus.ringWidth is ${focus.ringWidth}; the pack ships ${MIN_RING_WIDTH_PX}px (the WCAG 2.4.13 floor is 2px)`);
      }
      if (!(offset >= MIN_RING_OFFSET_PX)) {
        fail(`${setLabel}: focus.ringOffset is ${focus.ringOffset}; a ${MIN_RING_OFFSET_PX}px gap keeps the ring off a Core Blue fill it cannot reach 3:1 against`);
      }
      checkRingContrast(setLabel, tokenSet, focus.ringColor);
    }

    // Overlay composites: the surface tint over an elevation ground.
    for (const groundSlot of ["background", "surfaceContainer"]) {
      for (const alpha of OVERLAY_ALPHAS) {
        const tinted = composite(palette.surfaceTint, palette[groundSlot], alpha);
        for (const [slot, min] of [
          ["onSurface", 4.5],
          ["onSurfaceVariant", 4.5],
          ["outline", 3.0],
        ]) {
          const measured = contrast(palette[slot], tinted);
          if (measured < min) {
            fail(
              `${setLabel}: ${slot} ${palette[slot]} on ${palette.surfaceTint}@${alpha} over ${groundSlot} (${tinted}) measures ${ratio(measured)}, below ${min}:1`,
            );
          }
        }
      }
    }
  }

  return { rejected, accepted };
};

const { rejected, accepted } = run();

/* -------------------------------------------------------------------------- */
/* Report                                                                     */
/* -------------------------------------------------------------------------- */

const headline = (id) => {
  const rows = measurements.filter((m) => m.id === id);
  if (rows.length === 0) return undefined;
  return rows.reduce((worst, row) => (row.worst < worst.worst ? row : worst));
};

const report = [];
report.push("contrast contract — measured on the compiled token sets (WCAG 2.2 relative luminance)");
report.push("");
report.push("headline pairs, worst ground across the four token sets:");
for (const id of [
  "outline (Steel linework) on the ramp",
  "secondary (Violet Signal) as a graphical mark on the ramp",
  "outlineVariant (the dim Steel derivative) on the ramp",
  "onSurface on the Midnight ramp",
  "onSurfaceVariant (the quiet-but-enabled tone) on the ramp",
  "secondaryFixed (the body-text violet role) on the ramp",
  "onPrimary (dark ink) on the Core Blue fill",
  "primary (Core Blue) as link and action text on the ramp",
  "focus ring on the ramp and on the tinted overlays",
]) {
  const row = headline(id);
  if (row === undefined) continue;
  report.push(`  ${id}`);
  report.push(`    worst ${ratio(row.worst)} on ${row.worstGround} (needs ${row.bound})`);
}

report.push("");
report.push(`rules executed: ${measurements.length} measured pairs across ${TOKEN_SETS.length} token sets`);
report.push("");
report.push("self-test — the checker must reject what it exists to reject:");
for (const line of rejected) report.push(`  rejected  ${line}`);
for (const line of accepted) report.push(`  accepted  ${line}`);

if (findings.length > 0) {
  report.push("");
  report.push(`findings (${findings.length}) — the guidance and the colours disagree:`);
  for (const line of findings) report.push(`  FINDING  ${line}`);
}

if (failures.length > 0) {
  report.push("");
  report.push(`failures (${failures.length}):`);
  for (const line of failures) report.push(`  FAIL  ${line}`);
  report.push("");
  report.push("contrast contract: FAIL");
  console.error(report.join("\n"));
  process.exit(1);
}

report.push("");
report.push("contrast contract: PASS");
console.log(report.join("\n"));
