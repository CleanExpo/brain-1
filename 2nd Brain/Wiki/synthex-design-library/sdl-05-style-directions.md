---
type: wiki
updated: 2026-10-23
sources: 34
---
# SDL-05 — Foundations and style directions (type, colour, layout)

## 1) Summary

This page gives Synthex agents a short list of committed, ready-to-apply style directions, so a client site starts from a deliberate system rather than the "LLM default" (Inter on white, indigo button, 16px radius on everything, purple gradient hero). Each card fixes the decisions an agent would otherwise improvise: fonts with verified licences, an OKLCH palette whose contrast has been computed, a fluid type scale, radius/border/shadow rules, imagery, motion and the don'ts.

Five things the research established:

1. **Default to OFL fonts from Google Fonts, loaded with `next/font/google`.** Every font named in the cards below was checked against the `google/fonts` repository and sits in its `ofl/` directory (SIL Open Font License) [3]. The OFL permits commercial use and webfont self-hosting; it only forbids selling the font on its own [5]. `next/font` downloads Google fonts at build time and self-hosts them, so no browser request goes to Google [11][12].
2. **Fontshare is usable but read the licence, which changed on 17 Aug 2026.** Fontshare's API tags each family as `itf_ffl` or `sil_ofl` [1]. The ITF Free Font License v2.0 (bundled in the download) now expressly permits self-hosting for "your own websites", but forbids subsetting or format conversion, forbids handing the files to "external designers, agencies, contractors", and forbids offering the font as a selectable font in a template editor or SaaS [2]. For an agency that means: the *client* downloads it, the official WOFF2 ships unmodified via `next/font/local`, and it never goes into a Synthex site-builder font picker.
3. **Use `@theme inline` when tokens point at next/font variables.** Tailwind v4 says theme variables that reference other variables must use `inline`, otherwise utilities can resolve to the wrong value [13]; the Next.js docs show exactly `@theme inline { --font-sans: var(--font-inter); }` [12].
4. **Decorative hairlines fail non-text contrast.** All card `--color-line` values sit at roughly 1.3–1.7:1. WCAG 2.2 SC 1.4.11 requires 3:1 for any boundary needed to identify a control and for focus indicators [21]. Hairlines are for separators only; inputs and focus rings use `muted` or `ink` (the same split Radix makes between steps 6, 7 and 8) [17].
5. **The 2026 identity signal is "specific, not generic".** Current studio work leans on vernacular sources (Music and F37 built Fulham's typeface from hand-rendered lettering inside Craven Cottage, "genuinely Fulham, rather than something applied to Fulham" [25b]), bespoke type (Pentagram's SMCC [26]; Koto launching its own foundry, CcType [29]), serifs returning against sans dominance [33], and warm neutrals alongside Pantone's 2026 Cloud Dancer (11-4201) [24][33]. For Synthex clients that translates to: pull one real artefact from the business (van livery, a worksheet, a certificate, the local coastline) into the system instead of a stock "modern" look.

How the contrast was checked: WCAG 2.x relative-luminance formula applied to the OKLCH values converted to sRGB, in a script whose positive control returns #777777 on white = 4.48:1 and white/black = 21:1 (both correct). Gamut was checked too; three accents were reduced in chroma because they fell outside sRGB. APCA Lc figures are supplementary guidance only, because APCA is still a WCAG 3 draft [22].

## 2) Foundations

### 2.1 Typography

**Rules**
- Two families, a third only for a mono. "One font is often enough... a second font is usually tolerable, a third rarely" (Butterick) [23]. Give each family one job (display vs body), never switch mid-paragraph [23]. Serif-plus-sans is not required; lower contrast between faces often works better, and same-designer pairs are a safe shortcut [23].
- Prefer variable fonts. Next.js recommends them; with a variable font you omit `weight`, and extra axes (`opsz`, `wdth`, `SOFT`) are opt-in through `axes` to keep files small [12].
- Load in one `app/fonts.ts`, export with `variable: '--font-x'`, put `${font.variable}` on `<html>`, then map in CSS with `@theme inline` [12][13]. Default `display` is `swap`; `adjustFontFallback` is on by default to cut layout shift [12].
- Body text 16–20px, measure 60–75 characters (UNVERIFIED as a sourced figure in this research; it is long-standing practice), line-height 1.5–1.65 for body and 1.0–1.15 for display.

**Fluid type scale (Utopia)** [14]. Utopia interpolates between a minimum viewport (default 360px, 18px base, 1.2 Minor Third) and a maximum viewport (default 1240px, 20px base, 1.25 Major Third), and emits `--step-n` clamp values such as `--step-0: clamp(1.125rem, 1.0739rem + 0.2273vw, 1.25rem)`. Each card below gives its Utopia inputs and the computed display step (same formula, 360–1240px). Agents generate the full set from the Utopia calculator URL with those inputs and paste it into `:root`.

**Licence ledger (verified at the foundry or licence text, 2026-10-23)**

| Source | Status for client websites | Evidence |
|---|---|---|
| Google Fonts | Mostly SIL OFL 1.1, some Apache 2 / Ubuntu FL; redistribution permitted; per-family licence file is the authority [3]. All fonts used in this page: `ofl/` | [3][4][5] |
| Fontshare | Per-family `itf_ffl` or `sil_ofl` from the API (e.g. Satoshi, General Sans, Clash Display, Zodiak, Erode, Switzer = FFL; Space Grotesk, Manrope, JetBrains Mono = OFL) [1]. FFL v2.0: commercial web use and self-hosting allowed; no subsetting/conversion; no handing files to agencies or contractors; no font pickers in SaaS/template tools [2] | [1][2] |
| Velvetyne | "Libre and open-source", many OFL, but not all (Velvelyne uses "CUTE Conditions" restricting large companies). Check each download's licence file. Taken from search summaries of the foundry FAQ/news, the pages themselves returned HTTP 500 | [8] |
| Pangram Pangram | Free downloads are personal use only; commercial and web use need a paid licence, web priced by pageviews. UNVERIFIED at the foundry (site returned HTTP 429 three times); from secondary summaries | [9] |
| Klim | Test fonts: "within Your organisation only", "must not use the Test Fonts for any commercial purposes", no customer-facing use (terms dated 8 Nov 2018). Live sites need the paid web licence | [6][7] |
| Uncut.wtf | A catalogue (163 families), headline "free for commercial use", but "All fonts copyright of their respective creators" and no per-font licence shown. Treat as discovery only; verify each licence at source | [10] |

Agent rule: if the licence was not read from the licence file or the foundry's own page, the font does not ship.

### 2.2 Colour

- **Author in OKLCH.** `L` is perceptual lightness, consistent across hues, so palettes can be generated by formula and contrast stays predictable; HSL lightness is not consistent across hues [16]. OKLCH can express P3 colours; wrap P3-only values in `@media (color-gamut: p3)` with sRGB fallbacks, since some browsers clip [16]. Tailwind v4's default palette is already OKLCH [13].
- **Role tokens, not hue names.** Every card defines seven roles: `canvas` (page bg), `surface` (cards), `ink` (text), `muted` (secondary text and control borders), `accent`, `on-accent` (text on accent), `line` (decorative hairline). Realtime Colors uses a similar role split (text, background, primary, secondary, accent) and exports OKLCH and Tailwind, so it is the quickest way to preview a card on a fake site [18].
- **Scales when you need states.** Use the Radix 12-step logic: 1–2 app backgrounds, 3–5 component states, 6 non-interactive borders, 7 interactive borders, 8 strong borders and focus rings, 9–10 solid fills, 11–12 text. Radix guarantees step 11 hits APCA Lc 60 and step 12 Lc 90 on step 2 [17].
- **Generators.** Huemint generates palettes from a contrast graph (Delta-E between roles) learned from about 1.2 million design thumbnails, with colour locking; good for exploring accents around a client's fixed brand colour [19]. Coolors' own 2026 trend pages were not found in this research (UNVERIFIED); secondary forecasts point to teal, warmer neutrals (sand, clay, biscuit) and muted greens (sage, moss, eucalyptus) [33].

**Contrast rules (the gate is WCAG 2.2 AA)**
- Text: 4.5:1 normal, 3:1 large (at least 18pt, or 14pt bold, about 24px / 18.5px) [20].
- Non-text: 3:1 for control boundaries that identify a control, state indicators and meaningful graphics; 2.999:1 fails, no rounding [21].
- APCA as a design check, not the gate: Lc 90 preferred body, Lc 75 minimum body (above 18px), Lc 60 medium text (above 24px), Lc 45 large text (above 36px), Lc 30 spot text, Lc 15 the perception floor [22].

### 2.3 Layout

- **12-column editorial grid** for content pages: 12 divides into 1, 2, 3, 4 and 6, which lets a page move between a full-bleed hero, a 7/5 split and a 4-up card row without leaving the grid. It descends from the Swiss modular grid (Müller-Brockmann), which also brings flush-left text, asymmetry and generous white space [31].
- **Bento** for service overviews and capability summaries: size signals importance, one gap value, one radius; `grid-template-areas` named areas must be rectangles; subgrid aligns headings and buttons across tiles. These are from a 2026 practitioner guide; its adoption statistics are vendor claims (UNVERIFIED) [30].
- **Swiss** for industrial and data directions: strict columns, rules (lines) as structure, big numerals, left alignment.

### 2.4 Spacing

Use Utopia's space scale (3xs–3xl as multiples 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4, 6 of the base step) with "one-up pairs" such as `--space-s-m` (18px to 30px) for padding that grows with the viewport [15]. Tailwind's `--spacing-*` namespace drives padding, margin and sizing utilities [13]; keep Tailwind's base step for component internals and use Utopia pairs for section rhythm (`py-[var(--space-xl-2xl)]`).

## 3) Style direction cards

Each `@theme inline` block assumes `app/fonts.ts` exports the three fonts with `variable: '--f-display' | '--f-body' | '--f-mono'`. Contrast values are WCAG 2.x ratios from the checked script. `line` is decorative only in every card.

### 3.1 Editorial trust

- **Mood:** considered, authoritative, unhurried, literate.
- **Use for:** consultancies, insurance-facing restoration reporting, compliance and B2B advisory firms, anyone selling expertise in writing.
- **Fonts:** display [Newsreader](https://fonts.google.com/specimen/Newsreader) (variable `opsz`, `wght`), body [Public Sans](https://fonts.google.com/specimen/Public+Sans), mono [IBM Plex Mono](https://fonts.google.com/specimen/IBM+Plex+Mono). All OFL [3].
- **Palette:** canvas `oklch(0.975 0.008 85)` #f9f6f1; surface `oklch(0.995 0.004 85)` #fffdfa; ink `oklch(0.22 0.02 255)` #141b24; muted `oklch(0.47 0.02 255)` #535c66; accent `oklch(0.42 0.12 255)` #154d8c; on-accent #fcfaf6; line `oklch(0.88 0.01 85)` #dad7d0. Ink/canvas 16.1:1, muted/canvas 6.3:1, accent/canvas 7.9:1, on-accent/accent 8.2:1.
- **Type scale:** Utopia 17→19px, 1.2→1.333; display step 5 = `clamp(2.644rem, 1.681rem + 4.28vw, 4.998rem)` (42→80px). Use `opsz` axis.
- **Shape:** radius 2–4px; 1px hairline rules between sections; no shadows, depth comes from rules and white space.
- **Imagery:** documentary photography of real people and sites, captioned like a magazine; pull quotes; numbered sections.
- **Motion:** calm (opacity and 8px rise, 200–300ms, once).
- **References:** https://www.monocle.com, https://www.pentagram.com, https://www.underconsideration.com/brandnew
- **Don'ts:** no gradient heroes; no icon grids of six generic benefits; never set body in the display serif below 20px.

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.975 0.008 85);
  --color-surface: oklch(0.995 0.004 85);
  --color-ink: oklch(0.22 0.02 255);
  --color-muted: oklch(0.47 0.02 255);
  --color-accent: oklch(0.42 0.12 255);
  --color-on-accent: oklch(0.985 0.005 85);
  --color-line: oklch(0.88 0.01 85);
  --radius-ui: 0.1875rem;
  --shadow-ui: none;
  --text-display: clamp(2.644rem, 1.681rem + 4.28vw, 4.998rem);
}
```

### 3.2 Industrial utility

- **Mood:** engineered, no-nonsense, legible at a glance, equipment-catalogue.
- **Use for:** water-damage and fire restoration, equipment hire, drying and dehumidifier fleets, industrial cleaning, B2B suppliers with SKUs and specs.
- **Fonts:** display [Archivo](https://fonts.google.com/specimen/Archivo) (variable `wdth` 62–125, use condensed widths for headings), body [IBM Plex Sans](https://fonts.google.com/specimen/IBM+Plex+Sans), mono [IBM Plex Mono](https://fonts.google.com/specimen/IBM+Plex+Mono). All OFL [3].
- **Palette:** canvas `oklch(0.96 0.003 250)` #f0f2f4; surface `oklch(1 0 0)` #ffffff; ink `oklch(0.20 0.01 250)` #13161a; muted `oklch(0.46 0.01 250)` #54595e; accent (safety amber) `oklch(0.80 0.15 75)` #f5ae39; on-accent = ink; line `oklch(0.82 0.005 250)` #c2c4c7. Ink/canvas 16.1:1, muted/canvas 6.3:1, on-accent/accent 9.5:1. **Accent/canvas is only 1.7:1.**
- **Type scale:** Utopia 16→18px, 1.2→1.25; display step 5 = `clamp(2.488rem, 2.102rem + 1.718vw, 3.433rem)` (40→55px), uppercase condensed allowed for labels.
- **Shape:** radius 0–2px; 1px rules as a Swiss grid; spec tables with mono figures; flat, no shadows.
- **Imagery:** equipment on site, moisture meter readings, before/after pairs with timestamps; diagrams over lifestyle stock.
- **Motion:** snappy (120–180ms, no easing flourishes), or none.
- **References:** https://www.hilti.com.au, https://www.mcmaster.com, https://teenage.engineering
- **Don'ts:** never use the amber as text, link colour or focus ring on light backgrounds (1.7:1 fails both 1.4.3 and 1.4.11); use it only as a fill with ink text. No rounded "friendly" pills.

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.96 0.003 250);
  --color-surface: oklch(1 0 0);
  --color-ink: oklch(0.20 0.01 250);
  --color-muted: oklch(0.46 0.01 250);
  --color-accent: oklch(0.80 0.15 75);
  --color-on-accent: oklch(0.20 0.01 250);
  --color-line: oklch(0.82 0.005 250);
  --radius-ui: 0.125rem;
  --shadow-ui: none;
  --text-display: clamp(2.488rem, 2.102rem + 1.718vw, 3.433rem);
}
```

### 3.3 Warm craft

- **Mood:** friendly, local, hands-on, family-run, honest.
- **Use for:** carpet and upholstery cleaning, rug repair, owner-operator trades, local service businesses competing on trust and care.
- **Fonts:** display [Fraunces](https://fonts.google.com/specimen/Fraunces) (variable `opsz`, `wght`, `SOFT`, `WONK`; pull `axes: ['SOFT','opsz']`), body [Figtree](https://fonts.google.com/specimen/Figtree), mono [DM Mono](https://fonts.google.com/specimen/DM+Mono). All OFL [3].
- **Palette:** canvas `oklch(0.965 0.018 75)` #fbf2e6; surface `oklch(0.985 0.012 75)` #fff9f1; ink `oklch(0.27 0.03 45)` #33221a; muted `oklch(0.48 0.03 45)` #6d5950; accent (terracotta) `oklch(0.50 0.13 40)` #9e4421; on-accent #fdf8f1; line `oklch(0.87 0.02 70)` #ddd2c6. Ink/canvas 13.7:1, muted/canvas 6.0:1, accent/canvas 5.7:1, on-accent/accent 6.0:1.
- **Type scale:** Utopia 17→19px, 1.2→1.25; display step 5 = `clamp(2.644rem, 2.243rem + 1.782vw, 3.624rem)` (42→58px).
- **Shape:** radius 10–14px; soft warm shadow; optional paper-grain texture at very low opacity (the 2026 "texture" trend [28]).
- **Imagery:** the actual owner and crew, close-ups of fibres and hands at work, natural light; one hand-drawn or vernacular element (van lettering, a signature).
- **Motion:** calm, slightly springy hover on cards.
- **References:** https://www.mailchimp.com, https://www.koskela.com.au
- **Don'ts:** no beige-on-beige low contrast for secondary text (keep muted at 6:1); no cartoon mascots unless the client already owns one; Fraunces `WONK` only in headlines.

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.965 0.018 75);
  --color-surface: oklch(0.985 0.012 75);
  --color-ink: oklch(0.27 0.03 45);
  --color-muted: oklch(0.48 0.03 45);
  --color-accent: oklch(0.50 0.13 40);
  --color-on-accent: oklch(0.98 0.01 75);
  --color-line: oklch(0.87 0.02 70);
  --radius-ui: 0.75rem;
  --shadow-ui: 0 6px 20px -8px oklch(0.27 0.03 45 / 0.25);
  --text-display: clamp(2.644rem, 2.243rem + 1.782vw, 3.624rem);
}
```

### 3.4 Clinical clean

- **Mood:** hygienic, precise, calm, reassuring, accessible.
- **Use for:** mould remediation, biohazard and trauma cleaning, healthcare and aged-care cleaning contracts, allergy-sensitive services.
- **Fonts:** display [Hanken Grotesk](https://fonts.google.com/specimen/Hanken+Grotesk), body [Atkinson Hyperlegible Next](https://fonts.google.com/specimen/Atkinson+Hyperlegible+Next), mono [Atkinson Hyperlegible Mono](https://fonts.google.com/specimen/Atkinson+Hyperlegible+Mono). All OFL [3]. Atkinson's legibility focus suits audiences who may be stressed or older.
- **Palette:** canvas `oklch(0.99 0.003 220)` #fafcfd; surface #ffffff; ink `oklch(0.24 0.03 230)` #0f222b; muted `oklch(0.48 0.03 230)` #4d616b; accent (teal) `oklch(0.50 0.085 195)` #017272; on-accent #ffffff; line `oklch(0.90 0.01 220)` #d7e0e3. Ink/canvas 15.9:1, muted/canvas 6.3:1, accent/canvas 5.6:1, on-accent/accent 5.8:1. Teal aligns with the 2026 forecasts [33].
- **Type scale:** Utopia 16→18px, 1.125→1.2 (tight); display step 5 = `clamp(1.802rem, 1.394rem + 1.813vw, 2.799rem)` (29→45px).
- **Shape:** radius 8px; generous white space; a single faint shadow on raised cards; visible 2px focus ring in ink.
- **Imagery:** clean, bright, technician in PPE, process diagrams and certification marks; avoid disgust imagery.
- **Motion:** calm or none; respect `prefers-reduced-motion` strictly.
- **References:** https://www.healthdirect.gov.au, https://stripe.com
- **Don'ts:** no pure-white-on-pale-grey cards with no border (the boundary vanishes); no saturated "hospital" blue; no stock lab photos.

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.99 0.003 220);
  --color-surface: oklch(1 0 0);
  --color-ink: oklch(0.24 0.03 230);
  --color-muted: oklch(0.48 0.03 230);
  --color-accent: oklch(0.50 0.085 195);
  --color-on-accent: oklch(1 0 0);
  --color-line: oklch(0.90 0.01 220);
  --radius-ui: 0.5rem;
  --shadow-ui: 0 1px 3px oklch(0.24 0.03 230 / 0.08);
  --text-display: clamp(1.802rem, 1.394rem + 1.813vw, 2.799rem);
}
```

### 3.5 Bold trade

- **Mood:** loud, confident, tough, fast-response, hi-vis.
- **Use for:** plumbers, electricians, roofers, emergency call-outs, 24/7 restoration crews, franchise trade brands.
- **Fonts:** display [Big Shoulders](https://fonts.google.com/specimen/Big+Shoulders) (variable `opsz`, `wght`; tall condensed caps), body [Barlow](https://fonts.google.com/specimen/Barlow) (static weights, load 400/600), mono [Martian Mono](https://fonts.google.com/specimen/Martian+Mono). All OFL [3].
- **Palette (dark-first):** canvas `oklch(0.18 0.01 260)` #0f1216; surface `oklch(0.24 0.012 260)` #1c1f25; ink `oklch(0.97 0.005 90)` #f6f5f1; muted `oklch(0.76 0.01 260)` #adb1b8; accent (hi-vis yellow) `oklch(0.88 0.18 100)` #f4d916; on-accent = canvas; line `oklch(0.36 0.012 260)` #393d44. Ink/canvas 17.2:1, muted/canvas 8.8:1, accent/canvas 13.2:1, on-accent/accent 13.2:1.
- **Type scale:** Utopia 17→19px, 1.25→1.414 (dramatic); display step 5 = `clamp(3.242rem, 1.823rem + 6.309vw, 6.712rem)` (52→107px).
- **Shape:** radius 0–4px; thick 2–3px accent rules and stripes; hard offset shadow (4px 4px 0) on CTAs only.
- **Imagery:** crew and vans on real jobs, high-contrast and slightly gritty; phone number as a typographic hero.
- **Motion:** snappy, short slide-ins, sticky call bar on mobile.
- **References:** https://www.milwaukeetool.com.au, https://www.dewalt.com.au, https://www.carhartt-wip.com
- **Don'ts:** never put yellow text on white; never set paragraphs in Big Shoulders; avoid hazard-stripe overload (one stripe motif per page).

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.18 0.01 260);
  --color-surface: oklch(0.24 0.012 260);
  --color-ink: oklch(0.97 0.005 90);
  --color-muted: oklch(0.76 0.01 260);
  --color-accent: oklch(0.88 0.18 100);
  --color-on-accent: oklch(0.18 0.01 260);
  --color-line: oklch(0.36 0.012 260);
  --radius-ui: 0.125rem;
  --shadow-ui: 4px 4px 0 oklch(0.88 0.18 100);
  --text-display: clamp(3.242rem, 1.823rem + 6.309vw, 6.712rem);
}
```

### 3.6 Quiet luxury

- **Mood:** restrained, premium, tactile, discreet.
- **Use for:** high-end rug and textile restoration, heritage and fine-art restoration, premium builders, executive training retreats.
- **Fonts:** display [Cormorant Garamond](https://fonts.google.com/specimen/Cormorant+Garamond) (variable `wght`), body [Albert Sans](https://fonts.google.com/specimen/Albert+Sans), mono [Fragment Mono](https://fonts.google.com/specimen/Fragment+Mono). All OFL [3]. Fontshare alternates (FFL, client-downloaded, unmodified only [2]): Zodiak or Erode with Switzer [1].
- **Palette:** canvas `oklch(0.955 0.01 80)` #f4f0e9; surface `oklch(0.975 0.008 80)` #faf6f1; ink `oklch(0.25 0.012 60)` #26201c; muted `oklch(0.50 0.012 60)` #69625d; accent (deep forest) `oklch(0.36 0.04 150)` #2e4332; on-accent #f8f5ef; line `oklch(0.86 0.012 80)` #d5d0c8. Ink/canvas 14.1:1, muted/canvas 5.3:1, accent/canvas 9.4:1, on-accent/accent 9.8:1. Canvas sits close to the Cloud Dancer off-white family [24].
- **Type scale:** Utopia 17→19px, 1.2→1.333; display step 6 = `clamp(3.173rem, 1.745rem + 6.345vw, 6.662rem)` (51→107px), light weights, wide tracking on small caps labels.
- **Shape:** radius 0; hairlines; no shadows; very large margins.
- **Imagery:** slow, close, material-led photography (weave, timber, stone); few images, large.
- **Motion:** calm and slow (400–600ms fades), no parallax gimmicks.
- **References:** https://www.kinfolk.com, https://www.vitsoe.com
- **Don'ts:** no gold gradients; no script fonts; Cormorant never below 22px (its thin hairlines break at small sizes); muted text stays at 5.3:1 minimum, do not lighten for "elegance".

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.955 0.01 80);
  --color-surface: oklch(0.975 0.008 80);
  --color-ink: oklch(0.25 0.012 60);
  --color-muted: oklch(0.50 0.012 60);
  --color-accent: oklch(0.36 0.04 150);
  --color-on-accent: oklch(0.97 0.008 80);
  --color-line: oklch(0.86 0.012 80);
  --radius-ui: 0;
  --shadow-ui: none;
  --text-display: clamp(3.173rem, 1.745rem + 6.345vw, 6.662rem);
}
```

### 3.7 Data-forward

- **Mood:** precise, live, technical, dashboard-native.
- **Use for:** B2B platforms and portals, compliance reporting, job-tracking and claims tools, any client whose product is the data (RestoreAssist-type surfaces).
- **Fonts:** display and body [Geist](https://fonts.google.com/specimen/Geist), mono [Geist Mono](https://fonts.google.com/specimen/Geist+Mono) (both OFL [3]); one superfamily is a deliberate low-contrast pairing [23]. Use tabular figures for all numbers.
- **Palette (dark-first):** canvas `oklch(0.16 0.012 265)` #0b0d13; surface `oklch(0.21 0.014 265)` #15181f; ink `oklch(0.95 0.005 265)` #edeef2; muted `oklch(0.72 0.015 265)` #a0a5ae; accent (signal green) `oklch(0.78 0.14 160)` #56d298; on-accent = canvas; line `oklch(0.32 0.015 265)` #2f333b. Ink/canvas 16.8:1, muted/canvas 7.8:1, accent/canvas 10.3:1. Ship a light theme too; dark-only fails for print and many office users.
- **Type scale:** Utopia 15→16px, 1.125→1.2 (compact); display step 5 = `clamp(1.689rem, 1.363rem + 1.453vw, 2.488rem)` (27→40px). Large KPI numerals may jump off-scale.
- **Shape:** radius 6–8px; 1px borders define panels; bento layout for feature overviews [30]; no drop shadows on dark.
- **Imagery:** real product UI and charts (never fake screenshots), annotated.
- **Motion:** snappy, functional (number tickers, skeletons), nothing decorative.
- **References:** https://linear.app, https://vercel.com, https://www.ourworldindata.org
- **Don'ts:** no neon purple/blue "AI" gradients; never colour-code with green/red alone; do not use Geist on a site with no data story (it reads as a generic tech template).

```css
@theme inline {
  --font-display: var(--f-body); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.16 0.012 265);
  --color-surface: oklch(0.21 0.014 265);
  --color-ink: oklch(0.95 0.005 265);
  --color-muted: oklch(0.72 0.015 265);
  --color-accent: oklch(0.78 0.14 160);
  --color-on-accent: oklch(0.16 0.012 265);
  --color-line: oklch(0.32 0.015 265);
  --radius-ui: 0.375rem;
  --shadow-ui: none;
  --text-display: clamp(1.689rem, 1.363rem + 1.453vw, 2.488rem);
}
```

### 3.8 Australian coastal

- **Mood:** sunlit, relaxed, outdoors, regional pride, salt-and-sand.
- **Use for:** Sunshine Coast, Gold Coast, Northern Rivers and other coastal service firms; pool, deck, window and exterior cleaning; tourism-adjacent trades.
- **Fonts:** display [Bricolage Grotesque](https://fonts.google.com/specimen/Bricolage+Grotesque) (variable `opsz`, `wdth`, `wght`), body [DM Sans](https://fonts.google.com/specimen/DM+Sans), mono [Spline Sans Mono](https://fonts.google.com/specimen/Spline+Sans+Mono). All OFL [3].
- **Palette:** canvas (sand) `oklch(0.975 0.012 90)` #faf7ee; surface `oklch(0.995 0.006 90)` #fffdf9; ink (deep sea) `oklch(0.26 0.04 240)` #102635; muted `oklch(0.48 0.035 235)` #4b616f; accent (ocean teal) `oklch(0.48 0.08 220)` #17687d; on-accent #fdfcf7; line `oklch(0.88 0.02 90)` #dcd7c9. Ink/canvas 14.4:1, muted/canvas 6.0:1, accent/canvas 5.9:1, on-accent/accent 6.2:1. (Chroma reduced from 0.10 to fit sRGB.)
- **Type scale:** Utopia 17→19px, 1.2→1.25; display step 5 = `clamp(2.644rem, 2.243rem + 1.782vw, 3.624rem)` (42→58px).
- **Shape:** radius 16–24px (soft, pebble-like); wave or horizon line used once as a divider; light shadow.
- **Imagery:** local beaches and streets the client actually serves, golden-hour light, real customers' homes; suburb names in copy.
- **Motion:** calm, gentle drift; no looping wave animations.
- **References:** https://www.bondisands.com, https://www.patagonia.com.au
- **Don'ts:** no surfboard clip art, kangaroos or "G'day" clichés; no turquoise text on sand (fails); no bright tropical gradients.

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.975 0.012 90);
  --color-surface: oklch(0.995 0.006 90);
  --color-ink: oklch(0.26 0.04 240);
  --color-muted: oklch(0.48 0.035 235);
  --color-accent: oklch(0.48 0.08 220);
  --color-on-accent: oklch(0.99 0.006 90);
  --color-line: oklch(0.88 0.02 90);
  --radius-ui: 1.25rem;
  --shadow-ui: 0 8px 24px -12px oklch(0.26 0.04 240 / 0.25);
  --text-display: clamp(2.644rem, 2.243rem + 1.782vw, 3.624rem);
}
```

### 3.9 Learning studio

- **Mood:** encouraging, clear, structured, progress-minded.
- **Use for:** RTOs, trade training and certification (IICRC-style courses), online course portals, induction programs.
- **Fonts:** display [Young Serif](https://fonts.google.com/specimen/Young+Serif), body [Lexend](https://fonts.google.com/specimen/Lexend), mono [Sometype Mono](https://fonts.google.com/specimen/Sometype+Mono). All OFL [3]. Lexend's wide letterforms were designed around reading proficiency (that efficacy claim is UNVERIFIED here).
- **Palette:** canvas `oklch(0.985 0.006 280)` #f9fafe; surface #ffffff; ink `oklch(0.25 0.04 280)` #1e1f34; muted `oklch(0.48 0.04 280)` #595b74; accent (violet) `oklch(0.50 0.17 285)` #5d4dbe; on-accent #ffffff; line `oklch(0.89 0.015 280)` #d8dae5. Ink/canvas 15.4:1, muted/canvas 6.3:1, accent/canvas 6.1:1, on-accent/accent 6.4:1.
- **Type scale:** Utopia 18→20px, 1.2→1.25 (larger body for long lessons); display step 5 = `clamp(2.799rem, 2.384rem + 1.846vw, 3.815rem)` (45→61px).
- **Shape:** radius 12px; cards for modules; progress bars and step numbers as the visual system; bento for course catalogues.
- **Imagery:** learners doing the practical task, instructor portraits, diagrams; certificates shown as real artefacts.
- **Motion:** snappy feedback on quiz answers and progress, otherwise calm.
- **References:** https://www.canva.com, https://www.basecamp.com
- **Don'ts:** no childish illustration for adult trade learners; never signal right/wrong with colour alone; violet accent is for actions, not for paragraph links in long lessons (use ink with underline).

```css
@theme inline {
  --font-display: var(--f-display); --font-body: var(--f-body); --font-mono: var(--f-mono);
  --color-canvas: oklch(0.985 0.006 280);
  --color-surface: oklch(1 0 0);
  --color-ink: oklch(0.25 0.04 280);
  --color-muted: oklch(0.48 0.04 280);
  --color-accent: oklch(0.50 0.17 285);
  --color-on-accent: oklch(1 0 0);
  --color-line: oklch(0.89 0.015 280);
  --radius-ui: 0.75rem;
  --shadow-ui: 0 4px 14px -6px oklch(0.25 0.04 280 / 0.2);
  --text-display: clamp(2.799rem, 2.384rem + 1.846vw, 3.815rem);
}
```

**Shared wiring (once per project):**

```ts
// app/fonts.ts  (example: Editorial trust)
import { Newsreader, Public_Sans, IBM_Plex_Mono } from 'next/font/google'
export const display = Newsreader({ subsets: ['latin'], variable: '--f-display', axes: ['opsz'] })
export const body = Public_Sans({ subsets: ['latin'], variable: '--f-body' })
export const mono = IBM_Plex_Mono({ subsets: ['latin'], weight: ['400', '500'], variable: '--f-mono' })
// layout.tsx: <html lang="en-AU" className={`${display.variable} ${body.variable} ${mono.variable}`}>
```

Static (non-variable) families (IBM Plex Mono, DM Mono, Barlow, Fragment Mono, Young Serif) need explicit `weight` [12]. Form inputs and focus rings: `border-muted` and `outline-ink`, never `border-line` [21].

## 4) How an agent picks a direction from a client brief

1. **Read what the client already owns.** Logo colours, van livery, uniforms, signage, certificates, existing photos. If a fixed brand colour exists, it becomes `accent` only after a contrast check; if it fails as text (like Industrial's amber), it is a fill colour and the card's ink carries text.
2. **Classify the sale.** Emergency or price-led call-out: Bold trade. Specification and equipment: Industrial utility. Expertise, reports, insurer relationships: Editorial trust. Care in someone's home: Warm craft. Health or contamination risk: Clinical clean. Premium, low-volume, high-ticket: Quiet luxury. The product is software or data: Data-forward. Teaching and certification: Learning studio. Place is the selling point: Australian coastal (combinable with Warm craft's shapes).
3. **Check the audience constraint.** Older, stressed or low-literacy audiences push towards Clinical clean or Learning studio type (Atkinson, Lexend) regardless of category. Insurer and corporate buyers push towards Editorial trust.
4. **Pick one card, then make one specific move.** Take one vernacular artefact from step 1 (a lettering style, a stripe from the uniform, the local coastline) into the display layer. This is the difference between a card and a template [25b][26].
5. **Verify before shipping.** Re-run contrast for any changed token (4.5:1 text, 3:1 controls and focus) [20][21]; confirm every font's licence from its licence file [2][3]; confirm `@theme inline` is used for `var()` mappings [13]; test at 360px and 1240px against the Utopia endpoints [14].
6. **If two cards tie,** choose the quieter one. Bold and coastal directions are easy to overdo; the don'ts lists exist for that reason.

## 5) Sources (all accessed 2026-10-23)

1. Fontshare public API, font list with `license_type` per family: https://api.fontshare.com/v2/fonts?limit=100
2. ITF Free Font License (FFL) v2.0, 17 Aug 2026, read from the licence file bundled in the Satoshi download (https://api.fontshare.com/v2/fonts/download/satoshi); canonical page https://www.fontshare.com/licenses/itf-ffl (JavaScript-only, not machine-readable)
3. google/fonts repository README and `ofl/<family>/METADATA.pb` checks for all 25 families used: https://github.com/google/fonts
4. Google Fonts family metadata (existence, categories and variable axes): https://fonts.google.com/metadata/fonts
5. SIL Open Font License FAQ: https://openfontlicense.org/ofl-faq/
6. Klim Type Foundry, Test Font Licence Agreement: https://klim.co.nz/licences/test-fonts/
7. Klim Type Foundry, Web Font Licence Agreement and FAQ (via search summary): https://klim.co.nz/licences/web-fonts/ and https://klim.co.nz/faqs/
8. Velvetyne FAQ and news (via search summary; direct fetch returned HTTP 500): https://velvetyne.fr/about/faq/ and https://velvetyne.alwaysdata.net/news/your-next-font-is-not-velvetyne/
9. Pangram Pangram licensing, secondary (foundry site returned HTTP 429): https://licenseorg.com/guide/fonts/pangram-pangram and https://pangrampangram.com/pages/about
10. Uncut.wtf catalogue: https://uncut.wtf/
11. Next.js, Font Optimization (getting started): https://nextjs.org/docs/app/getting-started/fonts
12. Next.js, Font Module API reference (updated 2026-09-24): https://nextjs.org/docs/app/api-reference/components/font
13. Tailwind CSS v4, Theme variables (`@theme`, `inline`, namespaces, OKLCH defaults): https://tailwindcss.com/docs/theme
14. Utopia fluid type scale calculator: https://utopia.fyi/type/calculator/
15. Utopia fluid space calculator: https://utopia.fyi/space/calculator/
16. Evil Martians, "OKLCH in CSS: why we moved from RGB and HSL": https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl
17. Radix Colors, Understanding the scale: https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale
18. Realtime Colors: https://www.realtimecolors.com/
19. Huemint, About: https://huemint.com/about/
20. W3C, Understanding SC 1.4.3 Contrast (Minimum), WCAG 2.2: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
21. W3C, Understanding SC 1.4.11 Non-text Contrast, WCAG 2.2: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
22. Myndex, APCA introduction (Lc thresholds): https://github.com/Myndex/apca-introduction
23. Matthew Butterick, Practical Typography, Mixing fonts: https://practicaltypography.com/mixing-fonts.html
24. Pantone, Color of the Year 2026 (Cloud Dancer 11-4201): https://www.pantone.com/color-of-the-year/2026
25. It's Nice That, homepage (October 2026 identity coverage): https://www.itsnicethat.com ; 25b. "Fulham F.C gets a brand refresh built on hand-rendered lettering..." (19 Oct 2026): https://www.itsnicethat.com/articles/music-f37-foundry-fulham-football-club-refresh-graphic-design-project-191026
26. Pentagram, News (2026 identity projects incl. SMCC bespoke typeface): https://www.pentagram.com/news
27. Brand New / UnderConsideration (reviewed identities to 22 Oct 2026): https://www.underconsideration.com/brandnew/
28. Kota, "Branding inspiration: brand design trends for 2026" (via search summary): https://kota.co.uk/blog/branding-inspiration-brand-design-trends-for-2026
29. Creative Review, "Inside Koto's new type foundry, CcType" (via search summary): https://www.creativereview.co.uk/koto-new-type-foundry-cctype/
30. SaaSFrame, "Designing Bento Grids That Actually Work: A 2026 Practical Guide" (via search summary): https://www.saasframe.io/blog/designing-bento-grids-that-actually-work-a-2026-practical-guide
31. Wikipedia, Swiss Style (design) (via search summary): https://en.wikipedia.org/wiki/Swiss_Style_(design)
32. Collins, Work index: https://www.wearecollins.com/work
33. WE AND THE COLOR, design forecast 2026, and Color Trends 2026 roundups (via search summary; secondary): https://weandthecolor.com/design-forecast-2026-color-palettes-typography-youll-see-first/205925 and https://wannathis.one/blog/color-trends-2026-for-designers-and-brands
34. Reference-site reachability check (HTTP 200 via curl, 2026-10-23) for every reference URL in section 3. Reachability only: that these sites currently use the described type or colour is UNVERIFIED; they are mood references. Excluded for non-200 responses: aesop.com (403), ft.com (403), koto.studio and makers.com.au (no response).

**UNVERIFIED in this page:** Pangram Pangram terms (secondary only); Velvetyne per-font licences (search summaries); whether an agency may self-host an FFL font on a client's behalf (FFL v2.0 forbids giving files to agencies, so the safe reading is client-downloaded files, but this is an interpretation, not legal advice); Coolors 2026 trends (not found); bento adoption statistics; Lexend reading-efficacy claims; the 60–75 character measure (practice, not sourced here).
