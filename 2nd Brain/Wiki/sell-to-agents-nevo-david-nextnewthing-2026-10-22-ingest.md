---
type: wiki
source: "How to sell to AI Agents — The Next New Thing (YouTube vgoziEwGeoU, published 2026-03-11, 17:28)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Nevo David"
tags: [catalogue, ai-services, next-new-thing, agent-native, cli, social-scheduling, churn, open-source]
service_ideas:
  - {name: "Agent-operable CLI + skill wrapper over an existing API", category: "agents-ops", how_they_sell: "Nevo had Claude turn the Postiz public API into a CLI and skill so agents (OpenClaw etc.) can post with short commands and fewer tokens", unite_group_fit: "Synthex internal tooling: expose our own scan/publish functions as short CLI commands plus a skill so agents can run them; not a client-facing offer"}
  - {name: "Automation-fed social posting (scheduler connected to Zapier/agents)", category: "content", how_they_sell: "Claimed: users who post via automation keep posting, so churn drops versus manual posting", unite_group_fit: "Synthex content service: wire client posting to automated pipelines so output continues without the client acting"}
  - {name: "Agent-native UGC video generation CLI (Agent Media)", category: "video", how_they_sell: "Guest's friend's new startup; CLI with login and generate-video commands, no API", unite_group_fit: "low (and any generated video must follow our real-images-only rule)"}
tools: ["Postiz", "Postiz CLI (npm)", "Zapier", "MCP", "OpenClaw", "Claude", "Claude Cowork", "Perplexity Computer", "Vercel Agent Browser", "Playwright", "Agent Media", "Veo 3", "TikTok"]
updated: 2026-10-22
---
# How to sell to AI agents (Nevo David, Postiz)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=vgoziEwGeoU |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Nevo David, creator of Postiz, an open-source social media scheduler (as stated) |
| Published | 11/03/2026 |
| Length | 17:28 |
| Evidence tier | Tier 3 creator content. Episode is presented by Zapier (sponsor). Guest is promoting his own product (Postiz link with a UTM tag) and a friend's startup he markets. All revenue figures are self-reported, shown on his own screen. |

## What the video actually is
- A short founder interview: Nevo walks through his MRR chart and attributes growth spurts to riding each AI trend (MCP, automation platforms, then OpenClaw agents).
- The core argument is that agents prefer a CLI over raw API calls because commands are shorter, use fewer tokens and are easier to retry.
- Light on method detail; it is mostly a story plus a screen-share of the Postiz CLI skill file.

## Playbook / method as taught
1. 00:18 Enter a crowded category (social scheduling) and find a differentiator; for him it was being fully open source, which he says earned attention on X.
2. 01:42 Be first to ship an integration for each new hype wave (he added MCP early so users could schedule posts by chatting to ChatGPT/Claude).
3. 02:42 Connect to automation platforms (Zapier) because automated posting is consistent, which he says reduces cancellations.
4. 04:03 Treat agent tools (OpenClaw, Claude Cowork, Perplexity Computer) as a behaviour shift, not a single product.
5. 05:06 Build a CLI, publish it to npm, and ship a skill on the Claude skills hub describing short commands (list integrations, upload, create post) and error-handling hints.
6. 09:18 Have Claude generate the CLI from the public API docs rather than hand-writing it; simplify rather than just wrapping docs as a skill.
7. 13:03 Rationale: the CLI is a proxy to the API; the agent avoids rebuilding long JSON payloads, which he says reduces context rot and produces better content.
8. 15:08 He copied the pattern from Vercel's Agent Browser (a CLI over headless Playwright).

## Offers, pricing and numbers claimed
- Starting MRR around US$350 in September (year not stated) — claimed by Nevo David, from his revenue chart.
- Plateau, then growth to about US$17K–20K MRR after automation integrations — claimed by Nevo David.
- US$45K MRR at recording, expecting US$50K within about a week — claimed by Nevo David (17:06).
- Automation users post as often as every 15 minutes, and automation lowers churn — claimed by Nevo David; no churn figure given.
- A third-party user's OpenClaw agent "Larry" got large TikTok slideshow views via Postiz — described by Nevo David; view counts unclear in transcript.
- TikTok slideshows get favoured by the algorithm — claimed by Nevo David, unverified.

## Tools, repos and links named
- Zapier (sponsor): https://zapier.com/
- Postiz: https://postiz.com/?utm_source=l_nevo
- Nevo David LinkedIn: https://www.linkedin.com/in/nevo-david/
- The Next New Thing community: https://thenextnewthing.ai/
- Named without links: Postiz CLI (npm package), Postiz agent skill on Claude skills hub, OpenClaw, Claude Cowork, Perplexity Computer, Vercel Agent Browser, Playwright, Agent Media, Veo 3, MCP.

## What to reuse for Unite-Group
- **Website-redesign intake:** low direct relevance. Our suggestion: offer clients an MCP/agent-friendly endpoint (e.g. a booking or quote action) as a later upsell once agent traffic matters; not proven by this video.
- **Site scan / brand persona:** our suggestion — if Synthex's scanner and persona extractor are exposed as short CLI commands with a skill file, our own agents can run intake end-to-end with fewer tokens and cleaner retries. This is the main transferable pattern.
- **Initial review / flashcards / build:** no direct content.
- **AEO/SEO:** our suggestion — "agent-readable" documentation (concise markdown, short commands) is the same idea as making client sites legible to AI assistants.
- **Content:** the churn insight (automated posting keeps going when humans stall) supports selling ongoing automated social posting after a redesign, as claimed by the guest.
- **Sales:** "be first on each hype wave" is a distribution tactic for a software product, less relevant to a services agency.

## Cautions
- Revenue numbers are self-reported on screen; no third-party verification.
- Sponsored episode (Zapier) and the guest is promoting Postiz and a friend's startup.
- He mentions running Claude with permission prompts skipped; do not copy that into Synthex, which keeps permission gates.
- TikTok algorithm claims are anecdotal.
- Any AI UGC video of a presenter talking to camera would conflict with our real-images-only rule and may raise AU consumer-law issues if presented as a real customer testimonial.

Single quote: "build startups with a CLI are going to win big" — Nevo David, 12:00

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]]
