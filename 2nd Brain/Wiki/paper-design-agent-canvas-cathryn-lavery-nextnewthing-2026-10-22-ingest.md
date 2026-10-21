---
type: wiki
source: "Meet the Figma Killer (Testing It Live with a Design Expert) — The Next New Thing (YouTube iCte1U7MKCk, published 2026-07-08, 24:14)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Cathryn Lavery (designer, founder of BestSelf)"
tags: [catalogue, ai-services, next-new-thing, design, paper-design, mcp, claude-code, mobbin, thumbnails, decks]
service_ideas:
  - {name: "Agent-driven design on an editable canvas (Paper + Claude Code via MCP)", category: "design", how_they_sell: "Agent pulls references and assets into a canvas, drafts designs, and the human then nudges pixels directly instead of re-prompting", unite_group_fit: "Strong: Synthex could draft redesign mock-ups and style flashcards on an editable canvas, then hand-tweak before client review (our suggestion)"}
  - {name: "Reference-board generation (top competitor thumbnails / Mobbin patterns side by side)", category: "design", how_they_sell: "Agent fetches the best examples (e.g. 12 top thumbnails, six best pricing pages) and lays them out together for comparison", unite_group_fit: "Strong: produces the raw material for style flashcards and the initial review (our suggestion)"}
  - {name: "Brand-matched sponsor/pitch deck to deployed landing page", category: "website", how_they_sell: "One rambling voice prompt yields a six-slide deck in a named brand's style, then a web/mobile page deployed to Vercel", unite_group_fit: "Medium: quick one-page microsites or proposal decks for SME clients (our suggestion)"}
  - {name: "Bulk AI ad variants", category: "content", how_they_sell: "Shown as a creator making about a hundred ads in a day", unite_group_fit: "Low as shown: both host and guest judged the ads poor; volume without good prompts is not value"}
tools: ["Paper (paper.design)", "Paper MCP server", "Claude Code", "Claude desktop app", "Fable 5", "Claude Design", "Claude artifacts", "Codex", "Cursor", "VS Code", "Ghostty", "cmux", "Mobbin MCP", "vidIQ", "Wispr Flow", "Vercel", "Cloudflare", "Zapier (sponsor)"]
updated: 2026-10-22
---
# Meet the *Figma killer*: Paper tested live with designer Cathryn Lavery

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=iCte1U7MKCk |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Cathryn Lavery, designer and founder of BestSelf (bestself.co, per description) |
| Published | 08/07/2026 |
| Length | 24:14 |
| Evidence tier | Tier 3 creator content. Presented by Zapier (sponsor, per description). A reaction video: most demos are other creators' clips (Riley Brown, The Design Project, Nick Sarafa), plus one live test by the host. Guest is not selling Paper; host says he paid for it himself. |

## What the video actually is
- A reaction-and-test episode on Paper, a desktop design canvas that coding agents can control through an MCP server.
- Shows clips of others making thumbnails, a deck, a landing page, ads and a UI-reference board.
- Ends with a live head-to-head on one prompt: Paper versus Claude Design.
- Verdict is mixed: Paper's output looked better, Claude Design was much faster and already paid for.

## Playbook / method as taught
1. **Install the desktop app (02:15).** Paper must run locally; no web version for agent control, per the host.
2. **Connect the MCP (03:18).** Paste Paper's MCP doc link into Claude Code (or Codex/Cursor) and ask it to set up the server.
3. **Test cheaply (05:04).** Ask the agent which board is open and to draw one simple graphic, on a low-effort setting to save tokens.
4. **Pull references in (05:42–07:06).** Ask the agent to fetch a creator's 12 best-performing thumbnails into a frame (via a scraper skill, vidIQ or the browser).
5. **Edit inside the canvas (07:39–08:06).** Drop in your own photo, then use Paper's built-in AI to remix a chosen reference; about seven variants returned.
6. **Deck from a messy voice prompt (09:27–12:09).** Put your photos in one frame, dictate the brief including *look like Perplexity*, and the agent matches colours/fonts; add your website mid-run to fix facts.
7. **Deck to website (12:36).** Ask for a web/mobile landing page embedding the deck and deploy to Vercel in one prompt.
8. **UI inspiration side by side (15:27).** Use the Mobbin MCP to find patterns for a specific UI problem, then place them in Paper for comparison.
9. **Head-to-head test (18:27–23:24).** Same prompt in Paper and Claude Design; score and compare speed, look and editability.

## Offers, pricing and numbers claimed
- Paper costs about US$20/month — claimed by Andrew Warner, who is unsure (*I think*) (23:20).
- Paper took roughly 40 minutes for three slides — claimed by Cathryn Lavery (22:19).
- Paper output scored 8/10 by Andrew Warner and 7.2/10 by Cathryn Lavery (20:17).
- About a hundred ads made in a day by another creator — claimed by Andrew Warner from a clip (14:11).
- No service pricing or revenue numbers discussed.

## Tools, repos and links named
- Paper: https://paper.design/ (description). Paper MCP server.
- Agents: Claude Code, Claude desktop app, Fable 5, Codex, Cursor; terminals VS Code, Ghostty, cmux.
- Comparison: Claude Design, Claude artifacts.
- Other: Mobbin MCP, vidIQ, Wispr Flow (voice to text), Vercel, Cloudflare, Zapier (sponsor).
- Description links: Riley Brown's video https://www.youtube.com/watch?v=COh_cjrDOzc ; The Design Project's video https://www.youtube.com/watch?v=2UhH5ZQtiGA ; Nick Sarafa's video https://www.youtube.com/watch?v=j3EH4OAtHA4 ; BestSelf https://bestself.co/ ; host resources thenextnewthing.ai/Resources ; https://zapier.com/

## What to reuse for Unite-Group
- **Site scan / brand persona:** the *match this brand's style* step (09:27) shows agents can lift colours and fonts from a named reference; the same pull from the client's current site seeds the persona (our suggestion).
- **Initial review:** a side-by-side reference board (client's site next to the best examples in their category, via Mobbin MCP) makes the review concrete (our suggestion, from 15:27 and 17:15).
- **Flashcards:** generate several style variants on an editable canvas, as Paper's seven thumbnail options do (08:06); each variant becomes a flashcard the client ticks (our suggestion).
- **Build:** use the agent for the first draft, then hand-adjust on canvas; Cathryn says agent designs are rarely right first time and she prefers tweaking pixels to re-prompting (17:42).
- **Process:** a reusable brand/design skill could close the quality gap with the faster tool, per Cathryn (22:30); Synthex already has design skills and a Mobbin pattern skill to apply here (our suggestion).
- **Sales:** a branded proposal deck plus microsite produced in-session could be a strong sales demo (our suggestion).
- Quote: "I think paper is much better design." — Cathryn Lavery (21:19).

## Cautions
- *Figma killer* is title hype; neither speaker said they would replace their current tools, and the guest preferred Claude Design for this task.
- Clips are edited and fast-forwarded; the host notes real runs take much longer (07:06), and the live Paper test was slow.
- The live deck pulled wrong facts about the host (an old project), so research steps need checking.
- Scraping other creators' thumbnails or brand styles is for reference only; copying them into client work risks copyright and trade-mark issues in Australia (our suggestion).
- Paper's built-in AI image remixing conflicts with Synthex's real-images-only rule for client output; use it only for layout exploration, with real photos in final work (our suggestion).
- Pricing figure is the host's recollection.

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]]
