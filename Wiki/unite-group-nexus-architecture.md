---
type: wiki
updated: 2026-05-20
---

# Unite-Group Nexus — Product Architecture Blueprint

Engineering brief. Source of truth for all Nexus build work.

## What It Is
Client-facing CRM and autonomous agency platform. Two sectors:
- **Empire Sector** — Phill's 6 portfolio businesses ([[synthex]], RA, DR, NRPG, [[carsi]], [[ccw]])
- **Client Sector** — Paying retainer clients ([[ccw]]-CRM first, then future vetted association members)

Done means: thoroughly tested, no bloat, no false positives, client can pay for it.

## Wave 3 Update – 20 May 2026 (Forward-Thinking Layer)
**New Direction:** Nexus is now building the progressive intelligence layer.

- Progressive semantic search across wiki, Linear, client interactions, meeting corpus, and evidence
- Continuous improvement engine with $2B-pathway tagging and suggested actions
- All results must be cited and verifiable
- Weekly Monday 9am review cron live inside the platform
- Sandbox-first + human ratification on any schema or suggestion change

See full implementation plan: [[nexus-wave-3-progressive-search-plan]]

This layer directly strengthens the proprietary data moat for the 30 June 2028 $2B exit.

## Sitemap

```
/empire/                    Command Center (Phill only)
  /empire/businesses/[slug] Deep-dive per business
  /empire/agents/           Full agent pipeline
  /empire/clients/          Client sector management
  /empire/financial/        MRR, Stripe, Xero
  /empire/linear/           All Linear tickets
  /empire/search/           Progressive semantic search (Wave 3)
  /empire/improvements/     Continuous improvement engine (Wave 3)

/client/                    Client portal (paying clients only)
  /client/seo/              Rankings + movements
  /client/social/           Content pipeline
  /client/reports/          Monthly PDFs
  /client/billing/          Stripe portal embed

/onboarding/                Self-serve signup flow (narrowed – only vetted clients)
```

## Core Data Model

**businesses** — 6 portfolio companies  
**clients** — paying external clients  
**client_portals** — 1:1 portal config per client  
**subscriptions** — Stripe mirror  
**health_snapshots** — time-series from Pi-CEO (now with pgvector embeddings)  
**agent_actions** — every Margot→Board→PM→Orchestrator event (with embeddings)  
**tickets** — Linear mirror  
**financial_records** — Stripe + Xero  
**content_pipeline** — [[synthex]] output per client  
**profiles** — Supabase auth + role ([[founder]] | client)  
**search_index** — Wave 3 semantic layer (pgvector)

## Revenue Model (updated 2026-05-10)
The Starter/Growth/Pro monthly retainer plans were removed 2026-05-10 — that product is no longer sold. Two real revenue streams now:

1. **Bespoke SaaS contracts.** [[ccw]] pays A$2,750/mo (A$33k/yr ARR) on a 12-month paper SaaS contract signed 2026-05-03. Custom price per client; not tier-shaped.
2. **ANZ Industry Association memberships** — three annual tiers via [[industry-association-vision-2026]], launching Q3 2026:
   - Base — A$299/yr — directory + newsletter + report
   - Professional — A$799/yr — + [[carsi]] training, equipment pricing
   - Master — A$2,499/yr — + conference, awards, advocacy

Plus event tickets, [[carsi]] training fees, [[ccw]] equipment commissions later.

## Wave 3 Technical Guardrails
- All schema changes go through sandbox wizard first
- Every search result must be fully cited
- Improvement suggestions require human ratification
- Runtime wrapper (t4) enforcement across all routes
- Zero data exposure or consent breaches

## Competitor Intel: HighLevel (gohighlevel.com) — ingested 2026-05-12

The dominant white-label agency CRM. Nexus competes directly on the agency-platform vector plus the new intelligence layer.

**Where they’re vulnerable / where Nexus wins:**
1. **Generic voice** — Nexus is vertical-native + agent swarm
2. **No real agent layer** — HighLevel automates; Nexus thinks and acts
3. **Resale-on-rented-land** — Nexus offers bespoke ownership
4. **Wave 3 intelligence moat** — Progressive semantic search + continuous improvement engine creates compounding IP that is extremely hard to copy

## Action Items
- PM-Core owns end-to-end Ship Chain for Wave 3
- Engineers (Builder tier) own pgvector, ingest, and query performance
- Designers own voice tone and suggestion card visuals
- All work stays inside CleanExpo/Unite-Group repo

Cross-refs: [[nexus-wave-3-progressive-search-plan]] · [[marketing-agency-blueprint-2026]] · [[unite-hub-vision]] · [[aip-architecture]] · [[swot-saas-cluster-2026]]