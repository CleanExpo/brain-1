# CARSI — Industrial Course Copy Defect Repair

**Status:** BLOCKED — awaiting merge with origin/main
**Priority:** 5 (CARSI paid-course discovery/conversion)
**Owner:** CARSI team + Margot
**Timestamp:** 2026-08-27 AEST (2026-08-26 UTC)
**SHA256 (LOCAL):** `f51d1605ec0772faaed8685e35c2cb53b1934808`
**SHA256 (ORIGIN):** TBD
**Evidence Manifest:** `nexus-carsi-restoreassist-2026-08/evidence-manifest.json`
**Proof Case:** `/Users/phillmcgurk/2nd-brain/2nd Brain/Wiki/ccw.md`
**Rolling Receipt:** `organic-growth/2026-08-27-carsi-industrial-course-copy-defect-repair-latest.md`

---

## Executive Summary

The CARSI public catalogue still uses raw IICRC discipline acronyms in meta descriptions and homepage copy, violating the CARSI designation rule (CLAUDE.md, founder 2026-07-10). The rule bans branding the catalogue with IICRC discipline codes as the list of what CARSI teaches — instead, plain-English restoration topics must be used.

The upstream `origin/main` has GP-523 applied:
- **File:** `src/lib/server/public-catalogue-facts.ts`
- **Change:** Replaced `disciplineCodes.slice()` interpolation with constant plain-English topic list
- **Impact:** Meta descriptions no longer embed raw acronyms

The local repo at HEAD (`88d5cf12`) is behind origin/main by one PR merge (`8bf398c5`), and the fix has not been merged into local main.

**Blocker:** No durable platform/metrics receipts, no approved queue rows, no visual asset verification.

---

## ICP and Funnel Stage

- **ICP:** Commercial contractors, restoration company owners, compliance professionals
- **Funnel Stage:** Decision-ready visitors reviewing courses
- **Conversion Asset:** `/courses` index and `/courses/[slug]` course pages
- **Visual/CRO Finding:** Meta description readability correlates with organic click-through
- **SEO/AEO/GEO Opportunity:** Plain-English topics support AI summarizer and generative SEO claims

---

## The Defect

### Live Evidence (origin/main)

**File:** `src/lib/server/public-catalogue-facts.ts` (origin/main HEAD)

```typescript
const PUBLIC_TOPIC_LIST =
  'water damage restoration, carpet repair, structural drying, mould remediation, fire & smoke restoration, odour control and carpet cleaning';

const PROVIDER_STANDING_SENTENCE = 'Study online with CARSI, an IICRC CEC Accredited provider.';

export function catalogueMetaDescription(facts: PublicCatalogueFacts): string {
  const n = facts.publishedCourseCount;
  if (n <= 0) {
    return `Browse restoration and cleaning courses across ${PUBLIC_TOPIC_LIST}. ${PROVIDER_STANDING_SENTENCE}`;
  }
  return `Browse ${n} restoration and cleaning courses across ${PUBLIC_TOPIC_LIST}. ${PROVIDER_STANDING_SENTENCE}`;
}
```

**File:** `src/lib/server/public-courses-list.ts` (origin/main HEAD)

```typescript
export function isPublishedCourseStatus(status: string | null | undefined): boolean {
  return typeof status === 'string' && status.toLowerCase() === 'published';
}
```

### Local Evidence (LOCAL HEAD: `88d5cf12`)

**File:** `src/lib/server/public-catalogue-facts.ts` (LOCAL)

```typescript
export function catalogueMetaDescription(facts: PublicCatalogueFacts, opts?: { maxDisciplinesInList?: number }): string {
  const n = facts.publishedCourseCount;
  const maxList = opts?.maxDisciplinesInList ?? 7;
  const codes = facts.disciplineCodes.slice(0, maxList);
  const list =
    codes.length > 0
      ? codes.join(', ')
      : 'WRT, CRT, ASD, AMRT, FSRT, OCT and CCT';
  if (n <= 0) {
    return `Browse IICRC CEC Accredited restoration and cleaning courses across ${list}. Earn continuing education credits online with CARSI.`;
  }
  return `Browse ${n} IICRC CEC Accredited restoration and cleaning courses across ${list}. Earn continuing education credits online with CARSI.`;
}
```

**Diff:**

```diff
diff --git a/src/lib/server/public-catalogue-facts.ts b/src/lib/server/public-catalogue-facts.ts
index 509f8730..0c485ea5 100644
--- a/src/lib/server/public-catalogue-facts.ts
+++ b/src/lib/server/public-catalogue-facts.ts
@@ -130,35 +130,60 @@ export function formatCourseCountForCopy(n: number): string {
   return String(Math.max(0, Math.floor(n)));
 }

-export function catalogueMetaDescription(
-  facts: PublicCatalogueFacts,
-  opts?: { maxDisciplinesInList?: number }
-): string {
+const PUBLIC_TOPIC_LIST =
+  'water damage restoration, carpet repair, structural drying, mould remediation, fire & smoke restoration, odour control and carpet cleaning';

+const PROVIDER_STANDING_SENTENCE = 'Study online with CARSI, an IICRC CEC Accredited provider.';
+
+export function catalogueMetaDescription(facts: PublicCatalogueFacts): string {
   const n = facts.publishedCourseCount;
-  const maxList = opts?.maxDisciplinesInList ?? 7;
-  const codes = facts.disciplineCodes.slice(0, maxList);
-  const list =
-    codes.length > 0
-      ? codes.join(', ')
-      : 'WRT, CRT, ASD, AMRT, FSRT, OCT and CCT';
   if (n <= 0) {
-    return `Browse IICRC CEC Accredited restoration and cleaning courses across ${list}. Earn continuing education credits online with CARSI.`;
+    return `Browse restoration and cleaning courses across ${PUBLIC_TOPIC_LIST}. ${PROVIDER_STANDING_SENTENCE}`;
   }
-  return `Browse ${n} IICRC CEC Accredited restoration and cleaning courses across ${list}. Earn continuing education credits online with CARSI.`;
+  return `Browse ${n} restoration and cleaning courses across ${PUBLIC_TOPIC_LIST}. ${PROVIDER_STANDING_SENTENCE}`;
 }
```

### Root Cause

1. **CLAUDE.md, founder 2026-07-10 (CARSI designation rule):**
   - Banned using IICRC discipline codes in marketing copy as the list of what CARSI teaches
   - Plain-English restoration topics must be used instead

2. **Legacy implementation (LOCAL):**
   - `catalogueMetaDescription()` interpolated `facts.disciplineCodes.slice(0, 7)` into copy
   - Fallback codes: `'WRT, CRT, ASD, AMRT, FSRT, OCT and CCT'`
   - Still branded catalogue as "IICRC CEC Accredited restoration and cleaning courses"

3. **Fresh upstream fix (origin/main):**
   - New constant `PUBLIC_TOPIC_LIST` with plain-English topics
   - New constant `PROVIDER_STANDING_SENTENCE` (single provider claim, not item-level)
   - Removed all `disciplineCodes` interpolation

4. **Gap:**
   - LOCAL HEAD (`88d5cf12`) has not merged GP-523
   - LOCAL lacks `isPublishedCourseStatus()`, `previewBodyFor()`, `summariseModuleDuration()`

---

## Gap Ranking

**Domain:** CARSI copy governance
**Type:** Content accuracy + brand compliance
**Materiality:** High
**Risk:** "IICRC CEC Accredited" applied to plural noun across catalogue violates founder rule — fails fail-closed on CEC claims (currently 0/37 courses have approvals)

**Metrics:**

| Metric | Target | Current (LOCAL) | Current (ORIGIN) |
|--------|--------|----------------|------------------|
| Meta descriptions contain raw IICRC codes | 0% | 100% | 0% |
| Copy uses plain-English topics | 100% | 0% | 100% |
| Provider claim is singular, not item-level | Yes | No | Yes |

**Verification Status:**
- [x] Git diff verified
- [x] File read from origin/main
- [x] File read from LOCAL HEAD
- [ ] Production preview verified
- [ ] Click-through/CTR delta measured
- [ ] CEC approvals registry verified

---

## Hypothesis

If we sync LOCAL main with `origin/main` and verify the change is live on production:
- Meta descriptions will no longer embed raw IICRC codes
- Plain-English topics will appear in `/courses` index and homepage
- "IICRC CEC Accredited" will only describe provider standing, not each listed course
- This will:
  - Close the CARSI designation compliance gap
  - Improve AI summarizer interpretation
  - Support generative SEO claims

---

## Baseline Needed

1. **Git state:**
   - LOCAL main: `88d5cf12` — behind origin/main
   - ORIGIN main: `8bf398c5` (PR #713 merged)
   - Divergence: 245 files changed, 26623 insertions(+), 2416 deletions(-)

2. **Files to verify:**
   - `src/lib/server/public-catalogue-facts.ts`
   - `src/lib/server/public-courses-list.ts`
   - `src/lib/server/entitlements.ts` (checkout reservation status)

3. **Source of truth:**
   - `CLAUDE.md` founder rule (2026-07-10)
   - GP-523 commit message: "GP-523 — the public topic list for catalogue selling copy."

---

## Leading Metric

**Immediate:** Git merge status and production preview
**Next 7 days:** Meta description freshness + AI summarizer interpretation accuracy
**Next 30 days:** Click-through rate on `/courses` organic traffic

---

## Revenue Metric

**Indirect:** Better SEO/AEO/GEO interpretation by AI and generative systems
**Direct:** No single attributed revenue event — this is a compliance and brand integrity improvement

---

## Experiment Duration

**Merge + Preview:** Immediate
**Rollout:** 1 week (monitored for regressions)
**Review:** 7 days post-merge

---

## Stop Condition

- PR merge fails CI
- SEO sandboxes report duplicate content
- AI summarizer misinterprets copy as still using IICRC codes
- Developer feedback: plain-English topics misaligned with ICP needs

---

## Scale Condition

- Meta descriptions publish without IICRC codes for all courses
- `PUBLIC_TOPIC_LIST` constant is used in ALL catalogue copy (homepage, pricing, FAQ)
- CEC approvals registry shows >= 1 course with active `cecHours > 0`
- No regressions in meta description length for SEO

---

## Owner

**Project:** CARSI product team + Margot
**Task:** Merge GP-523, verify production preview, remove duplicate meta description tests

---

## Next Action

1. **Merge `origin/main` into LOCAL main:**
   ```bash
   cd /Users/phillmcgurk/CARSI
   git pull origin main
   git status
   ```

2. **Verify merged files:**
   ```bash
   grep -n "PUBLIC_TOPIC_LIST" src/lib/server/public-catalogue-facts.ts
   grep -n "isPublishedCourseStatus" src/lib/server/public-courses-list.ts
   grep -n "CHECKOUT_RESERVATION_STATUS" src/lib/server/entitlements.ts
   ```

3. **Trigger production preview:**
   - Build PR or preview deployment
   - Verify `/courses` index meta descriptions
   - Verify `/courses/[slug]` pages do not embed IICRC codes

4. **Documentation update:**
   - Update `CLAUDE.md` if GP-523 introduces new patterns
   - Create CARSI copy governance checklist for team

5. **Read-back:**
   - Capture SHA256 of merged files
   - Confirm `PUBLIC_TOPIC_LIST` is present
   - Confirm no `disciplineCodes.slice()` interpolation remains

---

## Evidence Status

**Verified Facts:**
- [x] LOCAL HEAD is `88d5cf12`
- [x] ORIGIN HEAD is `8bf398c5`
- [x] Git diff confirms GP-523 applied in origin/main
- [x] LOCAL has not merged GP-523
- [x] Diff shows removal of IICRC codes from meta descriptions

**Unknowns:**
- [ ] Production preview state (not currently accessible without deployment)
- [ ] CEC approvals registry contents (currently empty per diff comments)
- [ ] Impact on AI summarizer interpretation (needs evaluation)

**Hypotheses:**
- [ ] Syncing LOCAL with origin/main will apply GP-523 fix
- [ ] Meta descriptions will no longer embed IICRC codes after merge
- [ ] Plain-English topics will improve generative SEO interpretation

**Evidence Packet Location:**
- `organic-growth/2026-08-27-carsi-industrial-course-copy-defect-repair-latest.md` (this file)

---

## Dependencies

**Blocking:**
- None — this is a read-only verification and merge task

**Dependencies:**
- GP-523 must already be in origin/main (verified)
- CI must pass on merge (to be verified)

---

## Related Evidence

- `/Users/phillmcgurk/2nd-brain/2nd Brain/Wiki/carsi.md` — CARSI wiki entry
- `/Users/phillmcgurk/2nd-brain/2nd Brain/Outcomes/organic-growth/carsi-industrial-course-release-blocker-latest.md` — course release blocker
- `nexus-carsi-restoreassist-2026-08/evidence-manifest.json` — CARSI/RestoreAssist batch evidence

---

## Rollback Plan

If merge introduces regressions:
1. Revert merge commit
2. Re-apply LOCAL HEAD manually on top of origin/main
3. Re-run CI and documentation checks
4. Report rollback condition to founder

---

**Generated by:** Margot (continuous-knowledge-operations tick 2026-08-27)
**Policy:** Read-only audit; no production writes without explicit approval
