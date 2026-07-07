---
type: wiki
source: "Claude Fable 5 Built a $10K Website in Minutes — Zubair Trabzada | AI Workshop (YouTube: https://www.youtube.com/watch?v=m-f56P_L660, pub 2026-07-03)"
integrated: 2026-07-08
tags: [fable-5, web-design, 3d-scroll, higgsfield-mcp, mcp, portfolio-sites]
updated: 2026-07-08
---

# Fable 5 — One-Prompt Cinematic 3D Scroll Websites (Higgsfield MCP)

**Tier 3** — creator tutorial. Distilled method for having Fable 5 one-shot award-winning-style
cinematic 3D scroll-effect landing pages by giving it a video/image generation MCP to reach for.

## Thesis

The "3D scroll" effect isn't 3D geometry — it's a **generated video decomposed into frames** (plus
still images), scrubbed on scroll. Fable 5 supplies the knowledge/expertise and reaches out to an
attached image/video MCP to render assets, then stitches them into a cinematic scroll site. The
whole thing is producible from a single prompt if the MCP is connected.

## The mechanics

- **MCP used:** Higgsfield (custom remote MCP connector added in Claude Code via the connectors
  panel → add custom connector → paste Higgsfield remote MCP URL → authenticate; requires a funded
  Higgsfield account since it calls paid models). Toggle it **on** in the connectors list before
  prompting so Fable references it.
- **Render models behind the MCP:** Seedance/"Cance 2.0" (video, 4K frame quality — important so the
  scroll frames hold up), plus Nano Banana Pro / GPT image for stills. Kling or others substitutable.
- **Prompt shape:** "Build me an award-winning cinematic 3D scroll website for [fictional brand +
  premise]… generate everything with [video model] on the Higgsfield MCP" + scene-by-scene visual
  brief. Fable detects the MCP, generates images/clips, and serves the site on localhost. ffmpeg is
  used to assemble/segment frames.

## Worked examples (all one-prompt, fictional brands)

- **Orum & Nor** — Swiss luxury watch brand, cinematic 3D scroll.
- **Abyssal** — deep-sea submarine-expedition company; scroll walks descending ocean depth zones
  with per-frame visuals ("at 200m, 99% of sunlight is gone", bioluminescent creatures, product-spec
  panels pulled from the prompt: 8 seats, $250K, depart March 2027).
- **Personal portfolio** — from a single uploaded selfie + "study award-site-of-the-year style,
  huge bold typography, cinematic scroll"; generated all imagery/video itself.

## Practical notes

- Fable 5 free in Claude/Claude Code plans **until July 7**, then usage-based. Recommended effort:
  **extra / max** for these visual builds (author's preference; costs more tokens).
- Costs real money because the MCP calls paid render models — the trade vs one-shotting is doing it
  in one tool instead of wiring 3–4 tools by hand.
- Fable is "really good at editing an existing website" — iterate back-and-forth to tweak.
- Inspiration sourcing: browse Awwwards-style galleries, hand a reference site URL to clone the vibe.
- Deployment: ask Fable to publish the localhost build to a custom domain.

## Why it matters to the estate

A concrete, repeatable pattern for **agency-grade landing-page fulfilment** (portfolio/product/
e-commerce sites) that plugs directly into the video-agency and marketing skills — "everyone needs a
portfolio site" is a sellable service. The load-bearing insight for our own builds: **the scroll-3D
look is generated-video-as-frames**, and the quality ceiling is set by the render model's frame
resolution, not by Fable. Complements the DESIGN.md-driven approach in
[[design-system-approach]] and the BuilderOS design-system workflow in
[[fable-5-design-system-builderos-2026-07-08-ingest]].

## Related

- [[design-system-approach]]
- [[fable-5-design-system-builderos-2026-07-08-ingest]]
- [[fable-5-one-prompt-builds-puru-2026-07-08-ingest]]
- [[nexus-design-system]]
