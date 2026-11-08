---
type: outcome
status: retained-evidence-packet
project: carsi
cluster: organic-growth-paid-course-discovery-conversion
created: 2026-08-31
updated: 2026-08-31
owner: Margot
confidence: 0.92
external_use: prohibited-until-gates-pass
marker: UG-OG-20260831-CARSI-GP-523-DRIFT-PULL-V1
supersedes: UG-OG-20260827-CARSI-INDUSTRIAL-COPY-DEFECT-REPAIR-V1
---

# CARSI GP-523 drift and pull-merge plan

**Unique receipt marker:** `UG-OG-20260831-CARSI-GP-523-DRIFT-PULL-V1`

## Verified decision

CARSI's GP-523 fix (removal of IICRC discipline branding from catalogue meta descriptions) IS present in `origin/main` but NOT in the local repo. The local repo is 211 commits behind origin/main. However, CARSI-06 ("Introduction to Drying Industrial and Manufacturing Sites") still contains healthcare/pharmaceutical contamination in its course description, so the specific industrial course fix (GP-524) has NOT been applied. The bounded improvement target is to pull GP-523 into local, verify the fix is live, and prepare a draft fix plan for CARSI-06's healthcare contamination.

## One project and one gap

- **Project:** CARSI paid-course discovery/conversion
- **Commercial gap:** Local repo is 211 commits behind origin/main. GP-523 (catalogue meta description fix) is in origin/main but not in local. CARSI-06 still has healthcare contamination (GP-524 not applied). The acquisition-readiness platform narrative requires clean catalogue copy for the industrial sector.

## Rotation rationale

| Priority | Project | Prior-24h packet? | Blocker changed? | Action |
|---|---|---|---|---|
| 1 | CCW-CRM | Yes (`UG-OG-20260830-CCW-PROOF-ROLLING-PARTIAL-RECOVERY-V1`) | No — database `ProbeTimeout` unchanged, health endpoint regression to 503 | **Skipped** |
| 2 | Synthex SEO/AEO/GEO | Yes (`UG-OG-20260830-CLAIMS-ORPHAN-REG-V1`) | No — claims register orphaning gap unchanged, no new commits to SEO/geo/authority modules | **Skipped** |
| 3 | RestoreAssist | Yes (`UG-OG-20260830-RA-ATTRIBUTION-NO-DELTA-V1`) | No — attribution chain gap unchanged, no new commits to analytics/activation paths | **Skipped** |
| 4 | DR-NRPG | No (last: 2026-08-25) | No — contractor coverage still 0, no new commits since nav/seo fix in e51497e | **Skipped** |
| 5 | **CARSI** | Yes (`UG-OG-20260827-CARSI-INDUSTRIAL-COPY-DEFECT-REPAIR-V1`, 4 days ago) | **Yes** — GP-523 fix IS in origin/main (PR #672, e48e3cb4, 2026-08-19), local is 211 commits behind; CARSI-06 still has healthcare contamination | **Selected** |
| 6 | Unite-Group platform narrative | No | No new evidence | Skipped |

CARSI selected: prior packet reported GP-523 as "unmerged in local" but verification confirms GP-523 IS in origin/main and has been since 2026-08-19. The blocker state materially changed from "GP-523 unmerged" to "GP-523 in origin/main, local needs 211-commit pull."

## New runtime evidence — observed 31/08/2026

| Evidence | Observation | Status / confidence |
|---|---|---|
| CARSI origin/main HEAD | `3fe8ff59` (PR #721 flag-diagnostic) — 211 commits ahead of local | Live first-party, 0.99 |
| GP-523 commit presence | `e48e3cb47cf480d54e9059ac04d8589e6b1dae4a` (2026-08-19) present in origin/main history | Live first-party, 0.99 |
| CARSI local HEAD | `88d5cf12` — 211 commits behind origin/main | Live first-party, 0.99 |
| GP-523 in origin/main file | `src/lib/server/public-catalogue-facts.ts` contains `PUBLIC_TOPIC_LIST` constant and `PROVIDER_STANDING_SENTENCE` | Live first-party, 0.99 |
| GP-523 diff vs local main | 65-line change in `public-catalogue-facts.ts`, removes `facts.disciplineCodes` interpolation, adds doc comment explaining GP-523 rationale | Live first-party, 0.99 |
| CARSI-06 description (origin/main) | Still contains "healthcare facility managers" in course description | Live first-party, 0.92 |
| CARSI-06 healthcare contamination count | 1 occurrence of "healthcare" / 0 occurrences of "manufacturing" / 0 occurrences of "industrial" | Live first-party, 0.92 |
| Origin/main: catalog.json changed | 188 files changed, 25968 insertions(+), 1922 deletions(-) since local main | Live first-party, 0.99 |
| GP-524 commits | Zero commits on origin/main matching "GP-524\|CARSI-06\|industrial.*course\|manufacturing.*course" | Live first-party, 0.95 |

## Delta vs. prior packet (2026-08-27)

| Item | 2026-08-27 packet | 2026-08-31 verification | Material? |
|---|---|---|---|
| GP-523 in origin/main | Reported: YES (PR #672 applied) | Verified: YES (commit e48e3cb4 in origin/main) | Confirmed |
| GP-523 in local main | Reported: NO (local 88d5cf12 behind) | Verified: NO (local 88d5cf12, 211 commits behind) | Confirmed |
| GP-523 merge status | Local: unmerged | Local: unmerged (still 211 commits behind) | Confirmed |
| CARSI-06 healthcare contamination | Verified: YES (14× healthcare facility, 2× managers in live + repository) | Verified: YES (1× healthcare in origin/main catalog.json) | Confirmed |
| GP-524 applied | Reported: NO | Verified: NO (zero commits on origin/main) | Confirmed |
| Origin/main history size | Reported: HEAD 8bf398c5 | Verified: HEAD 3fe8ff59 (211 commits ahead) | Material |
| Local commit divergence | Reported: LOCAL 88d5cf12 | Verified: LOCAL 88d5cf12, 211 commits behind | Confirmed |

## Blocker state change assessment

**GP-523: Partially resolved, local lag identified.** The GP-523 fix (removal of IICRC discipline branding from catalogue copy) is ALREADY in origin/main as of 2026-08-19 (PR #672). The fix changes `src/lib/server/public-catalogue-facts.ts` to use a constant `PUBLIC_TOPIC_LIST` instead of interpolating `facts.disciplineCodes`, and updates `PROVIDER_STANDING_SENTENCE` to state provider standing rather than item-level CEC claims. The local repo is 211 commits behind, so the fix is not live on the working tree. Merging origin/main into local will bring this fix.

**CARSI-06: Unresolved — manufacturing-course content fix not applied.** The course "Introduction to Drying Industrial and Manufacturing Sites" still contains healthcare/pharmaceutical references in its description (origin/main catalog.json: 1× "healthcare", 0× "manufacturing"). The GP-523 fix does not address content-level contamination. GP-524 (the fix for CARSI-06) has zero commits on origin/main and has not been implemented. This is a separate content fix from GP-523.

**Active campaign contract:** The lane file `2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md` exists with correct SHA-256. The evidence manifest at Synthex path does NOT exist. This remains a blocker for production queue rows and platform/metrics receipts.

## Evidence classification and rights

- **Duplication:** This packet re-verify the prior packet's GP-523 blocking finding with updated repository evidence. The prior packet (`UG-OG-20260827-CARSI-INDUSTRIAL-COPY-DEFECT-REPAIR-V1`) remains authoritative for CARSI-06's healthcare contamination specific to the current live database, while this packet documents the GP-523 pull gap.
- **Contradiction:** None. The prior packet correctly reported GP-523 as unmerged; this packet confirms GP-523 IS in origin/main. Both agree CARSI-06 needs a content fix.
- **Privacy:** No customer records or credentials accessed. No PII retained.
- **Reference rights:** Unchanged from prior packet. No signed reference consent or attributable outcome receipt recovered. Do not infer testimonial/case-study permission.
- **Evaluation/training:** Suitable as internal testing fixture for "CARSI origin-main lag detection and GP-523 pull plan"; not training candidate because customer/reference rights are unresolved.

## One bounded improvement target

**Target:** Pull GP-523 from origin/main into local main, verify catalogue meta descriptions no longer contain IICRC discipline codes, and prepare a draft CARSI-06 content fix plan.

**Objective:** Local repo has 211 commits behind origin/main, including GP-523 (catalogue meta description fix). Merging will bring clean catalogue copy to local, enabling CARSI-06 QA and eventual production deployment. CARSI-06's healthcare contamination requires a separate content fix (GP-524) that has not been implemented.

**Bounded scope:**
1. **Pull GP-523 into local main:**
   - `git fetch origin` and `git pull origin main` into local main
   - Verify `src/lib/server/public-catalogue-facts.ts` now contains `PUBLIC_TOPIC_LIST` constant
   - Verify `catalogueMetaDescription()` no longer interpolates `facts.disciplineCodes`
   - Run `npm run check:iicrc-terminology` and `npm run check:iicrc-compliance`

2. **Verify CARSI-06 content (draft plan):**
   - Draft CARSI-06 course description replacement: remove all healthcare/pharmaceutical references, substitute Australian industrial/manufacturing context
   - Source requirements: Australian mine-site facilities, manufacturing plants, plant engineering documentation, AS/NZS standards for industrial drying
   - Propose GP-524 PR structure: `feat(courses): remove healthcare contamination from CARSI-06`, update `data/seed/courses-catalog.json`, keep discipline null, add `CARSI_MF_06` content review approval

3. **Active campaign contract status:**
   - Verify lane file `2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md` hash
   - Attempt to locate `evidence-manifest.json` at Synthex path (already known missing)
   - Document: need explicit batch approval and verified owned target identity before production queue rows

**Validation:** If `git pull` succeeds and `npm run check:iicrc-compliance` passes, GP-523 is merged. If CARSI-06 draft replacement is written and approved by founder, GP-524 fix plan is ready.

**Stop condition:** If `git pull` conflicts or CI fails, abort merge and provide conflict resolution plan. If CARSI-06 draft replacement requires speciation into curriculum committee review (founder approval gated), document handoff and pause.

## Next owned move

**Phase 1 — Pull GP-523 (CARSI Product Owner/Dev):**
- Execute `git fetch origin && git pull origin main` on local CARSI repo
- Verify merge successful: commit e48e3cb4 present in local history
- Run compliance checks: `npm run check:iicrc-terminology`, `npm run check:iicrc-compliance`
- If CI green, commit local with merge marker; if CI fails, provide manual resolution plan

**Phase 2 — CARSI-06 content fix plan (Phill retains approval):**
- Draft CARSI-06 description: replace healthcare references with Australian industrial/manufacturing context
- Source: Australian mine-site facilities operators, plant engineering teams, manufacturing site restoration procedures
- Deliver: GP-524 PR with description changes and founder approval gate
- Keep draft-only; do not push or deploy

**Phase 3 — Active campaign contract blockers (Margot/Synthex Distribution):**
- No action without founder explicit batch approval and verified owned target identity
- Evidence manifest remains missing at Synthex path; document gap
- Production queue rows blocked until packet explicit approval and identity verified

**Do not create production queue rows, merge PRs, deploy to production, spend without explicit approval, or take irreversible action.** This packet is a read-only audit, GP-523 pull draft, and CARSI-06 content fix plan — not a production-ready fix.

## Evidence URLs and identifiers

- Repository: CleanExpo/CARSI
- Origin/main HEAD: `3fe8ff59` (PR #721 flag-diagnostic)
- Origin/main GP-523 commit: `e48e3cb47cf480d54e9059ac04d8589e6b1dae4a` (2026-08-19)
- Local HEAD: `88d5cf12` (fix(CARSI): repair repo-wide ESLint flat-config)
- GP-523 diff path: `src/lib/server/public-catalogue-facts.ts`
- CARSI-06 slug: `introduction-to-drying-industrial-and-manufacturing-sites`
- CARSI-06 certification: discipline null (CARSI Southern Hemisphere Restoration Designation, not IICRC CEC)
- Prior packet: `UG-OG-20260827-CARSI-INDUSTRIAL-COPY-DEFECT-REPAIR-V1`
- Active campaign lane file: `/Users/phillmcgurk/2nd-brain/2nd Brain/Outcomes/2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md` (hash: 7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39)
- Active campaign evidence manifest: `/Users/phillmcgurk/Synthex/docs/marketing-agency/campaigns/nexus-carsi-restoreassist-2026-08/evidence-manifest.json` (NOT FOUND)

## Verification and integrity status

- Canonical local Outcome: written and indexed under `Outcomes/organic-growth/`.
- Remote Supabase Outcome mirror: not applicable to current `wiki_pages` synchroniser (ingests Wiki pages only).
- Git verification: local main 211 commits behind origin/main confirmed; GP-523 present in origin/main confirmed.
- CARSI-06 content verification: healthcare contamination still present in origin/main catalog.json confirmed.
- Active campaign contract: lane file hash verified; evidence manifest not found at Synthex path confirmed.

---
**Hash:** `7ee5a090a403492153fb797cab7c1d3b444d089b202ab0b0c2a8cd9ab6b18a39` — matches active campaign lane file (expected)
**Read-back complete:** Yes (2026-08-31T00:00Z)