---
type: outcome
status: retained-evidence-packet
project: unite-group-nexus
cluster: organic-growth-platform-proof
created: 2026-08-13
updated: 2026-08-14
owner: Margot
confidence: 0.99
external_use: prohibited-until-gates-pass
marker: UG-OG-20260814-UNITE-RUNTIME-PROOF-JOIN-V2
---

# Unite-Group platform proof ledger — acquisition narrative must resolve to revenue evidence

**Unique receipt marker:** `UG-OG-20260813-UNITE-PLATFORM-PROOF-V1`

## Verified decision

Do not market Unite-Group Nexus as a proven one-platform commercial system yet. The canonical product has a real portfolio registry, CRM, portfolio dashboard, Xero integration, Stripe attribution helper and autonomous-operations surfaces, but it cannot currently emit one acquisition-grade receipt joining an approved demand asset to an activated customer outcome, net settled revenue, reference rights and the supporting runtime evidence. The production health endpoint is also degraded because its Supabase probe fails.

The next growth move is not more platform copy. It is a read-only, provenance-first **platform proof ledger** in Nexus, with Synthex providing campaign/publication identity and each product providing activation and revenue receipts. Until that ledger passes a synthetic sandbox trace and production health is green, keep platform claims internal and evidence-qualified.

## Rotation and one commercially material gap

- **Project selected:** Unite-Group Nexus — the portfolio platform narrative.
- **Why rotation reached it:** CCW, Synthex, RestoreAssist, DR-NRPG and CARSI each have a retained evidence packet from the prior 24 hours. Their recorded blocker states remain materially unchanged: canonical upstream commits are unchanged; CCW health remains HTTP 503; RestoreAssist and Synthex health remain HTTP 200; NRPG postcode 4000 still returns no verified contractor; and the CARSI industrial course still exposes the recorded healthcare defect. The accepted CARSI/RestoreAssist campaign files remain hash-identical and no copy was regenerated.
- **One gap:** Nexus has no deterministic cross-portfolio proof receipt joining `evidenced asset → qualified visit → activation → customer outcome → net settled revenue → reference permission`.
- **Commercial consequence:** the platform narrative currently demonstrates breadth of software and orchestration, not repeatable, attributable commercial outcomes. That weakens ARR diligence, customer-proof readiness and the claim that Unite-Group is one acquirable platform rather than a collection of applications.
- **External research:** not used. The gap is internal and current first-party Wiki, repository, CI, deployment and runtime evidence were authoritative.

## Verified facts — observed 13/08/2026 AEST

| Evidence | Observation | Exact status |
|---|---|---|
| Exit thesis | Requires a platform solving a critical industry problem, backed by scalable operations and strong unit economics; implied exit ARR is A$167M–A$250M | Ratified strategic requirement |
| Current priorities | CCW client success and CCW marketing reference are priority 1 and 7; Synthex is the in-house marketing engine and paid ads are prohibited | Ratified operating constraint |
| Canonical product identity | `CleanExpo/Unite-Group` is the canonical monorepo; `apps/web` is the one current Unite-Group product. `CleanExpo/Unite-Hub` was deleted on 20/06/2026 | Verified from `SOURCE-OF-TRUTH.md` and failed remote lookup of the deleted repo |
| Canonical upstream | `origin/main` = `df967a0ccd3166fe3b587f75b5ef0c5e6368b09c`, commit message `feat(command-centre): add six-monitor mission canvas (#964)` | Current first-party repository evidence |
| Current CI | Monorepo CI run `31650768898` succeeded on the canonical commit | Code gate green |
| Current production deployment | GitHub deployment `5879061750` reports success for production and Vercel says “Deployment has completed” | Deployment receipt green |
| Production runtime | `https://unite-group.in/api/health` returned HTTP 503 with `status=degraded`, `connections.supabase=error`, Google and Xero configured, and no configured social platforms | Runtime gate red; deployment success is not operational health |
| Product access | Public root redirects to `/auth/login`; founder, portfolio-health, Xero-revenue and Wiki APIs are authenticated | Private founder CRM, not a public proof surface |
| Portfolio registry | Canonical `BUSINESSES` has eight entries, while live portfolio-health code probes only RestoreAssist, Synthex and Nexus plus Linear P0/P1 counts | Portfolio coverage partial by design |
| Revenue dashboard | Xero MTD revenue exists for six business keys; missing credentials, tokens or API errors fall back to fixed hard-coded mock values. The UI labels those values `Demo` | Honest presentation control exists; mock values are not commercial evidence |
| Exit-thesis ARR route | Authenticated route sums `businesses.arr_aud` and returns the total/gap, but the route carries no contract, invoice, settlement, period, source hash, owner or reference-right provenance | ARR display capability exists; acquisition-grade substantiation is absent in this route |
| Stripe attribution helper | Pure helper attributes net charge amount and fees to `metadata.business_key`, subtracts refunds and fails untagged/non-AUD charges into an unattributed set | Useful financial primitive; no campaign, draft, activation, customer outcome or consent join |
| Reference/outcome model search | No canonical `reference_consent`, `customer_outcome`, `proof_asset`, `payment_settled`, `net_settled` or equivalent platform-proof contract was found in `apps/web` | Cross-portfolio proof receipt absent from canonical code |
| Active work | No open GitHub PRs or issues were returned for `CleanExpo/Unite-Group` at observation time | No current repository-owned remediation found |

## Wiki reconciliation

- **Verified current fact:** `[[unite-group-nexus-architecture]]` correctly frames Nexus as the connective CRM/autonomous-agency platform and `[[exit-thesis]]` correctly requires platform economics, but their May/June implementation descriptions are not current runtime proof.
- **Verified current fact:** the repository supersedes older Wiki ambiguity: `apps/web` is the product and the former Unite-Hub repository no longer exists.
- **Verified contradiction:** Wiki/business pages describe the Hub and several businesses as live, while the current Nexus health probe is degraded and the platform does not hold a source-bound cross-portfolio outcome/revenue receipt.
- **Verified distinction:** green CI and a successful Vercel deployment prove code/deployment state; they do not prove healthy data access, customer outcomes, revenue quality or reference permission.
- **Unknown:** current authenticated `businesses.arr_aud` values, which KPI rows are Xero versus Demo, actual settled portfolio revenue, campaign-to-activation joins, CCW reference permission and customer outcome evidence. No founder session, production database, Xero, Stripe or customer record was accessed.
- **Hypothesis:** a single provenance-first proof ledger will shorten internal diligence and make the one-platform narrative credible because every platform claim can resolve to current runtime, activation, revenue and rights receipts. Commercial lift is prospective and not claimed.

## Safe proof-ledger contract

The first implementation should be a read-only sandbox fixture and schema, not a production database mutation. One proof record must fail closed unless it includes:

- `proof_id`, `business_key`, `customer_or_cohort_ref` (opaque; no customer PII);
- `claim_type` (`activation`, `retention`, `revenue`, `reference` or `platform_efficiency`);
- `claim_text`, `period_start`, `period_end`, `observed_at` and `fresh_until`;
- `source_system`, immutable `source_ref`, `source_hash`, `source_tier` and `owner`;
- Synthex fields: `campaign_id`, `draft_id`, `asset_id`, owned channel identity and durable platform/public receipt;
- product fields: `activation_event`, opaque subject ID, event timestamp and runtime/build receipt;
- revenue fields: contract/invoice/charge reference, currency, gross, refunds, fees, net settled amount and settlement timestamp;
- rights fields: exact allowed use, approver, consent source, consent date, expiry/revocation state;
- `verification_status` (`verified`, `partial`, `blocked`, `expired`) with blocker reasons;
- links to the exit-thesis claim and exact customer-proof statement the record supports.

No revenue row may be inferred from a checkout, subscription state, mock KPI, manually entered ARR value or unjoined invoice. No reference right may be inferred from logo use, an old relationship or an internal mention.

## Commercial experiment contract

- **ICP:** strategic acquirers, PE diligence teams and founder-vetted Australian vertical-SaaS prospects who need evidence that Unite-Group repeatedly turns Synthex demand, Nexus orchestration and vertical products into activated customer outcomes and defensible ARR.
- **Funnel stage:** acquisition/enterprise consideration → evidence-room review → management/product demonstration → qualified diligence or proposal.
- **Hypothesis:** if each platform claim resolves to a fresh, source-bound receipt connecting an approved asset, activation, customer outcome, net settled revenue and reference right, qualified reviewers will progress because platform breadth is converted into verifiable economics and operating proof.
- **Baseline needed:** count of current platform claims; percentage with a complete proof receipt; healthy Nexus runtime rate; authenticated portfolio businesses with source-bound ARR; active customer references with exact-use permission; Synthex campaigns joined to activation and net settled revenue; proof-room reviews, qualified follow-ups and proposals/diligence requests. These commercial counts are currently unknown.
- **Leading metric:** verified proof coverage = externally usable platform claims with complete, fresh receipts divided by all proposed platform claims. Readiness target is 100% for any claim used externally; current verified end-to-end coverage is zero recovered receipts.
- **Revenue metric:** net new signed ARR or acquisition-stage qualified value whose evidence-room interaction is joined to a verified proof record; retain net settled revenue by originating business as the underlying metric. Page views, dashboard rows, mock revenue, reach and unqualified interest do not count.
- **Experiment duration:** 28 days from the first owner-approved evidence room or proof-backed platform demonstration after all gates below pass. The clock has not started.
- **Stop condition:** stop external use for degraded Nexus health; mock/unproven revenue; missing source/hash/period; stale runtime evidence; unsupported customer outcome; missing or revoked reference permission; broken Synthex-to-product join; exposed PII; or any inability to reconcile net settled revenue.
- **Scale condition:** Nexus health is green for five consecutive rehearsals; at least CCW plus one owned product each has one complete proof record; every proposed claim resolves to a retained receipt; one synthetic Synthex-to-activation-to-net-revenue trace passes in sandbox; and at least one founder-vetted prospect/acquirer progresses to a qualified next stage during the 28-day window. Do not scale on narrative quality alone.
- **Owner:** Nexus Product owns the proof-ledger contract and evidence-room read model. Synthex owns campaign, owned-channel and publication identity. Product Analytics/Billing owners supply activation and net-settlement receipts. Customer Success owns attributable outcomes and reference consent. Phill approves every external claim and evidence-room release.
- **Next action:** first restore and read back the approved Nexus Supabase connection through the normal production gate. In parallel, create a draft-only sandbox fixture for exactly two candidate proof records—CCW and one owned product—using synthetic identifiers and no PII, then run deterministic validation proving incomplete/mock/stale/consentless records are blocked. Do not mutate production, contact a customer, publish, merge or deploy under this packet.

## Readiness gates

- [ ] `https://unite-group.in/api/health` returns HTTP 200 with Supabase `ok` in five consecutive rehearsals.
- [ ] The authenticated ARR view distinguishes source-bound verified ARR from unknown/manual/demo values.
- [ ] Sandbox proof-ledger validation rejects missing source, stale hash, mock revenue, checkout-only revenue and absent reference consent.
- [ ] CCW has one attributable outcome plus exact-use reference permission linked to a healthy current runtime receipt.
- [ ] One owned product has an activation-to-net-settled-revenue receipt.
- [ ] Synthex preserves campaign, draft, owned identity, platform receipt and public read-back through the product/revenue join.
- [ ] Every externally proposed platform claim resolves to a fresh proof ID and owner approval.

## Provenance, rights and reuse

- **Source tier:** first-party Wiki, canonical repository, GitHub Actions/deployment API, current live HTTP runtime and deterministic code search.
- **Publisher/author:** Unite Group / CleanExpo.
- **Observation and research date:** 13/08/2026 AEST.
- **Confidence:** 0.99 for hashes, commits, CI/deployment status, HTTP result and canonical code behaviour; 0.70 for the prospective commercial hypothesis.
- **Duplication:** this is the first indexed Unite-Group platform-proof receipt in the current rotation. It does not regenerate the accepted CARSI/RestoreAssist campaign.
- **Privacy/secrets:** no credential, customer record, production database row, Xero record or Stripe record was read. The retained packet contains no customer PII.
- **Permitted use:** internal reference, retrieval, implementation specification and deterministic evaluation/testing fixture.
- **Training use:** not approved. Customer, financial and consent evidence require explicit rights, privacy, consent, provenance and leakage review before any training candidacy.
- **Remote Wiki status:** this cron had no Supabase service or anon credential, and the current synchroniser ingests `Wiki/` rather than `Outcomes/`; no remote-row write/read-back claim is made.

## Evidence paths and URLs

- Canonical repository: `https://github.com/CleanExpo/Unite-Group/tree/df967a0ccd3166fe3b587f75b5ef0c5e6368b09c`
- CI: `https://github.com/CleanExpo/Unite-Group/actions/runs/31650768898`
- Production deployment ID: `5879061750`
- Production health: `https://unite-group.in/api/health`
- Product source of truth: `/Users/phillmcgurk/Unite-Group/SOURCE-OF-TRUTH.md`
- Portfolio registry: `/Users/phillmcgurk/Unite-Group/.portfolio/PORTFOLIO.yaml` at canonical upstream
- Revenue adapter: `apps/web/src/lib/integrations/xero/client.ts` at canonical upstream
- Stripe attribution primitive: `apps/web/src/lib/metering/stripe-attribution.ts` at canonical upstream
- Exit ARR route: `apps/web/src/app/api/wiki/exit-thesis/route.ts` at canonical upstream
- Portfolio health route: `apps/web/src/app/api/command-centre/portfolio-health/route.ts` at canonical upstream
- Canonical business pages: `[[businesses-overview]]`, `[[unite-crm]]`, `[[unite-group-nexus-architecture]]`
- Exit filter: `[[exit-thesis]]`
- Current priorities: `[[operational-priorities-q2-2026]]`

## Guardrails

No paid ads, publishing, customer contact, spending, credential access/change, production/environment/database mutation, queue row, merge or deployment occurred. Existing production and external approval gates remain unchanged.

---

## Rolling material delta — 14/08/2026 10:28 AEST

**Unique delta marker:** `UG-OG-20260814-UNITE-RUNTIME-PROOF-JOIN-V2`

### Verified decision

Unite-Group Nexus remains the selected project because canonical `main` changed materially after the prior packet. The new build now rejects stale broker-issued Hermes/Codex runtime receipts after 10 minutes and receipts more than 30 seconds in the future. That is credible autonomous-operations evidence, but it still does **not** join a fresh runtime receipt to a customer activation, attributable outcome, net settled revenue and exact-use reference right. Production health also remains degraded. Keep the platform narrative internal and evidence-qualified.

This tick converts that gap into a deterministic sandbox contract and durable implementation handoff rather than producing more platform copy.

### Rotation and exactly one commercially material gap

- **Project:** Unite-Group Nexus.
- **Gap:** no acquisition-grade platform proof record connects the new fresh runtime receipt control to customer and commercial evidence.
- **Why this revisit is permitted:** `origin/main` advanced by nine commits from `df967a0ccd3166fe3b587f75b5ef0c5e6368b09c` to `804eb8a4c265412f9792ecbf3a1ce8ca225e2de0`; merged PR #980 added a ten-minute signed-receipt expiry and 30-second future-skew boundary, with current main CI and deployment receipts. That is material new repository/runtime evidence.
- **Priority rotation:** CCW remains HTTP 503 at unchanged commit `848e2a7b…`; Synthex remains `f6795c9…`; RestoreAssist remains `e684d17…`; DR-NRPG remains `42fa478…` with postcode 4000 returning zero contractors; CARSI remains `def25c3…` with the blocked industrial course unchanged. Their recorded blockers did not materially clear.
- **Accepted campaign dedup:** the CARSI/RestoreAssist Outcome remains SHA-256 `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39`; the Synthex manifest remains `aad166491aec0dbf9e671d24a771da0d639884600a5cc00f0728afb37eb50884`. No campaign copy was regenerated.
- **External research:** not used. Current first-party Wiki, canonical repository, CI/deployment, live runtime and tracker evidence were authoritative for this internal proof gap.

### Verified facts — observed 14/08/2026

| Evidence | Observation | Exact status |
|---|---|---|
| Canonical upstream | `CleanExpo/Unite-Group` `origin/main` is `804eb8a4c265412f9792ecbf3a1ce8ca225e2de0` | Nine commits ahead of the prior receipt |
| Freshness control | `verifyTrustedToolArtifactReceipt` now rejects receipts older than `600000` ms and receipts more than `30000` ms ahead of the observation clock | Verified in canonical commit diff |
| Regression coverage | PR #980 adds expiry, future-skew, exact-boundary, same-session, cross-task and cross-worker replay tests | First-party test evidence |
| Main CI | Run `31756431965` is green, including `apps/workspace — build`, `apps/web — lint, type-check, test, build`, Playwright, security and project-readiness checks | CI green on current main |
| Deployment | Production deployment `5898189835` reports `success` and “Deployment has completed” for the current commit | Deployment green; not application-health proof |
| Production health | `https://unite-group.in/api/health` returned HTTP 503 with `status=degraded` and `connections.supabase=error`; body SHA-256 `00800cb3a0696f5b119e44acb66ed0cc9c7464a0594109a9dd6004a417106018` | Runtime gate red |
| Acquisition proof join | No complete platform record was recovered joining fresh runtime, owned-channel asset, activation, customer outcome, net settled AUD revenue, exact-use rights and owner approval | Current end-to-end proof coverage remains zero |
| Sandbox artifact | Seven deterministic fixtures executed: one complete synthetic contract accepted; expired, future-dated, degraded-runtime, personal-channel, mock-revenue and missing-consent records rejected; synthetic record remained externally ineligible | 7/7 passed, 0 failed |
| Durable handoff | [UNI-2528](https://linear.app/unite-group/issue/UNI-2528/nexus-join-fresh-runtime-receipts-to-acquisition-grade-customer-and) created as High-priority Unite-Group backlog work | Owned implementation dependency; no worker execution claimed |

### Sandbox proof-ledger artifact

- Manifest: `Outcomes/organic-growth/artifacts/unite-platform-proof-ledger-v1/manifest.json`
- Validator: `Outcomes/organic-growth/artifacts/unite-platform-proof-ledger-v1/validate.jq`
- Read-back result: `Outcomes/organic-growth/artifacts/unite-platform-proof-ledger-v1/validation-result.json`
- Marker: `UG-SBX-20260814-NEXUS-PROOF-LEDGER-V1`
- Manifest SHA-256: `61f56f93f80590e46bb59bf994b14fc03b92c6f7341cdaeb7bbe26dfd0e4e930`
- Validator SHA-256: `8bf51ed61c6d9df14d9a12959565e120bbc627835b3d56abf7168ae5d42ee157`
- Validation-result SHA-256: `a0817ce8062d703c9079dae579b129800e1e32165b932050887a06f64ea51d0e`
- Deterministic command: `jq -f validate.jq manifest.json`; result `cases=7`, `passed=7`, `failed=0`, current external claim status `blocked` and current complete records `0`.

The complete fixture is explicitly synthetic and contract-testing-only. It proves the validator contract, not a customer, revenue, reference or acquisition claim.

### Facts, unknowns and hypothesis

- **Verified fact:** Nexus now has a deployed, bounded freshness control for signed runtime evidence.
- **Verified fact:** deployment success and freshness validation do not prove production health; the live health endpoint remains degraded.
- **Verified fact:** no customer record, production database row, Xero/Stripe record, credential or PII was accessed.
- **Unknown:** current source-bound portfolio ARR, actual settled revenue, activation cohorts, attributable customer outcomes, exact-use reference rights and whether any authenticated Nexus surface already contains a partial join not exposed by the inspected canonical contract.
- **Hypothesis:** converting fresh runtime receipts into fail-closed customer/revenue proof records will reduce diligence friction and make the one-platform narrative more credible. No valuation or conversion lift is claimed.

### Commercial experiment contract

- **ICP:** strategic acquirers, PE diligence teams and founder-vetted vertical-SaaS prospects assessing whether Unite-Group repeatedly turns Synthex demand and autonomous Nexus operations into activated customer outcomes and defensible ARR.
- **Funnel stage:** acquisition/enterprise consideration → proof-room review → management demonstration → qualified diligence or proposal.
- **Hypothesis:** if each proposed platform claim resolves to a fresh signed runtime receipt plus owned-channel provenance, activation, attributable customer outcome, net settled AUD revenue and exact-use reference approval, qualified reviewers will progress because platform breadth is converted into inspectable economics and operating proof.
- **Baseline needed:** proposed platform claims; percentage with complete proof IDs; healthy Nexus runtime rate; fresh receipt pass/fail counts; source-bound ARR; activated customer/cohort receipts; net settled revenue; exact-use reference consents; proof-room reviews and qualified next stages. Current complete recovered proof count is zero.
- **Leading metric:** complete fresh proof records divided by proposed externally usable platform claims, with 100% required before any claim is used externally.
- **Revenue metric:** net new signed ARR or qualified acquisition-stage value whose evidence-room interaction is attributable to a complete proof ID; underlying product revenue must be net settled AUD, not checkout, subscription state, manually entered ARR or mock KPI.
- **Experiment duration:** 28 days from the first owner-approved proof room after production health passes five rehearsals and at least CCW plus one owned product each has a complete record. The clock has not started.
- **Stop condition:** degraded runtime; expired or future-dated receipt; personal/wrong channel identity; mock or unjoined revenue; missing activation/outcome provenance; missing/revoked rights; absent approval; exposed PII; or any source/hash/period mismatch.
- **Scale condition:** UNI-2528 passes on a draft PR; production health is green in five rehearsals; one synthetic end-to-end trace and two real complete records pass; every external claim resolves to a current proof ID; and at least one founder-vetted reviewer progresses to a qualified next stage during the 28-day window. Do not scale on dashboard quality, deployment success or narrative polish alone.
- **Owner:** Nexus Product owns UNI-2528 and the read-only proof contract. Synthex owns campaign/owned-channel/publication identity. Product Analytics/Billing owners supply activation and net-settlement receipts. Customer Success owns attributable outcomes and reference rights. Phill retains production, external-claim and proof-room approval.
- **Next action:** execute UNI-2528 from latest `origin/main` as a dormant, draft-only PR. Preserve the 10-minute/30-second runtime limits and add deterministic rejects for degraded runtime, personal identity, mock/checkout-only revenue, missing outcome provenance, consent and approval. Separately, the authorised infrastructure owner must restore Nexus Supabase health and retain five redacted health rehearsals. No production mutation or external claim is authorised by this packet.

### Provenance, reuse, write-back and guardrails

- **Source tier:** ratified Second Brain mirror; canonical Git repository; GitHub PR/CI/deployment APIs; current live first-party runtime; deterministic sandbox validation; Linear creation receipt.
- **Confidence:** 0.99 for hashes, commits, code constants, CI/deployment and HTTP status; 0.70 for the prospective commercial hypothesis.
- **Permitted use:** internal reference, retrieval, implementation specification and evaluation/testing fixture for `fresh runtime evidence is necessary but not sufficient for commercial proof`.
- **Training use:** not approved. Customer, operational, consent and financial evidence require rights, privacy, provenance, deduplication and leakage review.
- **Local canonical write:** this rolling Outcome and its index were updated; artifact and result were read back by hash.
- **Remote Wiki status:** no Supabase service credential was available to this cron; local Obsidian read-back of the governing Wiki pages succeeded. Outcomes are not ingested by the current `wiki_pages` synchroniser, so no remote Outcome-row claim is made.
- **Integrity:** pre-write `brain.js check` reported five unrelated pre-existing unindexed analyst files. This tick must not introduce a sixth item.
- **Guardrails preserved:** no paid ads, publishing, queue mutation, customer contact, spending, credential access/change, production/environment/database mutation, merge or deployment occurred. No personal LinkedIn fallback was used.
