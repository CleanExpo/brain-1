---
type: outcome
status: retained-evidence-packet
project: synthex
cluster: organic-growth-visual-readiness
created: 2026-08-13
updated: 2026-08-13
owner: Synthex Creative Director
confidence: 0.99
external_use: prohibited-until-gates-pass
marker: UG-OG-20260813-SYNTHEX-VISUAL-GATE-V1
---

# Synthex first-batch visual readiness gate

**Unique receipt marker:** `UG-OG-20260813-SYNTHEX-VISUAL-GATE-V1`

## Verified decision

The accepted CARSI/RestoreAssist campaign copy remains unchanged and must not be regenerated. Synthex cannot release this batch yet because **zero of the eight releasable draft visual briefs has an exact, rights-attributable source bundle in the canonical reference manifest**, and the Brand Video Render worker cannot currently read its queue. Keep all eight drafts internal and blocked. Fix visual provenance and the worker receipt before seeking batch approval or testing distribution.

## Rotation and bounded target

- **Project selected:** Synthex — portfolio marketing and attribution engine.
- **Commercially material gap:** visual asset readiness for the accepted CARSI/RestoreAssist organic batch.
- **Why this project:** CCW already has a verified evidence packet from the prior 24 hours and no new CCW commit, deployment or runtime recovery was observed. The priority sequence therefore rotated to Synthex.
- **Named blocker advanced:** visual asset readiness. This packet converts the blocker into a deterministic source-bundle and render-worker gate.
- **External research:** not used. Canonical repository, live runtime and first-party GitHub receipts were more authoritative for this gap.

## Verified facts — observed 13/08/2026

| Evidence | Observation | Exact status |
|---|---|---|
| Accepted campaign Outcome | SHA-256 remains `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39` | Unchanged; copy dedup gate passed |
| Accepted machine manifest | `docs/marketing-agency/campaigns/nexus-carsi-restoreassist-2026-08/evidence-manifest.json`; SHA-256 `aad166491aec0dbf9e671d24a771da0d639884600a5cc00f0728afb37eb50884` | Present locally; publishing and queue mutation both explicitly unauthorised |
| Synthex upstream | `origin/main` = `f6795c990de05b8b076f8622eb0ce48d99f1533c` | Current canonical repository commit |
| Synthex production | `https://synthex.social/` HTTP 200; `/api/health` HTTP 200, `status=healthy`, build `f6795c9`, database connected | Runtime healthy for the application; not proof of campaign readiness |
| Campaign CTA URLs | CARSI-04 and RestoreAssist RA-03 UTM URLs both returned HTTP 200 without losing their UTM query strings | Link reachability verified; event capture and revenue attribution remain unknown |
| Canonical real-image manifest | `public/reference-library/manifest.json`; SHA-256 `645549d36fb5ce7851b810420ce869163c5f39d1ff5957f5af1af6a3b8d3bcc9`; updated 11/07/2026 | 310 rights-labelled owned images across carpet cleaning, upholstery cleaning and water-damage restoration |
| Exact job-photo subset | Six carpet-cleaning subjects contain 16 `owned-job-photo` images: extraction, rotary work, truckmount, solution application, grooming and cleaned result | Useful source material, but none matches the batch's exact required scene and product-UI contracts |
| Manifest semantic coverage | No manifest match for hospital/healthcare, school/education, hotel/hospitality, technician, inspection, field capture or plant room | CARSI-01–05 and RA-01–03 have no exact manifest-bound visual bundle |
| Upstream brand naming | The upstream tree has no reference-library filename containing `carsi`, `restoreassist` or `restore-assist` | Brand-specific visual provenance is not established by filename; generic assets still require an explicit approved mapping |
| Brand Video Render workflow | 53 runs in the measured prior 24-hour window; 53 failed and 0 succeeded | Render path is not ready |
| Latest render receipt | GitHub Actions run `31628157265` failed while reading `brand_video_jobs`: `Invalid API key` | Queue could not be read; this is not evidence that a render was attempted or generated |
| Source stability | No commit in the prior 24 hours changed the reference library, brand configuration, render workflow, worker or queue planner | Blocker state has not silently changed |

Latest failed render receipt: https://github.com/CleanExpo/Synthex/actions/runs/31628157265

## Draft-by-draft visual gate

| Draft | Required source bundle | Canonical exact match | Decision |
|---|---|---:|---|
| CARSI-01 | Australian healthcare service corridor or plant-room interface, no patients | 0 | BLOCKED |
| CARSI-02 | Empty Australian education/facilities setting, no identifiable children | 0 | BLOCKED |
| CARSI-03 | Hotel back-of-house, plant room or empty function space | 0 | BLOCKED |
| CARSI-04 | Technician performing carpet pre-inspection in a commercial facility | 0 | BLOCKED — carpet job photos exist, but not the required inspection scene |
| CARSI-05 | Beginner technician reviewing a carpet/equipment checklist | 0 | BLOCKED — carpet job photos exist, but not the required education scene |
| RA-01 | Current RestoreAssist UI plus field-capture image, all identifiers redacted | 0 | BLOCKED |
| RA-02 | Technician using the current app in a basement, car park or plant room | 0 | BLOCKED |
| RA-03 | Anonymised prior report beside the current RestoreAssist report screen | 0 | BLOCKED |

CARSI-06 is excluded from this visual count because its industrial-course copy defect already makes it not approvable.

## Facts, unknowns and hypotheses

- **Verified fact:** the repository contains substantial rights-labelled restoration and carpet-cleaning imagery, but no exact source bundle for any of the eight visual briefs.
- **Verified fact:** Synthex production health is green while the separate Brand Video Render worker is red. Application health must not be used as a render-readiness proxy.
- **Verified fact:** no queue row was created, no render was generated and no publication occurred in this tick.
- **Unknown:** whether suitable owned brand-specific photos or screenshots exist outside the canonical manifest.
- **Unknown:** whether the GitHub Actions Supabase key is stale, malformed or pointed at the wrong project. The log proves only `Invalid API key`; no credential was inspected or changed.
- **Unknown:** current campaign landing, activation and settled-revenue baselines because no approved posts or durable campaign receipts exist.
- **Hypothesis:** source-matched real visuals will increase qualified progression compared with generic product imagery by making the campaign credible and specific. This remains prospective until release gates and attribution pass.

## Commercial experiment contract

- **ICP:** CARSI — Australian restoration, facilities and carpet-cleaning operators seeking practical sector or startup education. RestoreAssist — Australian restoration owners, assessors, project managers and field technicians seeking stronger field-to-report workflows.
- **Funnel stage:** organic discovery → qualified landing visit → course enrolment or RestoreAssist trial → activation → settled payment.
- **Hypothesis:** if each approved post uses an exact, rights-attributable real visual tied to the audience's work setting, qualified visitors will progress to course starts or activated trials more often than visitors exposed to generic imagery.
- **Baseline needed:** for each campaign ID, qualified landing sessions, CTA clicks, course/trial starts, first activation event, checkout/subscription starts and settled payments. Current baseline is unknown. Readiness baseline is **0/8 exact visual source bundles** and **0/53 successful render-worker runs** in the measured window.
- **Leading metric:** approved source bundles with source path, rights basis, consent/PII result, SHA-256 and rendered-asset read-back; after release, qualified landing-to-course/trial-start conversion by `campaign_id` and `draft_id`.
- **Revenue metric:** attributable `payment_settled` for CARSI and attributable settled RestoreAssist subscription revenue after `trial_started` and first-job activation.
- **Experiment duration:** 21 days from the first approved, receipt-backed publication; the clock does not start while identity, visuals, rendering or attribution are blocked.
- **Stop condition:** stop immediately for a source/scene mismatch, missing rights or consent evidence, exposed PII, failed render read-back, wrong target identity, missing UTM/event coverage, missing public platform receipt or unsupported claim. Pause an angle after three attributable posts with zero qualified course/trial starts, but only if tracking is verified.
- **Scale condition:** all eight source bundles pass; the render worker records a successful queue-read and artifact read-back; owned target identity and explicit batch approval pass; then at least one activation and one settled payment are attributable to each campaign during the 21-day window. Do not scale on impressions or likes alone.
- **Owner:** Synthex Creative Director owns source-bundle readiness. Synthex Platform remains the dependency owner for the render-worker credential gate; Synthex Analytics owns conversion and revenue receipts after approval. Durable handoff: [SYN-1145](https://linear.app/unite-group/issue/SYN-1145/repair-brand-video-worker-queue-authentication-and-retain-successful).
- **Next action:** create eight source-bundle cards without generating new copy. Each card must point to an exact owned image or current redacted product capture and record rights, consent/PII review and SHA-256. In parallel, the authorised Synthex Platform owner executes SYN-1145: repair the GitHub Actions Supabase credential through the normal secret-control process, then run the worker read-only against an empty queue or an approved sandbox job and retain the successful queue-read/artifact receipt. No credential handling is authorised by this packet.

## Evidence classification and rights

- **Source tier:** first-party repository, first-party production runtime and first-party GitHub Actions receipts.
- **Confidence:** 0.99 for observed files, hashes, HTTP responses and workflow failures; 0.70 for the prospective conversion hypothesis.
- **Duplication:** the accepted copy packet identified visual requirements; this receipt does not duplicate copy. It adds exact reference-manifest coverage and live render-worker evidence.
- **Contradiction:** the existence of 9,000+ repository files or a healthy Synthex health endpoint does not establish rights-attributable, brief-matched visual readiness. Only manifest-bound source bundles and generated-artifact read-back count.
- **Privacy:** no customer records, tokens or secrets were read. Product captures must be redacted before acceptance.
- **Permitted use:** internal reference, retrieval and a testing fixture for `healthy app ≠ ready media pipeline`.
- **Training use:** not approved. Reference images must not be promoted to model training without separate rights, consent, privacy, provenance and split/leakage review.

## Guardrails

No paid ads, publication, customer contact, queue mutation, spending, credential inspection/change, production or database mutation, merge or deployment occurred. Personal LinkedIn identity remains prohibited as a fallback.
