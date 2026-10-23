---
type: wiki
updated: 2026-10-23
sources: 47
---
# SDL-04 — Agent-ready component libraries, registries and design specs

## 1. Summary

The agent-installable component ecosystem has consolidated around one transport: the **shadcn registry**. Almost every serious library (Magic UI, Aceternity, React Bits, Cult UI, Skiper UI, coss ui) now exposes a `@namespace` that the shadcn CLI and shadcn MCP server can search, view and install from [S1–S5, S9]. Since June–August 2026 any public *or private* GitHub repository can itself be a registry (`shadcn add owner/repo/item`, private access via `GH_TOKEN` with Contents: Read-only), so Synthex can host its own registry without deploying anything [S7]. Since July 2026, new shadcn projects default to **Base UI** rather than Radix; Radix is explicitly "not being deprecated" [S8].

On the spec side, two formats are now concrete enough to build on: Google Labs' **DESIGN.md** (Apache-2.0, alpha; YAML tokens plus prose rationale, with a CLI that lints, diffs and exports to Tailwind v4 `@theme` CSS and W3C DTCG JSON) [S35, S36], and the **DTCG Design Tokens Format 2025.10** (Final Community Group Report, "considered stable") [S37].

The anti-slop guidance has also moved on. Anthropic's current `frontend-design` skill no longer just bans Inter and purple gradients; it now also bans the *second-generation* defaults that models switched to (cream with terracotta, near-black with acid green, broadsheet hairlines, tracked all-caps eyebrows) [S40, S44]. Impeccable ships 62 deterministic detector rules runnable as `npx impeccable detect src/` without an AI harness, which makes it a candidate CI gate [S43].

The most important commercial finding is about licences. Several popular libraries permit use in client sites but **forbid redistributing the components**, and one (coss ui, the successor to Origin UI) sits in an AGPL-3.0 repository. A Synthex registry must therefore *reference* third-party items, not re-host them.

## 2. Library table

Licence column: **V** = may be vendored into a client site's source; **NR** = no redistribution (allowed in an end product, but never in a Synthex registry or template pack); **HOLD** = do not use until the licence is clarified.

| Name | Contents | Licence | Install method | Standouts worth pre-approving | Link |
|---|---|---|---|---|---|
| shadcn/ui | Primitives, blocks, charts; Base UI or Radix bases | MIT [S47] — V | `npx shadcn@latest add <item>`; MCP `shadcn mcp init --client claude`; skill `skills add shadcn/ui` [S5, S6] | Sidebar, Data Table, Field/FieldGroup forms, Command, Sheet, Chart blocks | ui.shadcn.com |
| Base UI | Unstyled accessible primitives (`@base-ui/react`, v1.9.0 on badge) | MIT [S47] — V | `pnpm add @base-ui/react` [S30] | Foundation layer only; reached through shadcn | base-ui.com |
| Radix Primitives | Unstyled primitives | MIT [S47] — V | `shadcn init -b radix` [S8] | Existing Radix-based projects only | radix-ui.com |
| Magic UI | ~77 free animated components (text, backgrounds, effects); Pro templates at a one-off USD 199 | MIT for the free library [S11] — V; Pro terms UNVERIFIED | `shadcn add @magicui/globe` [S10]; MCP `@magicuidesign/mcp` (UNVERIFIED, third-party listing only) [S12] | Globe, Marquee, Number Ticker, Blur Fade, Border Beam, Animated Beam, Bento Grid | magicui.design |
| Aceternity UI | Free copy-paste effects; All-Access adds 17 templates and 182 blocks | Own licence: unlimited client end products, **no redistribution or template resale** [S13] — NR | `@aceternity` namespace at `ui.aceternity.com/registry/{name}.json` [S9] | Macbook Scroll, 3D Card Effect, Text Flipping Board, Parallax Hero Images, Magnetic Button, Terminal | ui.aceternity.com |
| React Bits | 215+ animated components: 33 text, 38 animation, 48 component, 34 micro, 63 backgrounds; JS/TS × CSS/Tailwind variants | MIT + Commons Clause per LICENSE.md (GitHub reports NOASSERTION): commercial use OK, "do not sell, sublicense, or redistribute the components themselves" [S16, S47] — NR | `shadcn add @react-bits/SplitText-TS-TW`; jsrepo; registry `https://reactbits.dev/r/{name}.json` [S15] | Split Text, Scroll Reveal, Rotating Text, a single shader background, Magnet | reactbits.dev |
| 21st.dev (21st MCP, formerly Magic MCP) | Community catalogue of components, themes and templates, plus optional hosted generation | Package ISC [S47]; licences of individual catalogue items vary by author — check each, UNVERIFIED | `npx @21st-dev/cli@latest init --client claude`, or remote MCP `https://21st.dev/api/mcp` with an `x-api-key` header; old Magic keys were reset [S17] | Use for **discovery only**; install from the original author's registry | 21st.dev |
| Origin UI → coss ui | Origin UI kept as a legacy Radix snapshot; coss ui is 56 Base UI components plus "particles" | coss monorepo is **AGPL-3.0**; `packages/ui` declares no separate licence [S32, S47] — HOLD | Copy/paste; registry namespace UNVERIFIED [S31] | None until the licence is confirmed in writing | coss.com/ui |
| Kibo UI | 41 components, 28 blocks, 1,101 patterns: Gantt, Kanban, dropzone, rich-text editor, AI chat primitives; now under shadcnblocks | MIT [S19, S47] — V | `npx kibo-ui add gantt` [S20] | Gantt, Kanban, Dropzone, Editor, Code Block, Calendar | kibo-ui.com |
| Motion Primitives | About 35 motion components (text effects, morphing dialog, progressive blur, dock); separate Pro site | MIT [S21, S47] — V; Pro terms UNVERIFIED | `npx motion-primitives@latest add text-effect` [S23] | Text Effect, Morphing Dialog, Progressive Blur, Infinite Slider, Animated Number, In View | motion-primitives.com |
| Cult UI | Animated niche components: AI inputs, Dynamic Island, MacOS Dock, device mockups | MIT (repo nolly-studio/cult-ui) [S47] — V; the linked "AI SDK Agents" product is a separate paid offering [S24] | `shadcn add @cult-ui/halo-button` [S24] | Browser Window, Dynamic Island, Prompt Composer, Hero Liquid Metal | cult-ui.com |
| Skiper UI | 106+ single-file components, mostly Premium (USD 129 one-off) | Not stated on the site; a third party says free use needs attribution — UNVERIFIED [S25, S26] — HOLD | `npx shadcn add @skiper-ui/skiper40` [S25] | None until the Terms of Service have been read | skiper-ui.com |
| Animata | Copy-paste React and Tailwind animations; motion optional | MIT [S47] — V | Copy the source; shadcn CLI per a 21st.dev listing (UNVERIFIED) [S28] | Treat as a reference source; rewrite rather than adopt | animata.design |
| HyperUI | Plain-HTML Tailwind marketing, application and e-commerce sections | MIT [S27, S47] — V | Copy/paste only [S27] | Pricing, FAQ, footer, empty-state sections as structural scaffolds | hyperui.dev |
| Tailwind Plus (formerly Tailwind UI) | Paid UI blocks, templates and Catalyst kit | Unlimited end products for unlimited clients; **no redistribution separate from an end product**, and no derivative UI kits [S29] — NR. The primary page is behind a login; summarised from search results on 23/10/2026 | Copy from the authenticated site | Catalyst application shell; marketing sections used as layout reference | tailwindcss.com/plus |

**Quality notes.** The animated libraries (Magic UI, Aceternity, React Bits, Skiper) are where "LLM look" comes from when overused: shimmer borders, beams, spotlight cards and particle backgrounds on every section. Anthropic's guidance and Impeccable both treat motion as one orchestrated moment, not decoration everywhere [S40, S43]. Pre-approve them per style direction, and cap usage at one or two effects per page. Kibo, shadcn and Base UI are the functional backbone.

## 3. Design-spec formats agents can read

### 3.1 DESIGN.md (Google Labs, Apache-2.0, alpha)

- **Front matter keys:** `version`, `name`, `description`, `omitted`, `colors`, `typography`, `rounded`, `spacing` and `components`. Each top-level key may appear only once.
- **Markdown sections:** they use `##` headings in a fixed order: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts.
- **The only hard requirement:** a `primary` colour.
- **References:** written `{colors.primary-60}`. Composite references are allowed only inside `components` [S36].
- **CLI:** `npx @google/design.md lint|diff|export --format css-tailwind|dtcg|json-tailwind|spec` [S35].
- **Spelling:** the headings must keep the spec's US spelling ("Colors") for the linter. Prose inside the sections uses Australian English.

```md
---
version: alpha
name: synthex-tradecraft
description: Industrial, plain-spoken direction for trade and restoration brands
colors:
  primary: "#1F3A2E"
  neutral: "#F2F1EC"
  ink: "#111111"
  signal: "#E0A100"
typography:
  display-lg: { fontFamily: "Bricolage Grotesque", fontSize: 3.5rem, fontWeight: 700, lineHeight: 1.05 }
  body-md: { fontFamily: "Source Serif 4", fontSize: 1.0625rem, lineHeight: 1.6 }
rounded: { sm: 2px, md: 6px }
spacing: { sm: 8px, md: 16px, lg: 32px, xl: 72px }
components:
  button-primary: { background: "{colors.primary}", text: "{colors.neutral}", radius: "{rounded.sm}", type: "{typography.body-md}" }
---
## Overview
Built for people who read on site, on a phone, in work gloves. Signature element: a job-photo strip.
## Colors
One dominant green; signal yellow only for the single primary action.
## Typography
One display family and one serif body. Body measure 60–75 characters.
## Layout
Asymmetric 12-column grid; the hero image bleeds to the left edge.
## Elevation & Depth
No drop shadows; depth from photography and overlap.
## Shapes
Near-square corners; no pill buttons.
## Components
Pre-approved: @synthex/hero-photo-strip, @kibo-ui/dropzone (quote upload).
## Do's and Don'ts
Don't: gradient text, three-icon feature rows, fade-up on every section.
```

### 3.2 Design tokens (DTCG 2025.10)

- **Token structure:** each token has `$value`, an optional `$type` (which can be inherited from its group) and an optional `$description`.
- **Aliases:** written `{group.token}`.
- **Colours:** objects with `colorSpace` and `components`.
- **Dimensions:** `{value, unit}`, where `unit` is `px` or `rem`.
- **Files:** use the `.tokens.json` extension and the `application/design-tokens+json` media type [S37].

```json
{
  "color": {
    "$type": "color",
    "primary": { "$value": { "colorSpace": "srgb", "components": [0.122, 0.227, 0.180], "hex": "#1F3A2E" } },
    "action":  { "$value": "{color.primary}", "$description": "Primary CTA background" }
  },
  "space": {
    "$type": "dimension",
    "md": { "$value": { "value": 16, "unit": "px" } }
  }
}
```

Generate this file from DESIGN.md (`export --format dtcg`) rather than hand-maintaining two sources [S35].

### 3.3 shadcn registry item (theme carrying tokens)

- **Item types:** include `registry:style`, `registry:theme`, `registry:block`, `registry:ui`, `registry:page`, `registry:font` and `registry:base`.
- **Token fields:** `cssVars` is keyed `theme`, `light` and `dark`; `css` carries `@layer`, `@utility` and `@keyframes`.
- **Other fields:** `docs` is shown on install, and `categories` and `meta` hold free-form tags and metadata [S4].
- **Build:** `shadcn build` writes the items to `public/r/*.json` [S2].

```json
{
  "$schema": "https://ui.shadcn.com/schema/registry-item.json",
  "name": "tradecraft-theme",
  "type": "registry:theme",
  "title": "Tradecraft direction",
  "categories": ["direction", "trades"],
  "cssVars": {
    "theme": { "font-display": "Bricolage Grotesque, sans-serif", "radius": "0.125rem" },
    "light": { "primary": "oklch(0.31 0.04 160)", "background": "oklch(0.96 0.01 100)" },
    "dark":  { "primary": "oklch(0.78 0.08 160)", "background": "oklch(0.18 0.01 160)" }
  },
  "registryDependencies": ["@synthex/hero-photo-strip"],
  "docs": "Read directions/tradecraft/DESIGN.md before composing pages.",
  "meta": { "designMd": "directions/tradecraft/DESIGN.md", "allowlist": "directions/tradecraft/allowlist.json" }
}
```

(Colour values are illustrative, not a tested palette.)

### 3.4 MCP configuration (project `.mcp.json`) and registries (`components.json`)

The `mcpServers` entry follows the shadcn MCP docs [S5]. The `registries` block follows the namespace docs: registries use `{name}` URL templates, and secrets are read from the environment [S3].

```json
{ "mcpServers": { "shadcn": { "command": "npx", "args": ["shadcn@latest", "mcp"] } } }
```
```json
{
  "registries": {
    "@react-bits": "https://reactbits.dev/r/{name}.json",
    "@vendor-private": { "url": "https://registry.example.com/{name}.json", "headers": { "Authorization": "Bearer ${REGISTRY_TOKEN}" } }
  }
}
```

Other MCP sources:

- **Figma MCP (remote server recommended):** exposes `get_design_context`, `get_variable_defs`, `get_screenshot`, `search_design_system` and Code Connect tools. It also has a `create_design_system_rules` prompt. Writing to the canvas needs a Full seat [S33, S34].
- **v0 Design Systems 2.0:** saves a system as a "skill" that points at your source code and refuses components it cannot verify [S39]. This is the same grounding principle as our allowlist.
- **Google Stitch:** reportedly exports HTML/CSS, React + Tailwind and DESIGN.md, and has an MCP server. All of this is UNVERIFIED from primary docs [S46].

## 4. Anti-slop rules (consolidated, deduplicated)

**Typography**

1. Don't default to Inter, Roboto, Arial, Open Sans, Lato or system fonts. Pick one distinctive family and use it decisively [S41, S43].
2. Use one family, or two clearly distinct ones, with a deliberate type scale. Don't pair two similar families without a reason [S40].
3. Keep body text under about 80 characters per line. Serif body text gets slightly longer lines and more leading [S40].
4. Don't emphasise one headline word with italics, bold or colour, and don't use gradient text [S40, S43].

**Colour**

5. Avoid the stock palettes: purple/indigo gradients, warm cream with terracotta, and near-black with a single acid-green or vermilion accent [S40, S43, S45].
6. Use a dominant colour with sharp accents rather than an evenly spread palette. Plan 4–6 named colours [S40, S41].
7. Don't put grey text on coloured backgrounds; it has to meet accessible contrast [S40, S43].
8. **Conflict to resolve per direction:** Impeccable says "don't use pure black/grey (always tint)" [S43], while Anthropic lists "tinted near-black instead of true black" as template chrome [S40]. Rule: each DESIGN.md states its black explicitly, and the agent never picks one by habit.

**Layout and structure**

9. Don't wrap everything in identical rounded cards, nest cards, or use one radius and one grey shadow everywhere [S40, S43].
10. Don't reach for the hero default (big number, small label, stats, gradient) or the centred hero, CTA and three icon cards [S40, S44].
11. Use borders, dividers, labels and 01/02/03 numbering only when they carry information or a real sequence [S40].
12. Don't use template chrome: tracked all-caps eyebrows, middle-dot meta strings, spaced em-dash labels, or arrows appended to every link [S40].
13. Don't use broadsheet pastiche (hairlines, zero radius, dense columns) as a default [S40].
14. Ground palette, type and layout in the subject's industry, materials and vernacular, and lead with the subject's signature element [S40, S45].
15. Concentrate boldness: one memorable element, the rest restrained [S40].

**Motion**

16. Build one orchestrated motion moment; don't fade-and-slide every section or put hover effects on every card [S40, S41].
17. Don't use bounce or elastic easing [S43].
18. Animate only `transform` and `opacity`. Make animations interruptible and respect `prefers-reduced-motion` [S42, S40].

**Copy**

19. Write plain, specific, sentence-case copy. Errors say what happened and how to fix it; empty states invite action [S40, S42].

**Quality floor**

20. Every flow is keyboard-operable, with a visible `:focus-visible` ring [S42].
21. Hit targets are at least 24px, or 44px on mobile; mobile inputs use at least 16px text; never disable zoom or paste [S42].
22. Images get explicit dimensions, non-critical images lazy-load, and skeletons match the final content [S42].
23. Show errors beside their fields, and announce toasts through `aria-live` [S42].

**Process**

24. Write a token plan and ASCII wireframe first, review it against the brief for defaults, then build [S40].
25. Critique the screenshot afterwards, and record what was tried so later passes differ [S40].
26. Banning one default is not enough. Name the replacement drawn from the product, and add a check so the default can't return [S44].

## 5. Recommended Synthex library architecture

### 5.1 Repository layout

The library is a private GitHub repo, for example `unite-group/synthex-design-library`, consumed as a shadcn GitHub registry [S7].

```
synthex-design-library/
  registry.json                  # shadcn registry entry point (name: synthex)
  AGENTS.md                      # agent workflow below + Vercel interface guidelines [S42]
  directions/
    index.json                   # brief signals -> direction id (deterministic table)
    <direction>/
      DESIGN.md                  # source of truth (lint-clean)
      tokens.tokens.json         # generated: design.md export --format dtcg
      theme.css                  # generated: --format css-tailwind (Tailwind v4 @theme)
      allowlist.json             # pre-approved items, own + upstream, with per-page caps
      references/                # screenshots / Mobbin briefs that justify the direction
  registry/
    themes/<direction>-theme/    # registry:theme items carrying cssVars
    blocks/                      # Synthex-authored sections (original code only)
    ui/                          # Synthex-authored primitives built on Base UI
  checks/
    impeccable.config            # detector rules enabled per direction
    licence-policy.json          # V / NR / HOLD per upstream namespace
  public/r/                      # shadcn build output (if also served over HTTPS)
```

### 5.2 Rules that make it safe

- **Licences.** Only MIT/ISC/Apache code that Synthex authored, or that is V-class, lives in `registry/`. NR-class items (Aceternity, React Bits, Tailwind Plus) appear only as `registryDependencies` entries such as `"@react-bits/SplitText-TS-TW"`. The client project's CLI then pulls them from upstream into that client's end product, which those licences allow. HOLD items (coss ui, Skiper UI) are blocked in `licence-policy.json`.
- **Primitive base.** The default is Base UI, matching shadcn's default. A Radix variant is needed only for legacy client codebases [S8].
- **One source per direction.** DESIGN.md is edited by hand; `tokens.tokens.json` and `theme.css` are regenerated in CI. `design.md diff` fails the build if a change adds lint errors [S35].
- **Gates in CI.**
  - `npx @google/design.md lint` on every DESIGN.md [S35].
  - `npx shadcn registry validate` [S7].
  - `npx impeccable detect` on built example pages [S43].
  - A licence check that rejects any file in `registry/` copied from an NR or HOLD source.
  - Each gate needs a planted-defect fixture so it has been seen to fail (for example, a page using Inter plus a purple gradient must turn the detector red).

### 5.3 Agent workflow (per client page or site)

1. **Bootstrap tools.** Run `npx shadcn init` (Base UI), `npx skills add shadcn/ui`, `npx shadcn mcp init --client claude` and `npx impeccable install` [S6, S5, S43]. Then add `@synthex` (GitHub registry) and the approved upstream namespaces to `components.json`.
2. **Read the brief.** Extract industry, audience, materials, tone and conversion goal. Write them to `PRODUCT.md`, using Impeccable's `init` convention [S43].
3. **Pick a direction deterministically.** Match the brief signals against `directions/index.json` and take the highest-scoring direction. On a tie, the agent writes both candidates with one-line reasons into the build log and picks the one whose `references/` best match the subject. It never falls back to a "default" or "neutral" direction, because that is where slop lives [S40, S44].
4. **Load the tokens.** Run `npx shadcn add @synthex/<direction>-theme`. This writes the `cssVars` into the project's CSS, so the tokens arrive through the same mechanism as components [S4].
5. **Read the direction's DESIGN.md in full,** then write the token plan and an ASCII wireframe for the page. Review them against the direction's Do's and Don'ts before writing code [S40].
6. **Compose from the allowlist.** Use `shadcn search` / `view` (or the MCP) to inspect each item before adding it [S3]. Add only items listed in `allowlist.json` and respect its per-page caps, for example at most one animated background and one text effect. Anything not on the allowlist needs a written justification and human review, mirroring v0's rule that unverified components are not used [S39].
7. **Build to the quality floor.** Meet rules 18–23 in section 4, with AU locale formatting for dates, numbers and currency [S42].
8. **Check.**
   - Run `npx impeccable detect src/` and fix every finding [S43].
   - Take screenshots at 390px and 1440px and critique them against DESIGN.md.
   - Record what was tried so the next pass differs [S40].
9. **Hand off.** Report the direction chosen and why, the items installed with their licence class, the detector output, and any remaining differences. Visual acceptance belongs to the human owner, not the agent.

### 5.4 Initial direction set (proposal, to be tested)

Start with four to six directions tied to Unite Group verticals rather than to aesthetic fashions, for example "tradecraft" (restoration and trades), "clinical-calm" (health and compliance) and "editorial-authority" (training and CARSI). Each needs reference captures before it is pre-approved. Whether these directions actually beat the current Synthex output is UNPROVEN until compared blind on real briefs.

## 6. Sources (all accessed 2026-10-23)

- S1 shadcn registry overview — https://ui.shadcn.com/docs/registry
- S2 shadcn registry getting started — https://ui.shadcn.com/docs/registry/getting-started
- S3 shadcn namespaces — https://ui.shadcn.com/docs/registry/namespace
- S4 shadcn registry-item.json — https://ui.shadcn.com/docs/registry/registry-item-json
- S5 shadcn MCP server — https://ui.shadcn.com/docs/mcp
- S6 shadcn skills — https://ui.shadcn.com/docs/skills
- S7 shadcn changelog (GitHub and private GitHub registries) — https://ui.shadcn.com/docs/changelog
- S8 shadcn: Base UI as the default (July 2026) — https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default
- S9 shadcn registry directory.json — https://raw.githubusercontent.com/shadcn-ui/ui/main/apps/v4/registry/directory.json
- S10 Magic UI installation — https://magicui.design/docs/installation
- S11 Magic UI LICENSE — https://raw.githubusercontent.com/magicuidesign/magicui/main/LICENSE.md
- S12 Magic UI MCP listing (third party) — https://lobehub.com/mcp/magicuidesign-mcp
- S13 Aceternity licence — https://ui.aceternity.com/licence
- S14 Aceternity components — https://ui.aceternity.com/components
- S15 React Bits README — https://github.com/DavidHDev/react-bits
- S16 React Bits LICENSE — https://raw.githubusercontent.com/DavidHDev/react-bits/main/LICENSE.md
- S17 21st MCP (Magic MCP) README — https://github.com/21st-dev/magic-mcp
- S18 Kibo README — https://github.com/haydenbleasel/kibo
- S19 Kibo UI docs — https://www.kibo-ui.com/docs
- S20 Kibo UI setup — https://www.kibo-ui.com/docs/setup
- S21 Motion Primitives README — https://github.com/ibelick/motion-primitives
- S22 Motion Primitives docs — https://motion-primitives.com/docs
- S23 Motion Primitives installation — https://motion-primitives.com/docs/installation
- S24 Cult UI docs — https://www.cult-ui.com/docs
- S25 Skiper UI site — https://skiper-ui.com
- S26 Skiper UI listing (third party) — https://tailkits.com/components/skiper-ui/
- S27 HyperUI README — https://github.com/markmead/hyperui
- S28 Animata README — https://github.com/codse/animata
- S29 Tailwind Plus licence (via search results; page behind login) — https://tailwindcss.com/plus/license
- S30 Base UI quick start — https://base-ui.com/react/overview/quick-start
- S31 coss ui docs — https://coss.com/ui/docs
- S32 coss monorepo LICENSE (AGPL-3.0) — https://github.com/cosscom/coss/blob/main/LICENSE
- S33 Figma MCP server — https://developers.figma.com/docs/figma-mcp-server/
- S34 Figma MCP tools and prompts — https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/
- S35 DESIGN.md README (CLI) — https://github.com/google-labs-code/design.md
- S36 DESIGN.md spec — https://github.com/google-labs-code/design.md/blob/main/docs/spec.md
- S37 DTCG Design Tokens Format 2025.10 — https://www.designtokens.org/tr/2025.10/format/
- S38 v0 design systems (legacy registry) — https://v0.app/docs/design-systems
- S39 v0 Design Systems 2.0 — https://v0.app/docs/design-systems-2
- S40 Anthropic frontend-design SKILL.md — https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- S41 Anthropic cookbook, prompting for frontend aesthetics — https://github.com/anthropics/claude-cookbooks/blob/main/coding/prompting_for_frontend_aesthetics.ipynb
- S42 Vercel web interface guidelines — https://github.com/vercel-labs/web-interface-guidelines
- S43 Impeccable README — https://github.com/pbakaus/impeccable
- S44 Capital and Compute, fixing AI slop tell by tell — https://capitalandcompute.net/blog/fix-ai-slop-design/
- S45 prg.sh, the purple gradient website — https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website
- S46 Stitch MCP to Claude Code (third party) — https://pasqualepillitteri.it/en/news/647/google-stitch-mcp-export-claude-code-design-to-code
- S47 GitHub REST API repository metadata (licence SPDX IDs, activity) — https://api.github.com/repos/{owner}/{repo}
