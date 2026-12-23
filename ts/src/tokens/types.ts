/**
 * Theory Cloud — exported token contract.
 *
 * This local structural type keeps the published design package free of a
 * hard FaceTheory dependency. FaceTheory compatibility is still enforced by
 * `contracts/facetheory-stitch-token-set.ts`, which checks these tokens
 * against the latest pinned FaceTheory validation baseline during `npm run
 * check`.
 */

export type TheoryCloudColorValue = string;

export interface TheoryCloudPaletteTokens {
  primary: TheoryCloudColorValue;
  primaryContainer: TheoryCloudColorValue;
  primaryFixed: TheoryCloudColorValue;
  primaryFixedDim: TheoryCloudColorValue;
  onPrimary: TheoryCloudColorValue;
  onPrimaryContainer: TheoryCloudColorValue;
  onPrimaryFixed: TheoryCloudColorValue;
  onPrimaryFixedVariant: TheoryCloudColorValue;
  inversePrimary: TheoryCloudColorValue;
  surfaceTint: TheoryCloudColorValue;

  secondary: TheoryCloudColorValue;
  secondaryContainer: TheoryCloudColorValue;
  secondaryFixed: TheoryCloudColorValue;
  secondaryFixedDim: TheoryCloudColorValue;
  onSecondary: TheoryCloudColorValue;
  onSecondaryContainer: TheoryCloudColorValue;
  onSecondaryFixed: TheoryCloudColorValue;
  onSecondaryFixedVariant: TheoryCloudColorValue;

  tertiary: TheoryCloudColorValue;
  tertiaryContainer: TheoryCloudColorValue;
  tertiaryFixed: TheoryCloudColorValue;
  tertiaryFixedDim: TheoryCloudColorValue;
  onTertiary: TheoryCloudColorValue;
  onTertiaryContainer: TheoryCloudColorValue;
  onTertiaryFixed: TheoryCloudColorValue;
  onTertiaryFixedVariant: TheoryCloudColorValue;

  background: TheoryCloudColorValue;
  surface: TheoryCloudColorValue;
  surfaceBright: TheoryCloudColorValue;
  surfaceDim: TheoryCloudColorValue;
  surfaceContainerLowest: TheoryCloudColorValue;
  surfaceContainerLow: TheoryCloudColorValue;
  surfaceContainer: TheoryCloudColorValue;
  surfaceContainerHigh: TheoryCloudColorValue;
  surfaceContainerHighest: TheoryCloudColorValue;
  surfaceVariant: TheoryCloudColorValue;

  inverseSurface: TheoryCloudColorValue;
  inverseOnSurface: TheoryCloudColorValue;

  onBackground: TheoryCloudColorValue;
  onSurface: TheoryCloudColorValue;
  onSurfaceVariant: TheoryCloudColorValue;

  outline: TheoryCloudColorValue;
  outlineVariant: TheoryCloudColorValue;

  error: TheoryCloudColorValue;
  errorContainer: TheoryCloudColorValue;
  onError: TheoryCloudColorValue;
  onErrorContainer: TheoryCloudColorValue;
}

export interface TheoryCloudTypographyTokens {
  displayFont: string;
  bodyFont: string;
  labelFont: string;
}

export interface TheoryCloudRoundnessTokens {
  sm: number;
  md: number;
  lg: number;
  xl: number;
}

export interface TheoryCloudSpacingTokens {
  baseUnit: number;
}

/**
 * Focus-ring treatment tokens, mirroring FaceTheory's `StitchFocusTokens`.
 *
 * `ringColor` must reach 3:1 (WCAG 2.2 SC 1.4.11) against the colours the ring
 * is adjacent to — the surface behind the gap (`ringOffset`), never the control
 * fill, which no single colour can reach 3:1 against while also clearing the
 * dark surfaces. `ringWidth` is at least 2 px (SC 2.4.13); the pack ships 3 px.
 */
export interface TheoryCloudFocusTokens {
  /** CSS width of the visible focus ring, e.g. `"3px"`. */
  ringWidth: string;
  /** CSS colour of the visible focus ring. */
  ringColor: TheoryCloudColorValue;
  /** CSS gap between the element edge and the ring, e.g. `"2px"`. */
  ringOffset: string;
}

export interface TheoryCloudTokenSet {
  mode: "dark";
  palette: TheoryCloudPaletteTokens;
  typography: TheoryCloudTypographyTokens;
  roundness: TheoryCloudRoundnessTokens;
  spacing: TheoryCloudSpacingTokens;
  /**
   * Focus-ring treatment (§11 "Focus indicator"). Optional, as it is in
   * FaceTheory's `StitchTokenSet`: a set that omits it still typechecks, and
   * FaceTheory's primitives then fall back to their own 2 px `#1b1b1f` ring,
   * which measures 1.09:1 on Midnight and fails the 3:1 non-text floor.
   */
  focus?: TheoryCloudFocusTokens;
}
