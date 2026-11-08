---
type: outcome
status: retained-evidence-packet
project: dr-nrpg
cluster: organic-growth-service-area-authority
created: 2026-08-25
updated: 2026-08-25
owner: Margot
confidence: 0.98
external_use: prohibited-until-gates-pass
marker: UG-OG-20260825-DRNRPG-NAV-SEO-REVERIFY-V1
supersedes: UG-OG-20260813-DRNRPG-DOMAIN-COVERAGE-V1
---

# DR-NRPG nav+seo+next15 fix — live verification tick

**Unique receipt marker:** `UG-OG-20260825-DRNRPG-NAV-SEO-REVERIFY-V1`

## Verified decision

DR-NRPG's nav/seo/next15 route restructure from commit `e51497e` (2026-08-25T00:19:30Z) has materially changed the route family and resolved several of the blockers identified in the prior packet (`UG-OG-20260813-DRNRPG-DOMAIN-COVERAGE-V1`). The new route structure is now live and functional, but the core commercial blockers (domain split and verified contractor coverage) remain unresolved. The bounded improvement target is to verify whether the improved route structure creates a viable contractor onboarding funnel and prepare a draft-only canonical-domain decision packet.

## One project and one gap

- **Project:** DR-NRPG service-area authority, contractor onboarding and legitimate backlinks.
- **Commercial gap:** The nav/seo/next15 route restructure has improved discoverability and SEO hygiene, but the verified contractor coverage gate (postcode 4000 returns zero contractors) remains the binding constraint. Users who discover and navigate to the DR-NRPG service pages and contractor directory will encounter an empty funnel — the improved navigation does not convert to verified coverage.

## Rotation rationale

| Priority | Project | Prior-24h packet? | Blocker changed? | Action |
|---|---|---|---|---|
| 1 | CCW-CRM | Yes (`UG-OG-20260824-CCW-PROOF-REVERIFY-V1`) | No — still `ProbeTimeout`, HTTP 503 | **Skipped** |
| 2 | Synthex SEO/AEO/GEO | Yes (`UG-OG-20260825-SYNTHEX-BRAND-AGNOSTIC-SEO-V1`) | No — brand-config integration gap unchanged | **Skipped** |
| 3 | RestoreAssist | Yes (`UG-OG-20260825-RA-HEALTH-ATTRIBUTION-NO-DELTA-V1`) | No — attribution chain gap unchanged | **Skipped** |
| 4 | **DR-NRPG** | No (prior packet `UG-OG-20260813-DRNRPG-DOMAIN-COVERAGE-V1`, 12 days old) | **Yes** — new commit `e51497e` (2026-08-25) fixing nav+seo+next15 | **Selected** |
| 5 | CARSI | No (prior packet 2026-08-14) | No — industrial course copy blocker unchanged | Skipped |
| 6 | Unite-Group platform narrative | No | No | Skipped |

## New runtime evidence — observed 25/08/2026

| Evidence | Observation | Status / confidence |
|---|---|---|
| `CleanExpo/DR-NRPG` `origin/main` | New upstream commit `e51497e4eed437c8df3ea3317eb24af14562813c` (2026-08-25T00:19:30Z) — "fix(nav+seo+next15): dead nav links, real 404s, async params migration (#256)" | Internal repository, 0.99 |
| Commit message highlights | - Fixed 13 dead header links<br>- Services: `/services/fire-damage` → `/services/fire-smoke-damage`, `/services/mould` → `/services/mould-remediation`, `/services/emergency` → removed<br>- Locations: city pages live at `/[city]`, not `/locations/[city]`<br>- Added `/locations` index page listing all 25 cities grouped by state<br>- Removed sectors dropdown (no app/sectors directory)<br>- `/sign-in` → `/login`, `/claim` → `/claim/step-1`<br>- Fixed SEO: return real 404s instead of soft 404s | Internal primary, 0.99 |
| GitHub Actions | Security - Scan & Audit workflow succeeded for commit `e51497e` (run 32801502921) | First-party runtime receipt, 0.99 |
| `https://www.nrpg.business/locations/qld/brisbane` | HTTP 200, title "Emergency Disaster Recovery Brisbane, QLD | 24/7 Response | NRPG | Disaster Recovery Australia", canonical: `https://www.nrpg.business/locations/qld/brisbane`, contains "Emergency Disaster Recovery Brisbane" 6×, "not found" 1×, "404" 1× | Live first-party, 0.97 |
| `https://www.nrpg.business/brisbane` | HTTP 200, title "Disaster Recovery Brisbane, QLD | Emergency Restoration | NRPG | Disaster Recovery Australia", canonical: `https://www.nrpg.business/brisbane`, contains "not found" 1× | Live first-party, 0.97 |
| `https://www.nrpg.business/locations` | HTTP 200, title "Service Areas | Disaster Recovery Australia | Disaster Recovery Australia", lists 25 cities grouped by state (brisbane, sydney, melbourne, adelaide, perth, hobart, gold, darwin, canberra, cairns) | Live first-party, 0.98 |
| `https://www.nrpg.business/services/fire-smoke-damage` | HTTP 200, title "Fire & Smoke Damage Restoration | NRPG Australia | Disaster Recovery Australia" | Live first-party, 0.98 |
| `https://www.nrpg.business/services/mould-remediation` | HTTP 200, title "Mould Remediation Services | NRPG Australia | Disaster Recovery Australia" | Live first-party, 0.98 |
| `https://www.nrpg.business/services/fire-damage` | HTTP 404 (real 404) | Live first-party, 0.98 |
| `https://www.nrpg.business/services/mould` | HTTP 404 (real 404) | Live first-party, 0.98 |
| `https://www.nrpg.business/services/emergency` | HTTP 404 (real 404) | Live first-party, 0.98 |
| `https://www.nrpg.business/services` | HTTP 200, title "Disaster Recovery Services | NRPG Australia | Disaster Recovery Australia" | Live first-party, 0.98 |
| `https://www.nrpg.business/contractors/directory` | HTTP 200, title "Find a Certified Contractor | Disaster Recovery Australia" | Live first-party, 0.98 |
| `https://www.nrpg.business/contractors/join` | HTTP 200, title "Join NRPG Network - Certified Disaster Recovery Contractors | Australia" | Live first-party, 0.98 |
| `https://www.nrpg.business/sign-in` | HTTP 404 (real 404) | Live first-party, 0.98 |
| `https://www.nrpg.business/login` | HTTP 200 | Live first-party, 0.98 |
| `https://www.nrpg.business/claim` | HTTP 404 (real 404) | Live first-party, 0.98 |
| `https://www.nrpg.business/claim/step-1` | HTTP 200 | Live first-party, 0.98 |
| `https://www.nrpg.business/sectors` | HTTP 404 | Live first-party, 0.98 |
| `https://www.nrpg.business/api/public/contractors/search?postcode=4000&limit=1` | HTTP 200, `total: 0`, empty contractors array | Live first-party, 0.99 |
| `https://www.nrpg.business/api/public/contractors/search?postcode=4011&limit=1` | HTTP 200, `total: 0`, empty contractors array | Live first-party, 0.99 |
| `https://www.nrpg.business/api/public/contractors/search?limit=1` | HTTP 200, `total: 0`, empty contractors array | Live first-party, 0.99 |
| Sitemap | 2,372 URLs rooted at `www.nrpg.business`, includes `/locations/qld/brisbane`, `/locations/nsw/sydney`, `/locations/vic/melbourne`, `/services/water-damage-restoration/brisbane`, etc. | Live first-party, 0.99 |
| `/locations/qld/brisbane` LocalBusiness schema | Contains `LocalBusiness`, `60-minute`, `24/7`, `IICRC` claims | Live first-party, 0.97 |

## Blocker state change assessment

**Partially addressed.** The nav/seo/next15 restructure has materially improved the route structure, but the core blockers from the prior packet remain:

1. **Domain split:** `disasterrecovery.com.au` and `www.nrpg.business` are still two live domains with divergent route families. The Wiki says `disasterrecovery.com.au` is production, but the current app canonicalizes to `www.nrpg.business`.

2. **Verified contractor coverage:** The public contractor search API still returns `total: 0` for postcode 4000, 4011, and unfiltered searches. Location pages at `/brisbane` still contain LocalBusiness schema, 60-minute response, IICRC, and 24/7 claims without verified contractor substantiation.

3. **Route canonicalization:** The new city pages at `/[city]` are now live, but the old `/locations/qld/brisbane` route still exists and serves content (HTTP 200) with its own self-referential canonical tag. This creates a canonical duplication for the Brisbane location. The sitemap references `/locations/qld/brisbane` but the intended canonical per the commit is `/brisbane`.

4. **Service slug migration:** Old service slugs (`/services/fire-damage`, `/services/mould`, `/services/emergency`) now return real 404s (improved over soft 404s), but any existing backlinks or bookmarks pointing to old URLs are now dead. New slugs (`/services/fire-smoke-damage`, `/services/mould-remediation`, `/services`) are live.

**No material change in the prior 24 hours for CCW, Synthex, or RestoreAssist.**

## Evidence classification and rights

- **Duplication:** This packet re-verification integrates the prior packet's blocker definition with new runtime evidence from commit `e51497e`. The prior packet remains authoritative for the complete evidence set, experiment contract, and stop/scale conditions.
- **Contradiction:** None new. The nav/seo fix validates the prior packet's observations (dead links, soft 404s) but introduces a new canonical duplication issue (`/locations/qld/brisbane` vs `/brisbane`).
- **Privacy:** No contractor records or credentials were accessed. No PII is retained here.
- **Reference rights:** Unchanged from prior packet. No signed reference consent or attributable outcome receipt was recovered. Do not infer testimonial/case-study permission.
- **Evaluation/training:** Suitable as an internal testing fixture for "nav/seo+next15 route restructure live verification"; not a training candidate because customer/reference rights are unresolved.

## One bounded improvement target

**Target:** Verify whether the improved route structure creates a viable contractor onboarding funnel and prepare a draft-only canonical-domain decision packet.

**Objective:** The nav/seo/next15 restructure has improved navigation discoverability, SEO hygiene, and route correctness. The next step is to verify whether these improvements translate to a better contractor onboarding funnel (i.e., contractors can discover and join the network) and to prepare a draft-only canonical-domain decision packet that reconciles the domain split.

**Bounded scope:**
1. **Check contractor onboarding funnel:** Does the `/contractors/join` page function properly? Does it expose a clear, simple onboarding flow for registered contractors? Is there a verification or approval step? (Live verification already shows `/contractors/join` returns 200, but content inspection needed.)
2. **Draft canonical-domain decision packet:** Inventory both domains, map every high-value URL, nominate the approved canonical domain for Phill's decision, and define a deterministic `location × service × verified contractor × certification × response capacity × freshness` gate. (This is the exact next action from the prior packet, updated to account for the new route structure.)

**Validation:** If contractors can successfully onboard through the `/contractors/join` page, and if the canonical-domain decision packet documents a clear path to consolidate behind one approved domain, the DR-NRPG service-area authority blocker can be materially progressed.

**Stop condition:** If `/contractors/join` redirects to a login or returns error 500, or if the draft canonical-domain decision packet cannot be created without speculative assumptions, the blocker remains unresolved and we revert to the prior next action.

## Next owned move

**Phase 1 — Contractor onboarding funnel verification (DR-NRPG Product/Platform owner):**
- Inspect `/contractors/join` page content for a clear, simple onboarding flow
- Check whether there's a verification/approval step or if registration is automatic
- Verify `/contractors/directory` returns real contractor listings when available (post-code 4000 is currently empty, but other postcodes or broad searches may return results)
- If the onboarding flow is clear and functional, mark this sub-blocker as resolved
- If not, identify the specific gap (e.g., missing fields, broken integration, manual approval process) and flag it

**Phase 2 — Draft canonical-domain decision packet (Phill retains approval):**
- Inventory both domains: `disasterrecovery.com.au` and `www.nrpg.business`
- Map every high-value URL (location pages, service pages, contractor pages) to the approved canonical domain
- Nominate the approved canonical domain for Phill's decision (recommend `www.nrpg.business` based on current app canonicalization and sitemap)
- Define a deterministic `location × service × verified contractor × certification × response capacity × freshness` gate
- Keep the draft only, do not publish or deploy

**Phase 3 — Synthex attribution (Synthex Distribution/Analytics owner):**
- Specify—but not deploy—the domain-to-claim/application-to-settled-revenue event envelope for DR-NRPG organic journey attribution

**Do not create production queue rows, merge PRs, deploy to production, spend without explicit approval, or take irreversible action.** This packet is a live-verification audit and a draft canonical-domain decision packet, not a production-ready fix.

## Evidence URLs and identifiers

- Repository commit: `https://github.com/CleanExpo/DR-NRPG/tree/e51497e4eed437c8df3ea3317eb24af14562813c`
- Production workflow: `https://github.com/CleanExpo/DR-NRPG/actions/runs/32801502921`
- GitHub deployment ID: `5780720601` (from prior packet)
- Current application: `https://www.nrpg.business`
- Current Brisbane page: `https://www.nrpg.business/brisbane`
- Locations index: `https://www.nrpg.business/locations`
- Contractor directory: `https://www.nrpg.business/contractors/directory`
- Contractor join: `https://www.nrpg.business/contractors/join`
- Wiki-named domain: `https://disasterrecovery.com.au`
- Live sitemap receipts: `https://www.nrpg.business/sitemap.xml`
- Prior packet: `UG-OG-20260813-DRNRPG-DOMAIN-COVERAGE-V1`

## Verification and integrity status

- Canonical local Outcome: written and indexed under `Outcomes/organic-growth/`.
- Remote Supabase Outcome mirror: not applicable to the current `wiki_pages` synchroniser, which ingests `Wiki/` pages only.

---