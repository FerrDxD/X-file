---
name: Berkas Mistis
description: Visual novel horor investigasi Indonesia — tema berkas kasus, kertas, stempel, catatan tempel, peta denah
colors:
  primary: "#D97706"
  primary-hover: "#FCD34D"
  primary-foreground: "#0B0C0E"
  background: "#0B0C0E"
  surface: "#14161A"
  surface-elevated: "#1E2128"
  border: "#2C303A"
  foreground: "#D1D5DE"
  muted-foreground: "#8B92A3"
  paper: "#EFE8D8"
  paper-elevated: "#F7F3EA"
  paper-foreground: "#1F1B16"
  paper-border: "#C4B79B"
  meter-rationality: "#3B82F6"
  meter-rationality-low: "#60A5FA"
  meter-fear: "#DC2626"
  meter-fear-high: "#F87171"
  meter-track: "#1E2128"
  stamp: "#DC2626"
  stamp-foreground: "#FFFFFF"
  success: "#10B981"
  warning: "#D97706"
  danger: "#DC2626"
typography:
  display:
    fontFamily: "Merriweather, Georgia, serif"
    fontSize: "56px"
    fontWeight: 300
    lineHeight: 1
  headline:
    fontFamily: "Merriweather, Georgia, serif"
    fontSize: "44px"
    fontWeight: 300
    lineHeight: 1.25
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "24px"
    lineHeight: 1.5
  label:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "16px"
    lineHeight: 1.25
  mono:
    fontFamily: "JetBrains Mono, Consolas, monospace"
    fontSize: "24px"
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
  full: "9999px"
spacing:
  component-sm: "8px"
  component: "16px"
  component-lg: "24px"
  section: "32px"
  page: "48px"
  touch-min: "48px"
  touch-comfortable: "64px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.primary-foreground}"
    rounded: "{rounded.sm}"
    padding: "8px 24px"
    height: "48px"
    typography: "{typography.body}"
    fontSize: "20px"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
  dialog-box:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.foreground}"
    border: "{colors.border}"
    rounded: "{rounded.md}"
    padding: "24px"
    typography: "{typography.body}"
  dossier-card:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.paper-foreground}"
    border: "{colors.paper-border}"
    rounded: "{rounded.sm}"
    padding: "24px"
    typography: "{typography.headline}"
  sticky-note:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.paper-foreground}"
    rounded: "0px"
    padding: "16px"
    typography: "{typography.body}"
  hotspot:
    backgroundColor: "#FFFFFF22"
    size: "64px"
  meter:
    backgroundColor: "{colors.meter-track}"
    rounded: "{rounded.full}"
  content-warning:
    backgroundColor: "{colors.background}"
    textColor: "{colors.foreground}"
    border: "{colors.danger}"
    padding: "48px"
---

# Design System: Berkas Mistis

## Overview

**Creative North Star: "The Case File Dossier"**

Berkas Mistis is an Indonesian horror-investigation visual novel built on Ren'Py, distributed as an HTML5 web build on itch.io. The visual world is a **case-file dossier**: archival paper, crimson stamps, amber sticky notes, and denah (floor-plan) cues set against an ink-dark "electric vault" background. The mood is restrained, tactile, and investigative — never theatrical. Depth comes from tonal layering (paper surfaces over ink), not drop shadows. Typography is deliberately hand-worked, not generative, per the product's brand commitments. The two always-visible meters — Zayn's rationality (blue) and Lily's fear (red) — carry no labels or character icons; they are distinguished only by fixed color and position, a constraint that shapes the whole palette.

**Key Characteristics:**
- Ink-dark surfaces with parchment paper layered on top (tonal layering, zero shadows)
- One accent only: Evidence Amber, used sparingly (≤10% of any screen)
- Meters as fixed-position color bars, never labeled, never iconified
- Merriweather serif for dossier/headline voice; Inter sans for body/dialog
- Touch-first: minimum 48px targets, 64px comfortable, landscape 16:9 at 1920×1080

## Colors

The palette is anchored in ink (dark UI) and paper (dossier surfaces), with a single accent and two meter colors that carry semantic weight without labels.

### Primary
- **Evidence Amber** (#D97706): primary accent — buttons, warning states, evidence highlights. Used sparingly; its rarity is the point.
- **Sticky Note Amber** (#FCD34D): primary-hover and sticky-note backgrounds — temporary, attention-grabbing marks on paper.

### Neutral
- **Electric Vault Black** (#0B0C0E): deepest space — background, content-warning bg, meter unfilled state. The "room with the electrical disturbance."
- **Vault Black** (#14161A): main dark UI surface — dialog boxes, elevated containers.
- **Dark Surface** (#1E2128): secondary dark surface, meter track, elevated containers.
- **Dark Separator** (#2C303A): dark borders, dividers between UI layers.
- **Secondary Text on Dark** (#8B92A3): muted foreground, secondary labels on dark surfaces.
- **Primary Text on Dark** (#D1D5DE): main body text on ink backgrounds.

### Paper
- **Case File Parchment** (#EFE8D8): dossier card backgrounds, standard paper surfaces.
- **Archive Paper** (#F7F3EA): elevated paper, lighter archive stock.
- **Paper Crease / Border** (#C4B79B): fold lines, card borders.
- **Print Ink on Paper** (#1F1B16): text on paper surfaces, high-contrast reading.

### Meters (color-differentiated only, no labels or icons)
- **Rationality Blue** (#3B82F6): Zayn's rationality meter fill — starts full, decreases on error.
- **Rationality Low** (#60A5FA): rationality meter at low state.
- **Fear Crimson** (#DC2626): Lily's fear meter fill — starts empty, increases on "Ask Lily" and with each investigation action. Also the dossier stamp color.
- **Fear High** (#F87171): fear meter at high state.
- **Meter Track** (#1E2128): unfilled meter track, ink-dark.

### Named Rules

**The One Accent Rule.** Evidence Amber is used on ≤10% of any given screen. Its rarity is the point — every competing accent dilutes the dossier.

**The Meter Is Color-Only Rule.** Meters carry no name labels and no character icons. They are distinguished solely by fixed blue/red color and fixed screen position, per product canon §15.3.

**The Paper-over-Ink Rule.** Paper surfaces always sit on ink backgrounds; ink never sits on paper. This single layering order keeps the dossier world coherent.

## Typography

**Display Font:** Merriweather (with Georgia fallback)  
**Body Font:** Inter, system-ui, sans-serif  
**Label/Mono Font:** JetBrains Mono, Consolas, monospace (for code/data readouts)

**Character:** Merriweather gives the dossier its archival, slightly formal voice; Inter keeps dialogue and body legible on touch screens at 24px base. The pairing is restrained and readable, never decorative for its own sake.

### Hierarchy
- **Display** (300 weight, 56px, tight 1.0 line-height): case titles, major headings — where the dossier voice speaks loudest.
- **Headline** (300 weight, 44px, tight 1.25 line-height): section titles, dossier card headings.
- **Body** (regular weight, 24px, relaxed 1.5 line-height): dialogue and standard case-file text. Max line length ~65–75ch for readability.
- **Label** (regular weight, 16px, tight 1.25 line-height): captions, small UI labels, meter-adjacent text.
- **Mono** (regular weight, 24px, normal 1.5 line-height): code, data, measurement readouts — never used as a "technical" costume.

### Named Rules

**The No-Generative-Type Rule.** Typography is hand-worked, never AI-generated, per product brand commitments. Font choices are fixed; do not substitute.

## Layout

Spatial model: landscape 16:9 at 1920×1080 base, designed for both PC browser and mobile touch. The spacing rhythm is a single scale: component-sm (8px), component (16px), component-lg (24px), section (32px), page (48px). Tight groups sit inside components; generous separation sits between sections. More space appears above a heading than below it. Touch targets are minimum 48px, comfortable 64px — buttons, hotspots, and meter bars all respect this floor. No keyboard dependency; every control works via mouse or touch.

## Elevation & Depth

This system uses **no shadows**. Depth is conveyed entirely through tonal layering: paper surfaces (parchment, archive paper) over ink-dark backgrounds, separated by paper-border crease lines. Surfaces are flat at rest; state changes (hover, active) shift color, not elevation. This keeps the dossier world flat, archival, and free of the "soft-shadowed rounded rectangle" costume the craft floor bans outside a chosen world.

## Shapes

Form language is a dossier of rectangles with deliberate exceptions:
- **Buttons and dialog boxes:** gently curved edges (buttons 4px sm radius; dialog box 8px md radius, per `design-token.json`) — approachable but formal.
- **Dossier cards:** gently curved edges (4px sm radius) with crease-border edges.
- **Meters:** pill-shaped (9999px full radius) — the only fully rounded form, marking them as distinct measurement instruments.
- **Sticky notes:** sharp corners (0px radius) — temporary, utilitarian marks.
- Borders are 1px crease lines (paper-border #C4B79B) on paper; dark separator (#2C303A) on ink. No colored border-left/right decoration above 1px.

## Components

For each component: shape, color assignment, states, and distinctive behavior.

### Buttons
- **Shape:** gently curved (4px radius), minimum 48px height (touch floor).
- **Primary:** Evidence Amber (#D97706) background, Electric Vault Black (#0B0C0E) text, padding 8px vertical / 24px horizontal, 20px control typography (`component.button.font-size` = `fontSize.sm`, not the 24px body level). Hover shifts to Sticky Note Amber (#FCD34D).
- **Hover / Focus:** background color shift (Evidence Amber → Sticky Note Amber); no shadow, no transform — color is the only state signal.
- **Secondary / Ghost:** not yet defined in the token system; do not invent.

### Chips (not used)
No chip component exists in the current token system. Do not synthesize.

### Cards / Containers
- **Dossier Card:** Case File Parchment (#EFE8D8) background, Print Ink on Paper (#1F1B16) text, Paper Crease (#C4B79B) border, 4px radius, 24px padding, headline typography. Used for case files, evidence dossiers.
- **Sticky Note:** Sticky Note Amber (#FCD34D) background, Print Ink on Paper (#1F1B16) text, sharp corners (0px), 16px padding. Temporary evidence marks.
- **Dialog Box:** Vault Black (#14161A) background, Primary Text on Dark (#D1D5DE) text, Dark Separator (#2C303A) border, 8px radius, 24px padding, body typography at 24px.

### Inputs / Fields
No dedicated input component exists in the current token system beyond Ren'Py's default input screen. Do not synthesize a custom input style beyond existing screen definitions.

### Navigation
Navigation buttons use the primary button token (Evidence Amber bg, Electric Vault Black text). Mobile variant enlarges touch targets and spacing. No keyboard dependency.

### Signature Component: The Dual Meter
The rationality (blue) and fear (red) meters are the product's distinguishing UI signature. Fixed-position color bars with no labels and no character icons. Fill colors: Rationality Blue (#3B82F6) / Fear Crimson (#DC2626). Track: Meter Track (#1E2128). Pill-shaped (9999px radius). State shifts only change fill intensity (Rationality Low #60A5FA, Fear High #F87171), never position or label.

### Content Warning
Content Warning screen: Electric Vault Black (#0B0C0E) background, Primary Text on Dark (#D1D5DE) text, Danger (#DC2626) accent, 48px page padding. Mandatory at start with an exit option; must never be removed or weakened, per canon §7.2.

## Do's and Don'ts

### Do:
- **Do** layer paper surfaces over ink backgrounds only; never invert the order (Paper-over-Ink Rule).
- **Do** keep Evidence Amber to ≤10% of any screen (One Accent Rule).
- **Do** differentiate meters solely by fixed blue/red color and fixed position — no labels, no icons (Meter Is Color-Only Rule).
- **Do** respect the 48px touch minimum and 64px comfortable target on every interactive element.
- **Do** use Merriweather for dossier/display voice and Inter for body/dialog; never substitute (No-Generative-Type Rule).

### Don't:
- **Don't** add drop shadows — depth is tonal layering, not shadow (craft floor ban outside a chosen neobrutalist world).
- **Don't** add a second accent color; one accent only (One Accent Rule).
- **Don't** put name labels or character icons on the meters (Meter Is Color-Only Rule).
- **Don't** use gradient text, glass/blur decoration, or colored border-left/right above 1px (craft floor refusals).
- **Don't** remove or weaken the content warning (canon §7.2).

---

*Generated from `design-token.json` (3-layer: primitive → semantic → component) and `PRODUCT.md` brand commitments — both live at the repository root, as does the `.impeccable/design.json` sidecar referenced here. Re-run `/impeccable document` after implementation changes to refresh tokens. Bahasa dokumen ini masih Inggris sambil keputusan bahasa dokumentasi (`GOVERNANCE.md` bagian 14 butir 9) masih terbuka; bila perusahaan memilih Indonesia, terjemahan dimasukkan sekaligus dengan keputusan itu, bukan sekarang.*