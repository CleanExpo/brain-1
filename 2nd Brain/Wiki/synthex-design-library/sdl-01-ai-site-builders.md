---
type: wiki
updated: 2026-10-23
sources: 40
---
# SDL-01 — AI site builders: what they generate and how

Scope: 24 AI site builders and design agents, researched on 23/10/2026 from their own product pages, docs and changelogs. Each claim cites a page that was fetched. Claims that rest only on search-result snippets or third-party coverage are marked **UNVERIFIED**. The aim is to find techniques Synthex's Claude Code agents can copy when they build Next.js 16, React and Tailwind sites, not to rank the tools.

## 1) Summary — the most useful findings

1. **The leading tools put a design-system file before any page.** Stitch has DESIGN.md, Figma Make has `guidelines/Guidelines.md`, v0 has design-system skills (`SKILL.md` plus `v0.json`), Lovable has `system.md` plus generated rule files, and Magic Patterns has Rules. Synthex should do the same: one versioned design file per site, read before every generation. ([design.md repo](https://github.com/google-labs-code/design.md), [Figma guidelines](https://help.figma.com/hc/articles/43602393097239), [v0 DS 2.0](https://v0.app/docs/design-systems-2), [Lovable DS](https://docs.lovable.dev/features/design-systems))
2. **DESIGN.md is a ready-made, lintable format.** It holds YAML tokens (the binding values) and prose explaining the reasoning, in eight sections in a fixed order. A CLI runs 11 lint rules, including WCAG contrast, and exports to Tailwind or DTCG. It is open source (Apache 2.0, alpha), so Synthex can adopt it as is. ([repo](https://github.com/google-labs-code/design.md), [README](https://raw.githubusercontent.com/google-labs-code/design.md/main/README.md), [Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/))
3. **Choosing a direction is a separate step from building.** Lovable says visual language is "a foundation, not a polish layer". Its library suggests asking for three hero directions before building anything. Replit and Stitch both have a canvas where you explore variants before committing to code. ([Lovable prompting](https://docs.lovable.dev/prompting/prompting-one), [Lovable library](https://docs.lovable.dev/prompting/prompting-library), [Replit canvas](https://docs.replit.com/design/canvas.md))
4. **Reference images get checked against the build, not just used to start it.** v0 "compares the app with each frame as it builds" when it is given Figma frames, and Magic Patterns recommends starting from a screenshot. ([v0 Figma](https://v0.app/docs/figma), [Magic Patterns prompting](https://www.magicpatterns.com/docs/documentation/editor/how-to-prompt.md))
5. **Section-by-section generation is the consensus.** Lovable, Figma Make, Magic Patterns and v0 all say to prompt one component or section at a time and review it before moving on. ([Lovable](https://docs.lovable.dev/prompting/prompting-one), [Figma blog](https://www.figma.com/blog/8-ways-to-build-with-figma-make/), [v0 prompting](https://v0.app/docs/text-prompting))
6. **The default stack is the default look.** v0's default chats use Next.js, shadcn/ui and Tailwind, and v0 warns that customising base shadcn primitives can produce unexpected output because it "is trained on their defaults". Synthex uses the same stack, so it inherits the same pull towards generic output unless tokens override it. ([v0 DS 2.0](https://v0.app/docs/design-systems-2), [v0 legacy DS](https://v0.app/docs/design-systems))
7. **Anthropic's own frontend-design skill lists the current "AI tells".** Banning the purple gradient is no longer enough. The skill also flags cream with terracotta, near-black with acid green, mono micro-labels, the big-number hero and identical rounded cards. ([frontend-design SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md))
8. **Mass-market builders steer style through a few named personalities.** Squarespace has seven brand personalities, and Lovable has about 20 named style directions, each with keywords. The keyword vocabulary is worth copying. The look-alike templates it tends to produce are not. ([Lovable library](https://docs.lovable.dev/prompting/prompting-library); Squarespace claim **UNVERIFIED**, third-party reviews only)

## 2) Per-tool table

| Tool | What it outputs | Stack | Design approach | Prompt/docs guide |
|---|---|---|---|---|
| v0 (Vercel) | Apps and components; agent with Design Mode | Next.js, shadcn/ui, Tailwind by default | Design-system skill (`SKILL.md`, `v0.json`, starter app). Figma frames used as references during the build. Legacy approach: shadcn registry with `tokens.css` | [text-prompting](https://v0.app/docs/text-prompting), [design-systems-2](https://v0.app/docs/design-systems-2), [instructions](https://v0.app/docs/instructions) |
| Lovable | Full-stack web apps | React with Lovable's built-in backend. shadcn/Radix/Tailwind is **UNVERIFIED** (third-party sources only) | Style keywords saved to project Knowledge. Enterprise design systems are themselves Lovable projects, with `system.md`, components copied to `src/design-system/<slug>/` | [prompting-one](https://docs.lovable.dev/prompting/prompting-one), [prompt library](https://docs.lovable.dev/prompting/prompting-library), [design systems](https://docs.lovable.dev/features/design-systems) |
| Bolt.new | Full-stack apps; about 46 templates | Not stated on the pages fetched | Imports Stitch designs together with their DESIGN.md. Visual Edits batch changes made by clicking elements | [Stitch integration](https://bolt.new/blog/bolt-stitch-integration), [templates](https://bolt.new/resources/templates) |
| Replit Agent | Web and mobile apps, dashboards | Not named | Design Canvas: frames, markup that the agent reads, and "Explore" branches before Build | [Agent](https://docs.replit.com/replitai/agent), [Canvas](https://docs.replit.com/design/canvas.md) |
| Framer AI | Pages, sections, CMS, code components, all hosted on Framer | Framer canvas; no code export (**UNVERIFIED**, third-party review) | Agent edits with @-mentions of styles and assets, plus `/component` and `/cms` skills. Framer MCP for Claude Code. Wireframer produces neutral layouts that you style later (**UNVERIFIED**, search snippet only; its lesson page returned 404) | [framer.com/ai](https://www.framer.com/ai/) |
| Webflow AI | Multi-page site plus design system | Webflow and Flowkit CSS (**UNVERIFIED**, page fetch failed) | Generates variables and components first (**UNVERIFIED**) | webflow.com/ai-site-builder (fetch failed) |
| Wix Harmony | Pages, sections, images, commerce | Wix platform | Aria agent plus manual editing; global styles; "Always on-brand" | [wix.com/harmony](https://www.wix.com/harmony) |
| Squarespace Blueprint | Templated site | Squarespace | Pick one of seven personalities, which drives curated palettes and font pairs (**UNVERIFIED**) | No primary page fetched |
| Relume | Sitemap, then wireframes, then a full marketing site | Exports to Webflow (Client-First), Figma, or React with Tailwind and shadcn | Assembles the site from more than 1,000 pre-built components; Relume MCP | [relume.ai](https://www.relume.ai/) |
| Durable | 30-second business site | Proprietary | Industry templates (six categories); brand builder and image studio | [durable.com](https://durable.com/) |
| 10Web | Full site | WordPress backend | Prompt, link or file, then a plan you confirm, then the build | [10web.io](https://10web.io/ai-website-builder/) |
| Hostinger | Full site | Hostinger builder | Manual mode (single prompt plus template) or Agentic mode | [hostinger.com](https://www.hostinger.com/ai-website-builder) |
| Readdy | Full site with integrations | Supabase, Stripe and others; front end not named | Text, screenshot, Figma frame, URL or template; more than 500 templates | [readdy.ai](https://readdy.ai/) |
| Same.new | Clones a site from a URL (**UNVERIFIED**) | Not established | Fetch failed with HTTP 429 | — |
| Aura.build | Landing pages | HTML, Tailwind and vanilla JS, plus Figma export (**UNVERIFIED**) | More than 1,700 templates, @-references to templates, screenshot to HTML (**UNVERIFIED**) | Homepage fetch empty |
| Figma Make | Prototypes and web apps | Model is Claude Sonnet 4, per Figma's blog | `guidelines/` folder of many short files; paste frames or library components in as references | [guidelines](https://help.figma.com/hc/articles/43602393097239), [8 ways](https://www.figma.com/blog/8-ways-to-build-with-figma-make/) |
| Google Stitch | UI screens and prototypes on an infinite canvas | Exports to Bolt and coding agents | Starts from "vibe" (intent and feeling); DESIGN.md; agent manager for parallel directions (**UNVERIFIED** in part; docs are rendered by JavaScript) | [DESIGN.md spec](https://github.com/google-labs-code/design.md), [Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/) |
| Claude Design (Anthropic) | Designs, prototypes, slides, one-pagers | Handoff bundle to Claude Code | Reads your codebase and design files to build a team design system, then applies it automatically. Includes a web-capture tool | [Anthropic news](https://www.anthropic.com/news/claude-design-anthropic-labs) |
| Paper.design | HTML/CSS canvas | Web standards; MCP | Agents read and write the canvas and sync tokens with the repo; real content; "anti-slop" workflow; shaders | [paper.design](https://paper.design/) |
| Magic Patterns | Front-end prototypes | Not named; integration skill ports output to your codebase | Design system (colours, typography, icons, components) plus Rules and Skills; `/Polish` skill | [how to prompt](https://www.magicpatterns.com/docs/documentation/editor/how-to-prompt.md), [design systems](https://www.magicpatterns.com/docs/documentation/design-systems/overview.md) |
| Uizard | Multi-screen prototypes and themes | Uizard | Generates themes; a brand kit matches your system | [autodesigner](https://uizard.io/autodesigner/) |
| Builder.io Visual Copilot | Figma to code | React, Vue, Svelte, Angular, Qwik and more; Tailwind or CSS Modules | Custom component mapping to your library | [figma-to-code](https://www.builder.io/figma-to-code) |
| Unicorn Studio | WebGL scenes to embed | About 50 KB gzipped runtime; WebGL2 | More than 75 configurable effects; layered canvas; Unicorn Agent | [docs](https://www.unicorn.studio/docs) |
| Dora AI | 3D and animated sites (**UNVERIFIED**) | — | Domain did not resolve (ENOTFOUND) on 23/10/2026, so it may be defunct | — |

Showcase trend signal: Bolt's template gallery leans towards editorial and studio names (Kern Studio, Noir Agency, Meridian Journal, Gridline Journal, Fashion Editorial "Vestige") alongside local trades (HVAC, Plumber, Landscaping) ([Bolt templates](https://bolt.new/resources/templates)). Framer's marketplace listing gives names only and does not show style ([Framer templates](https://www.framer.com/marketplace/templates/)). Visual trends could not be verified from screenshots in this pass.

## 3) Techniques to adopt

1. **Write the design file first and keep it in the repo.** Before any component exists, create `DESIGN.md` at the project root. Put YAML tokens (`colors`, `typography`, `rounded`, `spacing`, `components`) in the front matter, followed by prose sections in the canonical order: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts. Treat the tokens as binding and the prose as intent. ([design.md](https://github.com/google-labs-code/design.md))
2. **Lint and diff the design file like code.** After every edit, run `npx @google/design.md lint DESIGN.md` and fix every error, including broken references, missing primary and contrast-ratio. Run `diff` against the previous version to catch regressions, and `export --format css-tailwind` to generate the Tailwind v4 `@theme` tokens, so the design file is the single source of the CSS. ([design.md](https://github.com/google-labs-code/design.md)) Check the exact command syntax against `spec`/`--help` before scripting it (**UNVERIFIED** flag spelling).
3. **Give each colour token a stated purpose.** Name what each colour is for ("deep ink for headlines", "clay drives interaction") rather than listing hex values alone. Google's stated benefit is that agents learn a colour's purpose "instead of guessing intent". ([Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/), [README example](https://raw.githubusercontent.com/google-labs-code/design.md/main/README.md))
4. **Split the guidance into short routed files.** Keep one entry file that names the system and points to `foundations/colour.md`, `foundations/type.md`, `components/<name>.md` and `setup.md`. Write rules as short imperatives with allowed values and forbidden alternatives, and include a correct and an incorrect example. Use decision trees to choose tokens, and mark "must read first" rules. ([Figma guidelines](https://help.figma.com/hc/articles/43602393097239))
5. **Agree three directions before building.** For every new site, write three distinct art directions for the hero, each with a palette, a type pairing, a layout idea and one memorable element. Pick one, or have Phill pick, then lock it into DESIGN.md. ([Lovable library](https://docs.lovable.dev/prompting/prompting-library), [Replit canvas](https://docs.replit.com/design/canvas.md))
6. **Use a fixed style vocabulary in briefs.** Describe direction with concrete descriptors such as "bold, saturated", "editorial: magazine grid, pull quotes, drop caps" or "brutalist: raw type, oversized CTAs", never "modern" or "clean". Allow the tone to vary by section on purpose. ([Lovable prompting](https://docs.lovable.dev/prompting/prompting-one), [Lovable library](https://docs.lovable.dev/prompting/prompting-library))
7. **Generate one section at a time, then review it.** Build the hero, then the proof section, then features, and so on. Review each section before starting the next. Every change request must say what to change, where, and what to leave untouched. ([Lovable](https://docs.lovable.dev/prompting/prompting-one), [Figma blog](https://www.figma.com/blog/8-ways-to-build-with-figma-make/))
8. **Use real copy from the first draft.** Never use lorem ipsum. Real text exposes layout faults early, and Paper's workflow is built on real content and data. ([Lovable](https://docs.lovable.dev/prompting/prompting-one), [Paper](https://paper.design/))
9. **Make the reference image a test, not just a starting point.** When a reference screenshot or Figma frame exists, render the build at the same viewport and compare the two after each section, the way v0 compares its build against each frame. Record the differences that remain. ([v0 Figma](https://v0.app/docs/figma))
10. **Extract the design system from what already exists.** For client sites, first derive tokens and components from the client's codebase, current site or brand assets, as Claude Design, Magic Patterns (GitHub, npm, Figma, website) and Stitch do. Do this before inventing anything new. ([Claude Design](https://www.anthropic.com/news/claude-design-anthropic-labs), [Magic Patterns DS](https://www.magicpatterns.com/docs/documentation/design-systems/overview.md))
11. **Save the approved setup as a starter.** Once a direction is approved, save a starter app (providers, fonts, global CSS, themed primitives) and start every later page from it, so the setup is never repeated. ([v0 DS 2.0](https://v0.app/docs/design-systems-2))
12. **Re-theme shadcn primitives through tokens only.** Keep shadcn variable names and change values in the token CSS. Load distinctive fonts through `next/font` mapped to `--font-sans`, `--font-serif` and `--font-mono`. Do not rewrite primitive internals, which pulls generation off its trained path. ([v0 legacy DS](https://v0.app/docs/design-systems))
13. **Ship loading, empty and error states with every section.** Add them for each data-bearing section, and add responsive hover and focus states. ([v0 prompting](https://v0.app/docs/text-prompting), [Lovable library](https://docs.lovable.dev/prompting/prompting-library))
14. **Plan a page, confirm it, then build.** Produce a sitemap and section outline (Relume, 10Web), show it, then generate. This catches structural genericness before any styling is spent on it. ([Relume](https://www.relume.ai/), [10Web](https://10web.io/ai-website-builder/))
15. **Run a dedicated polish and review pass.** End each page with a separate pass for spacing, alignment and hierarchy (Magic Patterns `/Polish`), then an audit for contrast, alt text, typos and inconsistent styles, matching Framer's agent review list. ([Magic Patterns](https://www.magicpatterns.com/docs/documentation/editor/how-to-prompt.md), [Framer AI](https://www.framer.com/ai/))
16. **Keep heavy visuals as isolated embeds.** Where a hero needs WebGL motion, embed one scene from a small runtime (Unicorn Studio is about 50 KB gzipped and needs WebGL2) with a static fallback, rather than hand-rolling effects across the page. ([Unicorn docs](https://www.unicorn.studio/docs))

## 4) What makes their output look generic

- **Untouched defaults.** Default shadcn, Tailwind and Next.js produce the v0 and Lovable look. v0 says its output is tuned to shadcn defaults. ([v0 legacy DS](https://v0.app/docs/design-systems))
- **Template assembly.** Relume (more than 1,000 components), Aura (more than 1,700 templates, **UNVERIFIED**), Readdy (more than 500) and Hostinger (140 to 400+) all assemble sites from shared libraries, so different sites converge on the same sections. ([Relume](https://www.relume.ai/), [Readdy](https://readdy.ai/), [Hostinger](https://www.hostinger.com/ai-website-builder))
- **Personality presets.** Picking one of a few personalities gives a handful of palette and font pairs shared by thousands of sites (Squarespace, **UNVERIFIED**). Industry templates do the same (Durable). ([Durable](https://durable.com/))
- **Vague style asks.** "Make it cleaner" or "colourful" produces averages. Magic Patterns warns against broad style requests specifically. ([Magic Patterns](https://www.magicpatterns.com/docs/documentation/editor/how-to-prompt.md))
- **Second-order AI tells,** per Anthropic's skill ([frontend-design](https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md)):
  - Purple gradients are replaced by cream with a terracotta accent, near-black with acid green or vermilion, or tinted near-blacks.
  - A big number, small label and gradient accent used as the default hero.
  - Identical rounded cards with uniform radius and shadow.
  - The same soft grey shadow under every element.
  - Fade-and-slide on every section and a hover effect on every card.
  - Mono type for small labels, middle-dot meta strings, and arrows appended to links.
  - One accented headline word and all-caps eyebrow labels.
  - Hairline-rule "broadsheet" layouts.
  - Decorative gradient washes.
- **Banning without replacing.** Banning one default tends to surface the next one, so a ban list needs a positive, brief-derived direction alongside it (**UNVERIFIED**, third-party commentary in search results; consistent with the skill's own two-pass token-plan step).
- **No subject-specific hook.** Anthropic's skill says to open the hero with the most characteristic element of the subject's world and to let one element be memorable. Builders that skip the brief cannot do this.

## 5) Sources (all accessed 23/10/2026)

Fetched with content:
1. https://docs.lovable.dev/prompting/prompting-one
2. https://docs.lovable.dev/prompting/prompting-library
3. https://docs.lovable.dev/features/design-systems
4. https://v0.app/docs
5. https://v0.app/docs/text-prompting
6. https://v0.app/docs/llms.txt
7. https://v0.app/docs/design-systems-2
8. https://v0.app/docs/design-systems
9. https://v0.app/docs/instructions
10. https://v0.app/docs/figma
11. https://bolt.new/blog
12. https://bolt.new/blog/tag/design
13. https://bolt.new/blog/bolt-stitch-integration
14. https://bolt.new/resources/templates
15. https://github.com/google-labs-code/design.md
16. https://raw.githubusercontent.com/google-labs-code/design.md/main/README.md
17. https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/
18. https://www.anthropic.com/news/claude-design-anthropic-labs
19. https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md
20. https://help.figma.com/hc/articles/43602393097239
21. https://help.figma.com/hc/en-us/articles/33665861260823
22. https://www.figma.com/blog/8-ways-to-build-with-figma-make/
23. https://www.relume.ai/
24. https://www.framer.com/ai/
25. https://www.framer.com/marketplace/templates/
26. https://paper.design/
27. https://www.magicpatterns.com/docs
28. https://www.magicpatterns.com/docs/documentation/editor/how-to-prompt.md
29. https://www.magicpatterns.com/docs/documentation/design-systems/overview.md
30. https://readdy.ai/
31. https://docs.replit.com/replitai/agent
32. https://docs.replit.com/design/canvas.md
33. https://www.builder.io/figma-to-code
34. https://www.unicorn.studio/docs
35. https://uizard.io/autodesigner/
36. https://durable.com/
37. https://10web.io/ai-website-builder/
38. https://www.hostinger.com/ai-website-builder
39. https://www.wix.com/harmony
40. https://www.shadcn.io/design/lovable (third-party directory of DESIGN.md files for brands)

Attempted, no usable content (claims built on these are UNVERIFIED): stitch.withgoogle.com/docs and the /docs/learn/prompting and /docs/design-md/overview pages (JavaScript-rendered, title only); webflow.com/ai-site-builder and webflow.com/blog/ai-site-builder (header overflow); www.aura.build and designcode.io (title only); same.new (HTTP 429); www.dora.run (domain not found); framer.com academy and dictionary pages (404); builder.io visual-copilot docs (404); unicorn.studio homepage (title only).

Search-result coverage only (secondary, not fetched): Wix Harmony press coverage, Squarespace Blueprint reviews, Webflow AI reviews, Stitch "vibe design" March 2026 coverage, Aura listings, Framer Wireframer coverage.
