---
type: outcome
status: retained-evidence-packet
project: ccw-crm
cluster: organic-growth-proof-case
created: 2026-08-12
updated: 2026-08-14
owner: Margot
confidence: 0.99
external_use: prohibited-until-gates-pass
marker: UG-OG-20260814-CCW-CIN7-ACCEPTANCE-V2
---

# CCW proof-case revenue gate — deployment and reference readiness

**Unique receipt marker:** `UG-OG-20260812-CCW-PROOF-GATE-V1`

## Verified decision

CCW is the highest-value Unite-Group growth target, but it is **not prospect-reference ready today**. Keep the current marketing surface internal/draft-only as proof collateral until the authenticated deployment is healthy and CCW reference/outcome rights are source-bound. This is a revenue gate, not a request for more content.

## One project and one gap

- **Project:** CCW-CRM / CCW Online ERP.
- **Commercial gap:** no usable, source-bound proof chain connecting a healthy live ERP deployment to an attributable CCW outcome and approved reference right.
- **Acquisition consequence:** without that chain, CCW cannot yet substantiate repeatable deployment, customer value or referenceability for prospects or acquirers.

## Current primary evidence — observed 12/08/2026

| Evidence | Exact observation | Status / confidence | Permitted use |
|---|---|---|---|
| `CleanExpo/CCW-CRM` `origin/main` | Current upstream commit `7c92c9f5c5dd1e3214b0a4cd0d5fc6904af29af9` | Internal primary, 0.99 | Engineering provenance |
| GitHub Actions on that commit | Main `CI` and `CCW Boardroom CI` succeeded; `Deploy to Staging` run `31316629766` failed because `ssh-keyscan` received an empty host | First-party runtime receipt, 0.99 | Readiness diagnosis only |
| `https://ccw-crm-web.vercel.app/` | Public marketing root returned HTTP 200 | Live first-party runtime, 0.99 | Product positioning only |
| `https://ccw-crm-web.vercel.app/api/health` | HTTP 503; JSON reports `status=unhealthy`, database configured but unreachable, error `ProbeTimeout` | Live first-party runtime, 0.99 | Deployment blocker evidence |
| `https://api.ccw-erp.com/api/health` | DNS did not resolve | Live network observation, 0.99 | Deployment blocker evidence |
| `docs/PROJECT-STATUS.md` at upstream main | States the application cannot authenticate without a working production database and makes database authority an open question | Internal primary documentation, 0.98 | Internal readiness only |
| Live marketing source/render | Homepage positions quote-to-cash, inventory and finance value, but its only outcome quotation is labelled “illustrative”; rendered HTML contains no testimonial token | First-party source plus runtime, 0.99 | Draft positioning, not customer proof |
| `docs/CCW-Product-Report.md` at upstream main | Carries “DO NOT REISSUE AS-IS”; identifies stale deployment/integration claims and requires corrected reissue only after deployment restoration and owner sign-off | Internal primary documentation, 0.99 | Do-not-publish control |

No external research was used. The named gap is internal deployment/reference evidence, and current first-party repository, CI and runtime receipts resolve it more authoritatively than market sources.

## Evidence classification and rights

- **Duplication:** prior Wiki notes identified runtime conflict and missing reference evidence; this packet adds direct live HTTP/DNS receipts and the exact current staging failure.
- **Contradiction:** green code CI does not equal a healthy deployment. The public marketing root works while the health endpoint and authenticated system do not.
- **Privacy:** no customer records or credentials were accessed. No PII is retained here.
- **Reference rights:** logo rights are Wiki-ratified, but no current signed reference consent or attributable outcome receipt was recovered. Do not infer testimonial/case-study permission.
- **Evaluation/training:** suitable as an internal testing fixture for “CI green ≠ deployment green”; not a training candidate because customer/reference rights are unresolved.

## Commercial experiment contract

- **ICP:** Australian equipment wholesalers and distributors with SKU-led catalogues, B2B quoting, warehouse fulfilment and fragmented Cin7/Xero/Shopify-style operational hand-offs.
- **Funnel stage:** consideration → qualified demo → proposal.
- **Hypothesis:** if qualified prospects can see a healthy authenticated quote-to-cash workflow backed by one approved, attributable CCW outcome, more demos will progress to proposals because deployment and credibility objections are answered with evidence rather than claims.
- **Baseline needed:** prior 30-day qualified demo invitations, completed demos, runtime-blocked demos, proof-asset views, proposals, wins, losses and signed ARR. These counts were not found and must be established in the CRM before the experiment starts.
- **Leading metric:** completed healthy authenticated demos ÷ scheduled qualified demos, with runtime failure reason captured; secondary leading metric is proof-asset-viewed demos progressing to proposal.
- **Revenue metric:** new signed ARR from opportunities with an attributable proof-asset view, plus demo-to-proposal and proposal-to-win conversion.
- **Experiment duration:** 28 days after every readiness gate below passes.
- **Stop condition:** any failed live health/authentication check, any unapproved client claim, any unverifiable outcome, or any PII leakage stops external use immediately and returns the asset to internal-only.
- **Scale condition:** five consecutive successful authenticated demo rehearsals; a source-bound CCW reference consent; one attributable before/after outcome; and at least one qualified prospect progressing from proof-backed demo to proposal during the 28-day window. Scale through Synthex only after these conditions are met.
- **Owner:** CTO owns the deployment gate. Customer Success owns outcome/reference evidence. CMO/Synthex owns distribution only after both gates pass. Phill retains approval for external reference use.
- **Next action:** CTO must identify the authoritative CCW production database, restore the approved connection through the normal production gate, then produce a redacted health/authentication receipt. Customer Success then obtains a source-bound outcome and reference-consent receipt. No publishing or outreach is authorised by this packet.

## Readiness gates

- [ ] Live `/api/health` returns healthy and database reachable.
- [ ] Authenticated smoke path passes against the intended production environment.
- [ ] Staging deploy and smoke workflow pass or are formally retired with an approved replacement.
- [ ] Corrected client-facing product report is regenerated from current evidence and owner-approved.
- [ ] CCW reference consent is linked to the exact allowed uses.
- [ ] At least one attributable operational outcome has source, period, method and owner sign-off.
- [ ] Synthex attribution events are ready before any proof asset is distributed.

## Guardrails

No merge, deployment, credential change, production/database mutation, customer contact, publication, paid ads, spending or regulated claim occurred in this tick.

## Evidence paths and URLs

- Repository: `https://github.com/CleanExpo/CCW-CRM/tree/7c92c9f5c5dd1e3214b0a4cd0d5fc6904af29af9`
- CI run: `https://github.com/CleanExpo/CCW-CRM/actions/runs/31316447928`
- Staging failure: `https://github.com/CleanExpo/CCW-CRM/actions/runs/31316629766`
- Live marketing surface: `https://ccw-crm-web.vercel.app/`
- Live health surface: `https://ccw-crm-web.vercel.app/api/health`
- Canonical business page: `[[ccw]]`
- Exit filter: `[[exit-thesis]]`
- Current priorities: `[[operational-priorities-q2-2026]]`

---

## Rolling material delta — 14/08/2026 01:49 AEST

**Unique delta marker:** `UG-OG-20260814-CCW-CIN7-ACCEPTANCE-V2`

### Verified decision

CCW remains the selected priority project because its canonical repository and deployment changed materially after the prior packet. The new Cin7 reconciliation work is useful operational-proof infrastructure, but it is **not yet a referenceable customer outcome or safe production acceptance receipt**. Keep CCW prospect/reference collateral internal. First correct the stock-stability sequence gate, restore authenticated runtime through the owner-controlled database gate, and capture real acceptance/output receipts. Do not treat merged code, passing tests or a Vercel deployment as evidence that CCW staff used the workflow or received a commercial outcome.

### Exactly one commercially material gap

- **Gap:** no acquisition-grade CCW Cin7 acceptance receipt yet connects the newly deployed reconciliation controls to a healthy authenticated runtime, a customer-observed inventory outcome and approved reference use.
- **Why this is a permitted revisit:** `origin/main` advanced by 21 commits from `7c92c9f5c5dd1e3214b0a4cd0d5fc6904af29af9` to `848e2a7b96d00875f4e51b3065a72bdcfb1a5e4f` on 13/08/2026. This is material new repository and deployment evidence, so the rotation rule permits CCW to be selected again.
- **External research:** not used. The current first-party repository, tests, GitHub Actions/deployments and live runtime resolved this internal proof gap more authoritatively.

### Verified facts — observed 14/08/2026

| Evidence | Observation | Exact status |
|---|---|---|
| Canonical upstream | 21 commits added immutable acceptance snapshots, sequential catalogue walking, Cin7 fetched-versus-Total/truncation evidence, B1 residual JSON/CSV, stored-snapshot read-back and a three-run stock-stability/prune gate | Material technical delta; current commit `848e2a7b96d00875f4e51b3065a72bdcfb1a5e4f` |
| Safety behaviour | Acceptance fails closed when the stock catalogue is truncated; stock prune POST returns 409 while the stability gate is false; the reconciliation card exposes no inline prune button even when counts are stable | Verified in canonical source and targeted tests |
| Clean-worktree targeted validation | Six suites passed, 22 tests passed, 0 failed from `/Users/phillmcgurk/worktrees/ccw-evidence-20260814` at the exact upstream commit | Test receipt green |
| Main quality workflows | CI `31716580227`, CCW Boardroom CI `31716580192`, Lighthouse `31716580253`, secret scan `31716580252` and security scan `31716580167` succeeded on the current commit | Code-quality gates green |
| Vercel receipts | Deployment IDs `5891157800` (`ccw-crm-web`) and `5891167742` (`ccw-crm-sandbox`) report success on the current commit | Deployment receipts green; not application-health proof |
| Production health | `https://ccw-crm-web.vercel.app/api/health` returned HTTP 503, database configured but unreachable, `ProbeTimeout` | Runtime gate red |
| Authentication | A synthetic invalid-credential probe returned HTTP 503 `Authentication service unavailable`, not an ordinary authentication rejection | Authenticated ERP remains unusable from the observed production surface |
| Canonical API host | `https://api.ccw-erp.com/api/health` still did not resolve | Runtime identity remains conflicted |
| Staging | Run `31716963844` failed after lint, tests and type-check passed because `ssh-keyscan` again received an empty `STAGING_SSH_HOST`; smoke tests were skipped | Staging deployment gate red |
| Current client-facing report | `docs/CCW-Product-Report.md` still carries `DO NOT REISSUE AS-IS`; current status remains `docs/PROJECT-STATUS.md` | Reference collateral remains blocked |
| Accepted CARSI/RestoreAssist batch | Outcome SHA-256 remains `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39`; Synthex manifest remains `aad166491aec0dbf9e671d24a771da0d639884600a5cc00f0728afb37eb50884` | Unchanged; no copy regenerated and no queue/publish action taken |

### Fail-closed defect found in the new acceptance control

`listRecentCompleteAcceptanceStockRuns()` queries only `status='complete'` rows before taking three. That means a newer failed, blocked or truncated acceptance attempt can be omitted and three older complete rows can be described as the “last three consecutive” runs. The pure assessment function rejects incomplete inputs correctly, but the database query can filter those inputs out before assessment. This is a deterministic safety gap: the actual latest three acceptance attempts must all be complete, non-truncated and identical before prune can unlock.

Durable owner handoff: [UNI-2507](https://linear.app/unite-group/issue/UNI-2507/fail-closed-cin7-stock-stability-across-the-actual-latest-three) — High priority, Backlog, routed to CCW-CRM. It requires regression fixtures for newer failed/blocked/truncated attempts and keeps prune as a separate audited action.

### Facts, unknowns and hypothesis

- **Verified fact:** the merged controls materially improve evidence quality by retaining immutable, account-scoped snapshots and record-level residual explanations instead of relying on a live Cin7 re-walk.
- **Verified fact:** current production and staging receipts still fail; therefore no live acceptance run, B1 residual, stable stock sequence or CCW staff outcome was verified in this tick.
- **Verified fact:** no customer record, credential, production database row, Cin7 row or PII was accessed.
- **Unknown:** whether any CCW-authorised user has successfully completed an acceptance run in another environment; no durable customer/runtime receipt was recovered.
- **Unknown:** the actual current Cin7 and Optix counts, residuals, authenticated usage, support outcome, reference consent and attributable revenue effect.
- **Hypothesis:** once the latest-three gate is corrected and production authentication is healthy, a source-bound reconciliation packet will reduce inventory-integrity objections in founder-vetted equipment-wholesaler demonstrations. No conversion lift is claimed yet.

### Commercial experiment contract

- **ICP:** Australian equipment wholesalers and distributors using Cin7 for catalogue/inventory control and needing auditable reconciliation before operational changes.
- **Funnel stage:** consideration → authenticated proof demonstration → operational acceptance → qualified proposal/reference review.
- **Hypothesis:** a fail-closed, immutable Cin7-to-Optix reconciliation packet—showing complete catalogue coverage, explainable residuals and no unauthorised prune—will increase qualified-demo progression because prospects can inspect operational integrity rather than rely on feature claims.
- **Baseline needed:** actual latest-three acceptance sequence, catalogue fetched/Total/truncation values, B1 residual counts, authenticated demo attempts/completions, runtime failures, proof-asset views, proposals, wins, approved CCW outcome and exact-use reference consent. These remain unknown.
- **Leading metric:** verified acceptance demonstrations completed without runtime failure and with a retained immutable snapshot, residual export and correct latest-three stock gate, divided by scheduled qualified demonstrations.
- **Revenue metric:** new signed ARR from opportunities with an attributable acceptance-proof view; CCW's existing ARR remains a ratified Wiki claim, not a newly verified receipt from this tick.
- **Experiment duration:** 28 days after UNI-2507 passes, production health/authentication passes five consecutive rehearsals, staging is either green or formally retired, and reference/outcome rights are source-bound. The clock has not started.
- **Stop condition:** stop external use for any skipped failed/blocked/truncated acceptance attempt, incomplete catalogue, enabled prune without the actual latest three valid runs, failed health/authentication, unapproved customer claim, missing reference right, unverifiable outcome or PII exposure.
- **Scale condition:** UNI-2507 verified; five consecutive healthy authenticated rehearsals; one current CCW acceptance packet read back; one attributable CCW operational outcome and exact-use reference consent; and one founder-vetted prospect progressing from proof-backed demonstration to proposal during the 28-day window. Do not scale on merged code or demo views alone.
- **Owner:** CCW-CRM Engineering owns UNI-2507. CTO owns production database/runtime and staging truth. Customer Success owns the attributable CCW outcome and reference-consent receipt. Synthex owns downstream proof-asset attribution only after those gates pass. Phill retains production and external-reference approval.
- **Next action:** implement UNI-2507 in a clean worktree and retain final-commit CI/test evidence. Separately, the authorised owner restores the intended production database connection and captures five redacted health/authentication rehearsals plus one immutable Cin7 acceptance read-back. Customer Success then binds one measurable CCW outcome and exact-use consent. No production change, customer contact or publication is authorised by this packet.

### Provenance, reuse and guardrails

- **Source tier:** first-party Wiki, canonical Git repository, clean-worktree tests, GitHub Actions/deployment APIs and current live HTTP runtime.
- **Confidence:** 0.99 for hashes, commits, code behaviour, tests, workflow/deployment states and HTTP receipts; 0.70 for the prospective commercial hypothesis.
- **Permitted use:** internal reference, retrieval, implementation specification and regression/evaluation fixture for `complete-only query can break consecutive-run safety` and `deployment success ≠ healthy authenticated runtime`.
- **Training use:** not approved; customer, operational and financial evidence requires rights, privacy, consent, provenance and leakage review.
- **Guardrails preserved:** no paid ads, publishing, customer contact, queue mutation, spending, credential access/change, production/environment/database mutation, merge or deployment occurred in this tick.

### New evidence URLs

- Current commit: `https://github.com/CleanExpo/CCW-CRM/tree/848e2a7b96d00875f4e51b3065a72bdcfb1a5e4f`
- CI: `https://github.com/CleanExpo/CCW-CRM/actions/runs/31716580227`
- Failed staging run: `https://github.com/CleanExpo/CCW-CRM/actions/runs/31716963844`
- Production deployment ID: `5891157800`
- Sandbox deployment ID: `5891167742`
- Owner handoff: `https://linear.app/unite-group/issue/UNI-2507/fail-closed-cin7-stock-stability-across-the-actual-latest-three`
