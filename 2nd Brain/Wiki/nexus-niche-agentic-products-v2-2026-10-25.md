---
type: wiki
updated: 2026-10-25
---

# Nexus niche agentic products v2.0: three families, one platform (founder spec, 25/10/2026)

**Status:** founder spec, proposed/unbuilt; not deployment approval. Source header: "BUILD-READY SPECIFICATION; NOT DEPLOYMENT APPROVAL". Repo observations were read on 25 October; production operation, schema state, performance, pricing and sales are NOT verified by the spec. All routes, entities and thresholds below are proposals.

**Applies to:** Unite-Group Nexus website, Living Business Card, and every Unite-Group product where relevant (Phill 25/10/2026: extremely important, include throughout).

House rules apply first: [[nexus-doctrine]]. Related: [[open-horizon-design-system-2026-10-25]], [[living-business-cards-offer-2026-10-23]], [[nexus-os]], [[website-os-piece-register-2026-10-24]]. Synthex scope reminder: Synthex is the internal agency; this spec's pricing/billing wording applies to Nexus client offers only and never reframes Synthex as a launch.

## Sources (on disk, byte-faithful, Mini copy matches)
- Spec: `/Users/phillmcgurk/session-handoffs/founder-drive-2026-10-25b/UNITE_GROUP_NEXUS_NICHE_AGENTIC_PRODUCTS_BUILD_SPEC_V2_0_2026-10-25.md` (49074 bytes, sha256 4964c8e2570be4426ac97af4d6e9c2f65c978fcea77cb82bf122de50b9291dc1, Drive 1Yco7YX1kx-eG10P2_7XQqq3IB-_OXupP).
- Codex start prompt: `/Users/phillmcgurk/session-handoffs/founder-drive-2026-10-25b/CODEX_START_NICHE_AGENTIC_PRODUCTS_V2_0.txt` (1567 bytes, sha256 60b7cce3533f8eb5bc6a4c125d1dcb8d601e85d09dba4fe032653a9208eb487b, Drive 1KlDTOIHRc8ilMpXp1ftRm632PmBO3qDY). It opens with `/spm`, says to treat the spec as ADDITIVE (not a replacement for AGENTS.md / CLAUDE.md / Founder Board / SPM governance), "Do NOT build 25 unrelated apps", build non-prod foundations, and "A green build alone is not a shipped customer journey."
- Mini: `/Volumes/Mini Mini 2T Storage/session-handoffs/founder-drive-2026-10-25b/`. Manifest: `MANIFEST.md` there.
- Prior inputs named by the spec (not saved here): UNITE_GROUP_AGENTIC_INCOME_LAB_VIDEO_RESEARCH_AND_25_EXPERIMENTS_2026-10-25.md, Living Business Card master spec v2.1.4, Customer Continuity addendum; original video https://www.youtube.com/watch?v=JhyVSrQPVSg (third-party transcript not verified).

## Core decision
25 service ideas are a research inventory, NOT 25 SaaS products. One multi-tenant shared platform, three product families, evidence-tested composable offerings. Supersedes the prioritisation of A01-A25, not their IDs, and not the Living Card master. The business sells outcomes (recover lost enquiries, turn enquiries into completed jobs, memorable digital experiences, reputation, operational reliability, measurable returns), not AI novelty.

Founder test questions a customer must be able to answer: (1) what problem did Nexus solve? (2) how many actual opportunities were recovered? (3) which became paid work? (4) what did this service cost? (5) what happens next?

Ethos ("American Dream"): empower owners to build something of their own; customer feels seen, supported and in control, not manipulated by AI. Cinematic storytelling earns attention; trustworthy operations earn loyalty. Differentiation: one visitor can meet a Living Card, website widget, phone agent, booking form, email or expo booth and get coherent service without losing context; every consequential promise becomes a tracked obligation; every monetisation claim traces to source evidence; bots do repeatable labour, approvals bound customer-impacting actions.

## Three offer families
- A. Revenue Intelligence (first monetisation focus): missed-call rescue, quote follow-up, cancelled booking recovery, client reactivation, response-speed improvement, enquiry attribution, lead-to-job conversion, retention. Sold as managed measurable growth service.
- B. Experience Intelligence (differentiation and distribution): Living Business Card, cinematic interactive websites, contextual widgets, optional browser voice, Margot as public ambassador for Unite-Group only (do not impose Margot on customer brands), business-specific AI concierge, responsive video/3D storytelling, reputation workflows, AI-enhanced quote presentations.
- C. Operations Intelligence (niche defensibility): specialist trade intake and dispatch, inspection-documentation completeness, promise/commitment ledger, compliant training/competency reminders, multi-trade referral routing, verified service recovery, operational scorecards. Specialist decisions stay with qualified humans; no AI technical certification or unsafe dispatch.

## What is NOT built
Twenty-five separate apps/dashboards/databases/identity systems; a new telephony engine, foundation LLM, bespoke video model or duplicate CRM; unreviewed outreach, bulk spam, paid API usage hidden behind Max/Pro subscriptions, fake reviews, review gating, fabricated case studies, unsupported ROI, automatic high-risk actions; a production launch without a demonstrable end-to-end journey and release receipts.

## Architecture diagram (proposed)
```text
Card / Site / Voice Widget / Phone / Email / Expo / Manual Intake
     |  authenticated webhook or publishable intake channel
     v
Channel Adapter -> Consent + Tenant Resolve -> Event Intake (dedupe)
     -> Identity Resolution (confidence + confirmation) -> Customer Timeline
     -> Workflow Orchestrator -> Specialist Agent / Rules / Human Task
     -> Tool Adapter (CRM / Calendar / Email / Review / Job / Billing)
     -> Commitment Ledger + Source Evidence + FinOps Ledger
     -> Analytics / Experiment Attribution / Founder Control Centre
```
Replaceable adapters with rate limits, provenance, explicit capabilities. Existing CRM stays source of customer ownership truth. Cross-tenant data never becomes AI context.

## Repo reuse map (revalidate at execution; first deliverable is a reuse/change ledger with SHAs)
Living Card marketing `apps/web/src/app/cards`, `/cards/order`, `editions.ts` (10 Higgsfield editions, not proof of tenant-owned active cards). Card enquiry `apps/web/src/app/cards/order/enquiry-form.tsx` posts to `/api/leads` with `business_key=unite-cards`. CRM leads `apps/web/src/app/api/leads/route.ts` (founder-ID based, NOT safely multi-customer tenancy). Site agent `apps/web/src/lib/site-agent/site-keys.ts`. Gmail `apps/web/src/lib/integrations/gmail.ts`. Margot approve-to-send `apps/web/src/lib/margot/approval-gate.ts`, `send-on-approval.ts`. Reputation `apps/empire/src/lib/review-intelligence/draftReviewResponse.ts` (placeholder template, not an AI engine). Card feedback migration `apps/web/supabase/migrations/20261024210000_card_enquiries_feedback.sql` (founder-gated production; verify applied state and RLS). Tests `apps/web/playwright.visual.config.ts`, `pnpm run visual:gate` (fixture environment, not production E2E). Margot media: HeyGen workspace "Margot - Unite-Group". Marketing data: Synthex, Semrush connector, SEO-pro workflows. Work in a dedicated branch/worktree; no protected-branch update, merge or deploy without authority.

## Roles (summary)
Nexus Founder/Board; Platform operator; Client business owner; Client team member; Customer/end-user; Bot worker (per-task token, least privilege, cost/time ceilings); Auditor (read-only). Policy: TenantId mandatory on reads, writes, queues, asset storage, events, analytics; adversarial tenant-switch tests; public site keys are publishable identifiers not credentials; do not use `founder_id` as blanket identity for external client assets.

## Data entities (proposed; reconcile before migrations)
tenant, tenant_membership, business_profile, channel_connection (vault_ref, no raw secrets), external_identity (probabilistic matches proposed not merged), customer_conversation, interaction_event (idempotent, immutable), agent_run, agent_action (audit before/after external effects), commitment (owner, deadline, evidence), experiment (immutable_idea_id preserves A01-A25), experiment_variant, experiment_exposure, conversion_event (conversion vs cash), financial_event (revenue / savings / opportunity separate; amount_minor), cost_event (credits vs money distinct), decision_receipt, review_workflow, asset_provenance. Indices on (tenant_id, created_at), event source dedupe, idempotent outbox, per-tenant export/deletion, RLS plus server checks, additive migrations tested non-prod and explicitly approved for production.

## Agent roles (proposed, not deployed)
Demand Scout; Niche Strategist; Commercial Underwriter; Experience Designer; Integration Architect; Agent Engineer; Quality Judge (independent of implementer); Experiment Analyst; Customer Success Agent; SPM Orchestrator.

## Approval and agent-action state machine
Workflow states: `discovered -> qualified -> business_case_ready -> design_approved -> sandbox_build -> tests_passed -> internal_pilot_authorised -> internal_pilot -> measured -> scale_review -> approved_for_client_release -> live_verified`, or `blocked/retired`. Each transition records evidence, costs, operator, gate. A blocked experiment never inherits permission from another.

Action classes: A0 read-only (autonomous when permitted); A1 internal reversible (drafts, sandbox, test data; auto within budget); A2 controlled operational (real CRM record changes, private communications, calendar; policy, role authority and action-specific confirmation); A3 irreversible/external/high-risk (production deploy, bulk email, media publication, billing, refunds, legal commitments, contract changes, paid provider jobs, database migrations; explicit approval and receipt). Existing repo/founder gates override; no implicit promotion to production authorisation.

Agent prompt contract: `{tenant_scope, task_goal, data_provenance, allowed_tools, denied_actions, time_budget, monetary_cap, approval_policy, output_schema, evidence_requirement, stop_conditions}`. Output: `decision`, `confidence_or_unknown`, `source_refs`, `proposed_actions`, `measured_result_or_null`, `human_review_reason`, `cost_record`, `receipt_ref`. Typed tool wrappers only; scraped/email content is untrusted.

## Modules and the A01-A25 / V01-V06 mapping
Modules: REV-01 Missed-Call Rescue (pilot); REV-02 Quote Follow-up; REV-03 Booking Recovery; REV-04 Reactivation; REV-05 Conversion Repair; EXP-01 Living Business Card; EXP-02 Contextual Widget Kit; EXP-03 AI Concierge; EXP-04 Margot Media; EXP-05 Cinematic Creative Studio; EXP-06 Review and Reputation; OPS-01 Promise Ledger; OPS-02 Trade Job Intake; OPS-03 Documentation Assurance; OPS-04 Network Referral; OPS-05 Supplier and Margin Intelligence.

| Original ID | Destination |
|---|---|
| A01 | REV-01 flagship |
| A02 | REV-05 flagship; EXP website analytics |
| A03 | EXP-03 assistant module |
| A04 | REV-02 flagship |
| A05 | EXP-06 reputation module |
| A06 | REV-04 retention module |
| A07 | REV-03 booking recovery |
| A08 | EXP-05 quote-video premium addon |
| A09 | EXP-03 grounded knowledge module |
| A10 | OPS-01 onboarding promises |
| A11 | OPS-01 lifecycle assurance |
| A12 | OPS billing desk optional, approval required |
| A13 | EXP content commerce optional after demand proof |
| A14 | EXP-05 cinematic creative service |
| A15 | EXP-05/EXP-06 testimonial consent workflow |
| A16 | EXP local listing repair optional |
| A17 | REV-05 Synthex search visibility module (Semrush measured data) |
| A18 | OPS-05 competitive/pricing intelligence optional |
| A19 | EXP-06 customer feedback intelligence |
| A20 | EXP-03 multilingual module optional with QC |
| A21 | OPS-02 trade intake flagship |
| A22 | OPS-04 referral network |
| A23 | OPS-05 procurement module |
| A24 | EXP-01 card + REV event lead-to-revenue |
| A25 | OPS-01 flagship Promise Ledger |

V01-V06 (V01 procurement, V02 resale, V03 fulfilment arbitrage, V04 local lead sites, V05 compliant draft outreach, V06 implementation service) stay separately labelled hypotheses with no fabricated transcript or earnings claims; reassess against consumer law, margin and fit; do not expand into unrelated businesses before core evidence. No idea silently deleted or counted as new revenue.

## Module key rules (selected)
- REV-01: verify number/tenant; create event and provisional lead; consent before asking caller details; classify urgent vs normal; internal task plus owner-visible suggested response; no arrival-time promises; callback owned until confirmed; honour opt-out and emergency escalation; safe voicemail fallback; real-time failure alert; dedupe; SLA.
- REV-02: factual age/value only; one contextual draft; check suppression; approve before send; no invented scarcity. REV-03: count filled cancellations only after confirmed bookings. REV-04: consent, holdout, replies are not revenue. REV-05: reviewed A/B tests, revert on accessibility, performance or conversion guardrail breach.
- EXP-02: published site key, per-origin allowlist, CSP guidance, Shadow DOM/iframe when justified, cannot silently intercept existing forms. EXP-03: source-grounded facts, approved prices only, discloses AI, human handoff, no free-form CRM write. EXP-06: neutral invitations to all eligible customers, no rating gating, no incentives, owner approves replies.
- OPS-01 Promise Ledger: extract explicit commitments as proposed tasks linked to the originating quote; human confirms uncertain ones; owner, due time, state, escalation; completion verified by customer response, scheduling or delivered receipt, not AI self-report; escalation cannot spam. OPS-02: non-diagnostic intake; only qualified staff approve restoration scopes and pricing. OPS-04: opt-in, consent, conflict disclosure, no private client data to unapproved providers. OPS-05: no auto-purchases or mass vendor contact.

## Financial source-truth ledger (revenue truth)
`cash_received` (settled/reconciled, net of refund status); `invoiced_revenue`; `booked_revenue`; `pipeline_value` (never revenue); `verified_savings` (documented baseline less comparable achieved cost, net of fees); `gross_margin`; `contribution_margin`; `profit` (only after full reconciled allocation). No number appears as measured without a source reference and calculation version. Charts allow `unknown` instead of zero; every graph states timeframe, timezone (Australia/Brisbane default), unit, denominator, source. Provider invoices and actual costs recorded separately from model estimates.

## Screening and measurement
Qualification rubric (100-point decision aid): asset reuse 20; verified buyer pain 20; recurring contribution margin 20; bot deliverability 15; niche defensibility 15; low compliance/operating risk 10; score 0-5 each with evidence; `evidence_grade`: measured, interview, credible_secondary, assumption, unknown. Thresholds (proposed, not validated): 80+ eligible for cost-capped pilot after evidence review; 60-79 buyer discovery; below 60 defer; override only as a documented founder decision.
Metric definitions: Call capture rate; Recovered lead rate; Callback SLA; Quote win rate; Incremental conversion (treatment minus control, with uncertainty); Recurring revenue (verified payments, separate from contracted MRR); Agent completion (tool-evidenced, never AI-generated success text); Net contribution. Causal discipline: assign variants before treatment, stable units, holdouts for proactive outreach, pre-register primary metric, flag small samples, no significance claims from one success story.

## First vertical slice: Missed-Call-to-Booked-Work pilot (REV-01, A01)
Sequence: (1) owner installs authorised forwarding/voice provider in TEST environment, no production line change; (2) provider emits signed `call.missed` / `call.overflow` / test `call.completed` with unique event ID; (3) adapter validates signature, timestamp, origin, tenant; rejects replays/duplicates; (4) identity service suggests match, low confidence stays provisional, no auto merge; (5) lead/task created in tenant, urgency triaged by deterministic safety rules; (6) Promise Ledger creates one `callback_requested` commitment with owner and policy deadline (business local time); (7) draft response from approved business data, not sent while draft/awaiting_approval; (8) owner approves, integration sends once, records delivery result; (9) customer books through real calendar availability, system records confirmed slot; (10) outcome analyst links booking, quote, completed job, paid invoice only when verifiable; (11) dashboard compares eligible events to baseline/holdout, recommends scale/iterate/kill.
Acceptance tests: webhook signature failures rejected and logged without secret leakage; duplicate replay creates one call and no duplicate task; tenant A cannot see/mutate/message tenant B; unauthorised sends blocked at runtime and audited; no merge from weak match; full missed -> task -> approved response -> booking -> verified outcome E2E in staging; missed connection creates visible fallback task, not fake completion; voicemail fallback when AI unavailable (provider sandbox); no assumed marketing consent; analytics reconciliation proves denominator and invoice source or marks unknown; keyboard/screen-reader usable, no hidden phone-call fees.
Never say "booking confirmed" until calendar confirmation exists; never "message sent" until provider confirms; never imply Margot is a human.

Further pilots (sequenced): 02 Quote-to-Cash Recovery; 03 Verified Review-to-Service Recovery (eligibility by completed service, not happiness); 04 Trade Intake-to-Inspection (no insurer promises or diagnosis; AU/NZ if approved); 05 Website Friction Repair; 06 Expo Lead Continuity.

## Workstreams and phases
WS0 governance/admission (SPM) before any feature code; WS1 CRM tenant spine and RLS tests; WS2 agent action layer (capability registry, outbox, idempotency, dead-letter, budgets, approval service, external sends disabled by default); WS3 channel integrations (single swappable mock phone provider first); WS4 experiment registry and cash ledger (A01-A25 migration map, append V01-V06, synthetic values marked); WS5 analytics UI; WS6 product-family pilots; WS7 experience/creative; WS8 security/compliance; WS9 release and operate.
Phases: 0 discovery (0-2 weeks target, not deadline); 1 contract and evidence spine, no live paid integrations; 2 narrow authorised pilot in a founder-controlled test business; 3 first sellable managed offer only if pilot and legal/consent controls pass; 4 adjacent niches. Kill rules: stop on unapproved send, cross-tenant leakage, hallucinated financial/customer claim, repeated provider failure, complaint rate over guardrail, negative contribution beyond cap, non-compliant consent, missing evidence. 30/60/90 targets are validation targets, not forecasts (30d: 10-15 buyer interviews, >=3 stated willingness to pay, one sandbox E2E; 60d: one approved live pilot if gates pass; 90d: scale/iterate/retire decision).

## Guardrails (security and delivery)
Multi-tenant RLS plus server checks and negative cross-tenant tests; webhook replay protection and SSRF guards; prompt-injection and retrieval-poisoning tests; opt-in recording/transcripts; AU email/SMS consent and suppression; review requests not gated by sentiment; external generation disabled until per-provider, per-tenant cap set; "Subscription CLI development access is not a production inference entitlement"; no face/voice cloning without rights consent. Definition of Done per module: spec_reference + exact commit + test results + screen captures + provider sandbox receipt + RLS negative result + cost receipt + data provenance + reviewer verdict + release gate + rollback path + named owner. No repository push, PR merge, production DB change, external communications, paid video jobs or deployment without applicable authority. Handover principles: Discovery before build. Reuse before create. Governance before autonomy. Data before AI. Revenue before expansion. Evidence before opinion. Verification before completion. Human authority before irreversible execution.
Required acceptance outputs: reuse-register.md, product-portfolio.md, tenant-and-event-contracts.md, experiment-registry.md, metrics-dictionary.md, risk-and-approval-matrix.md, pilot-missed-call-e2e.md, customer-experience-storyboard.md, launch-readiness-checklist.md, source-receipts/.

## Open owner decisions
At first material gate: which founder-controlled business serves as the live missed-call pilot, the call-recording/phone provider, and maximum spend. Public product naming is internal and needs founder approval. Provider account rights (Higgsfield, HeyGen, Artlist, voice, telephony, email, Stripe, review providers) unconfirmed.
