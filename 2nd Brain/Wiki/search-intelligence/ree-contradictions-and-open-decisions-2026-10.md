---
type: wiki
title: REE contradictions found and founder decisions pending (16/10/2026)
description: Contradictions discovered while researching Synthex/REE (vault vs code canon, pathway vs lane proposals, stale prices, NRPG/DR terms, invented Synthex update feed) and the founder decisions each one needs — entity, prices, pilots, legal spend, vendor trials, Phase-4 spike, prod row deletion, CleanExpo scope
updated: 2026-10-16
tags: [synthex, ree, decisions, contradictions, founder]
---

# Contradictions found and decisions pending

## Contradictions (state, 16/10/2026)

| # | Contradiction | Evidence | Resolution / owner |
|---|---|---|---|
| 1 | [[synthex]] wiki page said "1,000+ active users, 2.2x engagement boost, 87% time savings, sold to external clients"; Synthex's own README calls that legacy public-SaaS copy, and its governance canon says it's an internal tool | Synthex README + `docs/governance/CLAUDE.md` (reconstructed 15/06/2026) | Founder: confirm the canon. The figures are marked UNVERIFIED on the synthex page |
| 2 | [[pathway-to-2b-2026-2028]] says **NO AD SPEND, EVER**; Wave-2 lanes proposed a A$1,000 paid test (H2) | Pathway constraint 1 | H2 rewritten to owned channels only |
| 3 | Pathway counts Synthex at $40M ARR as "SaaS internal + external"; the 16/10 plan says managed service first | Pathway Pillar 1 vs Board 2 | Founder decision: managed service now, SaaS later? |
| 4 | June 2026 offer docs (UNI-2062) quote CARSI A$44/A$99 a month and RestoreAssist A$79/tech; live pages show **CARSI from A$20/course, A$795/year** and **RestoreAssist A$99/month for 50 reports** | Live pages fetched 16/10/2026 | Retire the June anchors (A1) |
| 5 | NRPG has three contractor price models: A$395–1,095/month tiers (code), A$1,495 + A$550/claim "no monthly fees" (live join page), workspace A$99/299/799 (code) | Synthex research lane W2 | Founder picks one (E4) |
| 6 | The Disaster Recovery homepage says contractors "bill you directly… we do not hold client funds" **and** "direct insurance billing" **and** "Guaranteed Fast Payment" | Live homepage, 16/10/2026 | Fix wording with the operator (A2); ACCC risk |
| 7 | Synthex Sentinel's built-in algorithm-update list was invented: 5 of 7 entries since mid-2025 didn't match Google's record, and nothing after March 2026 was listed | Google Search Status Dashboard vs `lib/sentinel/algorithm-feed.ts` | Fixed in REE Phase 1 (unmerged; release blocked on the CI mirror) |
| 8 | The portfolio registry lists a CCW-CRM URL that returns 404 DEPLOYMENT_NOT_FOUND | Lane W2 fetch | Update the registry (A3) |
| 9 | unite-group.in, /aiw and /pricing are login-walled; the AI Websites spec assumes a public /aiw demo | Live fetch | Public front door (A4) |
| 10 | A Zanet Design tip ("get mentions of your services and areas in reviews") breaches Google's Maps policy ("should not… request that specific content be included") | Google contribution policy | Adopt the diagnosis, not the tip ([[zanet-design-doctrine]]) |

## Founder decisions pending

1. **Selling entity and public brand** for the managed service; confirm Synthex stays internal.
2. **Canonical prices and terms** per product, including the NRPG model and DR's funds-flow wording.
3. **Pilot brands:** DR + CCW (Board recommendation). Is CleanExpo in scope?
4. **Price tests and margin floor:** diagnostic A$900; sprint light A$990 / full A$4,500; retainer ≥ about A$2,300; floor 60%.
5. **Legal review spend** (about A$1,500 estimated) for the guarantee, terms and claim register.
6. **Vendor trials:** call tracking (WildJar vs Jet) and one grid tool. Each is new cost.
7. **REE Phase 4 spike:** Vercel Workflow vs Inngest (new dependency and cost).
8. **Five invented Sentinel rows in production:** hide only (Phase 1) or delete (SQL in the REE spec §16).
9. **Phase 1 release path:** run the Synthex release gate on a machine with Docker; the cloud sandbox can't run the CI mirror's service containers.
10. **On camera?** For "document the build" (I3), consistent with the video-first rule.

Related: [[ree-commercial-plan-2026-10]] · [[ree-board-decisions-2026-10]]
