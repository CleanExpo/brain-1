---
type: outcome
status: retained-evidence-packet
project: synthex
cluster: organic-growth-distribution
created: 2026-08-25
updated: 2026-08-25
owner: Margot
confidence: 0.92
external_use: prohibited-until-gates-pass
marker: UG-OG-20260825-SYNTHEX-BRAND-AGNOSTIC-SEO-V1
---

# Synthex brand-agnostic SEO gap analysis

**Unique receipt marker:** `UG-OG-20260825-SYNTHEX-BRAND-AGNOSTIC-SEO-V1`

## Verified decision

Synthex's SEO/AEO/GEO engine is live but **brand-agnostic and org-scoped**. The `@unite-group/brand-config` package (v0.1.0) defines 7 brands with complete voice, tone, forbiddenWords, doNot, audience, and defaultChannel configs, but the SEO/AEO/GEO stack does not import or apply any of these brand constraints. Additionally, the `geo-readiness-service.ts` falls back to fabricated demo data when no real analyses exist. This is a materially unverified state for a portfolio marketing engine.

**Acceptance criteria:**
1. The SEO/AEO/GEO stack consumes per-brand configs from `@unite-group/brand-config`
2. The `doNot` rules (e.g., "never present Unite Group as a single-vertical company", "never use clinical jargon without on-screen definition") are enforced in GEO/SEO content generation
3. The demo data fallback in `geo-readiness-service.ts` is replaced with real brand-aware analysis or marked explicitly

**Refusal criteria:**
- No modification to the GEO analysis engine logic
- No production contact to any brand teams without explicit approval
- No fabricated metrics (demo data fallback must be clearly labeled or disabled)

## One project and one gap

- **Project:** Synthex SEO/AEO/GEO demand generation
- **Commercial gap:** The Synthex SEO/AEO/GEO stack is org-scoped and brand-agnostic, with no per-brand configuration from `@unite-group/brand-config`. The geo-readiness service falls back to fabricated demo data when no real analyses exist, creating a potential "fabricated metrics" concern.

## Prior-24h evidence

**None exist.** The most recent organic-growth outcome is `2026-08-24-ccw-proof-case-reverify.md`. Synthex has no verified evidence packet from the prior 24 hours in the organic-growth directory.

## Repository/runtime evidence

### Verified live infrastructure

| Module | Location | Status | Lines |
|--------|----------|--------|-------|
| GEO readiness service | `lib/seo/geo-readiness-service.ts` | Live, debugged | 387 |
| Keyword seeder | `lib/seo/keyword-seeder.ts` | Live, traces from GBP | 169 |
| Rank tracker | `lib/seo/rank-tracker.ts` | Live, GSC-integrated | 312 |
| GEO analyzer | `lib/geo/geo-analyzer.ts` | Live, Princeton 9-tactic scoring | 2,765 |
| Tactic scorer | `lib/geo/tactic-scorer.ts` | Live, voice preservation | 789 |
| Authority analyzer | `lib/authority/authority-analyzer.ts` | Live, with connector tiering | 5,312 |
| GSC routes | `app/api/seo/search-console/` | Live, 11 routes | — |
| GEO routes | `app/api/geo/` | Live, 7 routes | — |
| Authority routes | `app/api/authority/` | Live, 5 routes | — |
| Cron jobs | `app/api/cron/` | Live, agency-tier1/2/hypercare | — |
| Brand config | `@unite-group/brand-config` (dist) | Live, 7 brands defined | 487 |

### Production health

```
GET https://synthex.social/api/health
HTTP 200
{
  "status": "healthy",
  "version": "2.0.1",
  "buildId": "15c1d97",
  "environment": "production",
  "checks": {
    "database": {"status": "healthy", "latency": 179},
    "cache": {"status": "healthy", "latency": 139},
    "environment": {"status": "healthy"},
    "resources": {"status": "healthy"}
  }
}
```

### Brand config state

The `@unite-group/brand-config` package (v0.1.0) is installed in node_modules and defines these brands:

| Brand | Slug | LegalName | Tagline | Forbidden words (subset) | DoNot rules |
|-------|------|-----------|---------|-------------------------|-------------|
| RestoreAssist (RA) | ra | RestoreAssist Pty Ltd | "Built in Brisbane for Australian tradies." | leverage, synergy, unlock value, streamline, revolutionise, AI-powered, utilise, DocuSketch, Encircle, Magicplan, Xactimate | "never abbreviate RA to 'RA'", "never use red as primary colour", "never create urgency — tradie already has it", "never use passive voice when active is available", "never name a competitor", "never use 'AI-powered' as filler" |
| Disaster Recovery (DR) | dr | Disaster Recovery Pty Ltd | "When the worst happens, ready answers." | — | "never trivialise loss", "never use red as primary colour" |
| NRPG | nrpg | NRPG | "Standards for the response network." | — | "never present NRPG as regulatory body — it is industry standard" |
| CARSI | carsi | CARSI | "Inspection-led training." | — | "never use clinical jargon without on-screen definition", "defaultChannel: youtube" |
| Synthex | synthex | Synthex | "Synthetic intelligence at production scale." | leverage, synergy | "never imply Synthex generates training data without consent", "never use stock AI-cliché imagery" |
| Unite Group | unite | Unite Group | "Connected service for the field." | — | "never present Unite Group as single-vertical" |
| John Coutis | john-coutis | John Coutis OAM | "Half a Body, Full of Life." | — | "never position JC before reader's problem", "never name a competitor" |

**Enforcement:** `assertSingleTenantBrand()` enforces 1:1 tenant↔brand per ADR-002. `resolveTenantConfig(slug)` resolves tenant to brand config. The `TENANTS` object includes all 6 Unite Group brands + `phill`.

### SEO/AEO/GEO engine state

#### No brand config import

The following modules do NOT import from `@unite-group/brand-config`:

```
lib/seo/metadata.ts
lib/seo/geo-readiness-service.ts
lib/seo/keyword-seeder.ts
lib/seo/rank-tracker.ts
lib/seo/technical-seo-service.ts
app/api/seo/geo-readiness/analyze/route.ts
app/api/seo/geo-readiness/history/route.ts
app/api/seo/geo-readiness/trends/route.ts
app/api/seo/audit/route.ts
app/api/seo/rankings/seed/route.ts
app/api/backlinks/analyze/route.ts
app/api/backlinks/prospects/route.ts
app/api/authority/citations/route.ts
app/api/authority/sources/route.ts
app/api/cron/seo-audits/route.ts
app/api/cron/geo-citation-monitor/route.ts
app/api/cron/gsc-auto-index/route.ts
```

The only imports of `@unite-group/brand-config` in the SEO/geo/authority/backlink space are:

```
app/api/cron/agency-tier1-weekly/route.ts → UNITE_WORKSPACE_SLUG
app/api/cron/agency-tier2-monthly/route.ts → UNITE_WORKSPACE_SLUG
app/api/cron/agency-hypercare-daily/route.ts → UNITE_WORKSPACE_SLUG
lib/agency/load-agency-brand-metrics.ts → UNITE_WORKSPACE_SLUG, SLUG_TO_BRAND
```

These only use `UNITE_WORKSPACE_SLUG = 'unite-group'` and `SLUG_TO_BRAND` mapping for agency reporting, NOT for SEO/AEO/GEO content generation.

#### Demo data fallback

`lib/seo/geo-readiness-service.ts` lines 86-258 contain:

```typescript
// Lines 86-142: DEMO DATA — getDemoHistory()
function getDemoHistory(): GeoAnalysisHistoryItem[] {
  return [
    {
      id: 1,
      contentUrl: 'https://example.com/blog/ai-trends',
      platform: 'all',
      overallScore: 78,
      citabilityScore: 82,
      structureScore: 75,
      multiModalScore: 60,
      authorityScore: 85,
      technicalScore: 72,
      createdAt: new Date(now.getTime() - 1 * 24 * 60 * 60 * 1000),
    },
    // ... more demo records
  ];
}

// Lines 229-258: History endpoint falls back to demo data when no analyses exist
export async function getAnalysisHistory(
  userId: string,
  limit: number = 20
): Promise<{ analyses: GeoAnalysisHistoryItem[]; total: number; isDemo: boolean }> {
  const analyses = await prisma.gEOAnalysis.findMany({ where: { userId } });
  if (analyses.length === 0) {
    const demoData = getDemoHistory();  // ← FABRICATED DEMO DATA
    return { analyses: demoData, total: demoData.length, isDemo: true };
  }
  // ... real analysis handling
}

// Lines 289-326: Trends endpoint falls back to demo data when no analyses exist
export async function getScoreTrends(
  userId: string,
  days: number = 30
): Promise<{ trends: GeoScoreTrend[]; period: { start: string; end: string; days: number }; isDemo: boolean }> {
  const analyses = await prisma.gEOAnalysis.findMany({ where: { userId } });
  if (analyses.length === 0) {
    const demoTrends = getDemoTrends(days);  // ← FABRICATED DEMO TRENDS
    return { trends: demoTrends, period, days, isDemo: true };
  }
  // ... real analysis handling
}
```

**Impact:** When the `prisma.gEOAnalysis` table is empty, the `/api/seo/geo-readiness/history` and `/api/seo/geo-readiness/trends` endpoints return hardcoded example URLs (`example.com/blog/ai-trends`, `example.com/blog/seo-guide`) with pre-computed scores. The `isDemo: true` flag is returned, but the API returns demo data to authenticated, paid users even when no real analyses exist.

#### Org-scoped vs. brand-scoped

The SEO/AEO/GEO engine uses:

- `prisma.organization` with `organizationId` (org-scoped)
- `prisma.gBPLocation` (GBP locations, org-scoped)
- `prisma.gSCProperty` (GSC properties, org-scoped)
- `userId` for geo-readiness (user-scoped, not org-scoped)

The `@unite-group/brand-config` uses:

- `BrandSlug` (brand-scoped: ra, dr, nrpg, carsi, synthex, unite, john-coutis)
- `TenantSlug` (1:1 tenant↔brand per ADR-002: ra/dr/nrpg/carsi/synthex/unite individually)
- `resolveTenantConfig(slug)` returns brand config

**Gap:** There is no mechanism to map an `organizationId` to a `brandSlug` for SEO/AEO/GEO content generation. Each brand would need its own organization record, and the SEO engine would need to be brand-aware.

## Blocker state change assessment

**No material change** in the prior 24 hours. The Synthex repo is on `feat/ops-product-aug18-v3` (21 commits ahead of origin/main, latest merge `42e6320e`). The SEO/AEO/GEO code is unchanged since the merge base. No new outcome files exist since 2026-08-24.

## Evidence classification and rights

- **Duplication:** This packet identifies a gap that was not previously documented. No prior organic-growth outcome exists for Synthex SEO/AEO/GEO from the prior 24 hours.
- **Contradiction:** None. The brand configs exist and are properly typed, but are not consumed by the SEO/AEO/GEO engine. This is an integration gap, not a contradiction.
- **Privacy:** No customer records or credentials were accessed. No PII is retained here.
- **Reference rights:** Not applicable — this is an internal knowledge audit.
- **Evaluation/training:** Suitable as an internal testing fixture for "brand-agnostic SEO engine" gap discovery.

## Next owned move

The blocker is architecturally complex (requires org↔brand mapping, brand config consumption, per-brand enforcement of voice/forbidden words), but the gap is well-defined and the fix is bounded. Recommended next actions:

1. **Draft-only implementation proposal:** Add a `lib/seo/brand-config-integration.ts` that:
   - Imports `resolveTenantConfig` from `@unite-group/brand-config`
   - Maps `organizationId` to `brandSlug` via tenant resolver
   - Provides per-brand `voice`, `tone`, `forbiddenWords`, `doNot` hooks to GEO/SEO service functions
   - Adds `isDemo: true` only when truly no analyses exist OR no brand config is applicable

2. **Inline the demo data flag:** Modify `getAnalysisHistory()` and `getScoreTrends()` to return `isDemo: false` by default, with a more conservative fallback to null instead of fabricated data.

3. **Create a sandbox test:** Add `app/api/cron/test-brand-seed/route.ts` to seed a synthetic "unite-group" org with all 6 portfolio brands, analyze a piece of content per brand, and verify brand-specific forbidden words and voice enforcement are applied.

**Do not create production queue rows, merge PRs, deploy to production, or spend without explicit approval.** This packet is a read-only audit and a draft implementation proposal, not a production-ready fix.