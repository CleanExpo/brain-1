---
type: outcome
status: retained-evidence-packet
project: dr-nrpg
cluster: organic-growth-service-area-authority
created: 2026-08-13
updated: 2026-08-13
owner: Margot
confidence: 0.99
external_use: prohibited-until-gates-pass
marker: UG-OG-20260813-DRNRPG-DOMAIN-COVERAGE-V1
---

# DR-NRPG domain and verified-coverage gate

**Unique receipt marker:** `UG-OG-20260813-DRNRPG-DOMAIN-COVERAGE-V1`

## Verified decision

DR-NRPG must not expand location content or backlink acquisition yet. The current canonical application and the Wiki-named production site are split across two live domains, while the current Brisbane postcode query returns zero verified contractors. This breaks the evidence-to-conversion chain and makes broad local-coverage claims unsafe. First establish one approved canonical domain and bind every indexable service-area claim to verified contractor coverage; then use Synthex to measure qualified demand through to settled revenue.

No DNS, domain, Vercel, repository, database, customer, publishing or credential change is authorised by this packet.

## Rotation and one commercially material gap

- **Project selected:** DR-NRPG.
- **Why rotation reached DR-NRPG:** CCW, Synthex and RestoreAssist each have a retained evidence packet from the prior 24 hours; their recorded blockers have not materially cleared. The accepted CARSI/RestoreAssist copy packet is unchanged and was not regenerated.
- **One gap:** the organic service-area journey is split between `disasterrecovery.com.au` and `www.nrpg.business`, and location authority is not gated by verified contractor coverage.
- **Commercial consequence:** search equity, canonical URLs, contractor onboarding and client conversion can accrue to different applications. A location page can claim local coverage even when the current contractor search returns no verified match for the tested postcode.
- **External research:** not used. Current repository, GitHub deployment, HTTP, sitemap, canonical-tag and first-party contractor-search receipts were authoritative for this gap.

## Verified facts — observed 13/08/2026

| Evidence | Observation | Exact status |
|---|---|---|
| Governing Wiki | `[[dr-nrpg]]` says production is `https://disasterrecovery.com.au` and mandates real contractor/service coverage rather than fake offices | Ratified strategic intent; contradicted by current deployment/domain evidence below |
| Canonical repository | `CleanExpo/DR-NRPG` `origin/main` = `42fa4787bf4b1b0d50802f4cf6b7f6bd6b464b05` | Current first-party source |
| GitHub deployment | Production deployment `5780720601` and workflow run `31107674223` succeeded from that commit; environment URL is `https://dr-nrpg-platform.vercel.app` | Current first-party deployment receipt |
| Current app canonical identity | Current app location page canonicalises to `https://www.nrpg.business/locations/qld/brisbane`; its sitemap contains 2,372 URLs rooted at `www.nrpg.business` | `www.nrpg.business` is the current app's search identity |
| Current app service-area journey | `www.nrpg.business/locations/qld/brisbane`, `/brisbane/water-damage`, `/contractors/directory` and `/contractors/join` all returned HTTP 200 with the intended page titles | Current route family reachable |
| Current app coverage query | `GET https://www.nrpg.business/api/public/contractors/search?postcode=4000&limit=1` returned HTTP 200 with `total=0` and an empty contractor array | No verified contractor result for postcode 4000 at observation time |
| Wiki-named domain | `https://disasterrecovery.com.au/` returned HTTP 200 but serves a different application and sitemap; its live sitemap contains 2,044 URLs | Live but not the current DR-NRPG application evidenced by the deployment above |
| Route divergence | On `disasterrecovery.com.au`, `/locations/brisbane` is live, but the current app route `/locations/qld/brisbane` renders a “Page Not Found” body with HTTP 200; `/brisbane/water-damage` and the public contractor-search API return HTTP 404 | Domain families are materially divergent; one route is a soft 404 |
| Funnel divergence | On `disasterrecovery.com.au`, `/contractors/directory` and `/contractors/join` redirect to a contractor login surface instead of the current public directory/join pages | Organic contractor funnel is not aligned to current app |
| Current page claims | The current Brisbane location page contains 60-minute-response, local-Brisbane-contractor, IICRC, insurer and 24/7 claims plus LocalBusiness schema | Claims exist; the tested postcode coverage result does not substantiate local Brisbane availability |
| Local checkout | `/Users/phillmcgurk/DR-NRPG` is 138 commits behind `origin/main` and dirty | Excluded from current-state conclusions |

## Facts, unknowns and hypotheses

- **Verified fact:** the current repository deployment, canonical tags and sitemap point to `www.nrpg.business`, not the Wiki-named `disasterrecovery.com.au`.
- **Verified fact:** the two domains expose different route families and contractor funnels.
- **Verified fact:** postcode 4000 returned zero verified contractors from the current app's public search API.
- **Verified fact:** current location code can publish LocalBusiness and local-response claims from static city data without first proving live contractor coverage.
- **Unknown:** which domain Phill has approved as the long-term public brand and canonical search property.
- **Unknown:** Search Console ownership, indexed-page counts, impressions, clicks, backlinks and migrations for either domain; no analytics or external SEO platform was queried.
- **Unknown:** verified contractor coverage outside postcode 4000, current paid contractor count, claim conversions and settled DR-NRPG revenue.
- **Unknown:** whether zero results for 4000 means no approved contractor, incomplete onboarding, data-ingestion failure or a configuration mismatch.
- **Hypothesis:** consolidating the current application behind one approved canonical domain, redirecting the superseded domain page-for-page, and indexing only coverage-backed locations will improve qualified claim and contractor progression while reducing unsupported local claims. This is prospective, not measured performance.

## Commercial experiment contract

- **ICP:** Australian property owners, facilities managers and insurance/restoration decision-makers seeking verified local disaster-recovery help; secondary supply-side ICP is vetted Australian restoration contractors seeking qualified service-area demand.
- **Funnel stage:** organic/AEO discovery → coverage-verified location or service page → contractor search or online claim → verified match → accepted job/contractor onboarding → settled platform revenue.
- **Hypothesis:** if one approved canonical domain exposes only service-area pages backed by current verified contractor coverage and routes users into the same public directory, join and claim journey, qualified organic visitors will complete more valid claims or contractor applications because availability and trust claims match runtime evidence.
- **Baseline needed:** per-domain Search Console properties, indexed/canonical URL counts, qualified organic sessions, location-page CTA events, claim starts/completions, contractor search attempts/results, verified matches, contractor applications/approvals, accepted jobs, paid contractors and settled revenue. Current measured technical baseline is two divergent live domains, 2,372 current-app sitemap URLs, 2,044 Wiki-named-domain sitemap URLs and zero verified contractor results for postcode 4000.
- **Leading metric:** percentage of indexable service-area URLs with a fresh coverage receipt showing at least one verified, active, non-suspended contractor with current certification and an active matching service area; secondary metric is qualified location-page sessions progressing to a valid claim or contractor application.
- **Revenue metric:** settled contractor membership/subscription revenue and any contractually defined settled platform/job revenue attributable to the canonical organic journey. No current amount or transaction event was verified in this tick.
- **Experiment duration:** 28 days after the domain, redirect, coverage, claims and attribution gates pass. The clock has not started.
- **Stop condition:** stop or noindex a location when coverage is zero/stale, a canonical points to the wrong domain, a redirect loses the path/query, a route soft-404s, a local/response/certification claim lacks a current receipt, PII leaks, or revenue cannot be joined without guessing.
- **Scale condition:** one approved canonical domain; page-for-page redirects and sitemap/canonical tests pass; at least five founder-vetted target service areas each have a fresh verified-coverage receipt; a synthetic Synthex trace joins landing → CTA → claim/application → verified match → defined revenue event; and at least one qualified organic journey reaches a real approved commercial outcome during the 28-day window. Do not scale on page count, rankings or traffic alone.
- **Owner:** DR-NRPG Product/Platform owns domain and route truth. Contractor Success owns coverage and certification receipts. Synthex owns cross-domain attribution and cohort reporting. Phill retains approval for DNS, domain, production, external claims and release.
- **Next action:** produce a draft-only canonical-domain decision packet and coverage manifest. It must inventory both domains, map every current high-value URL and redirect, nominate the approved canonical domain for Phill's decision, and define a deterministic `location × service × verified contractor × certification × response capacity × freshness` gate. In parallel, Synthex should specify—but not deploy—the domain-to-claim/application-to-settled-revenue event envelope. No DNS, Vercel, publishing or production mutation is permitted without explicit approval.

## Evidence classification, provenance and rights

- **Source tier:** first-party Wiki, canonical GitHub repository, GitHub deployment receipts, current public HTTP responses, canonical tags, sitemap XML and public first-party API.
- **Publisher/author:** Unite Group / CleanExpo / DR-NRPG.
- **Observation date and research date:** 13/08/2026 AEST.
- **Confidence:** 0.99 for hashes, deployments, URLs, HTTP status, route titles, sitemap counts and API response; 0.70 for the prospective commercial hypothesis.
- **Duplication:** no prior retained DR-NRPG organic-growth receipt was indexed in the prior 24 hours. This packet does not regenerate the accepted CARSI/RestoreAssist copy.
- **Contradiction:** the Wiki calls `disasterrecovery.com.au` production; current repository deployment and canonical evidence identify `www.nrpg.business` as the current app's public search identity. This packet preserves both claims and does not silently choose a winner.
- **Privacy:** only public aggregate route and empty search results were read. No contractor/customer record, credential or PII was accessed or retained.
- **Rights:** internal reference and evaluation/testing fixture only. No external publication, training reuse or backlink outreach is approved.
- **Expected effect:** prevent fragmented authority and unsupported service-area expansion; establish a truthful path from indexed local demand to verified supply and attributable revenue.

## Evidence URLs and identifiers

- Repository commit: `https://github.com/CleanExpo/DR-NRPG/tree/42fa4787bf4b1b0d50802f4cf6b7f6bd6b464b05`
- Production workflow: `https://github.com/CleanExpo/DR-NRPG/actions/runs/31107674223`
- GitHub deployment ID: `5780720601`
- Current application: `https://www.nrpg.business`
- Current Brisbane page: `https://www.nrpg.business/locations/qld/brisbane`
- Current contractor directory: `https://www.nrpg.business/contractors/directory`
- Wiki-named domain: `https://disasterrecovery.com.au`
- Live sitemap receipts: `https://www.nrpg.business/sitemap.xml` and `https://disasterrecovery.com.au/sitemap.xml`

## Verification and integrity status

- Canonical local Outcome: written and indexed under `Outcomes/organic-growth/`.
- Remote Supabase Outcome mirror: not applicable to the current `wiki_pages` synchroniser, which ingests `Wiki/` pages only.
- Supabase Wiki read/write from this cron: unavailable because no service credential was exposed; local canonical Wiki mirrors were used. No remote-content claim is made.
- Pre-existing Second Brain integrity baseline: five unrelated unindexed analyst files. This packet must not increase that count.

## Guardrails

No paid ads, backlink outreach, customer/contractor contact, publication, queue mutation, spending, credential access/change, DNS/domain change, Vercel change, production/database mutation, merge or deployment occurred.
