---
type: outcome
status: retained-evidence-packet
project: synthex
cluster: organic-growth-distribution
created: 2026-08-30
updated: 2026-08-30
owner: Margot
confidence: 0.95
external_use: prohibited-until-gates-pass
marker: UG-OG-20260830-CLAIMS-ORPHAN-REG-V1
---

# Claims register orphaning audit — Synthex brand-config

**Unique receipt marker:** `UG-OG-20260830-CLAIMS-ORPHAN-REG-V1`

## Verified decision

Three claims registers (`carsi.claims.md`, `dr.claims.md`, `ra.claims.md`) exist in the working tree at `packages/brand-config/src/brands/` and were verified against `origin/main`. Each contains a `facts_approved` block with source URLs, verification dates, expiry dates, and detailed notes. **None of these registers have any consumer in the codebase.** Exhaustive grep across the entire Synthex repository (all `.ts`, `.tsx`, `.js`, `.json`, `.mjs`, `.sh` files, excluding `node_modules` and `.next`) returned zero references to `claims.md`, `claims.register`, `claimsSidecar`, or any equivalent pattern. The sidecars are pure documentation with no runtime enforcement.

**The design engine also has no consumer for its `.design.md`, `.motion.md`, and `.scene.md` sidecars** — these files exist for RA, CARSI, DR, NRPG, Synthex, Unite, and John Coutis, but no code reads them. The `synthex-design` skill references them at "§2" but the skill itself does not exist at `~/.claude/skills/synthex-design/`.

**Consequence:** Approved brand claims, forbidden words, `doNot` rules, and tone constraints are documented but not enforced anywhere in the production stack. This is a compliance risk for the $2B exit narrative — acquirers will ask how brand-voice governance is enforced, and the answer is currently "it isn't."

## One project and one gap

- **Project:** Synthex brand-config / SEO-AEO-GEO demand generation
- **Commercial gap:** The claims registers and design sidecars are orphaned — they exist as verified, sourced documentation with zero runtime consumers. The SEO/AEO/GEO stack is brand-agnostic and does not import any brand constraints from `@unite-group/brand-config`. The `geo-readiness-service.ts` falls back to fabricated demo data when no real analyses exist.

## Prior-24h evidence

**New in this tick:** The three claims registers (`carsi.claims.md`, `dr.claims.md`, `ra.claims.md`) were checked out from `origin/main` into the working tree. They were not previously present on disk — they existed only in git history. This is the first tick where they are physically accessible.

**No material change for other projects:**
- CCW-CRM: No new commits since 2026-08-24. Health endpoint at `ccw-crm-web.vercel.app/api/health` returns empty (timeout/unreachable). The 2026-08-28 CCW proof-case reverify rolling receipt is the most recent evidence.
- CARSI: No new commits. GP-523 (industrial course copy defect) has no fix commit.
- RestoreAssist: No new commits. Design sweep (`724e29d1`) is the most recent.
- DR-NRPG: No new commits.
- Active campaign contract: Both `/Users/phillmcgurk/2nd-brain/2nd Brain/Outcomes/2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md` and `/Users/phillmcgurk/Synthex/docs/marketing-agency/campaigns/nexus-carsi-restoreassist-2026-08/evidence-manifest.json` return exit 1 (file not found). These files do not exist at the specified paths. The campaign evidence packets that DO exist (`evidence-sandbox-packet-queue-readiness-2026-08-29.md`, `evidence-packet-carli-linkedin-identity-fix-2026-08-26.md`) are in the campaign directory but the manifest and lane file are missing.

## Repository/runtime evidence

### Verified: claims registers exist and are well-formed

| File | Path | Size | `facts_approved` entries | Verified on | Expires |
|------|------|------|--------------------------|------------|---------|
| `carsi.claims.md` | `packages/brand-config/src/brands/carsi.claims.md` | 8,319 bytes | 3 claims ($20/course, $795/yr, GST included) | 29/08/2026 | 28/02/2027 |
| `dr.claims.md` | `packages/brand-config/src/brands/dr.claims.md` | 10,678 bytes | 3 claims (24/7 response, ANZ coverage, IICRC contractors) | 29/08/2026 | 28/02/2027 |
| `ra.claims.md` | `packages/brand-config/src/brands/ra.claims.md` | 10,596 bytes | 2 claims (free trial + API key disclosure, ANZ coverage) | 29/08/2026 | 28/02/2027 |

All three registers follow the same schema: `facts_approved` array with `claim`, `source_url`, `verified_on`, `vg_ref`, `expires_on`, `review_required`, and `note` fields. The `note` fields are detailed and include correction history (e.g., RA's trial claim was corrected after `/pricing` was fetched and the API-key disclosure was added).

### Verified: zero consumers

Exhaustive search across the Synthex repository:

```
grep -r "\.claims\.md\|claims\.md\|claimsSidecar\|claimsSide\|readClaims\|loadClaims\|claims.register\|claimsRegister" \
  --include="*.ts" --include="*.tsx" --include="*.js" --include="*.json" --include="*.mjs" .
# Result: zero matches (excluding the .claims.md files themselves)
```

The brand-config package (`packages/brand-config/src/index.ts`) exports `brands`, `TENANTS`, `resolveTenantConfig`, `themeFactory`, and types. It does **not** export claims, and no consumer imports claims from the package. The `themeFactory` function only consumes `BrandConfig` (colour, typography, logo, motion, voiceover) — it has no concept of claims.

### Verified: design sidecars also orphaned

| File | Present on disk | Consumer |
|------|----------------|----------|
| `ra.design.md` | Yes (7,401 bytes) | None |
| `ra.motion.md` | Yes | None |
| `ra.scene.md` | Yes | None |
| `carsi.design.md` | Yes | None |
| `dr.design.md` | Yes | None |
| `nrpg.design.md` | Yes | None |
| `synthex.design.md` | Yes | None |
| `unite.design.md` | Yes | None |
| `john-coutis.design.md` | Yes | None |

The `synthex-design` skill is referenced in the claims register headers ("Read by the synthex-design skill at §2") but does not exist at `~/.claude/skills/synthex-design/`. The skill catalog at `~/.claude/skills/CLAUDE.md` does not list it.

### Verified: SEO/AEO/GEO gap from 2026-08-25 still open

The 2026-08-25 Synthex brand-agnostic SEO gap analysis (`UG-OG-20260825-SYNTHEX-BRAND-AGNOSTIC-SEO-V1`) identified three acceptance criteria. **None have been met:**

1. ❌ SEO/AEO/GEO stack does not consume per-brand configs from `@unite-group/brand-config`
2. ❌ `doNot` rules are not enforced in GEO/SEO content generation
3. ❌ Demo data fallback in `geo-readiness-service.ts` is not replaced or marked

No code changes have been made to any of the 17 listed SEO/geo/authority modules since the gap analysis was written.

## Blocker state change assessment

**Material change for Synthex brand-config:** Yes. The claims registers are now physically present in the working tree (checked out from `origin/main` during this tick). Previously they existed only in git history. This changes the audit surface — they can now be read, verified, and potentially wired into consumers.

**No material change for other projects:** CCW-CRM, CARSI, RestoreAssist, DR-NRPG, and Unite-Group platform narrative all have no new runtime, tracker, customer, commercial, or repository evidence in the prior 24 hours.

## Evidence classification and rights

- **Duplication:** This packet identifies a gap (claims register orphaning) that was not previously documented. The 2026-08-25 packet identified the brand-agnostic SEO gap but did not audit claims register consumption.
- **Contradiction:** None. The claims registers exist and are properly formatted, but are not consumed. This is an integration gap, not a contradiction.
- **Privacy:** No customer records or credentials were accessed. No PII is retained here.
- **Reference rights:** Not applicable — this is an internal knowledge audit.
- **Evaluation/training:** Suitable as an internal testing fixture for "brand-config consumption gap" discovery.

## Next owned move

The gap is architecturally bounded. Recommended next actions (draft-only, no production changes):

1. **Create a claims-reader module** (`packages/brand-config/src/claims-reader.ts`):
   - Import `resolveTenantConfig` from `./tenant-resolver`
   - Read `*.claims.md` sidecars via `import.meta.glob` or `fs.readFileSync`
   - Export `getApprovedClaims(brandSlug)` and `enforceForbiddenWords(text, brandSlug)`
   - This gives the SEO/AEO/GEO stack a single entry point for brand-aware claim enforcement

2. **Wire brand-config into the SEO stack** (draft-only):
   - Add `lib/seo/brand-config-integration.ts` as a thin adapter
   - Have GEO content generation call `enforceForbiddenWords()` on generated text
   - Have claim rendering call `getApprovedClaims()` instead of hardcoding

3. **Fix the demo data fallback** (draft-only):
   - Modify `getAnalysisHistory()` and `getScoreTrends()` in `lib/seo/geo-readiness-service.ts` to return `null` instead of fabricated data when no analyses exist
   - Add an explicit `isDemo: false` default

4. **Resolve the active campaign contract blocker**:
   - The two specified files (`2026-08-13-nexus-carsi-restoreassist-first-publishing-lane.md` and `evidence-manifest.json`) do not exist at the specified paths
   - The campaign evidence packets that DO exist are in the campaign directory but lack the manifest
   - This needs founder attention — the active campaign contract cannot be verified without these files

**Do not create production queue rows, merge PRs, deploy to production, or spend without explicit approval.** This packet is a read-only audit and a draft implementation proposal, not a production-ready fix.