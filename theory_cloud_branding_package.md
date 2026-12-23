# Theory Cloud — Branding Package

## 1. Brand Core

### Brand name
**Theory Cloud**

### Positioning
Theory Cloud is an AI-centric product ecosystem for builders. It provides frameworks for accelerating generative AI coding, application deployment and hosting, and MCP tools that give coding agents durable knowledge, identity, and memory.

The platform operates across **three branded surfaces**, each living in a distinct AWS account while sharing a unified identity system:
- **theorycloud.ai** — the brand core and application hosting system; home of platform management and the environment where **theorymcp** application deployment is managed
- **theorymcp.ai** — MCP endpoints and the agentic interface
- **autheory.app** — the authentication layer that authenticates across the platform

Together, these surfaces form a coordinated platform architecture under the Theory Cloud brand.

### Brand promise
**Bring order to intelligence.**

### Core idea
Theory Cloud turns the chaos of modern AI tooling into a structured, composable, scalable system for building and operating intelligent software.

### Tagline territory
- Bring order to intelligence
- Systems for intelligent builders
- Structure for generative systems
- Build intelligence with intent
- Composable infrastructure for AI-native products

---

## 2. Chosen Logo Direction

### Direction name
**Phi Grid + Spiral Core / Simplified Icon Mark**

### Strategic meaning
The selected symbol combines two forces:
- **Grid** = structure, frameworks, repeatability, deployment, systems thinking
- **Spiral core** = intelligence, emergence, generation, memory, evolving context

The result is a mark that feels engineered rather than decorative. It communicates that Theory Cloud is not just an AI company; it is a platform for building intelligence correctly.

### Brand interpretation
- The left structural blocks imply a modular framework system
- The curved inner form implies a living intelligence core
- The shape feels simultaneously architectural and dynamic
- The icon is compact, scalable, and product-friendly

### Semiotic associations
- developer platform
- cloud infrastructure
- modern systems design
- intelligence engine
- durable memory and context
- premium technical product

---

## 3. Logo System

### Primary logo
Use the simplified icon mark paired with the **Theory Cloud** wordmark.

**Recommended composition:**
- icon on left
- wordmark on right
- medium spacing
- generous clearspace

### Secondary logo
Stacked lockup:
- icon above
- Theory Cloud below

Useful for:
- social avatars with text
- presentation covers
- landing page hero treatments

### Icon-only mark
Use the simplified icon mark without text for:
- app icons
- favicon
- CLI and terminal assets
- product badges
- watermarking

### Monochrome version
A one-color version should always exist in:
- black
- white
- single dark brand tone

### Inverse version
For dark backgrounds, use the icon in light monochrome or controlled gradient.

---

## 4. Logo Usage Rules

### Clearspace
Minimum clearspace around the mark should equal the width of one structural segment from the left side of the icon.

### Minimum sizes
- Digital icon: no smaller than 20px high
- Wordmark lockup: no smaller than 120px wide
- Print icon: no smaller than 8mm high

### What to avoid
- Do not stretch or distort
- Do not rotate
- Do not add drop shadows in standard use
- Do not over-glow the spiral
- Do not redraw the internal curve
- Do not place on visually noisy backgrounds without containment
- Do not use multiple gradients at once

### Visual principle
The icon should feel **precise, calm, and inevitable**.

---

## 5. Visual Personality

### Brand attributes
- Structured
- Intelligent
- Intentional
- Composable
- Technical
- Premium
- Calm
- Future-facing

### Tone to avoid
- childish
- chaotic
- sci-fi cliché
- crypto-looking
- over-ornamental
- generic AI glow overload

### Emotional target
Users should feel:
- confidence
- clarity
- capability
- momentum
- trust in the system

---

## 6. Color System

### Primary palette
**Midnight** — deep base for product and brand surfaces  
Suggested hex: `#081226`

**Core Blue** — system intelligence / clarity  
Suggested hex: `#2EA7FF`

**Violet Signal** — generative core / memory / energy  
Suggested hex: `#7A5CFF`

**Ice White** — typography and high contrast interface text  
Suggested hex: `#F4F8FF`

### Secondary palette
**Steel** — neutral UI linework  
Suggested hex: `#6F7D95`

**Mist** — soft background tint  
Suggested hex: `#DCE6F5`

**Graphite** — light mode dark text  
Suggested hex: `#1C2433`

### Accent reserve
**Phi Gold** — use sparingly for diagrams, premium moments, or editorial references to the golden ratio  
Suggested hex: `#C9A96B`

### Gradient direction
Primary gradient for premium moments:
- Core Blue → Violet Signal

Use gradients only in:
- hero graphics
- icon highlight moments
- motion treatments
- key marketing assets

Avoid overusing gradients in body UI.

### Contrast roles

The eight brand hexes are locked, so which colour may carry text is arithmetic, not taste. Every ratio below is the WCAG 2.2 relative-luminance ratio computed from the locked hex values at `ts/src/tokens/base.ts`; `ts/scripts/verify-contrast.mjs` recomputes them under `npm run check` and fails on drift. The rules are in §11; the locks are in §27.C.

**Steel `#6F7D95` and Violet Signal `#7A5CFF` are non-body-text colours.** Neither reaches the WCAG 2.2 SC 1.4.3 AA floor of 4.5:1 for normal text on any surface the pack ships:

| Colour | Midnight `#081226` | surfaceContainerLow `#0B172D` | surfaceContainer `#111E38` | surfaceContainerHigh `#17264A` | surfaceBright `#1D2E5C` |
| --- | --- | --- | --- | --- | --- |
| Steel linework | 4.48:1 | 4.29:1 | 3.98:1 | 3.57:1 | 3.16:1 |
| Violet Signal accent | 4.27:1 | 4.09:1 | 3.79:1 | 3.40:1 | 3.01:1 |

Both clear the SC 1.4.11 non-text floor of 3:1 everywhere in that ramp, which is the floor their roles are measured against: Steel is boundary and linework, Violet Signal is accent and graphical mark. The dimmer Steel derivative behind `outlineVariant` (`#3B465C`) measures 1.97:1 on Midnight and is decoration only — never a control boundary and never a state carrier.

**Violet text uses the fixed violet.** `secondaryFixed` (`#B6A4FF`) is the body-text violet role: 8.66:1 on Midnight, 6.10:1 on surfaceBright. `secondaryFixedDim` (`#9B85FF`) measures 6.39:1 down to 4.50:1 on surfaceBright — at the floor on the brightest container, so `secondaryFixed` is the safer text tone there.

**Dark ink on bright blue.** The correct ink on a Core Blue fill is Midnight: `onPrimary` `#081226` on `primary` `#2EA7FF` measures 7.19:1. Ice White on the same blue measures 2.44:1 and Mist 2.06:1, so neither is a Core Blue button label. Each blue container names its own ink:

| Blue | Ink | Ratio |
| --- | --- | --- |
| `primary` Core Blue `#2EA7FF` | `onPrimary` Midnight `#081226` | 7.19:1 |
| `primaryFixed` `#7FC7FF` | `onPrimaryFixed` Midnight `#081226` | 10.24:1 |
| `primaryFixedDim` `#5CB5FF` | `onPrimaryFixedVariant` Graphite `#1C2433` | 7.05:1 |
| `primaryContainer` `#143B5C` | `onPrimaryContainer` Ice White `#F4F8FF` | 10.89:1 |

On the deepest blue container the ink inverts — Midnight on `primaryContainer` measures 1.61:1 — which is why the pairing is stated per container rather than per colour.

**A tint never carries meaning alone.** A surface tint, an elevation wash or a state tint is always paired with a label, an icon or state text: colour is never the only carrier (WCAG 1.4.1). A tint is also bounded — composited over its ground it may not push body text below 4.5:1 (§11).

---

## 7. Typography

### Primary type style
Use a neutral, modern sans serif with strong legibility and slightly geometric construction.

Recommended references:
- Inter
- Söhne
- Suisse Int’l
- Geist

### Typography principles
- headlines: confident and clean
- body text: highly legible and compact
- UI labels: crisp and restrained
- code references: use a monospaced companion

### Monospace companion
Recommended references:
- JetBrains Mono
- IBM Plex Mono
- Geist Mono

### Typographic feel
- minimal but not sterile
- precise but not academic
- premium but not luxurious

---

## 8. Shape Language

### Core shapes
- rectangles and modular blocks
- quarter curves
- spiral-informed inner radii
- clean orthogonal alignment

### Geometry rules
- think in grids, not blobs
- curves should feel mathematically guided
- corners can be slightly rounded, never cartoonish
- balance hard structure with one dynamic gesture

### Visual motif library
Use these recurring motifs in graphics:
- modular tiles
- segmented frames
- cropped spiral arcs
- phi-based proportion blocks
- orbital or memory-ring line work

---

## 9. Image and Illustration Direction

### Illustration style
- abstract systems diagrams
- layered geometric compositions
- restrained technical linework
- subtle glow only where intelligence is being implied

### Avoid
- robot heads
- brains
- generic chat bubbles
- cliché circuits everywhere
- stock “AI” visual tropes

### Graphic direction
Good design references should feel like a blend of:
- infrastructure software
- research systems
- premium developer tools
- computational elegance

---

## 10. Motion Direction

### Motion behavior
Motion should express:
- emergence from structure
- calm activation
- intelligence snapping into place

### Recommended motion patterns
- grid fades in first, spiral energy follows
- segmented blocks align into a system frame
- one arc animates through the core
- subtle pulse on the inner curve to imply living memory

### Motion personality
- smooth
- precise
- low-noise
- no flashy elastic effects

---

## 11. UI / Product Styling Guidance

### Product UI feel
Theory Cloud interfaces should feel like:
- a modern control plane
- a developer-grade system
- AI-native but not whimsical

### UI characteristics
- dark-first design language
- strong spacing discipline
- modular cards and panels
- restrained borders
- high information clarity
- limited but meaningful accent color

### Suitable surfaces
- dashboard navigation
- terminal / CLI visuals
- deployment panels
- memory graphs
- agent workflow diagrams

### Signature UI pattern
Use segmented rectangular modules with one curved internal highlight to echo the logo.

### Contrast and colour roles

Colour roles in product UI are measured, not chosen per screen. The ratios in §6 are recomputed by `ts/scripts/verify-contrast.mjs` on the compiled token sets as part of `npm run check`: 128 token pairs across the base, Core, MCP and Auth sets, with a negative self-test that makes the checker reject a failing pair. A rule below that the script cannot compute is a rendered-state rule and stays a consumer-side check.

**Floors.** WCAG 2.2 SC 1.4.3 (AA) 4.5:1 for normal text and 3:1 for large text (≥ 18.66 px bold or ≥ 24 px); SC 1.4.11 (AA) 3:1 for UI component states and meaningful graphical objects.

**Body-text roles.** `onSurface` Ice White (17.53:1 on Midnight, 12.34:1 on surfaceBright), `onSurfaceVariant` Mist (14.83:1 to 10.44:1) — the quiet tone is quiet, never below AA — and for accent text `secondaryFixed`, `primaryFixed` (7.21:1 worst case) and `tertiaryFixed` (8.67:1 worst case). Core Blue as link and action text measures 7.19:1 on Midnight and 5.06:1 on surfaceBright.

**Non-body-text register.** Steel `#6F7D95`, Violet Signal `#7A5CFF` and the dim Steel derivative `#3B465C` may not be assigned to any body-text slot: `onSurface`, `onSurfaceVariant`, `onBackground`, `onPrimary`, `onPrimaryContainer`, `onPrimaryFixed`, `onPrimaryFixedVariant`, `onSecondaryContainer`, `onSecondaryFixed`, `onSecondaryFixedVariant`, `onTertiary`, `onTertiaryContainer`, `onTertiaryFixed`, `onTertiaryFixedVariant`, `onErrorContainer`, `inverseOnSurface`. Steel is the boundary colour of a control (3.16:1 worst case, above the 3:1 non-text floor); a control's *label* uses a body-text role.

**Named below-floor pairs.** These measure below a floor and are classified rather than silently used:

| Pair | Measured | Classification | Use instead |
| --- | --- | --- | --- |
| Steel on Midnight | 4.48:1 | non-body-text (boundary) | Mist or Ice White for text |
| Violet Signal on Midnight | 4.27:1 | non-body-text (accent, mark) | `secondaryFixed` for violet text (8.66:1) |
| `onSecondary` Ice White on the Violet Signal fill | 4.11:1 | large text only (3:1 floor) | `secondaryFixed` with Midnight ink (8.66:1), or `secondaryContainer` with Ice White (13.01:1) |
| `onError` Ice White on the error fill | 2.86:1 | never text on the fill — below both floors | `errorContainer` with `onErrorContainer` (13.74:1); error as text on Midnight is 6.14:1 |
| error as text on `surfaceBright` | 4.32:1 | large text only on the brightest container | keep error text on grounds through `surfaceContainerHigh` (4.89:1) |

**Tint never carries meaning alone.** A tint, an elevation wash or a state tint is always accompanied by a label, an icon or state text (WCAG 1.4.1). Composited over its ground the tint is bounded too: `surfaceTint` at 8% and 12% over `background` and `surfaceContainer` keeps Ice White at 12.83:1 or better, Mist at 10.86:1 or better and Steel at 3.28:1 or better, so a tinted overlay never costs body text its floor or linework its boundary.

**Focus indicator.** WCAG 2.2 SC 2.4.7 (AA) requires a visible keyboard focus indicator; SC 1.4.11 puts it at 3:1 against its adjacent colours; SC 2.4.13 (AAA) asks for an indicator at least 2 CSS px thick whose contrast against the unfocused state is 3:1. A focus ring is measured against the colour it is *adjacent* to. With a gap, that is the surface behind the gap:

- the ring must reach 3:1 against every ground in the Midnight ramp — Core Blue measures 7.19:1 on Midnight and 5.06:1 on surfaceBright;
- the ring is at least 3 px thick with a gap of at least 2 px. The gap is load-bearing, not decorative: Core Blue's fill luminance is 0.35438 and Midnight's is 0.00624, so a colour at 3:1 against Midnight needs a luminance of at least 0.1187 while a colour at 3:1 against a Core Blue fill needs 0.0848 or less (or 1.163 or more, which no colour has). No single colour reaches 3:1 against both the surface and a Core Blue fill, so the ring is separated from the control instead of touching it;
- the browser default ring is not an acceptable treatment, and neither is FaceTheory's `#1b1b1f` fallback: it measures 1.09:1 on Midnight and 1.04:1 on `surfaceContainer`.

The pack carries this treatment as the `focus` token block in every token set — `ringWidth: "3px"`, `ringColor: #2EA7FF` (Core Blue), `ringOffset: "2px"` — which FaceTheory's primitives read as `--stitch-focus-ring-width`, `--stitch-focus-ring-color` and `--stitch-focus-ring-offset`. Ring contrast: 7.19:1 on Midnight, 6.88:1 on `surfaceContainerLow`, 6.39:1 on `surfaceContainer`, 5.73:1 on `surfaceContainerHigh`, 5.06:1 on `surfaceBright`, and at least 5.26:1 on the 8% and 12% tinted overlays of each surface. `verify-contrast.mjs` asserts all three values and the contrast.

**Disabled versus enabled.** WCAG 1.4.3 exempts text that is part of an *inactive* user interface component, and 1.4.11 exempts inactive components too: a genuinely disabled control may sit below the floors. Nothing else may. An enabled control, an enabled alternative, the label of an alternative the reader can take, and any text explaining why an action is unavailable are enabled text and must reach 4.5:1. A low-contrast *enabled* element is a contrast failure, not a disabled state — do not label it "disabled" to exempt it, and do not reach for a dimmed text colour to signal disabledness (the pack ships no dimmed text colour for that purpose).

**Overlays.** A translucent panel, scrim or tint is composited over its ground before any ratio is computed: `composite(tint, ground, alpha)` per sRGB channel, then the ratio. A ratio computed against the tint's nominal colour rather than the composite is not a measurement.

**Chart and graphical marks.** A mark that carries meaning reaches 3:1 against its ground (SC 1.4.11): Violet Signal 3.01:1 worst case, Core Blue 5.06:1, Phi Gold 5.87:1. Series are never separated by hue alone — pair each series with a shape, a label or a pattern (WCAG 1.4.1).

**Proof boundary.** The executable check proves token-pair arithmetic on the compiled token sets. It does not read rendered pixels, does not run a screen reader, and does not replace a rendered-state measurement in a consumer app: a focus ring over a real control, a tint over a real image and a chart mark on a real chart are consumer-side checks.

### Control geometry

Measured refinements and what was adopted, with the numbers in `docs/interaction-refinement-measurements.md`. A geometry rule is a rule for the consuming surface's stylesheet: the token set carries no height, size or type-scale slot, so none of these is enforceable by the check.

- **Primary and secondary actions are at least 48 px tall** (= 12 × `spacing.baseUnit`). The Phase 1 homepage measures 45 px (27 px line box + 2 × 8 px padding + 2 × 1 px border); FaceTheory `v6.1.0`'s `--lg` button measures 48 px. 48 px stays on the 4 px grid and inside the 48–52 px band.
- **A standalone interactive target is at least 44 px** where the composition can afford it (WCAG 2.5.5, AAA). WCAG 2.2 AA asks 24 px (2.5.8) and every measured target clears it: site nav link 30 px, tertiary action 35 px, skip link 43 px, primary and secondary actions 45 px. A link inside a sentence is exempt under 2.5.5's inline exception. The pack records the numbers rather than imposing the AAA size, because the AA floor is met.
- **Display sizes are set by the composition, not by a narrow-width scale.** The narrow composition sets its `h1` at 2.25 rem (36 px) and 320 px leaves a 280 px column; the widest heading word measures 161 px in a conservative advance model, a 1.74× margin (a 62.5 px `h1` would still fit one word). A 4 rem display size is used only at 1120 px and above, where the column is at least 1072 px. At 400 % zoom a 1280 px viewport is the same 320 px column and the narrow composition applies.

---

## 12. Messaging System

### One-line description
Theory Cloud is a platform for building, deploying, and powering AI-native applications and coding agents with structure, context, and memory.

### Expanded description
Theory Cloud provides the frameworks, infrastructure, and MCP tooling needed to accelerate generative AI development. From coding and deployment to agent memory, identity, and knowledge, it gives builders a structured system for shipping intelligent products.

### Messaging pillars
#### 1. Structure for intelligence
AI systems need architecture, not just prompts.

#### 2. Composable developer infrastructure
Frameworks, deployment, hosting, and tools designed to work together.

#### 3. Persistent agent capability
Knowledge, identity, and memory that let agents become more useful over time.

#### 4. Builder-first velocity
Less glue code. Faster shipping. More durable systems.

#### 5. Platform-wide continuity
Three distinct product surfaces, one coherent system for hosting, agent interfaces, and authentication.

---

## 13. Voice and Tone

### Voice
- clear
- technical
- assured
- concise
- thoughtful

### Tone range
- product pages: crisp and confident
- docs: direct and practical
- launch materials: ambitious but grounded
- UI copy: calm and efficient

### Writing rules
- avoid hype language
- avoid saying “revolutionary” or “magic”
- prefer precision over spectacle
- speak like a systems company with taste

### Example copy style
**Bad:** Unlock the future of AI innovation with limitless possibilities.  
**Good:** Build and deploy intelligent systems with the structure they need to scale.

---

## 14. Creative Direction Prompts

### Prompt 1 — brand exploration
Design a premium developer-platform brand system for Theory Cloud, centered on a simplified geometric icon that merges modular phi-based grid blocks with a subtle spiral core. The identity should feel structured, intelligent, calm, and inevitable. Use deep midnight backgrounds, electric blue and violet accents, precise spacing, modern sans typography, and minimal abstract system graphics. Avoid generic AI clichés, robots, chat bubbles, and noisy neon effects.

### Prompt 2 — logo refinement
Refine a modern icon for Theory Cloud using a compact arrangement of modular rectangular blocks on the left and a curved spiral-inspired core on the right. The mark should feel mathematically balanced, product-ready, and scalable for app icons, dashboards, and developer tooling. Preserve a premium infrastructure-software aesthetic.

### Prompt 3 — website art direction
Create website brand visuals for Theory Cloud using segmented geometric layouts, phi-inspired proportions, cropped spiral arcs, deep dark surfaces, high-contrast typography, and restrained blue-to-violet gradients. The style should feel like a next-generation AI systems platform for builders.

### Prompt 4 — UI exploration
Design a dark-mode UI concept for Theory Cloud, an AI-native platform for coding acceleration, deployment, hosting, and agent memory tooling. Use modular cards, precise linework, subtle glow accents, structured layouts, and a visual language derived from the brand icon.

---

## 15. Starter Asset Checklist

To operationalize the brand, create these next:
- primary horizontal logo
- stacked logo
- icon-only mark
- monochrome logo set
- favicon and app icon
- color palette swatches
- typography pairings
- landing page hero direction
- dashboard UI kit starter
- social card templates
- presentation cover template
- documentation cover style

---

## 16. Creative North Star

Theory Cloud should look like **intelligence made reliable**.

Not mysterious.  
Not chaotic.  
Not decorative.

**Structured, living systems — built for builders.**

---

## 17. Mini Brand Board

### Brand board overview
The Theory Cloud visual system should feel like a fusion of:
- premium infrastructure software
- modern developer tooling
- computational elegance
- controlled AI energy

### Visual mood
The overall visual mood is:
- dark, precise, and atmospheric
- geometric but not cold
- intelligent without being academic
- energetic without becoming noisy

### Composition principles
Use compositions built from:
- modular rectangular blocks
- negative space
- cropped spiral arcs
- thin technical linework
- strong alignment and clean spacing

### Texture and finish
Surfaces should feel:
- smooth and digital
- slightly luminous in focal moments
- flat or softly dimensional
- never glossy in a consumer-tech way

### Recommended brand board sections
A usable brand board should show:
- primary icon on dark and light backgrounds
- horizontal and stacked lockups
- palette swatches with usage notes
- headline and body typography pairings
- UI fragments using segmented cards and spiral accents
- abstract brand graphics using phi-like geometry
- sample hero art direction

### Photography guidance
If photography is ever used, it should support—not dominate—the system.
Use:
- dark environments
- architectural details
- macro shots of tools, screens, or infrastructure
- abstract light and structure

Avoid lifestyle-heavy startup photography.

---

## 18. Reusable Design Prompt Set

### A. Logo refinement prompt
Create a premium logo refinement for Theory Cloud using a simplified geometric icon composed of modular rectangular blocks on the left and a spiral-inspired curved core on the right. The mark should feel mathematically balanced, minimal, scalable, and product-ready. The style should suggest structured intelligence, composable infrastructure, memory, and developer systems. Use a clean dark presentation, precise spacing, and restrained blue-to-violet gradient accents. Avoid generic AI iconography, robot motifs, excessive glow, and visual clutter.

### B. Wordmark exploration prompt
Design a modern wordmark for Theory Cloud to pair with a compact geometric icon. The typography should feel premium, technical, and calm, with subtle geometric character and strong legibility. Explore restrained sans-serif letterforms with slightly engineered proportions. The result should feel suitable for a serious AI infrastructure and developer platform brand.

### C. Brand board prompt
Create a mini brand board for Theory Cloud, an AI-native developer platform. Include the simplified icon mark, logo lockups, a midnight blue foundation palette, blue-to-violet gradient accents, neutral UI tones, modern sans typography, monospace support type, modular grid-based graphics, and subtle spiral-inspired brand motifs. The system should feel structured, intelligent, elegant, and future-facing.

### D. Website hero prompt
Design a website hero section for Theory Cloud using a dark premium interface aesthetic. Feature a clean headline, concise product positioning, a geometric icon derived from modular grid blocks and a spiral core, and abstract supporting graphics built from segmented frames and phi-inspired proportions. Use restrained gradients, crisp typography, and a sense of controlled intelligence.

### E. Product UI prompt
Create a dark-mode product UI concept for Theory Cloud, an AI-centric ecosystem for coding acceleration, application deployment, hosting, and MCP tools that provide agent knowledge, identity, and memory. Use modular cards, structured spacing, segmented panels, subtle glow accents, technical linework, and visual motifs derived from the brand icon. The interface should feel like a premium control plane for intelligent systems.

### F. Social / launch graphic prompt
Create a social launch graphic for Theory Cloud with a dark editorial tech aesthetic, strong typographic hierarchy, the simplified icon mark, modular geometric framing, subtle spiral accents, and restrained blue-to-violet energy. It should feel like a serious systems brand launching a new AI platform.

### G. Presentation cover prompt
Design a keynote or pitch deck cover for Theory Cloud featuring the icon mark, large confident typography, a minimal dark background, precise grid alignment, and faint phi-inspired geometric framing. The cover should feel like a next-generation infrastructure company, not a generic AI startup.

### H. Documentation art prompt
Create cover artwork for Theory Cloud documentation using thin technical linework, segmented modular frames, cropped spiral arcs, deep dark surfaces, and a calm systems aesthetic. It should feel useful, intelligent, and exact.

---

## 19. Landing Page Art Direction Kit

### Landing page objective
The landing page should immediately communicate that Theory Cloud is:
- a serious builder platform
- AI-native but structured
- modular, composable, and scalable
- focused on durable systems, not temporary demos
- composed of three coordinated surfaces with shared identity and authentication

### Hero structure
#### Headline territory
Possible headline directions:
- Bring order to intelligence
- Build intelligent systems with structure
- Frameworks and infrastructure for AI-native products
- Deploy agents, apps, and memory with intent

#### Supporting copy
Supporting copy should explain that Theory Cloud unifies:
- generative AI coding acceleration
- deployment and hosting
- MCP tools for knowledge, identity, and memory

#### Hero visual
The hero graphic should be one of:
- a large-scale brand icon in abstract motion
- modular product panels emerging from a geometric system frame
- a spiral-core system diagram with structured blocks orbiting or locking into place

### Above-the-fold elements
Include:
- icon + wordmark
- clear headline
- concise subheading
- one primary CTA
- one secondary CTA
- small product proof row beneath hero

### Core sections
#### Section 1 — Platform overview
Explain the ecosystem in three branded surfaces:
- **theorycloud.ai** — build, host, and manage applications
- **theorymcp.ai** — expose MCP endpoints and operate agent interfaces
- **autheory.app** — authenticate users and sessions across the platform

#### Section 2 — Product architecture
Use a structured diagram showing:
- **theorycloud.ai** as brand core and application hosting plane
- **theorymcp.ai** as MCP and agent interaction plane
- **autheory.app** as shared authentication plane
- memory / identity / knowledge flowing across the system

#### Section 3 — Why it matters
Communicate outcomes:
- faster shipping
- less glue code
- better agent context
- more durable AI systems

#### Section 4 — Developer trust
Use:
- architecture snippets
- product screenshots
- code examples
- integration patterns

#### Section 5 — Call to action
Reinforce the promise:
- build with structure
- deploy with confidence
- give agents durable capability

### Layout guidance
- generous whitespace
- modular section framing
- no oversized rounded consumer-SaaS blobs
- strong vertical rhythm
- visual repetition of icon-derived geometry

### Visual assets needed
- hero icon render
- system diagram illustration
- UI screenshot frames
- feature cards
- integration strip
- documentation preview art
- footer geometry motif

### Art direction keywords
- computational elegance
- structured motion
- technical confidence
- living systems
- premium developer infrastructure

---

## 20. Wordmark Exploration Guidance

### Wordmark goal
The wordmark should make Theory Cloud feel like a platform company with taste and authority.

### Desired characteristics
- neutral but ownable
- modern and technical
- highly legible
- restrained personality
- suitable beside a compact icon

### Suggested direction families
#### Direction A — Clean geometric sans
A crisp sans with subtle geometric influence.
Best for: product UI, docs, software credibility.

#### Direction B — Slightly engineered grotesk
A more premium, brand-led sans with refined proportions.
Best for: marketing, enterprise credibility, visual distinction.

#### Direction C — Custom-adjusted wordmark
A custom treatment of a neutral sans with selective modifications.
Best for: stronger ownability without becoming stylized.

### Recommended letterform ideas
Focus on subtle refinements to:
- **T** for a stable top bar and precise stem
- **h** for a clean shoulder and upright technical feel
- **e** for open counters and clarity
- **o** for circular precision
- **r** for compact confident rhythm
- **y** for a crisp tail with controlled character
- **C** in Cloud to echo the icon’s curved core
- **l** and **d** to preserve strong vertical rhythm

### Spacing guidance
- slightly tighter than default web typography
- not compressed
- balanced optical spacing
- calm rhythm over expressive contrast

### Case recommendation
Primary recommendation:
- **Theory Cloud** in title case

Alternative system usage:
- **THEORY CLOUD** in all caps for editorial lockups and launch graphics

Avoid lowercase as the primary system unless the brand shifts toward a softer, more consumer-facing tone.

### Wordmark pairings with the icon
The icon should usually sit to the left of the wordmark.
Maintain enough spacing so the symbol feels like a system mark, not a letterform.
The wordmark should never compete with the icon’s internal spiral.

### What to avoid
- futuristic stencil fonts
- sharp sci-fi terminals as primary wordmark styles
- overly wide spacing
- exaggerated custom ligatures
- crypto or gaming aesthetics

---

## 21. Suggested Design Workflow

### Step 1
Refine the icon into 3 polished variants:
- ultra-minimal
- balanced product mark
- premium gradient marketing mark

### Step 2
Pair the icon with 3 wordmark directions.

### Step 3
Build a one-page brand board with palette, type, logo lockups, and graphic motifs.

### Step 4
Translate the system into a landing page hero and 2–3 UI screens.

### Step 5
Create launch collateral:
- social cards
- documentation covers
- deck cover
- favicon / app tile

---

## 22. Immediate Creative Brief

Design a complete brand system for Theory Cloud around a simplified geometric icon that combines modular grid structure with a spiral-inspired intelligence core. The identity should position Theory Cloud as a premium AI-native developer platform focused on frameworks, deployment, hosting, and MCP tools that give coding agents knowledge, identity, and memory. The system should feel structured, inevitable, calm, and technically elegant. Use dark-first surfaces, disciplined geometry, restrained gradients, modern sans typography, and brand graphics derived from phi-like proportion and segmented modular design.

---

## 23. Concrete Wordmark Directions

### Direction 1 — Clean Geometric Sans

#### Best use
Best for product-first execution, software UI, docs, dashboards, terminal-adjacent environments, and a clean infrastructure feel.

#### Core feeling
- calm
- precise
- neutral
- scalable
- highly usable

#### Visual character
Use a clean sans with subtle geometric influence and minimal personality spikes. The goal is not to look generic, but to feel inevitable.

#### Letterform behavior
- **T** should have a stable horizontal bar with slightly shortened proportions so it feels engineered
- **h** should be upright and restrained with a clean shoulder
- **e** should have open counters and excellent legibility at small sizes
- **o** should be close to circular, but not perfectly sterile
- **C** in Cloud should subtly echo the icon’s curved core without becoming decorative

#### Weight recommendation
- primary wordmark weight: medium or semibold
- supporting typography: regular and medium

#### Spacing recommendation
Slightly tightened tracking for confidence, but never compressed.

#### Recommended references
- Inter with custom spacing adjustments
- Geist with minor refinement
- Suisse Int’l-inspired proportioning

#### Why it works with the icon
This is the safest and strongest pairing if the icon carries the main brand character. The wordmark stays disciplined and lets the symbol lead.

#### Risk
If left entirely uncustomized, it may feel too generic for a company with strong ambition.

#### Recommendation
Excellent default route if you want Theory Cloud to feel product-led, serious, and immediately credible.

---

### Direction 2 — Engineered Grotesk

#### Best use
Best for a more premium market-facing brand presence while still preserving technical credibility.

#### Core feeling
- premium
- assured
- slightly more ownable
- editorial but technical
- enterprise-ready

#### Visual character
This route uses a refined grotesk or neo-grotesk style with subtle tension in the proportions. It should feel like a platform company with taste.

#### Letterform behavior
- **T** can be slightly wider and more deliberate
- **h** can have a touch more shape in the shoulder, giving the wordmark rhythm
- **r** should be compact and confident
- **y** can carry a slightly sharper, more intentional tail
- **Cloud** should maintain optical consistency but allow the **C** to softly resonate with the icon’s curve

#### Weight recommendation
- primary wordmark: medium to semibold
- editorial applications: semibold or bold in all caps lockups

#### Spacing recommendation
Slightly tighter spacing than a default grotesk, with careful optical correction around “Theory.”

#### Recommended references
- Söhne-inspired tone
- Suisse Int’l with stronger editorial posture
- Graphik-adjacent refinement

#### Why it works with the icon
The icon already gives you structured geometry plus movement. This wordmark adds polish and authority without overpowering it.

#### Risk
If pushed too far, it can start feeling fashion-forward instead of systems-forward.

#### Recommendation
This is the best route if you want the brand to feel premium, investor-ready, and category-defining.

---

### Direction 3 — Custom Adjusted Neutral Sans

#### Best use
Best when you want a brand identity that is still minimal, but more ownable and distinctive over time.

#### Core feeling
- controlled
- original
- technical
- mature
- ownable

#### Visual character
Start from a neutral sans foundation, then make small custom edits to a few key letters so the wordmark feels bespoke. The goal is subtle ownership, not visible stylization.

#### Suggested custom moves
- modify the **T** so the top bar feels slightly more structural and architectural
- refine the **o** counters for near-perfect balance
- give the **r** a shorter, more compact shoulder for tighter rhythm
- shape the **y** tail with a clean decisive exit
- tune the **C** in Cloud so it quietly mirrors the icon’s curved interior
- consider a tiny custom spacing refinement between “Theory” and “Cloud” to make the pair feel more like a system name than two unrelated words

#### Weight recommendation
- primary wordmark: medium
- alternate premium lockup: semibold

#### Spacing recommendation
Custom optical kerning required; this route depends on detail.

#### Recommended references
- start from Inter, Geist, or Suisse-like neutrality
- customize only 3–5 characters

#### Why it works with the icon
This route lets the icon and wordmark feel purpose-built for one another, which is the strongest long-term brand position.

#### Risk
Requires discipline. Too many modifications will make it look forced or trendy.

#### Recommendation
This is the highest-upside route if you intend to invest in a durable, distinctive identity.

---

## 24. Side-by-Side Evaluation

### Direction 1 — Clean Geometric Sans
**Best for:** immediate product credibility  
**Feels like:** strong developer platform  
**Tradeoff:** less distinctiveness

### Direction 2 — Engineered Grotesk
**Best for:** premium market presence  
**Feels like:** category leader  
**Tradeoff:** can drift too editorial if overdone

### Direction 3 — Custom Adjusted Neutral Sans
**Best for:** long-term ownability  
**Feels like:** mature, intentional platform brand  
**Tradeoff:** needs careful execution

---

## 25. My Recommendation

For Theory Cloud, the strongest path is:

### Primary recommendation
**Direction 3 — Custom Adjusted Neutral Sans**

This gives you the best balance of:
- product credibility
- long-term distinctiveness
- harmony with the icon
- room to scale into a full system

### Secondary recommendation
Use **Direction 2 — Engineered Grotesk** as the benchmark for premium marketing presence.

### Practical strategy
A very strong real-world approach is:
- start from Direction 1 or 2 as the foundation
- apply only a few carefully chosen custom edits from Direction 3

That gives you a wordmark that feels both credible and ownable.

### Selection note
**Chosen direction: Adjusted Neutral Sans**

This route is now the preferred wordmark system for Theory Cloud. It should be treated as the default pairing with the simplified icon mark in future logo, website, product UI, and launch asset explorations.

## 26. Prompt Set for Wordmark Generation

### Prompt A — Clean geometric sans wordmark
Design a wordmark for Theory Cloud using a clean geometric sans style with restrained technical character. The typography should feel precise, calm, and highly legible, suitable for an AI-native developer platform. Use balanced proportions, slightly tightened spacing, and subtle geometric influence. The wordmark should pair naturally with a compact icon built from modular blocks and a spiral-inspired core.

### Prompt B — Engineered grotesk wordmark
Design a premium wordmark for Theory Cloud using an engineered grotesk style. The lettering should feel sophisticated, technical, and confident, with refined proportions and understated personality. The result should look appropriate for a serious AI infrastructure and developer platform brand, pairing well with a geometric icon that merges structure and intelligence.

### Prompt C — Custom neutral sans wordmark
Create a custom-adjusted neutral sans wordmark for Theory Cloud. Start from a minimal modern sans foundation, then introduce subtle refinements to selected characters such as T, r, y, and C to create a more ownable identity. The result should feel calm, structural, and technically elegant rather than expressive or trendy.

---

## 27. Formal Brand Sheet

### Brand system status
The Theory Cloud identity is now defined by the following locked decisions:
- **Primary icon:** simplified phi-grid / spiral-core mark
- **Primary wordmark:** Adjusted Neutral Sans
- **Primary posture:** structured, intelligent, calm, technical, premium
- **Primary usage mode:** dark-first digital product and brand environments

---

### A. Primary Logo Lockup

#### Default lockup
Use the simplified icon mark to the left of the **Theory Cloud** wordmark.

#### Lockup behavior
- icon and wordmark aligned on optical center
- spacing between icon and wordmark should feel generous and stable
- the icon should not overpower the wordmark
- the wordmark should not feel detached from the icon

#### Preferred use cases
- website header
- product navbar
- launch graphics
- decks
- documentation covers

---

### B. Secondary Lockups

#### Stacked lockup
Use the icon above the wordmark for vertical spaces, social headers, title slides, and constrained compositions.

#### Icon-only lockup
Use the icon alone for:
- app icon
- favicon
- profile avatars
- badges
- small product surfaces

#### Wordmark-only lockup
Use the wordmark alone only when the icon has already been established in the same environment.

---

### C. Color Standards

#### Primary colors
**Midnight**  
Hex: `#081226`

**Core Blue**  
Hex: `#2EA7FF`

**Violet Signal**  
Hex: `#7A5CFF`

**Ice White**  
Hex: `#F4F8FF`

#### Secondary neutrals
**Steel**  
Hex: `#6F7D95`

**Mist**  
Hex: `#DCE6F5`

**Graphite**  
Hex: `#1C2433`

#### Accent reserve
**Phi Gold**  
Hex: `#C9A96B`

#### Gradient standard
Default gradient direction:
- Core Blue → Violet Signal

Use only in:
- logo highlight moments
- hero art
- app icon treatments
- launch visuals

Do not use gradients for long-form UI text, standard buttons, or dense product surfaces.

#### Contrast rules
- Steel `#6F7D95` and Violet Signal `#7A5CFF` are non-body-text colours: 4.48:1 and 4.27:1 on Midnight, both below the 4.5:1 AA floor for normal text; both above the 3:1 non-text floor.
- Violet text uses `secondaryFixed` `#B6A4FF` (8.66:1 on Midnight, 6.10:1 on surfaceBright).
- The ink on a Core Blue fill is Midnight (`onPrimary`, 7.19:1); Ice White on that blue is 2.44:1 and is not a button label.
- `outlineVariant` `#3B465C` is decoration only (1.97:1) and never a control boundary or a state carrier.
- Contrast floors, rendered-state rules and the below-floor pairs are stated in §11 and recomputed by `ts/scripts/verify-contrast.mjs` under `npm run check`.

---

### D. Typography Standards

#### Primary wordmark direction
**Adjusted Neutral Sans**

#### System type pairing
**Primary sans:** Inter, Geist, or a similarly neutral modern sans  
**Monospace support:** JetBrains Mono, Geist Mono, or IBM Plex Mono

#### Typography roles
- display headlines: semibold or medium, clean and spacious
- body text: regular, compact, high legibility
- labels/navigation: medium, crisp, restrained
- code/UI technical reference: monospace sparingly

#### Typographic rules
- prioritize clarity over personality
- avoid exaggerated tracking
- avoid sci-fi or pseudo-terminal display fonts
- preserve calm rhythm across interfaces

---

### E. Logo Usage Specifications

#### Clearspace
Minimum clearspace equals the width of one left-side structural block in the icon.

#### Minimum size
- favicon / very small digital icon: 16px minimum with simplified rendering if needed
- standard digital icon: 20–24px preferred
- full logo lockup: 120px width minimum
- print icon: 8mm minimum

#### Background control
Preferred backgrounds:
- Midnight
- black
- white
- controlled neutral surfaces

On complex imagery, place the logo inside a contained field or ensure strong contrast.

#### Monochrome rules
Maintain approved one-color versions in:
- pure white
- graphite/near-black
- single dark brand tone

---

### F. Logo Do / Don’t Rules

#### Do
- use the icon with precise spacing
- keep the curve crisp and contained
- use restrained gradients sparingly
- preserve optical balance between icon and wordmark
- maintain generous negative space

#### Don’t
- distort the icon
- oversoften the geometry
- add noisy glow effects
- use multiple competing gradients
- squeeze the wordmark too close to the icon
- apply the logo over busy backgrounds without containment
- substitute decorative fonts for the wordmark

---

### G. Shape and Layout Standards

#### Signature geometry
The brand system should repeatedly use:
- modular rectangular segmentation
- controlled orthogonal layouts
- occasional spiral-informed curved cuts
- phi-adjacent proportional thinking

#### Layout behavior
- strong grid alignment
- large, intentional margins
- visual restraint
- repetition of block-and-curve motifs

#### Avoid
- random rounded SaaS blobs
- decorative mesh gradients everywhere
- overly organic AI visuals
- crypto/gaming visual language

---

### H. Motion Standards

#### Motion principle
**Structure first, intelligence second.**

#### Approved motion behaviors
- segmented blocks assemble into a frame
- a single curved motion passes through the core
- gradients pulse subtly, never flash
- content snaps into precise alignment

#### Motion to avoid
- elastic bounces
- excessive glow trails
- particle chaos
- dramatic cinematic effects that overpower the brand

---

### I. Voice Standards

#### Voice attributes
- precise
- calm
- technical
- confident
- thoughtful

#### Voice rule
Theory Cloud should sound like a systems company with taste.

#### Copy principle
Prefer:
- structure
- capability
- clarity
- outcomes

over:
- hype
- mystique
- vague futurism

---

### J. Approved Messaging Framework

#### Short descriptor
**AI-native platform infrastructure for builders**

#### Standard one-liner
Theory Cloud provides frameworks, hosting infrastructure, MCP tools, and platform authentication for building and operating AI-native applications and capable coding agents with knowledge, identity, and memory.

#### Promise line
**Bring order to intelligence.**

#### Supporting message themes
- build with structure
- deploy with confidence
- give agents durable context
- accelerate intelligent software delivery

---

### K. Core Brand Applications

#### Website
- dark-first header and hero
- icon + wordmark horizontal lockup
- modular layouts with restrained gradients
- surface-aware sub-brand labeling for theorycloud.ai, theorymcp.ai, and autheory.app

#### Product UI
- icon-first navbar presence
- segmented cards and structured panels
- subtle spiral echoes in illustrations, not interface chrome overload

#### Documentation
- monochrome or low-gradient use
- technical linework
- strong typography and spacing

#### Social / launch
- higher-contrast type hierarchy
- larger icon presence
- disciplined glow usage

#### Decks
- large type, dark grounds, minimal composition, icon-led cover design

---

### L. Asset List to Lock Next

To finalize the system in production-quality form, create:
- master logo files
- dark and light logo variants
- monochrome logo files
- favicon and app icon set
- typography reference sheet
- color token sheet
- website hero starter comps
- product UI starter kit
- social launch templates
- deck cover template

---

### M. Final Brand Summary

**Theory Cloud** should look and feel like:
- engineered intelligence
- modular infrastructure
- durable systems for builders

The brand is not about AI spectacle.
It is about making intelligent systems feel structured, reliable, and ready to scale.

---

## 28. Homepage Hero Exploration Set

### Goal
The homepage hero must make Theory Cloud feel immediately credible as an AI-native platform for builders. It should communicate structure, intelligence, and system-level capability in the first screen.

### Hero direction 1 — Structured Intelligence

#### Core feeling
- precise
- calm
- premium
- inevitable

#### Visual idea
A large Theory Cloud icon or icon-derived geometric composition sits beside a strong headline. Around it, segmented frames and subtle spiral-derived arcs suggest system organization and living intelligence.

#### Headline territory
- Bring order to intelligence
- Build intelligent systems with structure
- Infrastructure for AI-native builders

#### Supporting visual notes
- dark midnight background
- faint modular linework
- restrained blue-to-violet highlight moments
- no visual clutter

#### Best use
Default corporate homepage and investor-facing presentation.

---

### Hero direction 2 — Developer Control Plane

#### Core feeling
- capable
- technical
- product-led
- trustworthy

#### Visual idea
The hero blends brand and product by showing a clean control-plane interface with distinct modules for **theorycloud.ai**, **theorymcp.ai**, and **autheory.app**. The icon appears in the header while the product UI demonstrates how hosting, agent interfaces, and authentication work as one platform.

#### Headline territory
- Accelerate generative coding and deployment
- Build, deploy, and power capable agents
- Structured tooling for intelligent software

#### Supporting visual notes
- dashboard or control-plane framing
- modular cards and panels
- dense enough to feel real, sparse enough to stay premium
- subtle brand gradient highlights only in key moments
- three-surface navigation or architecture row to clarify the platform

#### Best use
Product-led homepage and launch pages.

---

### Hero direction 3 — Living System Architecture

#### Core feeling
- advanced
- intelligent
- dynamic
- systems-first

#### Visual idea
Abstract system architecture built from segmented blocks, curved signal paths, and memory rings. The hero feels like a computational map rather than a typical SaaS page.

#### Headline territory
- Systems for intelligent builders
- Memory, identity, and infrastructure for agents
- Compose intelligence with intent

#### Supporting visual notes
- more abstract than the control-plane direction
- visual energy concentrated near the spiral core
- phi-like proportions and segmented pathways
- strong editorial typography

#### Best use
High-design marketing site, launch reveal, or category-defining brand page.

---

### Shared hero rules
All hero directions should:
- use the primary icon + Adjusted Neutral Sans wordmark
- preserve dark-first premium surfaces
- keep gradients restrained and intentional
- avoid generic AI particles, robot imagery, or chaotic glows
- maintain strong structure and negative space

---

### Recommended exploration order
1. Structured Intelligence  
2. Developer Control Plane  
3. Living System Architecture

This order moves from most foundational to most expressive.

---

### Prompt Set for Hero Generation

#### Prompt A — Structured Intelligence
Design a premium homepage hero for Theory Cloud, an AI-native platform for builders. Use a dark midnight background, a refined geometric icon combining modular grid structure with a spiral-inspired core, and an adjusted neutral sans wordmark. The layout should feel calm, precise, and structured, with large confident typography, segmented geometric framing, subtle phi-inspired arcs, restrained blue-to-violet highlights, and strong negative space. Avoid generic AI visuals and keep the design elegant and systems-focused.

#### Prompt B — Developer Control Plane
Design a product-led homepage hero for Theory Cloud featuring a premium dark-mode control plane UI for generative coding, deployment, hosting, and MCP tools for agent knowledge, identity, and memory. Use modular panels, structured cards, precise typography, the Theory Cloud icon and wordmark in the header, and restrained blue-to-violet highlights. The design should feel credible, useful, and built for serious developers.

#### Prompt C — Living System Architecture
Design a high-end homepage hero for Theory Cloud using abstract system architecture graphics derived from modular segmentation, spiral-inspired motion, memory rings, and phi-like proportions. Include the Theory Cloud icon and adjusted neutral sans wordmark, strong editorial typography, deep dark surfaces, and concentrated blue-to-violet energy near the core. The result should feel like a category-defining AI infrastructure brand for builders.

---

### Hero recommendation
The strongest near-term route is a hybrid of:
- **Structured Intelligence** for overall layout discipline
- **Developer Control Plane** for product credibility

That combination is most likely to convert well while preserving the premium brand posture.

---

## 29. Platform Architecture Brand Model

### Purpose
Theory Cloud is not a single-surface product identity. It is a **platform brand with three coordinated surfaces** that must feel unified while remaining operationally distinct.

The architecture model defines how the umbrella brand, domains, naming, navigation, and visual system work together.

---

### A. Brand Architecture Type

#### Recommended model
**Branded house with named platform surfaces**

This means:
- **Theory Cloud** is the master brand
- each surface inherits the master identity
- each surface has a clearly defined functional role
- the surfaces are not separate standalone brands

#### Why this works
This model preserves:
- platform coherence
- trust across domains
- shared visual recognition
- product extensibility over time

It also avoids the confusion that would come from treating **theorycloud.ai**, **theorymcp.ai**, and **autheory.app** as unrelated brands.

---

### B. Surface Hierarchy

#### Master brand
**Theory Cloud**

#### Surface 1 — Brand core / hosting plane
**theorycloud.ai**
- platform brand core
- application hosting system
- location where theorymcp application deployment is managed
- likely primary marketing and account-entry surface

#### Surface 2 — MCP / agent interaction plane
**theorymcp.ai**
- MCP endpoints
- agentic interface
- interaction layer for agent tools and connected workflows

#### Surface 3 — Authentication plane
**autheory.app**
- shared authentication system
- cross-platform authentication across Theory Cloud surfaces
- trusted identity layer for the ecosystem

---

### C. Naming System

#### Public-facing naming
Use the following naming conventions consistently:

- **Theory Cloud** — master platform brand
- **theorycloud.ai** — core platform / hosting
- **theorymcp.ai** — MCP and agent interface
- **autheory.app** — authentication system

#### Naming rule
In user-facing copy, lead with the master brand first, then the surface role.

Examples:
- **Theory Cloud Hosting on theorycloud.ai**
- **Theory Cloud MCP on theorymcp.ai**
- **Theory Cloud Auth on autheory.app**

#### Recommendation
Consider using endorsed naming in certain interfaces:
- **Theory Cloud / Core**
- **Theory Cloud / MCP**
- **Theory Cloud / Auth**

This is especially useful in navigation systems, docs, admin panels, and architecture diagrams.

---

### D. Endorsed Brand Relationship

#### Recommended expression
Each surface should visibly inherit from Theory Cloud through:
- shared icon family
- shared type system
- shared color palette
- shared spacing and layout discipline
- small endorsed-brand cues in header/footer or login surfaces

#### Visual endorsement examples
- “by Theory Cloud” in select product or footer contexts
- shared icon mark in each surface header
- common login/account handoff design language

#### Rule
The endorsement should be present enough to signal trust, but not so repetitive that each surface feels overbranded.

---

### E. Shared vs Distinct Identity Rules

#### Shared system elements
These should remain consistent across all three surfaces:
- master icon and icon-derived geometry
- Adjusted Neutral Sans wordmark system
- primary dark-first palette
- blue-to-violet gradient family
- modular layout logic
- motion language
- voice and tone principles

#### Distinct surface cues
Each surface should have a **light layer of differentiation**, not a new identity.

Recommended differentiation mechanisms:
- surface subtitle labels
- subtle accent balance shifts
- contextual product labels in navigation
- icon badges or section indicators
- unique product diagrams or hero emphasis per surface

#### What to avoid
- totally different color palettes by surface
- unrelated icons or wordmarks
- different typography systems
- separate brand personalities

---

### F. Surface Accent Strategy

#### theorycloud.ai
Primary emphasis:
- Midnight
- Core Blue
- balanced blue-to-violet gradient

Desired feeling:
- core platform
- stable
- authoritative
- orchestration and control

#### theorymcp.ai
Primary emphasis:
- slightly stronger Violet Signal usage
- more dynamic signal-path graphics
- modular interaction motifs

Desired feeling:
- active
- connected
- agentic
- interface-rich

#### autheory.app
Primary emphasis:
- more restrained palette usage
- higher white/neutral balance in some flows if needed
- calmer, trust-forward compositions

Desired feeling:
- secure
- quiet
- dependable
- foundational

#### Rule
All surfaces must still look like they come from the same company within one glance.

---

### G. Navigation and Header Model

#### Global principle
A user moving between surfaces should feel like they are moving between parts of one platform, not leaving one company for another.

#### Recommended header behavior
Each surface header should include:
- Theory Cloud master icon
- Theory Cloud wordmark or abbreviated master brand reference where appropriate
- current surface label
- consistent navigation structure
- account/profile continuity

#### Example header patterns
**Pattern 1 — Endorsed header**
Theory Cloud  |  Core
Theory Cloud  |  MCP
Theory Cloud  |  Auth

**Pattern 2 — Master brand with surface chip**
Theory Cloud   [Core]
Theory Cloud   [MCP]
Theory Cloud   [Auth]

**Pattern 3 — Icon + master name, surface as nav context**
Theory Cloud
Hosting / MCP / Auth

#### Best recommendation
Use **Pattern 2** for product surfaces because it is concise, scalable, and easy to maintain.

---

### H. URL and Brand Expression Rules

#### URL handling rule
The domain should communicate operational context, but the visible brand should remain Theory Cloud-led.

#### Best practice
- in mastheads and major headers, lead with **Theory Cloud**
- use the domain-specific name as a contextual label, environment label, or product area title
- avoid making the raw domain the sole brand expression unless in technical or browser-level contexts

#### Example
Visible header:
**Theory Cloud**   [MCP]

Browser URL / technical reference:
`theorymcp.ai`

This preserves platform trust and avoids fragmented recognition.

---

### I. Cross-Surface Experience Rules

#### Account and auth continuity
Because **autheory.app** authenticates across the platform, transitions between surfaces should emphasize continuity through:
- shared account language
- familiar layout and typography
- consistent authentication prompts
- common success and error patterns

#### Deployment continuity
Because **theorycloud.ai** manages application hosting and theorymcp deployment, system diagrams and product UX should make this relationship visible.

#### Agent continuity
Because **theorymcp.ai** provides MCP endpoints and agent interface, platform visuals should show it as an active layer powered by the wider Theory Cloud system.

---

### J. Messaging Architecture

#### Umbrella brand message
**Theory Cloud brings order to intelligence across application hosting, MCP interfaces, and platform authentication.**

#### Surface message — theorycloud.ai
Build, host, and manage AI-native applications and deployments.

#### Surface message — theorymcp.ai
Expose MCP endpoints and operate agent interfaces with durable platform context.

#### Surface message — autheory.app
Authenticate users and sessions securely across the Theory Cloud platform.

#### Combined message
One platform for hosting, agent operation, and authentication.

---

### K. Design System Application by Surface

#### theorycloud.ai
Use more control-plane visuals:
- deployment cards
- hosting status
- environment management
- architecture dashboards

#### theorymcp.ai
Use more interaction and endpoint visuals:
- endpoint maps
- tool flows
- agent panels
- knowledge and memory layers

#### autheory.app
Use more trust and access visuals:
- authentication panels
- account continuity screens
- secure session flows
- minimal branded handoff states

---

### L. Documentation and Diagram Rules

#### Documentation principle
All documentation should show the three-surface relationship explicitly.

#### Recommended diagram model
Represent the platform as:
- **Theory Cloud** at the top as umbrella system
- **theorycloud.ai** as core hosting / management plane
- **theorymcp.ai** as endpoint / agent plane
- **autheory.app** as cross-cutting auth layer

#### Benefit
This makes infrastructure, identity, and product responsibilities easier to understand for users, developers, and internal teams.

---

### M. Brand Governance Rules

#### Governance principle
New product surfaces added later should follow the same architecture model:
- Theory Cloud remains the master brand
- surfaces receive descriptive functional naming
- visual divergence stays limited
- platform continuity remains visible

#### Approval rule
Any new surface should be tested against one question:
**Does this feel like a distinct function inside Theory Cloud, or an unrelated new brand?**

If it feels unrelated, the architecture is drifting.

---

### N. Final Recommendation

Treat the system as:

**Theory Cloud**  
A master platform brand with three coordinated surfaces:
- **Core** on theorycloud.ai
- **MCP** on theorymcp.ai
- **Auth** on autheory.app

This is the clearest, strongest, and most scalable brand model for the platform.

---

## 30. Platform Architecture Diagram + Cross-Surface Header Model

### Objective
Make the Theory Cloud three-surface system visually explicit so users, designers, and engineers can immediately understand how the platform is organized.

---

### A. Platform Architecture Diagram

#### Diagram principle
The diagram should show **one master platform** with **three coordinated surfaces** and clear responsibility boundaries.

#### Recommended structure
**Theory Cloud** sits at the top as the umbrella platform.

Below it, show three coordinated surfaces:
- **Core** — theorycloud.ai
- **MCP** — theorymcp.ai
- **Auth** — autheory.app

#### Responsibility mapping
**Core / theorycloud.ai**
- application hosting
- deployment management
- platform orchestration
- brand core

**MCP / theorymcp.ai**
- MCP endpoints
- agentic interface
- tool interaction layer
- memory / knowledge access surface

**Auth / autheory.app**
- authentication
- session continuity
- platform identity layer
- trusted cross-surface access

#### Visual recommendation
Use a top-down modular diagram:
- Theory Cloud master node at the top
- Core and MCP as primary product planes beneath
- Auth shown as a cross-cutting foundational layer supporting both

Alternative representation:
- Theory Cloud as outer container
- Core and MCP as interior operational modules
- Auth as a persistent shared service rail spanning the system

#### Best recommendation
For clarity, use this model:

**Top:** Theory Cloud  
**Middle:** Core | MCP  
**Bottom / cross-cutting:** Auth

This makes the relationships immediately legible.

---

### B. Diagram Style Rules

#### Visual style
- dark background
- modular rectangular nodes
- thin connecting lines
- restrained blue-to-violet highlights
- subtle curve references from the icon system
- no overly technical cloud-diagram clutter

#### Node styling
- Theory Cloud node should feel most central and stable
- Core node should feel operational and orchestrating
- MCP node should feel active and connected
- Auth node should feel quiet, foundational, and trusted

#### Flow indications
Use labeled or implied flows for:
- deployment from Core to MCP-managed application interfaces
- authentication continuity from Auth to all surfaces
- shared brand/system continuity across the platform

---

### C. Cross-Surface Header Model

#### Header objective
The header model must make each surface feel like part of Theory Cloud while still indicating current context.

#### Recommended pattern
**Theory Cloud** + **surface chip**

Examples:
- Theory Cloud [Core]
- Theory Cloud [MCP]
- Theory Cloud [Auth]

#### Why this works
- keeps Theory Cloud primary
- gives each surface clear context
- scales to future surfaces
- works in web, product UI, docs, and admin environments

---

### D. Header Anatomy

#### Left section
- master icon
- Theory Cloud wordmark
- current surface chip

#### Center / primary nav
For marketing surfaces:
- Platform
- Core
- MCP
- Docs
- Pricing or Launch

For product surfaces:
- surface-relevant sections only
- keep naming consistent with the surface role

#### Right section
- account / workspace selector
- documentation link
- sign in / user menu

#### Surface chip behavior
The chip should:
- be compact
- feel like product context, not a second logo
- use subtle tinting by surface
- always maintain Theory Cloud as the main branded element

---

### E. Surface Header Variants

#### Core header
**Theory Cloud [Core]**
Use for:
- hosting dashboard
- deployment management
- platform settings
- environment orchestration

Suggested nav:
- Deployments
- Applications
- Hosting
- Logs
- Settings

#### MCP header
**Theory Cloud [MCP]**
Use for:
- endpoint management
- agent interface
- tools
- memory or context surfaces

Suggested nav:
- Endpoints
- Agents
- Tools
- Memory
- Activity

#### Auth header
**Theory Cloud [Auth]**
Use for:
- sign in
- account management
- org membership
- session and security flows

Suggested nav:
- Sign In
- Accounts
- Sessions
- Security
- Support

---

### F. Surface Accent Behavior in Headers

#### Core
- slightly more blue emphasis
- stable neutral background
- feels operational and central

#### MCP
- slightly more violet emphasis
- more active signal accent lines where appropriate
- feels dynamic but controlled

#### Auth
- most restrained accent treatment
- calmer neutral or muted gradient usage
- trust-forward and quiet

#### Rule
The differences should read as context, not separate branding.

---

### G. Cross-Surface Transition Rules

#### Transition principle
When moving from one surface to another, users should feel continuity in:
- icon placement
- wordmark treatment
- header spacing
- account state
- navigation logic
- theme and motion language

#### Transition cues
Good continuity cues include:
- persistent master icon location
- consistent top bar height
- same chip treatment across surfaces
- consistent account menu placement
- shared loading and handoff states

---

### H. Diagram Captioning System

#### Recommended label format
For diagrams, use both role and domain:
- **Core**  
  theorycloud.ai
- **MCP**  
  theorymcp.ai
- **Auth**  
  autheory.app

This gives both product clarity and technical specificity.

#### Master node label
**Theory Cloud**  
Platform brand and system layer

---

### I. Recommended Visual Deliverables

To operationalize this architecture, create:
- a master architecture diagram in brand style
- a dark-mode version for website and decks
- a simplified docs version
- header mocks for Core, MCP, and Auth
- cross-surface transition examples

---

### J. Final Recommendation

The clearest platform expression is:

**Theory Cloud**  
with contextual surface chips for **Core**, **MCP**, and **Auth**

paired with a simple architecture diagram showing:
- Theory Cloud at the top
- Core and MCP as primary surfaces
- Auth as the shared trust layer beneath them

This model is scalable, brand-safe, and easy for users to understand.

---

## 31. What to Build Next

With the platform diagram and header model defined, the next most useful deliverables are:
- visual architecture diagram mockups
- Core / MCP / Auth header mockups
- homepage hero comps that integrate the three-surface model
- surface-specific starter UI comps

The strongest immediate next step is to produce the **visual architecture diagram and header mockups** so the system can be assessed in concrete form.


---

## Appendix A — P2-10 interaction refinement measurements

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

## Appendix B — 2.2.0 vs v2.2.0-rc.8 token parity record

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
