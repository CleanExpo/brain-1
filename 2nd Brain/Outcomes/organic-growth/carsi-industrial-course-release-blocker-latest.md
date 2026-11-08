---
type: outcome
component: carsi-industrial-course-release-blocker
status: blocked
created: 2026-08-13
updated: 2026-08-14
project: CARSI
campaign: CARSI_SECTOR_TRAINING_202608
owner: CARSI Product Owner
linear: GP-522
current_linear: GP-524
marker: UG-OG-20260814-CARSI-INDUSTRIAL-SOURCE-GATE-V2
---

# CARSI industrial-course release blocker — latest receipt

## Decision

**CARSI-06 remains not approvable and must not be published.** The live *Introduction to Drying Industrial and Manufacturing Sites* course still contains healthcare/pharmaceutical copy across its description and all five lesson modules. This is a product-copy defect, not a marketing-copy gap. Do not solve it with a global word replacement: the affected material includes pharmaceutical manufacturing concepts and requires a source-backed Australian industrial/manufacturing rewrite.

No campaign copy was regenerated. No production, database, queue, OAuth, customer-contact or publishing action was taken.

## Verified evidence — 13/08/2026 00:38 AEST

- **Accepted campaign contract unchanged:** `Outcomes/2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md` independently re-hashed to SHA-256 `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39`.
- **Live runtime:** `https://carsi.com.au/courses/introduction-to-drying-industrial-and-manufacturing-sites` returned HTTP 200. Its visible text contained:
  - `healthcare facilities` **14 times**;
  - `healthcare facility managers` **2 times**; and
  - examples such as manufacturing-plant flooding being attributed to healthcare facilities.
- **Live evidence hashes:** raw response SHA-256 `91b91d362cfa8fb169a1499a44a3e06cfb598844a9244aa0efac4c8072adb761`; normalised visible-text SHA-256 `ba7fbd1bb5d5692009b1d917613a09a15a0cbfdfb66932171f285406fb1803dd`.
- **Fetched canonical repository evidence:** `CleanExpo/CARSI` `origin/main` at `def25c38afe667d4f72b9bfa718c06572db4d1a9` contains the same defect in `data/seed/courses-catalog.json`.
  - The course object SHA-256 is `3f381ea67ebb73f60e7f8d5b89549c3649b5bfca43c2e34dc0e85e677afd4cca`.
  - The description has one healthcare reference.
  - All five modules contain cross-sector material: 53 exact `healthcare facility/facilities` hits plus 15 `hospital`, `patient`, `drug trial` or `tablet compression` hits under the deterministic audit used for this receipt.
- **Repository/runtime distinction:** the live database is CARSI's production source of truth; the fetched repository seed corroborates the defect but is not treated as proof of the production database's internal row state.
- **External research:** not opened. The current live page and fetched canonical repository were sufficient to prove this bounded blocker; supplemental market research would not change the release decision.

## Exact evidence status

| Item | Status |
|---|---|
| Product-copy defect exists on the live course | **VERIFIED** |
| Defect exists in fetched `origin/main` seed evidence | **VERIFIED** |
| Mining campaign copy is safe to release | **FALSE / BLOCKED** |
| Correct Australian industrial source pack and approved replacement body exist | **UNKNOWN — not found in the inspected canonical course-update set** |
| Live course-view, enrolment and settled-payment attribution baseline | **UNKNOWN — no accepted Synthex production receipt supplied by this tick** |
| Owned company-page identity and campaign approval | **STILL SEPARATELY BLOCKED under the accepted campaign contract** |

## Commercial experiment contract

- **Project:** CARSI — exactly one project selected for this tick.
- **Commercial gap:** industrial/manufacturing course copy prevents the mining/resources acquisition asset from entering claims review or attributable distribution.
- **ICP:** Australian mine-site facilities and village/accommodation operators, contract cleaners, industrial maintenance teams and restoration providers responsible for water-loss recovery around production, equipment and hazardous materials.
- **Funnel stage:** discovery/consideration → course view → enrolment → course start/completion → settled payment where applicable.
- **Hypothesis:** replacing the contaminated healthcare/pharmaceutical material with an Australian industrial/manufacturing course body will make CARSI-06 eligible for claims QA and, only after identity and human approval gates clear, create an attributable path from mining-sector demand to course starts and settled revenue.
- **Baseline needed:** zero-defect live content read-back; verified Synthex coverage for `landing_view`, `course_view`, `enrolment_started`, `enrolment_completed`, `course_started`, `course_completed`, `checkout_started` and `payment_settled`; current 28-day counts for course views, starts, completions and net settled revenue. These metrics are not inferred here.
- **Leading metric:** first, **0** cross-sector healthcare/pharmaceutical defect hits across description and all five modules; after approved release, attributable course starts per qualified mining/resources visit.
- **Revenue metric:** net settled CARSI payment attributable to campaign `CARSI_SECTOR_TRAINING_202608`, reconciled after refunds. Checkout starts are not revenue.
- **Experiment duration:** six weeks after the corrected course, event coverage, owned channel identity and explicit batch approval are all read-back verified; remain descriptive if fewer than 100 eligible visits occur.
- **Stop condition:** any healthcare/pharmaceutical residue, unsupported regulatory/accreditation/CEC claim, broken CTA, missing attribution, wrong channel identity or absent public receipt stops release immediately. Pause the angle after three attributable posts with zero qualified actions only after tracking is proven.
- **Scale condition:** zero-defect content and claims QA, verified owned target identity, explicit human approval, repeated attributable course starts, and at least one reconciled settled-payment path. Likes or impressions alone do not qualify.
- **Owner:** CARSI Product Owner owns the course correction and live read-back; Synthex Distribution/Analytics own identity, attribution and receipts; Phill retains publishing approval.

## Next action

CARSI Product Owner should prepare a founder-reviewable Australian industrial/manufacturing replacement for the description and all five modules using the `carsi-course-production` standard. It must be a substantive rewrite, preserve production identifiers, price, publication state and media fields through the guarded admin full-echo path, and remain outside production until separately approved. The release preflight must then prove:

1. HTTP 200 on the same live URL;
2. zero healthcare/pharmaceutical defect hits in visible text;
3. correct industrial/manufacturing learning outcomes across all five modules;
4. Australian English, metric units, Australian WHS/regulatory framing and no unsupported CEC/certification claims;
5. a new live-page hash and read-back receipt;
6. Synthex conversion-event coverage; and
7. verified owned company/channel identity plus explicit campaign approval before any queue or publish action.

## Provenance and reuse classification

- **Source tier:** live first-party runtime and first-party canonical repository.
- **Confidence:** high for the blocker; unknown for replacement content and performance potential.
- **Duplication/contradiction:** advances the existing CARSI-06 hold with quantified current evidence; does not replace or duplicate the accepted campaign copy.
- **Human/RAG reference:** eligible.
- **Evaluation/testing fixture:** eligible as a deterministic cross-sector-copy regression case with the hashes and phrase counts above.
- **Training candidate:** **not approved**; no rights, privacy, consent, deduplication or split/leakage review has been completed.
- **Privacy:** no customer PII included.
- **Rights:** internal repository evidence and publicly readable first-party page used for internal verification only; no third-party corpus ingestion.

---

## Rolling material delta — 14/08/2026 06:04 AEST

**Unique delta marker:** `UG-OG-20260814-CARSI-INDUSTRIAL-SOURCE-GATE-V2`

### Verified decision

CARSI remains the selected project because a new commercial contradiction was recovered from the same blocked course: the live product presents the industrial course as **free**, while canonical `origin/main` records `isFree: false` and `priceAud: "29"`, and the ratified CARSI Wiki says the catalogue has no free courses. Together with the unchanged healthcare contamination, this means CARSI-06 has no source-consistent course body or offer to support paid discovery, enrolment attribution or mining-sector promotion.

Keep CARSI-06 blocked. The next safe move is now owned: [GP-524](https://linear.app/unite-group/issue/GP-524/carsi-06-replace-contaminated-industrial-course-with-source-backed) requires a draft-only, full-echo Australian replacement packet and deterministic preflight. It does not authorise a production update, campaign queue row or publication.

### Rotation and exactly one commercially material gap

- **Project:** CARSI.
- **Gap:** CARSI-06 lacks one source-consistent, release-ready industrial course product record: its live body is cross-sector contaminated and its live offer conflicts with repository/Wiki pricing evidence.
- **Why this revisit is permitted:** CCW remained on `848e2a7b96d00875f4e51b3065a72bdcfb1a5e4f` with live health HTTP 503; Synthex remained on `f6795c990de05b8b076f8622eb0ce48d99f1533c`; RestoreAssist remained on `e684d17d4df539949cfa67ae31c08d7fa437d920`; and DR-NRPG remained on `42fa4787bf4b1b0d50802f4cf6b7f6bd6b464b05`. Their retained blockers did not materially clear. This CARSI tick adds previously unretained runtime-versus-repository offer evidence, an official Australian source basis and an owned implementation handoff.
- **Accepted batch dedup:** the CARSI/RestoreAssist Outcome remains SHA-256 `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39`; the Synthex manifest remains `aad166491aec0dbf9e671d24a771da0d639884600a5cc00f0728afb37eb50884`. No accepted campaign copy was regenerated.
- **External research:** bounded to official Safe Work Australia primary pages after Wiki and repository/runtime inspection. No creator/community source or licensed IICRC text was used.

### Verified facts — observed 14/08/2026

| Evidence | Observation | Exact status |
|---|---|---|
| CARSI canonical upstream | `origin/main` remains `def25c38afe667d4f72b9bfa718c06572db4d1a9` | No repository change since the prior packet |
| Canonical course snapshot | Course object SHA-256 `709e9748c02d17d3ff6a80100f033186aaa1594357676aec190147d4def62ac0`; five modules; `isFree=false`; `priceAud="29"`; `durationHours=1`; `cecHours=0`; `iicrcDiscipline=null` | Current repository evidence; production database remains authoritative for the live course |
| Canonical contamination scan | 57 `healthcare facilit` stems, 1 `hospital`, 8 `patient`, 5 `drug trial` and 1 `tablet compression` across the course object | All five module bodies remain unsafe as rewrite sources |
| Live course read-back | HTTP 200; normalised visible-text SHA-256 `e14d2e21635880fd394b30e49bd38a3c054bf9a6e55294307f3df7448aa24227` on two fetches; 16 visible `healthcare facilit` stems | Product-copy blocker unchanged and independently read back |
| Live offer | Visible page says `Free`, `Enrol free & start`, `Free access — no payment required` and `Free — no payment or credit card required`; no `$29` or `AUD` token in visible text | Contradicts canonical repository pricing and the Wiki's July catalogue statement |
| Raw live HTML | Two responses had different raw hashes (`91b91d…` and `3c875b…`) but identical normalised visible-text hash | Dynamic response bytes changed; customer-visible evidence did not |
| Derivative SEO card | `data/seo/course-cards/introduction-to-drying-industrial-and-manufacturing-sites.json` also describes the course as free and claims regulatory clearance | Must be corrected or quarantined with the course body; not an independent source |
| Draft assessment | Existing quiz is explicitly grounded in the contaminated modules and repeats unsupported operational/regulatory assertions | Must be regenerated only after the replacement body passes review |
| Intro-video brief | Existing brief is cleanly industrial in tone but claims `keeping people safe and production moving` | Prospective derivative only; needs source/claims QA before rendering or release |
| Visual brief | Existing image brief is industrial/Australian but is prompt-only, not a rights-attributable owned source bundle | Visual release remains separately blocked under Synthex's Real Images Only gate |
| Durable owner handoff | GP-524 created as High-priority CARSI backlog work with workspace, source basis, guardrails and deterministic acceptance checks | Tracker receipt produced; no worker execution or code change claimed |

### Official Australian replacement-source basis

These sources are suitable for bounded WHS framing, not for copying boilerplate or making compliance guarantees:

| Official source | Observed evidence | Source receipt |
|---|---|---|
| [Safe Work Australia — Managing electrical risks in the workplace](https://www.safeworkaustralia.gov.au/doc/model-code-practice-managing-electrical-risks-workplace) | Practical guidance for controlling electrical equipment and work on or near energised electrical equipment | raw SHA-256 `77955a3e693265601f8444375be7153ea566dece6a3fe0f27fa3acb697f64f22`; visible-text SHA-256 `9c2e9abb1b9eb18365ccefba5e32affd2b1e23e6d80147941f093bebd7d8b00c` |
| [Safe Work Australia — Managing hazardous chemicals](https://www.safeworkaustralia.gov.au/doc/model-code-practice-managing-risks-hazardous-chemicals-workplace) | Practical guidance for businesses using, handling, generating or storing hazardous chemicals; includes SDS and emergency-plan controls | last updated 16/06/2023; raw SHA-256 `8c94872153b3fb587fa92ec78a21f5b9566ce5ab6ba44682eabf111d4006b952` |
| [Safe Work Australia — Safety data sheets](https://www.safeworkaustralia.gov.au/safety-topic/hazards/chemicals/safety-data-sheets) | Workplaces supplying, using or storing hazardous chemicals must retain applicable SDS information | raw SHA-256 `4e3a469338c58e4e60da93173b2bb0759e0d5ff33457daf5a3dcbe8d16914bb1` |
| [Safe Work Australia — Managing risks of plant](https://www.safeworkaustralia.gov.au/doc/model-code-practice-managing-risks-plant-workplace) | Guidance for controlling, installing, constructing and commissioning workplace plant | last updated 14/11/2024; raw SHA-256 `82042ccec59c19dc801c82ebb21fcf6e868d1544a73afb7bd6d7b48c9d8fc5da` |
| [Safe Work Australia — Confined spaces](https://www.safeworkaustralia.gov.au/doc/model-code-practice-confined-spaces) | Guidance for work controlled or performed in confined spaces | last updated 14/11/2024; raw SHA-256 `85e631df5e60bb32ca47f4b7bef8007203f7fa2bae505a19f826e6f9c970063a` |
| [Safe Work Australia — Emergency plans](https://www.safeworkaustralia.gov.au/doc/emergency-plans-fact-sheet) | Guidance for preparing and maintaining general workplace emergency plans | last updated 08/10/2021; raw SHA-256 `b79f2750998990b9aad90acb3b855686500a0b5df16eca3d2be22f0710c2193b` |

### Draft replacement acceptance contract retained in GP-524

The founder-review packet must:

1. preserve the course slug and all five current module/lesson UUIDs, ordering, media fields, publication fields, `cecHours: 0` and `iicrcDiscipline: null` through a full-echo draft payload;
2. replace the description and all five module bodies substantively using Australian English, metric units, 230 V/50 Hz context and current WHS framing;
3. return zero hits for `healthcare facilit`, `pharmaceutical`, `hospital`, `patient`, `drug trial` and `tablet compression` across the candidate body;
4. avoid guarantees about regulatory clearance, permit reinstatement, insurance reimbursement, safe recommissioning, response time or uninterrupted production;
5. update or quarantine the SEO card, draft quiz and intro-video brief so derivatives cannot outrun the approved body;
6. resolve the live-free versus repository-A$29 offer conflict from the authoritative production record before claims or campaign approval; and
7. remain draft/PR-only until course-owner review and Phill's separate production approval.

### Facts, unknowns and hypothesis

- **Verified fact:** live customer-visible content is still contaminated and currently advertises free enrolment.
- **Verified fact:** the canonical repository records A$29 and not-free, while `[[carsi]]` says the July catalogue has no free courses.
- **Verified fact:** the live production database is the CARSI course source of truth; repository seed evidence cannot silently override it.
- **Unknown:** whether free access is intentional, a stale production row, a course-specific exception or a deployment/data-sync defect.
- **Unknown:** current course views, enrolments, starts, completions, refunds, settled revenue and campaign attribution; no customer, Stripe, analytics or production database rows were accessed.
- **Unknown:** whether the current price has founder approval. GP-524 must fail closed rather than choose one.
- **Hypothesis:** a source-consistent industrial course and verified offer can turn mining/factory demand into measurable course starts and net settled revenue. No demand or conversion lift is claimed yet.

### Commercial experiment contract

- **ICP:** Australian mine-site and factory facilities managers, village/accommodation operators, industrial maintenance teams, contract cleaners and restoration providers responsible for water-loss recovery around plant, electrical systems, chemical stores and production assets.
- **Funnel stage:** organic/AEO discovery → course view → verified offer → enrolment → course start/completion → settled payment where applicable.
- **Hypothesis:** if CARSI-06 presents one accurate Australian industrial body and one verified offer, approved Synthex distribution can test whether mining/manufacturing demand progresses into qualified starts and revenue without contaminating results with an incorrect sector or price.
- **Baseline needed:** authoritative live price/free state and approval source; prior 28-day qualified course views, enrolment starts/completions, course starts/completions, checkout starts, settled payments, refunds and net settled revenue; Synthex event coverage by campaign/draft. These remain unknown.
- **Leading metric:** first, zero prohibited cross-sector terms and zero offer contradictions across live course, SEO, schema, campaign and checkout; after approved release, attributable qualified course starts divided by qualified industrial-course visits.
- **Revenue metric:** net settled AUD course revenue after refunds attributable to `CARSI_SECTOR_TRAINING_202608` and draft `CARSI-06`. Free enrolments, checkout starts, impressions and clicks are not revenue.
- **Experiment duration:** six weeks after the corrected body, authoritative offer, event coverage, owned company identity, visual source bundle and explicit batch approval all pass. The clock has not started.
- **Stop condition:** any cross-sector residue, unsupported WHS/regulatory/accreditation/CEC claim, offer mismatch, broken CTA, missing attribution, personal/wrong channel identity, non-owned visual or missing public/platform receipt.
- **Scale condition:** zero-defect claims and offer preflight; owned target identity; approved visual; complete attribution; repeated attributable course starts; and at least one reconciled net-settled-payment path if the authoritative offer is paid. Do not scale on reach alone.
- **Owner:** CARSI Product Owner owns GP-524, course/offer truth and live read-back. Synthex Distribution/Analytics owns company identity, attribution and receipts. Phill retains production, offer and campaign approval.
- **Next action:** execute GP-524 as a draft-only replacement packet and PR from a clean checkout of `origin/main`; retain final candidate hashes and deterministic preflight. The authorised course owner then resolves the live offer from production records and presents the exact full-echo payload for Phill's approval. Do not mutate production or release CARSI-06 in that work.

### Provenance, reuse and guardrails

- **Source tier:** ratified local Second Brain mirror; canonical repository; current public first-party runtime; official Safe Work Australia primary guidance; Linear creation receipt.
- **Confidence:** 0.99 for hashes, commit, visible text, repository fields and source-page observations; 0.70 for the prospective commercial hypothesis.
- **Permitted use:** internal reference, retrieval, implementation specification and evaluation/testing fixtures for cross-sector contamination, dynamic-HTML normalisation and offer-source contradiction.
- **Training use:** not approved. Official guidance may be cited/retrieved for human reference, but no source was rights-cleared as model-training material.
- **Remote Wiki status:** no Supabase service credential was available to this cron; the local canonical Second Brain mirror was read first. No remote-row write/read-back claim is made.
- **Integrity baseline:** `brain.js check` still reports the same five pre-existing unrelated unindexed analyst files. This tick did not add a sixth drift item.
- **Guardrails preserved:** no paid ads, publishing, queue mutation, customer contact, spending, credential access/change, production/environment/database mutation, merge or deployment occurred. Phill McGurk's personal LinkedIn identity remains prohibited as fallback.
