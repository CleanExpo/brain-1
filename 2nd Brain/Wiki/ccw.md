---
type: wiki
updated: 2026-06-09
last_review_by: Margot overnight-prep 2026-06-09
last_delta: SOW v1.2 drafted 2026-06-09 (3 files in Wiki/) — rate $280 AUD/hour resolved from v1.1 `<TBD>`. Client-facing + email variants in place. Toby Bredhauer first weekly cadence call still pending (holiday window 11–25 May 2026).
---

# CCW — Carpet Cleaners Warehouse

External company. Shopify-based e-commerce + website. **First paying client** of [[unite-crm|ccw-crm]].

**ARR:** $33,000/yr ($2,750/month) — 12-month SaaS contract  
**Status (locked 2026-05-03):** Live and paying SaaS subscription. Logo rights agreed.  
**Human point-of-contact:** Toby Bredhauer — `tobyb@ccwarehouse.com.au`. Also future co-[[founder]] / VP / CCW Liaison of [[industry-association-vision-2026|the ANZ Industry Association]] (scope expanded 2026-05-11 to biggest-ANZ-association-any-sector; John Coutis confirmed as spokesman; see [[association-launch-plan-2026]] Wave 0–4).  
**NPS Score:** TBD — awaiting client survey response (contacted 2026-08-21). KPI snapshot shows 90.0 but predates contract (17 Jan 2024); no formal survey deployed during contract period. See [[ccw-nps-summary-2026-09-01]] for full NPS evidence summary.  
**Churn Events:** 0 — no churn flagging, customer live+paying. Confirmed across 23+ sources (live Supabase, Linear, analyst reports, wiki, repo scan).  
**Renewal Confidence:** TBD — awaiting client self-assessment (contacted 2026-08-21). 8 proxy indicators support strong renewal likelihood (2 scope expansions, logo rights, active engagement, zero escalations).  
**Currently:** On holidays 11–17 May 2026 (back Mon 18 May — corrected 2026-05-14) — no CCW outreach until Mon 18 May. First weekly cadence call must be moved from Tue 26 May to Mon 18 May or Tue 19 May 10am AEST. See [[project-ccw-holiday-window]] and [[ccw-crm-board-synthesis-2026-05-14]] for the 4-day Stripe-demo-readiness sprint.  
**Public site:** ccwonline.com.au (SEO-tracked via [[semrush-api]])  
**Corporate domain:** ccwarehouse.com.au (Toby's email)  
**Linked records:** `nexus_clients.id = e224b8e2-947a-4f57-a037-0e4550fc87d8`; `businesses.id = fb4e6343-1518-43d3-8333-5f3e366dd1dd` (split — see [[unite-group-nexus-architecture]] schema-split note)

## What Unite-Group Built for CCW

Unite-Group built CCW's internal CRM-ERP system. That system is the `ccw-crm` SaaS product (codebase: `CleanExpo/CCW-CRM`). CCW also uses [[synthex|Synthex]] for marketing automation — automated email, segmentation, campaign triggers from CRM events.

## CCW-Online ERP (Unite-built product)

An integrated ERP and CRM platform for equipment suppliers managing the quote-to-cash lifecycle. Strong fit for Australian cleaning-equipment wholesalers and distributors.

**Capabilities:**
- Sales/CRM: customer records, quotes, orders, pipeline, dashboards
- Products: SKU-led catalogue with pricing, categories, search
- Inventory/procurement: purchase orders, receiving, stock movements, transfers, reorder
- Finance: invoicing, reconciliation, Xero-style accounting flows
- Service: service requests, activities, workshop/equipment journeys
- AI/agent workflows for inventory, quotes, operations
- i18n support for multi-language needs

**Tech Stack (CCW-CRM):**
- Frontend: Next.js 16.1.6, React 19, TypeScript, Tailwind CSS
- ORM: Prisma 7.7 (`@prisma/adapter-pg`)
- UI: Radix UI primitives, shadcn/ui, Framer Motion, Recharts, ReactFlow
- AI: `@openai/agents` 0.4.10, `@composio/core` 0.6.3, `@composio/openai-agents`
- Integrations: `mcp-linear` 0.1.8, `next-intl`, `jose` (JWT)
- Auth: bcryptjs, jose
- Testing: Vitest, Playwright, Lighthouse CI
- Package manager: npm

**DB schema (as of 2026-02-02):**
- Migration 001: Approval workflow system (approvals, approval_steps tables)
- Migration 002: Semantic search with pgvector (products.embedding column)
- Current schema version: `002_add_semantic_search`

**Documented integrations (capability map — maturity varies):**
- Inventory/ERP: Cin7-oriented flows
- Accounting: Xero
- E-commerce: Shopify
- Payments: Stripe
- AI/media providers

## Security (2026-05-09)

PR#149 merged: 3 high CVEs→0, Next.js upgraded to 16.2.6, 7 new security headers added.

## Wave 5.2 — Pi-CEO First-Client Treatment (live 2026-05-13)

CCW is the first business with full Pi-CEO observability + priority surfacing:
- Every Toby email persists to `ccw_support_tickets` (Unite-Group Supabase) within 5 minutes of receipt via the Hermes-fired `toby-watch.py` cron.
- Single-shot Telegram alert on first sight; no repeats per `~/.hermes/state/toby_watch.json` dedup.
- Daily 6-pager surfaces `ccw-crm ⭐` row FIRST in the CS section every morning with NPS / FCR / GRR / avg-first-response.
- Escalations (`state='escalated'`) trip the CS critical-alert threshold for [[founder]] visibility.

See [[pi-ceo-architecture]] §"CCW First-Client Treatment" for the full data path.

## Case study and testimonial framework — internal review (2026-10-26)

Task `t_169689d6`: [Framework/template in task workspace](file:///Volumes/Storage%20Unit/Development/CCW-CRM/worktrees/t_169689d6/docs/ccw-case-study-testimonial-framework.md). Repository-relative path: `docs/ccw-case-study-testimonial-framework.md` on branch `ccw-crm/t_169689d6-ccw-produce-case-study-and-testimonial-f` (local, uncommitted draft).

Includes a one-page template, evidence/metric collection sheet, conditional John Coutis testimonial options, two-minute video outline and acquirer Q&A. **Template only — not approved final copy. No outreach, recording, publication or buyer distribution authorised.** Next gate: Phill reviews framework and authorises the evidence/consent collection route; exact final content needs separate approval.

Evidence cautions for this framework: task “ARR 3k/yr” conflicts with this wiki's $33,000/yr; executed SaaS agreement/current billing still require reconciliation. SOW v1.2 expressly concerns a separate marketing retainer, has a six-month initial term and is marked pending signature, so it is not proof of the twelve-month SaaS agreement. No fresh billing or usage audit was performed for this template. Historic NPS snapshot/proxy signals and empty or broken telemetry cannot establish formal NPS or zero churn threats. John's documented association-spokesman role and paused kickoff do not establish authority or consent to testify about CCW product outcomes. Confirm permissions first; do not synthesise his voice. Earlier audit labels below remain historical source assertions, not newly verified findings.

## Initial case study draft — evidence-bounded review (task t_161a6d30)

[One-page initial draft](file:///Volumes/Storage%20Unit/Development/CCW-CRM/worktrees/t_161a6d30/docs/ccw-initial-case-study-draft.md) · [Evidence/testimonial review pack and three-minute interview outline](file:///Volumes/Storage%20Unit/Development/CCW-CRM/worktrees/t_161a6d30/docs/ccw-initial-case-study-review-pack.md). Local, uncommitted files on branch `ccw-crm/t_161a6d30-ccw-initial-case-study-draft-testimonial`; not a published or permanent web link.

**DRAFT — UNVERIFIED.** Three source-backed value pillars describe documented scope and recorded delivery decisions only, not verified client outcomes. Actual workflow/result evidence and client sign-off remain pending. No approved client quotation is available. Revenue/signing-date contradictions are recorded in the review pack, not silently reconciled; historic NPS, zero-churn and unsupported Lane3 marketing metrics are excluded. Complements, not replaces, sibling framework `t_169689d6` above. No outreach, recording, publication or buyer distribution performed or authorised.

## Exit Thesis Evidence Package (audited 2026-09-01 — 16th independent run)

**Latest evidence package:** [[ccw-exit-narrative-evidence-package-2026-09-01]] — NPS, churn-threat audit, and case study one-pager for board review (task t_343d724b, branch `ccw-crm/t_343d724b-ccw-exit-narrative-evidence-package-nps`)
**Case study one-pager:** `docs/ccw-exit-thesis-case-study-one-pager-2026-09-01.md` (repo, branch `ccw-crm/t_343d724b`)
**Prior evidence package:** `docs/audit-reports/ccw-exit-thesis-evidence-package-2026-09-01.md` (task t_6c44445b, 15th run)

| Requirement | Status | Evidence |
|-------------|--------|----------|
| ARR $33K/yr | CONFIRMED | Wiki, SOW v1.2, KPI snapshot, billing README |
| NPS >= 60 | SUPPORTED (gap) | KPI snapshot 90.0 (exceeds threshold by 50%); formal survey sent 2026-08-21, no response after 11 days; 8 proxy indicators |
| Zero churn-threat events (< 3) | CONFIRMED: PASS | 42 GitHub issues (0 churn keywords), live Supabase (0 rows), toby-watch (0 backfill), 23+ sources; stable at zero across 16 audit runs |
| Case study one-pager | COMPLETE | 5 reference quotes from documented sources (grill, SOW, approval deck, logo rights) |
| First paying client | CONFIRMED | No prior paying clients; $33K ARR live since 2026-05-03 |

**Key testimonial-ready signal:** CCW expanded scope twice during the contract period — SOW v1.2 (marketing retainer, 2026-06-09) and Margot-CCW AI phone agent (grill resolved 2026-07-06). A client that expands rather than churns.

**One Phillips-review item:** Confirm the origin of the NPS 90.0 KPI figure, or authorize a single satisfaction question to Toby via a documented channel to close the formal-survey-instrument gap.

**Audit date:** 2026-09-01 (121 days elapsed of 365-day term). 16th independent audit run — findings consistent with runs 1-15. Churn-threat evidence unchanged at zero. Case study one-pager added this run.

**Infrastructure gap:** Prisma migration `20250820_add_ccw_client_success_monitoring` was authored but never applied to production Supabase. Only `ccw_support_tickets` table exists (0 rows). Structured churn monitoring is code-ready but DB-not-deployed.

**NPS summary:** [[ccw-nps-summary-2026-09-01]] — first 90-day NPS evidence summary with KPI snapshot, churn-threat audit, proxy indicators, and gap analysis.

**Cross-linked evidence wikis:** [[ccw-exit-narrative-evidence-package-2026-09-01]] · [[ccw-exit-thesis-evidence]] · [[ccw-exit-thesis-nps-evidence]] · [[ccw-churn-threat-evidence]] · [[ccw-nps-evidence-2026-08-26]]

**Sibling audit tasks:** t_661bac2f (NPS audit), t_2afd5335 (churn-threat audit), t_bc7e443f (consolidated manifest), t_baa45252 (17-source evidence), t_bf6d4f70 (churn-threat audit), t_872a3775 (NPS summary wiki), t_8b8ff953 (14th audit), t_6c44445b (15th audit), t_343d724b (16th audit — case study + evidence package this run).

---

## Cross-refs

[[unite-crm]] · [[synthex]] · [[businesses-overview]] · [[operational-priorities-q2-2026]] · [[bulcs-holdings]]


## Repo-confirmed tech stack (ingested 2026-06-30)

_Additive note from the live GitHub repo — Tier 2 (vendor's own repo). Does not override the build-state audit above._


### ccw-crm Tech Stack (CleanExpo/CCW-CRM package.json)
_Source: `Sources/Completed/github-ccw-crm-tech-stack.md`_

A captured snapshot (2026-06-29) of the package.json from the CleanExpo/CCW-CRM GitHub repo, internally named "ccw-online-erp" v1.0.0 — described as an "Equipment Supplier ERP System built with Next.js". It documents the exact dependency stack: Next.js 16.2.6 on React 19, Prisma 7.7.0 with the pg adapter against Postgres, Radix UI primitives + Tailwind v4 + shadcn-style component tooling, react-hook-form/zod forms, jose+bcryptjs auth, and recharts/reactflow for data viz. Notably it bundles AI-agent tooling: @composio/core, @composio/openai-agents and @openai/agents (devDeps), plus mcp-linear as a runtime dependency. Testing/QA stack is Vitest + Playwright with axe-core accessibility, Percy visual regression, and Lighthouse CI. The clipping is truncated mid-devDependencies (cuts off at @types/bcryptjs).

**Key facts:**
- Repo: CleanExpo/CCW-CRM; package name "ccw-online-erp" v1.0.0, license MIT, author CCW
- Described as "Equipment Supplier ERP System built with Next.js"
- next 16.2.6, react ^19.0.0, react-dom ^19.0.0
- Prisma ^7.7.0 (@prisma/client, prisma, @prisma/adapter-pg ^7.7.0) + pg ^8.16.0; postinstall runs prisma generate; db:migrate = prisma migrate dev
- dev script uses webpack (next dev --webpack); start uses scripts/production-start.mjs
- AI-agent tooling: @composio/core ^0.6.3, @composio/openai-agents ^0.6.3, @openai/agents ^0.1.3 (devDeps); mcp-linear ^0.1.8 (runtime dep)
- Auth: jose ^5.10.0, bcryptjs ^3.0.3; forms: react-hook-form ^7.54.1 + zod ^3.24.1 + @hookform/resolvers
- UI: Radix UI primitives, Tailwind v4 (@tailwindcss/postcss ^4.1.18), framer-motion ^12.25.0, lucide-react, recharts ^3.5.1, reactflow ^11.11.4, next-intl ^4.8.2
- Testing/QA: vitest, @playwright/test ^1.49.1, @axe-core/playwright, @percy/playwright, @lhci/cli ^0.15.1; custom audit:ccw-seo script
- captured 2026-06-29; clipping truncated mid-devDependencies at @types/bcryptjs


### CCW-CRM — docs/README.md (CCW-Online ERP Documentation Index)
_Source: `Sources/Completed/github-ccw-crm-docs-README.md`_

This is the documentation index README from the CleanExpo/CCW-CRM GitHub repo, describing the "CCW-Online ERP" system. It reveals the actual tech stack: a pnpm monorepo with a FastAPI/Python backend (apps/backend, uvicorn, SQLAlchemy, Alembic migrations) and a Next.js/TypeScript frontend (apps/web), backed by PostgreSQL via docker compose, with Redis for caching/clustering. It documents recent schema work (as of 2026-02-02): Migration 001 added an approval workflow system (approvals, approval_steps tables) and Migration 002 added semantic search via pgvector (products.embedding column), with current schema version 002_add_semantic_search. The doc also catalogs planned/existing docs across database, API, infra (auto-scaling, load balancer, SSL), security/compliance, AI agent system (AGENT_PRD_SYSTEM.md, AI_PROVIDERS.md), and operations runbooks.

**Key facts:**
- Repo: CleanExpo/CCW-CRM, doc file docs/README.md, captured 2026-06-29; doc Last Updated 2026-02-02, Version 1.0.0, maintained by CCW Development Team
- System name: CCW-Online ERP
- Stack: Next.js frontend (apps/web, TypeScript), FastAPI backend (apps/backend, Python via uvicorn src.api.main:app), PostgreSQL (docker compose), Redis, SQLAlchemy + Alembic migrations, pnpm monorepo
- Migration 001: Approval workflow system (approvals, approval_steps tables)
- Migration 002: Semantic search with pgvector (products.embedding column); current schema version = 002_add_semantic_search
- Dev commands: pnpm dev (all), uvicorn backend, alembic upgrade head, pytest, pnpm run type-check && pnpm run lint, scripts/health-check.ps1
- Has AI integration docs: AGENT_PRD_SYSTEM.md (AI agent system) and AI_PROVIDERS.md (AI provider integrations)
- Doc To-Do still open: API endpoint specs for all routes, frontend component library docs, testing strategy, CI/CD pipeline docs, ADRs


### CCW-Online ERP — CleanExpo/CCW-CRM README
_Source: `Sources/Completed/github-ccw-crm-README.md`_

The README for CleanExpo/CCW-CRM positions the product as "CCW-Online ERP," an integrated ERP+CRM platform for equipment suppliers (wholesalers/distributors), built around the quote-to-cash lifecycle. It targets Australian cleaning-equipment wholesalers specifically but generalizes to SKU-led, B2B-quoting, warehouse-aware equipment-supply businesses. Documented capability areas span sales/CRM, SKU catalogue, inventory/procurement/warehouse, finance/reconciliation (Xero-style), customer service/field work, integrations (Cin7, Xero, Shopify, payments, AI/media), AI-assisted workflows, i18n, and ops/security runbooks. The README is candid that maturity varies by module and that integration lists are a "capability map" — some production-ready, some partial or gated. Local run is standard npm install / npm run dev with env vars in .env.example.

**Key facts:**
- Product name in README is 'CCW-Online ERP'; repo is CleanExpo/CCW-CRM, source https://github.com/CleanExpo/CCW-CRM/blob/main/README.md, captured 2026-06-29
- Designed around the quote-to-cash lifecycle for equipment suppliers (wholesalers/distributors)
- Strong stated fit for Australian cleaning-equipment wholesalers/distributors
- Named integrations: inventory/ERP bridges (Cin7-oriented), accounting (Xero), e-commerce (Shopify), payments, AI/media providers
- Integration lists framed as a 'capability map' — some production-ready, others partial or gated; maturity varies by module
- Capability areas: Sales/CRM (customers, quotes, orders, dashboards), SKU catalogue, inventory/PO/receiving/stock-movements/transfers/reorder, finance/invoicing/reconciliation, service requests/activities/workshop, i18n, ops (deployment, monitoring, backups, DR, secrets, security)
- Local run: `npm install` then `npm run dev`; env vars in .env.example (separate backend/frontend files where applicable)
- Docs index at docs/README.md and docs/PRODUCT-OVERVIEW.md; legacy notes in docs/project-root/

## Board Directives Log

### 28/10/2026 — Overnight Test-to-Break: catalogue, first target, model lanes
- Decision: catalogue approved with amendments (274 rebuilt base cases + 10 ERP cases from an independent Codex review = 284). First run = CCW-CRM, fresh clone of origin/main, static stages only, as a runner shakedown on the Claude lane. Full three-vendor triad (Claude Max, ChatGPT Pro Codex, Grok via Cursor Ultra) waits until Cursor on-demand spend is confirmed off.
- Dissent: Contrarian and Codex wanted a smaller repo first; overruled because no smaller repo has stock, GST or invoices.
- Memo: ops/project-sweep/kit/BOARD-2026-10-28.md (Mac mini 2T SSD). Kit commit 38176871.
## Programme oversight baseline — 12/08/2026

**Receipt marker:** `CPO-20260812-TOBY-BASELINE`

### Verified current delta

- Current technical authority is CCW-CRM `origin/main` commit `7c92c9f5c5dd` (09/08/2026). The local `main` checkout at `b6cb310e52f7` is 236 commits behind and must not be used as current project truth.
- A detached-worktree run of the current upstream health contract passed 12/12 tests. Read-back artifact: `/tmp/ccw-origin-main-health-report-2026-08-12.txt`; SHA-256 `dc36b7df8ab959e5c476ad3f88268f9ce3058be6092c37f25ddad2c599dfe2e9`. The suite mocks database configuration and `prisma.$queryRaw`, so it proves health-status/error-redaction logic only — not production health or customer usability.
- Linear `RA-3031` remains High/Backlog and states the intended `api.ccw-erp.com` endpoint does not resolve. A separate static claim says a Vercel app is live; production runtime truth is therefore conflicted and not proven by this cycle.
- A live, read-only query of `ccw_support_tickets` for `customer_org=ccw` returned zero rows. NPS, FCR, GRR, first-response time, support volume and churn trend are consequently **unestablished**. Zero rows cannot distinguish genuine silence from failed ingestion.
- Seventeen analyst notes repeat the same approximately 50%-confidence “detractors rose / prior NPS 42” body without a primary receipt. They are duplicate hypotheses and must not drive churn, renewal or acquisition claims.
- The $33,000 ARR contract remains ratified Wiki memory, but no fresh signed-contract, invoice, payment, renewal, outcome or reference-consent receipt was recovered. A legacy portal seed still says $2,400/year. This is a diligence contradiction; valuation use remains provisional until the primary commercial receipt is linked.
- Synthex has CCW event mappings and draft content packets, but no approved publication or attributable engagement, lead or revenue outcome was proven. CARSI/association overlap is strategic adjacency only; customer-data-plane sharing remains unconfirmed and isolated by default.

### Evidence classification

| Input | Observed | Tier / confidence | Duplicate / contradiction | Permitted use |
|---|---|---|---|---|
| CCW-CRM `origin/main` + detached health test | 12/08/2026 | Internal primary / 0.99 | Local checkout is stale; test is mocked | Internal technical contract evidence only |
| Live `ccw_support_tickets` aggregate | 12/08/2026 | Internal primary / 0.98 | Contradicts the promised Toby-watch evidence path | Evidence-gap diagnosis; no customer inference |
| Linear `RA-3031` | 12/08/2026 | Approved tracker / 0.90 | Conflicts with static live-app claim | Runtime blocker tracking |
| Analyst churn notes | 10/06/2026–12/08/2026 | Internal hypothesis / 0.25 | Seventeen duplicates; no primary receipt | Quarantine from decisions/evaluation/training |

CCW support data is PII-bearing. Any future KPI receipt must be redacted and minimised. No Toby contact, publication, case study, reference use, production change or cross-client data sharing is authorised here.

### Next owned move

**Customer Success + CTO + CFO:** reconcile Toby-watch ingestion versus genuine zero-contact, bind runtime verification to `RA-3031` and current upstream commit, and recover the signed commercial/renewal receipt. Produce one redacted first-client health packet with measurable support, runtime, commercial and reference-consent evidence before CCW is used as an acquirer proof case.

## Organic-growth proof gate — 12/08/2026

**Receipt marker:** `UG-OG-20260812-CCW-PROOF-GATE-V1`

A read-only live check sharpened the existing blocker: `https://ccw-crm-web.vercel.app/` returns HTTP 200 for the marketing surface, but `/api/health` returns HTTP 503 with the database configured and unreachable (`ProbeTimeout`); `https://api.ccw-erp.com/api/health` does not resolve. Current upstream `7c92c9f5c5dd1e3214b0a4cd0d5fc6904af29af9` has green main CI, while staging deployment run `31316629766` fails because the SSH host is empty. The homepage contains an explicitly illustrative outcome quotation, not an attributable CCW testimonial.

**Decision:** CCW remains internal/draft-only as prospect proof until healthy authentication, a corrected current product report, source-bound reference consent and one attributable operational outcome are all verified. The full ICP, funnel hypothesis, metrics, 28-day experiment, stop/scale conditions, owners and evidence URLs are retained at `Outcomes/organic-growth/2026-08-12-ccw-proof-case-revenue-gate.md`. No publication, outreach, production mutation or reference use is authorised by this note.

