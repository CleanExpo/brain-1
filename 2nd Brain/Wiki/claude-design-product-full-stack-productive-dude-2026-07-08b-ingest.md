---
type: wiki
source: "Claude Design FULL Tutorial: Beginner to Pro — Productive Dude (YouTube: https://www.youtube.com/watch?v=CJ4ndXv3CkY, pub 2026-07-07)"
integrated: 2026-07-08
tags: [claude-design, opus-4-8, design-system, higgsfield, netlify, claude-code, marketing-stack]
updated: 2026-07-08
---

# Claude Design — Native Product Surface, End-to-End Marketing Stack

**Tier 3** — creator tutorial (Productive Dude / AI Foundations). Distinct from the Fable-5 +
BuilderOS `design.md` skill ([[fable-5-design-system-builderos-2026-07-08-ingest]]) and the Paper
agent-canvas ([[fable-5-paper-agent-design-riley-brown-2026-07-08b-ingest]]): this covers **Claude
Design itself** — Anthropic's own design surface running on **Opus 4.8**, from web or the Claude
Desktop app.

## Thesis

Every Claude Design project starts from a **design system**, then generates from four templates —
**website, animation, slides, document** — all pointed by that one system. One fictional company
("Apex Roofing") gets a full marketing stack (branded site + video ad + pitch deck + signable
contract), then everything is consolidated into a Claude Code repo and deployed live. The design
system is "the standard that points the rest of your assets in a certain direction."

## The design-system build

1. **Name + blurb** (elevator pitch) give the system its identity. Optionally seed with a GitHub
   repo, local code folder, or a **Figma file** for context; or just drag in fonts/logos/assets.
2. **Logo** via Higgsfield **Recraft V4.1 in vector mode** → real **SVG** (scales billboard-to-tshirt,
   recolour + rename without Photoshop; you can fix a wrong generated name because it's an SVG).
3. **Fonts + palette** sourced in a separate **Claude Chat with Sonnet 4.6 (medium effort)** — ask for
   4 Google-font heading/body pairings and 4 palettes; paste the winners into "any other notes"
   (incl. logo treatment instructions).
4. **Brand-guide prompt** (when end-use is unknown): ask for web components, motion-graphic ideas,
   logo variations, colour ramps/neutrals + semantic status colours, cards/forms/elevation — but
   **not** an actual site. Generates in ~5 min on **Opus 4.8 high**. Output is a living, editable doc;
   set **Published**, optionally mark **default** design system.

## The four templates (worked example)

- **Website:** one big prompt → hero + quote form, services, location, second form, nav with
  dropdown popover + per-service subpages. Claude **asks clarifying questions** before building.
  **Tweaks** panel wires live controls (form position, headline variants, brand toggle
  subtle/balanced/bold). Image placeholders come with **per-image prompts + aspect ratios**; generate
  in Higgsfield **Seedream 4.5**, drag back in, "insert by number."
- **Animation (ad studio):** generates a dashboard of Meta/Instagram video + static ad formats with
  tweaks (dimensions, accent, copy, animation speed) + SVG intros/outros. Scene images (Higgsfield) →
  **Kling 3.0** image-to-video → drag clips in → Claude stitches a **15-sec Reels ad** with
  transitions, big text, logo outro. Write **better scene prompts in Claude Chat** (problem→resolution
  narrative) rather than asking Claude Design directly.
- **Slides:** pitch deck (e.g. shingle-colour gallery) with image-placeholder prompts, brand-neutral.
- **Document:** signable contract/proposal with editable name + line-item slots, light branding.

## Consolidate → deploy (the reusable move)

**Share → Send to Claude Code** on each artifact (design system, site, ad generator, deck, contract)
pastes a prompt into a Claude Code session. Claude Code builds a **consolidated repo**: website +
tools subdir (decks/ads/docs) + a **Claude skills directory** (document generator, deck creator, video
ad creator, lead qualifier) + CLAUDE.md + Netlify config. Then **one prompt deploys to Netlify** via
the Netlify connector/CLI; **admin sign-in wired to env variables** (admin username/password set in
Netlify project config, "contains secret values"); test lead submitted end-to-end and received in the
admin panel. Claude Design = fast prototype; Claude Code = durable codebase you keep iterating.

## Why it matters to the estate

The **design-system-first → four-templates → send-to-Claude-Code → one-prompt-deploy** flow is a
complete, low-skill agency-fulfilment pipeline: a whole client marketing stack (site + ad + deck +
contract + internal skills repo) from one branded system. The **"Share → Send to Claude Code"** bridge
that converts a Claude Design prototype into a real repo with generated Claude **skills** is the
load-bearing pattern — it's how a visual prototype becomes an iterable, deployable product. Composes
with the Higgsfield asset stack already catalogued and the Netlify/env-var admin-gate deploy step.

## Related

- [[fable-5-design-system-builderos-2026-07-08-ingest]]
- [[fable-5-paper-agent-design-riley-brown-2026-07-08b-ingest]]
- [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]
- [[design-system-approach]]
- [[claude-code-cinematic-ads-2026-06]]
