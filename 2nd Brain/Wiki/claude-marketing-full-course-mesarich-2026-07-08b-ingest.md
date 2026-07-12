---
type: wiki
source: "Master Claude for Marketing in 72 Minutes (FULL COURSE) — Brock Mesarich / AI for Non Techies (YouTube _8TUhqsgyXk, 2026-07-07)"
integrated: 2026-07-08
tags: [marketing, claude-cowork, skills, mcp, curriculum, lead-gen, seo, content-repurposing]
updated: 2026-07-08
---

# Master Claude for Marketing — Full Curriculum

End-to-end, non-technical curriculum for running an entire marketing department inside **Claude
Cowork**. Thesis: Claude is the brain (CLAUDE.md + memory + skills), MCP connectors are the tools,
and skills-stacked-into-orchestrators turn one input into a full multi-channel output. This page
captures the **framework and build order**, not the timestamped walkthrough.

## The workspace foundation

- **Cowork mode** (Claude desktop) works inside real folders on disk it can read/edit/create —
  distinct from chat mode. Create a `Claude Marketing/` workspace, "always allow" changes.
- Two SSOT files, kept short (re-read on every message): **CLAUDE.md** (who you are, brand,
  interaction rules) and **memory.md** (durable facts: offers, results, decisions, key people).
  A setup prompt interviews you and scaffolds the folder tree (content / social / emails / leads /
  assets).

## The skill ladder (the core method)

1. **Four voice skills** — email, blog, newsletter, LinkedIn. The email skill is auto-built by
   scraping your last ~20–35 *sent* Gmail messages (via Gmail connector) to capture greeting/tone/
   sign-off. Others learn from pasted reference examples. Hard rule baked in: *draft only, never
   send/modify/delete*. Trigger with `/skill-name`; edit via "edit with Claude"; save to workspace.
2. **Content-repurposing orchestrator** — a parent skill that takes **one input** (a YouTube URL)
   and fans out to blog + newsletter + LinkedIn in your voice by calling the four child skills. The
   recurring pattern: build hyperspecific skills, then package them into higher-level orchestrators.
3. **Visual skills** (via Higgsfield MCP, shipped as a plugin zip): explainer infographic, product
   infographic (scrapes a product URL, builds Amazon/IG-ready specs), and **product-to-ad UGC video**
   (picks/generates a UGC actor matched to target audience, writes a 30s script, one-shots a short-
   form ad). Nano Banana Pro for images; Seedance for video.

## Connector map (tool → job)

| Connector | Job |
|---|---|
| Gmail | Scrape sent mail for voice; draft outreach in-voice |
| Firecrawl (MCP) | Scrape YouTube/IG/X/web (Claude can't scrape socials natively) |
| Higgsfield (MCP) | Generate images + UGC video without leaving Claude |
| Clay (MCP) | Lead database — 150 sources, waterfall enrichment, verified emails/phones/firmographics |
| Supabase (MCP) | Store scraped/structured data behind live dashboards |
| Zapier (MCP) | Universal adapter to 9,000+ apps with no native Claude connector (e.g. Beehiiv, Skool) |
| Blotato (MCP) | Schedule/post to 9 social platforms (image posts sometimes need Claude Code, not Cowork, due to sandbox upload limits) |
| Semrush (MCP) | Keyword/gap/competitor SEO data |

## Two higher-leverage plays

- **Live-artifact dashboards** — a mini-app inside Claude fed by a scheduled task (e.g. 7am daily) →
  Firecrawl scrapes competitor content → Supabase stores it → artifact renders a tracker with outlier
  scores + an editable idea board. Reusable for any tracked data (own channel stats, blogs, products).
- **AI-SEO / GEO** — framed as one of the biggest current opportunities: ranking inside ChatGPT/
  Claude/Gemini answers, not just Google. Semrush MCP returns keyword targets, current rankings,
  copy-paste title-tag fixes, the questions your audience asks, competitor gaps, and true search
  competitors.

## Why it matters to the estate

This is the consumer/creator-facing version of what our stack does at depth: the skill-stacking-
into-orchestrators pattern equals our sub-skill dispatch (marketing-orchestrator, remotion). The
CLAUDE.md/memory brevity discipline and "draft-only" hard rule align with our conventions and
brand-guardian. Connector list is a useful competitor benchmark — Clay (lead enrichment) and
Blotato (scheduling) are gaps vs our own DataForSEO/Semrush + YouTube-API paths. AI-SEO framing
reinforces our [[geo-optimization]] investment.

## Related

- [[content-automation-blotato-higgsfield-zubair-2026-07-08b-ingest]]
- [[marketing-brain-system]]
- [[claude-skills-patterns-2026-06]]
- [[semrush-api]]
- [[geo-optimization]]
- [[building-great-agent-skills]]
