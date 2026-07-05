---
type: outcome
created: 2026-07-06
---

# Outcome — Floor-Care in RestoreAssist: feasibility answer (2026-07-06)

**Question (founder):** what is required to add the Carpet Cleaning / Floor Care industry to RestoreAssist.app?

**Answer: don't extend RestoreAssist — fork its neutral shell into a new floor-care field tool.** Two read-only recon agents, all claims file-cited (full returns in session task outputs).

**RestoreAssist coupling audit.**
- Neutral, reusable shell ≈45 of 120+ Prisma models: Account/User/Organization/Workspace (multi-tenant, DB-per-workspace via `lib/tenant/provision.ts`), full invoicing stack + Xero, Estimates, CostLibrary, SubscriptionTier/Stripe, media, notifications, support, audit (schema.prisma:891, 4490+).
- Restoration-welded ≈70 models on the `Inspection` spine (schema.prisma:1892): MoistureReading, WaterDamageClassification, Mould/Fire/Storm/Biohazard assessments, ClaimAnalysis, InsurerProfile (schema.prisma:7491), IicrcChunk standards RAG. Vocabulary pervasive: IICRC in 364 files, S500 in 284, moisture 292 — ~15% of the codebase.
- AI prompts baked into code (`lib/ai/claim-type-prompts.ts` hardcoded switch; `lib/reports/generate-report-ai.ts`); branding hardcoded (`lib/brand.ts`); pricing single-line (`lib/pricing.ts`).
- No `industry`/`vertical` flag exists anywhere. `ClaimType.CARPET` (schema.prisma:2114) is a TRAP seam: it is carpet-as-water-damage restoration (standingWaterHours, delamination), not the floor-care industry. That slice correctly stays in RA.
- Verdict: white-label fork. Threading an industry flag through ~70 models and 300+ files is worse than forking the shell and rebuilding the domain layer.

**Head start already in the estate.**
- CARSI main carries 15 legacy IICRC carpet courses + 2 new floor-care programs — one PUBLISHED at $1,295/mo (`floor-care-onboarding-operational-readiness`, 12 modules, `docs/onboarding/floor-care/00-program-overview.md`), quizzes seeded; deliberately non-IICRC (commit `0ec22e7e` excludes them from CEC display).
- Concierge OS spec already designates carpet cleaning as the CCW vertical: "Case = cleaning job; provider panel = operators" (`spec.md:234`), CARSI as credentialing source (`spec.md:236-237`), RestoreAssist as the field-tool→pack precedent (`spec.md:231-232`). Phase-4 notes-only; R5 (shared vs isolated CRM data plane) unresolved. Gate doc mandates one-vertical-per-branch/repo.

**Build shape (from the audit, S/M/L):** [L] floor-care domain spine (job/maintenance-program replacing insurance-claim) · [L] floor-care prompts + standards content replacing IICRC/S500 RAG · [M] re-seed forms/cost-DB/materials · [M] de-hardcode branding/pricing into config (benefits RA too) · [S] UI copy/dashboards.

**Governance tie-in:** this is the Carpet vertical's field tool per [[05-master-plan-v4-delta]] (grill-resolved today): activation gate = CCW cash flow + Toby signed as rev-share operator + no open security incidents. Build is SHAPED now, not started: sketch at [[06-floorcare-field-tool]], grill next per vault hard rule 1.
