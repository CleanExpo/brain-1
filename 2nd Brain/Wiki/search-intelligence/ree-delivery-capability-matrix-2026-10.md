---
type: wiki
title: Client-delivery capability matrix — what Unite-Group + Synthex can sell today (16/10/2026)
description: Which client services Unite-Group (CRM, AI Websites, site agent, drip) and Synthex (diagnostics, onboarding, provisioning, Studio approvals, reports, GBP/GSC, real-photo library, video) can deliver today — REAL/PARTIAL/STUB per service with file evidence and the gap to sell it
updated: 2026-10-16
tags: [synthex, ree, wave-2]
---

# Client-delivery capability matrix — what Unite-Group + Synthex can sell today (16/10/2026)

> Distilled from research lane `W1-ecosystem-core` (16/10/2026, Codex, read-only). Evidence classes: O observed · A authoritative · I inference · L lead. Lane facts not re-opened by the coordinator remain lane-sourced. Full report: `Sources/Completed/2026-10-16-synthex-ree/W1-ecosystem-core.md`.

### 1. TL;DR

- **I:** Sell scoped, human-reviewed diagnostic, onboarding and content services first. No inspected evidence establishes reliable unattended client delivery across the whole engine.
- **O:** `unite-group.in/`, `/aiw` and `/pricing` all redirect anonymous visitors to sign-in. The proposed public AI Website demonstration is not available at those URLs.
- **O:** Synthex’s public homepage offers a free Opportunity Map; `/pricing` describes scoped pilots and retainers without numeric prices. This fits managed delivery better than SaaS resale.
- **O:** The website engine is substantial: Synthex resolves connected GBP accounts, generates validated HTML/JSON-LD, and exposes REST/MCP entry points. Deployment, complete-site operations and client acceptance remain separate work.
- **O:** Unite-Group has an embeddable agent, site keys, durable quotas and consent-aware lead enrolment. `/aiw` is unwired; drip sending is explicitly gated; per-client commercial quotas are incomplete.
- **O:** Synthex client-org provisioning is transactional and idempotent, but its Clients dashboard calls a retired data client that throws. These are different client models, not one finished portal.
- **O:** Agency report crons are internal-workspace snapshots; monthly/daily AEO queries are portfolio-wide. Do not sell these as isolated client outcome reports.
- **O/I:** Brand configuration, 310 indexed reference images, one registered carpet-cleaning LoRA, video tooling and scoped MCP tools reduce assembly work. They do not prove rights for every client, production reliability or a competitive moat by themselves.
- **I:** Consolidate responsibility rather than databases: Unite-Group for operator CRM, Synthex for marketing delivery, CCW-CRM for CCW commerce. Use explicit identity mappings and permission boundaries.
- **I:** Prioritise the public acquisition-to-owned-lead seam, one sellable evidence packet, tenant-safe approvals/reporting, and measured fulfilment costs before a broad agent fleet or free-site promise.

#### F1 — public acquisition surfaces

**O, fresh HTTP checks 16/10/2026; no forms submitted:**

| Requested URL | What loaded | Prospect implication |
|---|---|---|
| [Unite-Group homepage](https://unite-group.in/) | Final HTTP 200 at `/auth/login?redirectTo=%2F`; Google/email sign-in | No public service offer or price visible in fetched HTML. |
| [AIW](https://unite-group.in/aiw) | Web tool could not access it; curl succeeded, final HTTP 200 at `/auth/login?redirectTo=%2Faiw` | Not a functioning public AIW demonstration at this URL. |
| [Unite-Group pricing](https://unite-group.in/pricing) | Final HTTP 200 at login with pricing redirect | No public numeric price observed. |
| [Synthex homepage](https://synthex.social/) | HTTP 200; free-map acquisition page | CTAs lead to `/opportunity-map`; controlled-pilot positioning. |
| [Synthex pricing](https://synthex.social/pricing) | HTTP 200; pilot scoping, approved production, scoped retainer | No numeric prices observed; current CTA leads to the map. |
| [Opportunity Map](https://synthex.social/opportunity-map) | HTTP 200; website/context intake form | Free, no-login entry; generation and handoff were not exercised. |

**O:** Web-indexed pricing content was older and showed a contact CTA; fresh curl showed the map CTA. Fresh HTTP evidence governs this report. **L:** Homepage assertions about universal approval enforcement and tenant isolation are marketing claims, not verified service guarantees. **I:** The quickest funnel uses the existing Synthex map, followed by a clearly scoped Unite-Group service; do not wait for a new public platform. No visual/UI acceptance is claimed from HTML fetching.

#### Client-delivery capability matrix

**O evidence / I commercial classification and gaps**, as at 16/10/2026. REAL subcomponents remain conditional on access and a successful service rehearsal.

| Service | Where it lives / file evidence | REAL/PARTIAL/STUB | Gap to sell it | Effort |
|---|---|---|---|---|
| Paid evidence diagnostic | S `app/api/opportunity-map/route.ts`; `lib/seo/pagespeed-service.ts`; L4 | REAL primitives; PARTIAL service | Human-checked packet, defined scope, named reviewer, measured preparation time. | S |
| Brand onboarding | S `lib/brand-dna/extractor.ts`; `packages/brand-config/src/types.ts` | REAL extraction; PARTIAL approved brief | Confirm inferred audience/voice, rights, business facts and conversion goal. | S |
| Prospect-to-sales handoff | S `app/api/opportunity-map/handoff/route.ts` | REAL local capture; PARTIAL cross-system handoff | Owner, response SLA, receipt and explicit U/S identity mapping. | S–M |
| Managed website/page creation | S `lib/ai-websites/generate-for-org.ts`; `app/api/ai-websites/generate/route.ts` | PARTIAL | Complete pages, real brand rules, domain/deploy, QA, rollback, maintenance terms. | M |
| Public AIW sales demo | U spec; `apps/web/src/proxy.ts`; live `/aiw` | PARTIAL | Build/wire approved public page and prove lead-to-review journey. | M |
| Embedded chat reception | U `apps/web/public/widget/nexus-agent.js`; `src/app/api/agent/route.ts` | REAL implementation; PARTIAL service | Approved corpus, strict origins, tenant lead binding, live test and escalation. | M |
| Browser voice reception | U `apps/web/src/app/api/agent/voice/signed-url/route.ts`; founder queue | PARTIAL | Activation prerequisites, real widget session, consent/cost/quality checks. | M |
| Phone/SMS receptionist | U AIW spec, §2/§4 gaps | STUB at offer/spec level | No complete telephony service evidenced; provider/consent/number operations required. | L |
| Lead capture and operator CRM | U `apps/web/src/app/api/leads/route.ts`; `src/lib/crm/approval-lifecycle.ts` | REAL founder tooling; PARTIAL client isolation | Business/tenant identity, assignment, permissions and fulfilment receipt. | M |
| Email nurture | U `apps/web/src/lib/campaigns/drip-processor.ts`; `src/app/api/cron/drip-process/route.ts` | PARTIAL, live-send gated | Verified sender, suppression/unsubscribe path, retries and controlled recipient proof. | M |
| Site-agent service plans | U `apps/web/src/lib/site-agent/plan-quota.ts` | PARTIAL | Founder-approved limits/prices; per-client plan mapping and overage behaviour. | M |
| Billing for managed delivery | U `apps/web/src/app/api/webhooks/stripe/route.ts`; `src/lib/revenue/stripe-account.ts` | PARTIAL | Webhook records events only; define invoice/checkout-to-service reconciliation. S billing stays inactive by canon. | M |
| Client-org provisioning | S `lib/tenancy/provision-client-org.ts`; command-centre clients route | REAL implementation; PARTIAL operational onboarding | Hierarchy, invite delivery, entitlements, cancellation/offboarding rehearsal. | M |
| External client portal | U empire portal; S dashboard clients + `/api/clients` | PARTIAL / broken dependency | Select current surface; remove legacy dependency and false defaults; test client journey. | L |
| Content approval and scheduling | S `lib/marketing-agency/studio/approve-and-schedule.ts`; U founder approvals | REAL bounded path; PARTIAL universal coverage | Exact-artifact approval through provider receipt, revocation and retry checks. | M |
| Public client authority profile | S `app/clients/[slug]/page.tsx`; `lib/clients/getClientBySlug.ts` | PARTIAL | Explicit publication consent; substantiate verification label; featured badge join is inert. | M |
| Monthly outcome reporting | S `lib/reports/report-generator.ts`; agency crons | REAL export pieces; PARTIAL service | Tenant-safe metrics, durable completion, conversions and labour/provider costs. | M |
| GBP/GSC managed maintenance | S `lib/google/{business-profile,search-console-oauth}.ts`; L4 | REAL connectors; PARTIAL SLA | Client grants, eligible locations, baseline, exact approvals/read-back. | M |
| Evidence-led campaign packs | S `lib/marketing-agency/full-campaign-generator.ts`; Studio draft store | REAL assembly; PARTIAL fulfilment | Approved sources, editorial review, scoped channels and delivery receipts. | S–M |
| Autonomous mock campaign demo | S `lib/marketing-agency/orchestrator.ts` | STUB | Fixture/mock output is unsuitable as paid finished creative. Use actual Studio path. | M |
| Owned-photo repurposing | S `public/reference-library/manifest.json`; `lib/services/ai/reference-library.ts` | REAL indexed assets; PARTIAL rights/availability proof | Inspect originals, confirm client-use licences, remove private metadata. | S |
| AI image/LoRA production | S `lib/services/ai/image-generation.ts`; `image/trained-loras.json` | REAL guarded code; PARTIAL approved service | Exact output review, permissions and grounded-only rule; no synthetic job-proof claims. | M |
| Explainer/discovery/social video | S `lib/video/production-pipeline.ts`; Studio avatar/video; Remotion modules | PARTIAL | Render hosting, receipts, rights, human review and platform-specific acceptance. | M–L |
| Agent-assisted delivery/MCP | S `app/api/mcp/[transport]/route.ts`; U operator MCP package | REAL adapters; PARTIAL fleet | Scoped credentials, durable execution and measured work saved. | M |
| Shared customer identity | U `packages/spine/README.md`; nested migrations/DAL/tests | PARTIAL, non-production | No hosted spine/cutover evidenced; retain mappings and gated migration plan. | L |

**I — what can be contracted now:** narrow, manually supervised diagnostics, brand fact/voice onboarding, reviewed campaign briefs/copy and permitted existing-photo packages. These have inspectable production primitives and can use manual fulfilment while runtime prerequisites are checked. “Reliable” is a service commitment requiring a rehearsal and operator coverage; this audit cannot award it from source code. Chat, email automation, portals, automated reporting and video should be sold only after their specific journey passes. Do not sell rank guarantees, arbitrary-GBP instant deployment or unattended end-to-end autonomy.

#### F6 — assets worth compounding; duplication worth containing

**O:** The inspected `brand-config` package is in **Synthex**, not Unite-Group’s package directory. Its typed brands, theme factory and voice rules are imported by AEO, Remotion and other services. U also has `businesses.brand_config` in historical commercial decisions; S has BrandDNA, Organisation settings and portfolio-brand configs. **I:** Establish field ownership and projection rules instead of another brand database.

**O:** Counting `S/public/reference-library/manifest.json` yields **143 subjects / 310 image references**: carpet 163, upholstery 8, restoration 139. The README distinguishes first-party photos from licensed CCW catalogue assets and records no owned restoration job-site photos. `trained-loras.json` registers one active carpet style model, 163 training images, dated 11/07/2026. These are registry observations, not fresh training/rights verification. **I:** Real job evidence and expert annotations are the commercially differentiating asset; generated imagery cannot substitute for proof of completed client jobs.

**O:** U Spine’s README explicitly says no hosted spine database and no production cutover; CI uses ephemeral Supabase. U’s operator MCP exposes read-only portfolio/pilot views. S’s MCP scopes tools per bearer identity and dispatches through its Studio services. **I:** Reuse these access contracts, but do not sell a completed shared identity platform or assume an MCP endpoint supplies a durable workforce.

**O:** Margot’s operating model (`U/apps/empire/docs/margot/marketing-strategy-operating-model.md`) connects evidence → CRM → qualification → approvals → learning, while explicitly withholding automatic campaigns and lead conversion. S Hermes (`lib/hermes/discovery/sweep.ts`) has manual traffic baselines, empty competitor/regulatory detectors and a GitHub wiki-signal path. The vault itself was unavailable here. **I:** Preserve the operating model and evidence memory; measure useful completed tasks rather than agent counts. Synthex’s branded video scheduler limitations and execution durability remain L4 dependencies.

**O/I:** Three CRM domains are not automatically three redundant products. C `src/app/api/orders/route.ts` handles commerce; `src/app/api/portal/customer-context/route.ts` resolves the authenticated customer. U handles founder leads/decisions; S handles marketing organisations, leads and delivery. Waste occurs in duplicate identity, contact, approval and reporting adapters—especially S’s legacy clients versus child organisations—not in CCW’s legitimate orders/invoices domain. Map immutable external IDs; never pool CCW customer data or copy across clients without permission. `S/.claude/memory/ceo-foundation.md` expressly preserves the CCW boundary.

Related: [[ree-commercial-plan-2026-10]] · [[ree-top-50-initiatives-2026-10]] · [[ree-reverse-engineer-everything]]
