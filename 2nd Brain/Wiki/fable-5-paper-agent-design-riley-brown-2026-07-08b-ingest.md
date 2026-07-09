---
type: wiki
source: "Claude Fable 5 Just Changed Design Forever — Riley Brown (YouTube: https://www.youtube.com/watch?v=COh_cjrDOzc, pub 2026-07-07)"
integrated: 2026-07-08
tags: [fable-5, paper-design, mcp, figma-alternative, thumbnails, instagram-graphics, vercel]
updated: 2026-07-08
---

# Fable 5 + Paper — Agent-Native Design Canvas (MCP)

**Tier 3** — creator tutorial (Riley Brown). Distinct from the native Claude Design surface
([[claude-design-product-full-stack-productive-dude-2026-07-08b-ingest]]) and the BuilderOS `design.md`
skill: this is **Claude Code running Fable 5, controlling Paper** — an **agent-native version of Figma**
(paper.design, Mac/Windows desktop app) — over an **MCP server**.

## Thesis

"I don't open Paper anymore. Claude does." Fable 5 **writes designs to the Paper MCP server**, reads
the board context back, and renders onto a Figma-like canvas. Everything is **HTML-based** → fast and
high quality. The same board + chat session flows across thumbnails → Instagram graphics → decks →
deployed site.

## Setup (the connection)

Paper → **Using agents → Get started** exposes `paper.design/docs/mcp`. In Claude Desktop (or Codex /
Cursor / any agent tool), paste that link and tell the agent to set up the MCP server to control
Paper. Test: open a board, ask Claude which board is open + to draw a simple graphic; it names the
frame and draws → connection confirmed. **Use low effort** for trivial ops to save Fable tokens.

## Four workflows

- **YouTube thumbnails / any graphic.** Paper has **built-in image generation**. Select a reference
  thumbnail + a photo of yourself (shift-click multiple = reference images; **select the target
  aspect-ratio image FIRST**), prompt "replace the man with this guy, change text to X." To pull
  high-quality reference thumbnails from other creators, use Claude Code + a free **youtube-thumbnails
  skill** to scrape a channel's top-N thumbnails into a frame, then remix. Iterate to ~7 variants.
- **Instagram graphics with editable text.** Recreate an IG style (e.g. black-gradient-behind-text
  overlay) on your own photo. **Text is real editable text, not baked into the image** — you or the
  agent edit it directly. Each generated asset has a **copy-link** you paste to point the agent at an
  exact asset. **Cmd-Shift-R** replaces an image in a graphic with a copied one.
- **Presentations / landing pages (Fable high effort).** Draw a **frame** around reference images,
  name it ("photos of me"), and pass the **single frame link** instead of many asset links. Prompt a
  6-slide deck; a **scraper skill (Firecrawl API)** scrapes any site's styling (e.g. Perplexity brand)
  and applies it. You can **interrupt mid-build** to feed corrections (e.g. your real site URL).
- **Deploy to the internet.** "Create a landing page with the deck embedded, optimise web+mobile,
  **deploy to Vercel and send the link**." One prompt → live responsive site with the interactive deck.

## Key mechanics

- **Frame-link references** collapse many-asset context into one handle (name the frame, pass its link).
- **Per-asset copy-links** = deterministic "use exactly this asset" pointers for the agent.
- **HTML-native canvas** = editable text + fast high-quality renders (not flattened image text).
- **Skills carry capability:** youtube-thumbnails (scrape) + scraper/Firecrawl (style-transfer) are
  what let plain Claude Code do the design work.

## Why it matters to the estate

Paper is a **Figma-class canvas an agent drives via MCP** — a fulfilment surface where thumbnails, IG
graphics, decks, and deployed sites all come off one board through prompts. The **frame-link /
copy-link asset-pointer** convention is a clean pattern for giving any canvas-driving agent
deterministic references, and the **skill-carries-capability** point (scrape + Firecrawl style-transfer)
mirrors the estate's skills-as-capability model. Complements the design.md-in-code approach — Paper is
the visual-first counterpart to BuilderOS's spec-first one.

## Related

- [[claude-design-product-full-stack-productive-dude-2026-07-08b-ingest]]
- [[fable-5-design-system-builderos-2026-07-08-ingest]]
- [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]
- [[claude-skills-patterns-2026-06]]
- [[creator-radar]]
