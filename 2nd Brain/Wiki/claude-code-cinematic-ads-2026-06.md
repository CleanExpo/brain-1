---
type: wiki
updated: 2026-06-30
tier: tier-3
tags: [source-ingest, ingested-2026-06-30]
---

# Claude Code: URL-to-Cinematic-Ad Pipeline (June 2026)

A reusable pattern for a brand-video Claude Code skill (URL → cinematic SaaS ad). Relevant to [[brand-video]] and RestoreAssist/Synthex/CCW promo reels.

## Claude Code Makes Cinematic AI Ads From Any Website

**Source:** `Sources/Completed/Claude Code Makes Cinematic AI Ads From Any Website.md` — tier-3 — ingested 2026-06-30

**Relevance:** Direct template for a brand-video/SaaS-ad Claude Code skill — a URL-to-cinematic-ad pipeline pattern Pi-CEO could adopt for RestoreAssist/Synthex/CCW UI-driven promo reels, plus the practical MCP-as-connector and GPT-over-Nano-Banana text-preservation tips.

### Summary
A YouTube build walkthrough by Duncan Rogoff (Learn Claude Code / Claude Code Club) showing how to construct a reusable Claude Code skill called "SaaS Ad Studio" that turns any SaaS website URL into a cinematic AI ad featuring the real UI — solving the problem that prior product-ad workflows assumed a physical, hand-held product. The pipeline uses the Higgsfield MCP server (sponsor) connected to Claude Code as a custom connector, plus a downloaded Higgsfield motion-graphics skill and a CRM example PDF containing a "master prompt" for a 60-second locked-frame UI reveal. The skill takes a product URL (with optional login creds, aspect ratio, duration, brand colors), extracts brand DNA (full-page screenshot, colors, fonts, key stats), proposes 3 concepts, builds a storyboard/shot list with hero frames, then animates, scores, and assembles a final video. The demo runs a 15-second 16:9 test on the Claude Code Club site, iterating the storyboard from 5 to ~8 shots and improving transitions through conversational art-direction. Notable technical aside: the presenter instructs Claude to use the GPT image model instead of Nano Banana Pro because it preserves on-screen text better.

### Key facts
- Skill built live and named 'SaaS Ad Studio', invoked via /SAS slash command in Claude Code desktop (requires app restart after creation)
- Uses Higgsfield MCP server connected as a custom connector via a URL from higgsfield.ai (MCP & CLI menu); grants image/video/audio generation from inside Claude Code
- Source assets: Higgsfield CRM example PDF with a 'master prompt' for a 60-second locked-frame UI reveal, plus a free downloadable Higgsfield motion-graphics (mograph) skill
- UGC portions of the master prompt were deliberately cut; focus kept on the 60-second locked-frame UI reveal
- Presenter overrides default image model from Nano Banana Pro to GPT image model for better on-screen text preservation
- Demo render: 15-second, 16:9 aspect ratio test ad for cloudcodeclub.ai to save credits
- Storyboard refined from ~5 shots to ~8 shots, fast-paced, fewer consecutive screen captures, abstract/laptop shots added, polished transitions over hard cuts
- Pipeline steps: product URL -> brand DNA extraction -> concept (hook+problem) -> shot list + hero frames -> animate -> music -> assemble -> final delivery
- Sound design default chosen: music + on-screen text (vs music + AI voiceover)
- Claude Code Club community access advertised at $9 via skool.com/claudecodeclub
- Published 2026-06-30; YouTube video id ZwgUSt72hw0

### Entities
Duncan Rogoff, Learn Claude Code, Claude Code Club, Claude Code, Higgsfield, Higgsfield MCP, Higgsfield CRM, Nano Banana Pro, GPT image model, Skool, Sea Dance / seadance (video model)
