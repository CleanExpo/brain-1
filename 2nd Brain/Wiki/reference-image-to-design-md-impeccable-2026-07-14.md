---
type: wiki
created: 2026-07-14
---

# Reference Image → DESIGN.md → Impeccable — the "Pimp My Vault" theming workflow

Source: Eric Michaud (Easy Machine AI), "Obsidian Customization Is Getting Out of Hand", 2026-07-14 — raw transcript in `Sources/Completed/`. Ingested the same day the [[impeccable]] skill (pbakaus/impeccable v3.9.1, 23 sub-commands, 46 anti-pattern rules) was installed into the estate skills library.

## The workflow (product-agnostic — works for vaults, plugins, apps, sites)

1. **Find one visual reference.** Any source: a photo, a game UI, Google Stitch generations, GetDesign.MD downloads, Pinterest, or ChatGPT/Grok image gen ("here's my idea + screenshots of my product — mock it up"). One strong image beats a mood board.
2. **Mock up against the real product.** Feed the reference image PLUS screenshots of the actual product to an image model; iterate cheap on stills (light/dark variants, style A/B on a canvas) BEFORE touching code. Same economics as our storyboard-before-video rule in [[artlist-mastery]].
3. **Distill the winner into DESIGN.md.** One prompt to a code agent: "create <name>.design.md from this reference — this is the ONLY asset you may add" (explicit no-implementation constraint stops the agent racing ahead). DESIGN.md is the Google-Stitch-format theming contract any agent can consume for consistent output.
4. **Build with `/impeccable craft`.** Unlike a ChatGPT mockup (just an image), craft respects the product's real structure/tokens/boundaries, so what it shows is what will actually build. Scope to the target surface; require light+dark; no commit until visually approved.
5. **Extend to every surface.** Apply the same DESIGN.md across the app shell (for Obsidian: tabs, sidebars, ribbons, markdown) so it reads as one product, not a themed island.
6. **Refine with the toolkit:** `/impeccable audit` (readability, contrast, overlap), `/impeccable polish` (best-practice pass); mouse-over/gradient micro-interactions as explicit follow-up prompts.

## Operator lessons from the run

- **Model laddering:** heavy model for the overarching plan/drafting, lighter model for iterative edits — a 20-minute edit dropped to ~2-4 min with no quality loss on scoped tweaks.
- **Constrain asset output** ("the only asset added is the .md") or agents assume the goal and keep building.
- **A/B on a canvas** before approving; pick for contrast/juxtaposition, not polish.

## Estate reconciliation (IMPORTANT — convention clash)

- The estate already runs a **4-layer per-brand system**: `{brand}.design.md` (visual) + `.motion.md` + `.scene.md` + `BrandConfig.ts` (runtime) in `Synthex/packages/brand-config` — per [[feedback_design_md_boundary]] this remains the **brand SSOT**. Impeccable's root `DESIGN.md` is a **per-project/theming artifact derived FROM those tokens**, never a competing source of truth.
- Routing precedence for UI builds is unchanged: **Mobbin first** (founder directive 2026-07-13, [[mobbin-ui-patterns]]) → then impeccable's craft/audit/polish flows.
- `design-audit` (built on an older 24-rule impeccable) is superseded by the installed v3.9.1 (46 rules) — deprecation candidate, flagged in the skills-library audit.

## Estate applications

- Obsidian 2nd-Brain vault theming (this workflow verbatim).
- Per-brand dashboard/plugin skins: derive project DESIGN.md from `{brand}.design.md` tokens, then impeccable craft.
- Tools cited by the source for inspiration sourcing: Google Stitch, GetDesign.MD, image-gen mockups — complements, not replacements, for the Mobbin library.
