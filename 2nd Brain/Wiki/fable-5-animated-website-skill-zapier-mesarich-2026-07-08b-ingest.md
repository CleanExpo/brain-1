---
type: wiki
source: "Claude Fable 5 Builds $15,000+ Animated Websites (in minutes) — Brock Mesarich / AI for Non Techies (YouTube: https://www.youtube.com/watch?v=OnUjckeLuhQ, pub 2026-07-06)"
integrated: 2026-07-08
tags: [fable-5, higgsfield-mcp, animated-websites, claude-skill, zapier-mcp, vercel-mcp, productization]
updated: 2026-07-08
---

# Fable 5 — Animated-Website Skill + Zapier/Vercel MCP Bridges

**Tier 3** — creator tutorial. Companion to
[[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]] (same Higgsfield-MCP + frames-on-
scroll technique — not re-derived here). This page captures the two angles that page doesn't: a
**packaged, distributable Claude skill** that encodes the whole workflow, and using generic **MCP
bridges** (Zapier, Vercel) to extend Claude past its native connector list.

## The distinct angle: ship the workflow as a reusable skill

Rather than re-prompting the technique each time, the workflow is frozen into an uploadable Claude
skill ("animated website"). What the skill encodes:

- Ingest a generated video → **analyse it, extract and optimise specific frames, convert frames to
  images** → so the site renders one still-frame per scroll position (not an embedded `<video>`).
  This is the mechanic behind the "3D scroll" look.
- A **fixed design system** baked into the skill so every output looks consistent — the operator
  supplies assets + a one-line prompt, the skill supplies the taste and structure.
- Install path: Claude desktop → customize → **Skills → Add skill → Upload a skill** → drop the
  `.zip` **without unzipping** (Claude needs the zip format to register it).

Takeaway for the estate: a repeatable visual-build workflow is more valuable as a *versioned skill
artifact* than as a copy-pasted prompt — matches our own skill-library check-out model.

## Generic MCP bridges (extend Claude past the connector browser)

- **Zapier MCP** — when an app isn't in Claude's "browse connectors" list, add the Zapier remote
  MCP server; it fronts **9,000+ apps** (Beehiiv, Skool, etc.). Set up once via a paste-in prompt,
  then attach individual app tool-sets to the server. General-purpose escape hatch for any missing
  integration.
- **Higgsfield MCP** — custom connector (add connector → custom, *not* browse) → paste remote URL →
  authenticate (funded account). Set **always approve** so Fable can render without per-call prompts.
  Behind it, Claude+Higgsfield **auto-select the render model** (it chose Seed Dance 2.0 / "SeaArt
  2.0" for video), and Higgsfield **auto-rewrites vague prompts** into good ones — so operator
  prompts can be deliberately loose.
- **Vercel MCP** — publish the localhost build live to a URL / custom domain from inside Claude.

## Practical notes

- Requires **Fable/Stable 5 toggled on**; author ran **effort "high"** (called ultra "overboard").
- Surface choice: **Claude Code** gave finer control / better outputs than **Claude Co-work**, though
  both run the same pipeline.
- End-to-end build ≈ **15 min of actual Fable work** for a one-shot site; ~**30 min** including setup.
- Framing: these are pitched as **$10–15K client/agency deliverables** built in minutes — a sellable
  service, not just a demo.

## Why it matters to the estate

Two reusable levers independent of the specific website use-case: (1) **freeze a proven multi-tool
workflow into an uploadable skill with an embedded design system** so juniors/agents reproduce it
one-shot; (2) **Zapier MCP as a universal integration backstop** for any tool Claude lacks a native
connector for. Both plug into the video-agency + marketing skills and the [[skills-library-architecture]]
check-out model.

## Related

- [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]
- [[fable-5-25-websites-get-out-of-the-way-saraev-2026-07-08b-ingest]]
- [[fable-5-design-system-builderos-2026-07-08-ingest]]
- [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]]
