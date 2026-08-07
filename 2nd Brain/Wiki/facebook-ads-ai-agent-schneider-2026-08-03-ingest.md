---
type: wiki
source: "LIVE CLASS: Build a Facebook Ads AI Agent — Cody Schneider / Graphed (YouTube DbUzpz-_Yew, published 2026-07-30)"
integrated: 2026-08-08
tags: [facebook-ads, paid-media, agents, andromeda, data-warehouse, conversion-api, creative]
updated: 2026-08-08
---

# Facebook Ads AI Agent — Andromeda Creative Loop

Cody Schneider (Graphed; 15yr performance marketing) runs Facebook accounts via **Claude Code agents** that research pain points, generate static + UGC creative, bulk-upload through the **Marketing API**, kill losers, and scale winners — cutting CPL from ~$100 to ~$53 in four weeks on a financial-advisor campaign. Post-**Andromeda** (Meta's creative-ranking AI), **the ad is the targeting**: interest-based audiences are deprecated; diverse creative personas give the algorithm matching signal. Agent architecture only works with **warehouse for reads, API for writes**.

## Why Andromeda changes the playbook

| Old | New |
|---|---|
| Select interests (e.g. mountain biking) | Creative + landing page content = targeting signal |
| Few ad variants | Many persona/format variants at scale |
| Manual Media Buyer tweaks | Survival-of-the-fittest loop: test → trim → promote → remix |

Strategy: **prospect winning formats** → allocate budget to survivors → **remix winners** before fatigue → inject new DNA (competitor ad libraries, Viral AI trending TikTok/Reels formats) to avoid creative entropy collapse.

## Infrastructure stack

### Conversion tracking (foundation)

1. **Google Tag Manager** — single container; deploy all pixels; custom **dataLayer events** on target actions (signup, purchase, demo)
2. **Unified analytics** — Facebook Ads + GA/PostHog + CRM/CMS (Shopify/WordPress) into one truth layer for multi-touch reality (Facebook click → later organic return)
3. **Event depth ladder** — start upfunnel (signup) for volume; deepen to qualified actions as conversion count allows (~50+ events/week threshold); **max ~5 conversion events** — don't track everything
4. **Server-side Conversion API (CAPI)** — qualify leads in **seconds**, not sales-cycle weeks:
   - Enrich firmographics (SimilarWeb traffic, headcount, CRM used, Google review velocity, zip tier)
   - Agent scores 1–10; fire CAPI only above threshold (e.g. ≥6)
   - Train Meta on *quality* leads, not form spam

### Creative production

| Asset | Stack |
|---|---|
| **Research** | Reddit scrape via Perplexity (live demo) or **XAI API** at scale — use customer language verbatim |
| **Static ads** | Kai AI → Google Nano Banana; feed competitor **Facebook/Google ad library** screenshots + brand style guide |
| **UGC video** | HeyGen public UGC avatars + **ElevenLabs** voice (better than native); Seedance for premium remixes after winners found |
| **Scripts** | Claude generates hooks from mined pain points ("inconsistent page builders", "overwhelming themes") |

Cheaper models for testing; expensive models only on proven formats.

### Facebook Marketing API (not MCP for production)

- Create **developer app** (not public App Review) → **system user** → non-expiring token scoped to ad account + page + Instagram
- **Use API for:** upload creative, create/pause ads, move winners between campaigns
- **Never use API for:** analytics queries at scale — rate limits, TOS risk, hallucination on large payloads → **account ban risk**

**Data pipeline → warehouse → agent:**

```
FB Ads / GA / CRM ──Airbyte──► ClickHouse (or Snowflake)
                                    ▲
                              Agent reads (SQL)
                                    │
                              Agent writes ──► Marketing API only
```

Open-source path: Airbyte + ClickHouse. Postgres/Supabase fails at 100M-row ad analytics latency.

MCP/CLI exist but API direct is more complete and stable at volume.

## Campaign structure

**Testing campaign**

- Multiple ad sets optional
- **5 ads per ad set** competing for budget
- Meta often auto-concentrates spend on early winner

**Winners campaign**

- Surviving ads promoted; compete until **ad fatigue** (CPA rises)
- Remix winning concept → back to testing

Can use different conversion events (testing = signup, winners = demo/payment) — workable but same event across campaigns is simpler.

## Deployment & economics

- Build locally in Claude Code → deploy agent to **Railway** (or similar) on hourly/daily cadence
- DIY enterprise-ready: **4–6 weeks**; hacked MVP ~2 weeks; managed infra (Graphed) ~10 min setup
- **Budget heuristics:** ~$30/day local business for 2-week signal; ~$100/day national; spend velocity ∝ learning speed
- Small scale: skip full cloud agent; still wire API for upload/account mgmt — saves ~4h per batch vs Ads Manager UI

## Q&A distillates

- Closed-won HubSpot events **4 weeks late** — too slow for Meta learning; use real-time proxy scoring instead
- Map closed-won customer shape → score inbound leads against that shape
- Hyros-style attribution audits channel claims; this stack **owns execution + unified warehouse**, not just last-click reconciliation
- Visual verticals (med spa, cosmetic) suit UGC/static hybrid well

## Estate relevance

- **[[marketing-agency-blueprint-2026]]** — paid media pillar gains a **Creative Loop Agent** deliverable for B2B publisher clients; CPQL narrative aligns with server-side lead scoring pattern.
- **[[industry-association-vision-2026]]** — member-services: CAPI + review-velocity scoring fits SMB trades (plumbers, restorers) where Google review count signals business quality.
- **[[ccw]]** — if/when paid prospecting for dealers; Andromeda rewards many persona-specific creatives (restoration contractor vs facility manager vs insurer).
- **[[claude-marketing-full-course-mesarich-2026-07-08b-ingest]]** — Mesarich covers Clay/Blotato/Higgsfield in Cowork; Schneider covers **performance loop + warehouse discipline** in Code — merge into Synthex paid-media skill spec.
- **[[synthex]]** — agent deployment pattern (local build → cloud cron → warehouse-backed reads) mirrors marketing-orchestrator architecture; **never** query Marketing API for analytics in Convex actions.

## Related

- [[claude-marketing-full-course-mesarich-2026-07-08b-ingest]]
- [[marketing-agency-blueprint-2026]]
- [[marketing-brain-system]]
- [[local-seo-one-person-claude-nico-2026-08-03-ingest]]
- [[ccw]]
- [[industry-association-vision-2026]]
- [[synthex-seo-aeo-geo-master-generator-2026-05-18]]
