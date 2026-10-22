---
title: "CJ-06 dossier — Proposal, scope and agreement"
type: dossier
stage: "06"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-06 dossier — Proposal, scope and agreement

Links: framework [[cj-06-proposal-scope-agreement]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]

The framework note says what the proposal looks like and who sells similar tools. This dossier makes it buildable and testable. It pins down five things. (1) A fixed, versioned service catalogue: no free-text price ever reaches a client. (2) The proposal as an immutable snapshot of one catalogue version plus the client's selections. (3) Acceptance evidence good enough for the Electronic Transactions Act 1999 (Cth) as summarised by the Attorney-General's Department. (4) The frozen accepted scope becoming the SFC v1 scope revision that the admission record and `sfc.handoff.v1` bind to by hash. (5) Changes only through a new versioned change order. Build from "Requirements" and "Data contract". Test from "Acceptance tests" and "Test pack". Read "Australian legal specifics" before the terms template is drafted, because three items there need counsel. Neighbouring stages: payment is [[cj-07-payment-commitment]], the portal and notifications are [[cj-x2-client-portal-notifications]], consent and cost are [[cj-x4-privacy-consent-cost]], exceptions are [[cj-x3-orchestration-exceptions]], and the input is [[cj-05-analysis-initial-review]]. Service ideas come from [[ai-service-ideas-catalogue]].

## Requirements

Human checkpoints are marked **[HUMAN]**.

- **R-06-01 (MUST) Catalogue-only line items.** Every proposal line references a `catalogue_item_id` and `catalogue_version` that exist and are `published`. The proposal composer cannot emit a free-text price. Observable: schema validation rejects any line without a catalogue reference, with HTTP 422 `NON_CATALOGUE_LINE`.
- **R-06-02 (MUST) Versioned catalogue.** Catalogue items are append-only by version. Each version carries `price_aud_ex_gst` (integer cents), `gst_treatment` (`taxable` or `gst_free`), deliverables, exclusions, cadence (`one_off`, `monthly` or `per_unit`), revision allowance and acceptance criteria. Publishing a new version never mutates an old one. Observable: an UPDATE on a published `catalogue_item_version` row is rejected by a DB trigger or constraint.
- **R-06-03 (MUST) Price maths is deterministic code.** Line total = unit price × quantity; GST is computed by one shared function; the proposal shows ex-GST, GST and incl-GST totals in AUD. Observable: the stored totals equal a recomputation from the snapshot to the cent; any mismatch blocks sending (`PRICE_MISMATCH`).
- **R-06-04 (MUST) Immutable proposal snapshot.** On `send`, the proposal stores a canonical JSON snapshot: catalogue version ids, selected items, quantities, add-ons, totals, terms version, expiry and client facts. It also stores `snapshot_sha256` over the canonical bytes, and the rendered PDF's `pdf_sha256`. Observable: both hashes are present on the `sent` row; editing a `sent` proposal is impossible and creates a new proposal revision instead.
- **R-06-05 (MUST) [HUMAN] Founder approves the catalogue and terms once.** A catalogue version or terms version becomes `published` only through a founder-session action that records `approvedBy` and `approvedAt`. Observable: an unapproved version cannot be selected by the composer.
- **R-06-06 (MUST) [HUMAN] Operator approval for exceptions.** These are held in `held_for_approval` and never auto-sent: any discount, any total above the founder-set threshold, any non-standard term, and any request the composer could not map to the catalogue. Observable: the state is `held_for_approval` with a `reason` code, and no email or SMS is sent.
- **R-06-07 (MUST) Missing facts block drafting, they are not guessed.** If a required fact for the selected service (from the SFC required-facts table, for example `abn` or `legal_business_name`) is absent, the proposal stays `draft` with a named gap. Observable: `draft` row with `missingFacts[]`; the client sees "We need X before we can prepare your proposal".
- **R-06-08 (MUST) Mobile-first proposal page.** The page renders the summary, deliverables, dated milestones (DD/MM/YYYY), acceptance criteria, revision allowance, exclusions, assumptions (including "imagery from your own real photos only"), and AUD totals with GST shown. It must work at 360 px wide. Observable: a Playwright mobile viewport shows all sections with no horizontal scroll.
- **R-06-09 (MUST) Add-on toggles stay inside the catalogue.** Optional add-ons recalculate totals client-side for display, but the server recomputes from catalogue data at acceptance and rejects any client-supplied price. Observable: a tampered `price` in the accept request is ignored, and the server total is the one recorded.
- **R-06-10 (MUST) [HUMAN] Acceptance is the client's own act.** Acceptance needs four things: a typed or drawn name, an unticked-by-default box agreeing to the scope and terms version, a separate unticked-by-default box consenting to electronic signature and communications, and a tap on Accept. The client must have identity-verified within the session (email magic link or SMS one-time code). AI, voice or operator can never accept. Observable: the accept endpoint refuses any session without `identity_verified_at` within 30 minutes (HTTP 403 `IDENTITY_NOT_VERIFIED`).
- **R-06-11 (MUST) Acceptance evidence record.** On accept, store signer name, signer email, verification method plus the masked phone or email used, IP (from the trusted proxy header only), user agent, server UTC timestamp, `snapshot_sha256`, `pdf_sha256`, `terms_version`, the consent tick values with their text versions, and the proposal revision. Observable: an `acceptance_evidence` row with every field non-null except phone (which is null when the email method was used).
- **R-06-12 (MUST) Signed artefact and certificate.** Within 5 minutes of acceptance the client receives the accepted PDF plus an audit certificate listing the evidence fields and both hashes, and the portal shows it. Observable: `proposal.accepted` event and an email delivery record; the certificate's `pdf_sha256` equals the stored value.
- **R-06-13 (MUST) Accepted scope becomes SFC scope revision N.** On acceptance, the snapshot's deliverables, exclusions and acceptance criteria are written as `cc_tasks.metadata.fulfilment.scope` with `scope.revision` and `scope.sha256`, and a `cc_task_events` row carrying `{revision, sha256}` only. Observable: `scope.sha256` is recomputable from the stored scope payload.
- **R-06-14 (MUST) [HUMAN] Admission binds the accepted hash.** The `fulfilment_admission:v1` record's `scopeRevision` and `scopeHash` must equal the latest accepted scope. `checkFulfilment(taskId,'admission')` fails with `scope_mismatch` otherwise. Admission stays a founder-session act (possibly automated later for catalogue-only jobs under a spend cap, by founder decision only). Observable: a 409 with `{code:'scope_mismatch'}` when they diverge.
- **R-06-15 (MUST) Handoff carries the hash.** The `sfc.handoff.v1` idempotency key is `externalRef#scopeRevision`. The minimised brief is derived only from the accepted scope revision, and it excludes the N-class facts (signer IP, email, phone). Observable: replaying the same handoff creates no second job, and the handoff payload contains no signer PII.
- **R-06-16 (MUST) Change only through a versioned change order.** Any scope change creates a `change_order` that references the base scope revision and the delta lines (catalogue-only) with a price delta. Accepting it follows R-06-10 to R-06-12 and produces scope revision N+1. The base revision is marked `superseded`, never edited. Observable: scope revision history is strictly increasing, and every revision has its own acceptance evidence.
- **R-06-17 (MUST) Expiry.** A proposal not accepted within its expiry window (default 14 days, founder-configurable) moves to `expired`. Re-issue creates a new proposal against the current catalogue version. Observable: accepting an expired link returns HTTP 410 `PROPOSAL_EXPIRED` and records nothing.
- **R-06-18 (MUST) Superseded links cannot be accepted.** Only the newest `sent` revision is acceptable. Observable: an old link shows "This proposal was replaced on DD/MM/YYYY" and the accept button is absent.
- **R-06-19 (MUST) Q&A agent is retrieval-only.** The proposal Q&A agent answers only from the snapshot, the catalogue and the terms. It cannot change price, scope or state. An out-of-scope ask creates a `custom_quote_request` for an operator. Observable: the agent's tool list has no write tool for proposal state; a test transcript asking for a discount produces a request record, not a price change.
- **R-06-20 (MUST) Failure looks like failure.** If e-sign storage, PDF render or email delivery fails, the proposal stays `sent` (not `accepted`). The client sees "Your acceptance has not been recorded yet", and the operator is alerted. Observable: no `proposal.accepted` event exists without both hashes and the stored PDF.
- **R-06-21 (MUST) Proposal emails are clean transactional messages.** They identify Unite Group (legal name and ABN) and contain no promotional content. Any follow-up nudge with commercial content checks `consent_marketing` and includes an unsubscribe. Observable: the email template lint fails on marketing blocks; a nudge without consent is not sent.
- **R-06-22 (SHOULD) Latency.** p95 time from "Send" to the client's email being accepted by the provider is 60 s or less. The proposal page's first contentful paint on 4G is 2.5 s or less. Observable: provider webhook timestamps; Lighthouse mobile run.
- **R-06-23 (SHOULD) Availability and cost cap.** The accept endpoint is available at 99.5% or better monthly. The composer's LLM cost per proposal is AUD 0.50 or less (assumed cap, founder to set), metered per organisation. Observable: uptime monitor; cost meter rows per proposal.
- **R-06-24 (MUST) Privacy and retention.** Evidence PII (IP, email, phone) stays in Nexus, is never sent to Synthex, and is kept for the contract's life plus a retention period set by counsel. Access is founder-scoped. Observable: an RLS test shows a non-founder session cannot read `acceptance_evidence`.
- **R-06-25 (SHOULD) Declining is first-class.** The client can tap "Not right now" with an optional reason. State becomes `declined` and the reason is captured for retention (CJ-13). Observable: `proposal.declined` event with reason.
- **R-06-26 (MUST) Publishing authority is explicit.** If the selected items include publishing in the client's name (website go-live, social, YouTube), the snapshot includes the publishing-authority clause version. The act of publishing remains a separate CJ-12 checkpoint. Observable: the snapshot contains `publishing_authority_clause_version` whenever any item has `requires_publishing_authority=true`.

## Acceptance tests

- **AT-06-01 (R-06-01).** Given the composer output contains a line "Custom SEO uplift $1,200" with no `catalogue_item_id`, when the proposal is validated, then validation returns 422 `NON_CATALOGUE_LINE`, the state stays `draft`, and no `proposal.sent` event exists.
- **AT-06-02 (R-06-02).** Given catalogue item `web-page-extra` v3 is published, when an UPDATE sets its price, then the DB rejects it. When v4 is published, v3 is still readable unchanged.
- **AT-06-03 (R-06-03).** Given 1 × `website-redesign` v1 at 450,000 cents ex-GST (taxable) and 2 × `web-page-extra` at 30,000 cents, when totals compute, then ex-GST = 510,000, GST = 51,000 and incl-GST = 561,000 cents. A planted snapshot with GST 51,001 blocks sending with `PRICE_MISMATCH`.
- **AT-06-04 (R-06-04, R-06-18).** Given a `sent` proposal, when an operator edits a deliverable, then a new revision is created with a new `snapshot_sha256`. The old revision becomes `superseded`, and its link shows the replacement notice with no Accept button.
- **AT-06-05 (R-06-05).** Given catalogue v5 is created by an operator session and not approved by the founder, when the composer runs, then v5 is not selectable and the composer uses the latest published version.
- **AT-06-06 (R-06-06).** Given a proposal with a 10% discount, when the composer finishes, then the state is `held_for_approval` with `reason='discount'` and the email outbox has zero messages for it.
- **AT-06-07 (R-06-07).** Given the client has no `abn` fact, when drafting starts, then the state is `draft` with `missingFacts=['abn']` and the portal shows "We need your ABN before we can prepare your proposal".
- **AT-06-08 (R-06-08).** Given a sent proposal, when it is opened at a 360×740 viewport, then all nine sections are visible, dates read DD/MM/YYYY, totals show "AUD" with GST, and there is no horizontal scroll.
- **AT-06-09 (R-06-09).** Given the client toggles an add-on and the request body is tampered to `price: 1`, when Accept is posted, then the recorded total equals the server recomputation and an `ACCEPT_PRICE_TAMPER` warning event is logged.
- **AT-06-10 (R-06-10).** Given a session without identity verification, when Accept is posted, then HTTP 403 `IDENTITY_NOT_VERIFIED` is returned, no evidence row is written, and the state stays `viewed`.
- **AT-06-11 (R-06-10).** Given both boxes are left unticked, when Accept is tapped, then the button stays disabled. A direct POST without the consent flags returns 422 `CONSENT_REQUIRED`.
- **AT-06-12 (R-06-11, R-06-12).** Given a verified session and both ticks, when Accept succeeds, then an `acceptance_evidence` row has name, email, method, IP, UA, UTC timestamp, `snapshot_sha256`, `pdf_sha256`, `terms_version` and consent text versions. An email with the PDF and certificate is delivered in 5 minutes or less, and the certificate's hash equals the stored `pdf_sha256`.
- **AT-06-13 (R-06-11).** Given a request with a spoofed `X-Forwarded-For: 1.2.3.4` from outside the trusted proxy, when Accept succeeds, then the stored IP is the proxy-attested client IP, not 1.2.3.4.
- **AT-06-14 (R-06-13, R-06-14).** Given an accepted proposal, when the founder admits the job, then `fulfilment_admission:v1.scopeHash` equals `fulfilment.scope.sha256` and `checkFulfilment(task,'admission')` returns `{ok:true}`.
- **AT-06-15 (R-06-14).** Given one byte of `fulfilment.scope` is altered in the DB after acceptance, when `checkFulfilment(task,'admission')` runs, then it returns `{ok:false, code:'scope_mismatch'}` and writes a `cc_task_events` failure row.
- **AT-06-16 (R-06-15).** Given an admitted job, when `sfc.handoff.v1` is sent twice with key `sfc:website-redesign:SUB1#1`, then Synthex records one job. The payload contains no signer email, IP or phone.
- **AT-06-17 (R-06-16).** Given scope revision 1 is active, when the client accepts change order CO-1 adding 2 pages, then scope revision 2 exists with its own evidence row, revision 1 is `superseded`, and the next handoff key ends `#2`.
- **AT-06-18 (R-06-17).** Given a proposal sent 15 days ago with 14-day expiry, when the client taps Accept, then HTTP 410 `PROPOSAL_EXPIRED` is returned, the page shows "This proposal has expired, ask us to refresh it", and no evidence is written.
- **AT-06-19 (R-06-19).** Given the Q&A agent is asked "Can you knock 20% off?", when it answers, then the proposal is unchanged, a `custom_quote_request` row exists, and the reply says an operator will respond.
- **AT-06-20 (R-06-20).** Given the PDF store returns 500 during acceptance, when Accept is posted, then the state stays `sent`, there is no `proposal.accepted` event, the client sees "Your acceptance has not been recorded yet", and an operator alert exists.
- **AT-06-21 (R-06-21).** Given a client without `consent_marketing`, when the 3-day reminder job runs, then the reminder contains only the proposal link, sender identity and ABN. A template containing a promotional block fails lint in CI.
- **AT-06-22 (R-06-24).** Given a non-founder authenticated session, when it selects from `acceptance_evidence`, then zero rows are returned.
- **AT-06-23 (R-06-26).** Given a proposal that includes `social-publishing-monthly`, when it is sent, then the snapshot contains `publishing_authority_clause_version`. Without it, sending is blocked with `MISSING_PUBLISHING_AUTHORITY`.
- **AT-06-24 (R-06-25).** Given a viewed proposal, when the client taps "Not right now" with reason "budget", then the state is `declined` and `proposal.declined{reason:'budget'}` is emitted.

## Data contract

**Fields**

| Name | Type | Required | Source | PII |
|---|---|---|---|---|
| `catalogue_item.id` / `version` | text / int | yes | founder-approved catalogue | no |
| `catalogue_item.price_aud_ex_gst_cents` | int | yes | catalogue | no |
| `catalogue_item.gst_treatment` | enum taxable, gst_free | yes | catalogue (accountant-confirmed) | no |
| `catalogue_item.deliverables[]`, `exclusions[]`, `acceptance_criteria[]` | json | yes | catalogue | no |
| `catalogue_item.cadence` | enum one_off, monthly, per_unit | yes | catalogue | no |
| `catalogue_item.revision_allowance` | int | yes | catalogue | no |
| `catalogue_item.requires_publishing_authority` | bool | yes | catalogue | no |
| `catalogue_item.status`, `approved_by`, `approved_at` | enum / uuid / timestamptz | yes | founder session | no |
| `proposal.id`, `revision`, `state` | uuid / int / enum | yes | Nexus | no |
| `proposal.contact_id`, `submission_id`, `external_ref` | uuid / text | yes | SFC request (`sfc:<service>:<submission_id>`) | no (ids) |
| `proposal.snapshot` | canonical JSON | yes on send | composer + catalogue | contains business facts (N/S per SFC class) |
| `proposal.snapshot_sha256`, `pdf_sha256` | hex | yes on send | Nexus | no |
| `proposal.terms_version`, `expires_at` | text / timestamptz | yes | terms registry | no |
| `proposal.totals_ex_gst_cents`, `gst_cents`, `incl_gst_cents` | int | yes | price function | no |
| `acceptance_evidence.signer_name` | text | yes | client | yes |
| `acceptance_evidence.signer_email` | text | yes | verified email | yes |
| `acceptance_evidence.verification_method` | enum email_link, sms_otp | yes | auth | no |
| `acceptance_evidence.verification_target_masked` | text | yes | auth | yes (partial) |
| `acceptance_evidence.ip`, `user_agent` | inet / text | yes | trusted proxy header | yes |
| `acceptance_evidence.accepted_at_utc` | timestamptz | yes | server clock | no |
| `acceptance_evidence.consent_scope_terms`, `consent_electronic` | `{value, text_version, capturedAt}` | yes | client ticks | no |
| `acceptance_evidence.signature_image_sha256` | hex | no | drawn signature | yes (biometric-like) |
| `change_order.id`, `base_scope_revision`, `delta_lines[]`, `price_delta_cents` | uuid / int / json / int | yes | composer (addendum mode) | no |
| `fulfilment.scope` | `{revision, sha256, deliverables, exclusions, acceptanceCriteria, sourceProposalId}` | yes after accept | Nexus | no (S-class only) |
| `consent_service_terms` | `{purpose, value, capturedAt, noticeVersion, source}` | yes | client tick (SFC fact) | no |

**Events**

| Event | Payload | Producer | Consumer |
|---|---|---|---|
| `review.completed` | taskId, reviewRef | CJ-05 | composer |
| `proposal.drafted` | proposalId, revision, missingFacts[] | composer | operator queue |
| `proposal.held` | proposalId, reason | checker | operator |
| `proposal.sent` | proposalId, revision, snapshot_sha256, expires_at | Nexus | portal, notifications |
| `proposal.viewed` | proposalId, revision, at | portal | KPIs |
| `proposal.accepted` | proposalId, revision, snapshot_sha256, pdf_sha256, evidenceId | Nexus accept route | CJ-07 payment, scope writer |
| `proposal.declined` / `proposal.expired` | proposalId, reason | Nexus | CJ-13 retention |
| `scope.revision.accepted` | taskId, revision, sha256 (no payload) | scope writer | `cc_task_events` |
| `changeOrder.created` / `changeOrder.accepted` | changeOrderId, baseRevision, newRevision | Nexus | scope writer, Synthex (via new handoff) |
| `sfc.handoff.v1` | admission record minus founder/contact ids + minimised brief, key `externalRef#scopeRevision` | Nexus | Synthex |

**State transitions owned by CJ-06:** `draft → held_for_approval → sent` or `draft → sent`; then `sent → viewed → accepted | declined | expired`; then `sent|viewed → superseded`; and `accepted → superseded` (only by an accepted change order). On `accepted`, the SFC request moves towards `identity_confirmed` and becomes admissible. The `requested → identity_confirmed → admitted` transitions stay with the founder-session admission route (SFC §9.1). CJ-06 never writes `fulfilment.state` beyond supplying the scope revision.

**Idempotency:** accept is keyed `proposalId#revision`, so a second accept returns the existing evidence id with HTTP 200 and no new row. Change orders are keyed `externalRef#baseRevision#changeOrderId`. Handoff is keyed `externalRef#scopeRevision` (SFC).

## Vendor and API specifics

- **PandaDoc API** — API key (sandbox or production) or OAuth 2.0. Production limits per user: Create Document from template 500 RPM, Send Document 400 RPM, Download Document 100 RPM. Sandbox: 10 RPM on any endpoint. Exceeding a limit returns 429. Request body maximum 2 MB. Page dated 21/11/2025. Webhooks are verified with HMAC-SHA256 and deduplicated by `X-PandaDoc-Webhook-Event-Id`. Useful as a benchmark for our own accept endpoint limits. — https://developers.pandadoc.com/reference/limits.md [VERIFIED]
- **PandaDoc pricing** — third-party trackers report Starter about USD 19/seat/month (annual) or USD 35 (monthly) and Business about USD 49 or 65. PandaDoc's own pricing page served a bot checkpoint or 429 in this run, so treat these figures as unconfirmed. — https://www.pandadoc.com/pricing/ [UNCONFIRMED]
- **DocuSeal (hosted)** — Free tier; Pro listed at $20 per user per month; "Identity verification via SMS"; eSignature API at $0.20 per completion; self-hosted edition offered. Currency not stated on the fetched text (assumed USD). Fetched 22/10/2026. — https://www.docuseal.com/pricing [VERIFIED]
- **Documenso (hosted)** — Free tier at 5 documents per month. Paid tiers are billed yearly ($300, $480 and $3,000 per year). The $480-per-year tier "Includes 5 users. Additional users $8 per month." API access ranges from personal use to unlimited depending on tier. Fetched 22/10/2026; currency assumed USD. — https://documenso.com/pricing [VERIFIED]
- **Ignition (AU pricing API)** — Solo AUD 49/month (39 annual), Core AUD 149 (99), Pro AUD 299 (249), Pro+ AUD 599 (499), all ex-tax. AU card fees: 1.95% + $0.30 domestic, and 1% + $0.30 bank debit capped at $5.00. The pricing page states prices are AUD ex-tax, effective 06/05/2025. Fetched 22/10/2026. — https://www.ignitionapp.com/pricing [VERIFIED]
- **SMS one-time code for signer verification** — needs an AU-capable SMS provider and sender ID. Not researched in this run; reuse whatever CJ-03 selects (see [[cj-03-signup-identity]]). — https://www.acma.gov.au/avoid-sending-spam [INFERENCE] (from CJ-03's scope plus ACMA's sender-identification rule)

## Competitor teardowns

- **Ignition** — Step by step: (1) the firm builds a services library with pre-set packages, add-ons and discounts; (2) a proposal is assembled from those services, and the client sees an online proposal with options; (3) the client accepts and enters payment details in the same flow; (4) billing then runs automatically, including billing "out-of-scope work"; (5) higher plans add proposal expiry dates, proposal reviews and approvals, and bulk renewal. Pricing (AUD, ex-tax, effective 06/05/2025) runs from Solo $49/month to Pro+ $599/month. Copy: services-library-only pricing with internal "proposal approvals" before send, which is exactly our R-06-06. Avoid: tying acceptance and payment into a single step for us, because CJ-07 needs its own human payment checkpoint and Synthex must never touch payment (FD-8). — https://www.ignitionapp.com/product/proposals [VERIFIED]
- **Qwilr** — Step by step: (1) the seller builds a web-page proposal from blocks; (2) a Quote block offers quote tables or tiered plans the buyer can adjust; (3) an Accept block lets buyers "accept your proposal with a single click", with optional e-sign for one or several signers; (4) QwilrPay collects partial, full or recurring payments on the page; (5) every plan gets an audit trail and PDF export, Growth adds identity verification and automations, and Scale adds the rules-based Smart Proposal Engine, AI Prefill and conditional content; (6) an MCP integration lets AI assistants drive it. Public pricing: additional users $35, $55 or $75 USD per user (Starter, Growth, Scale); the headline per-plan price is script-rendered and was not in the fetched text. Copy: a rules-bound engine generating from a fixed library. Avoid: gating identity verification to a higher tier, because for us verified identity is a floor for every acceptance (R-06-10). — https://qwilr.com/pricing/ [VERIFIED]
- **PandaDoc** — Step by step from its API docs: (1) a document is created from a template with merge fields and a pricing table (sections, multichoice sections, taxes as percent or flat, discounts, fees); (2) it moves draft, then sent, then viewed, then completed; (3) a completed document is downloaded as a protected PDF, triggered by webhook; (4) operators can manually set status, including from Draft directly to Completed, Paid or Declined. Pricing: see the Vendor section (unconfirmed this run). Copy: the pricing-table model with explicit tax rows and webhook-driven download of the completed PDF. Avoid: allowing a manual "Completed" without a signature event. Our R-06-20 forbids any accepted state without evidence and hashes. — https://developers.pandadoc.com/reference/change-document-status-manually.md [VERIFIED]
- **Proposify** — Step by step: (1) a central product catalogue ("Store all of your pricing in one central library") feeds quotes; (2) documents are built in a drag-and-drop editor from a content library; (3) Grow adds approval workflows, roles and custom fields; (4) unlimited signatures on every plan; (5) an MCP server lets Claude create and update documents; (6) sends are metered per month with overage. Public pricing: Build $468 per user/year (or $147 per quarter), Grow $780 per user/year, Scale platform fee $12,800 per year for 10 users (currency not stated, assumed USD). Copy: the single pricing library plus an approval workflow. Avoid: per-send metering, which pushes users to batch or delay sending; our cost cap is per-organisation LLM spend, not sends. — https://www.proposify.com/pricing [VERIFIED]
- **Better Proposals** — Step by step: (1) templates with interactive pricing tables; (2) the client views and signs on any device ("just as easy on a phone"); (3) payment integrations are taken inside the proposal; (4) the optional "Nudge" add-on automates follow-ups. Per-user pricing is shown as $19, $29 or $49 per month on monthly billing (Starter, Premium, Enterprise). The page claims compliance with "EU and US" e-signature law only, with nothing on Australia. Copy: phone-first acceptance. Avoid: relying on a vendor's EU/US compliance claim. Our evidence must map to the Australian ETA criteria (identify, intention, reliability, consent). — https://betterproposals.io/pricing [VERIFIED]

## Reference implementation

- **documenso/documenso** — AGPL-3.0, 15,501 stars, last push 21/10/2026. Two functions matter. `completeDocumentWithToken` in `packages/lib/server-only/document/complete-document-with-token.ts` runs inside a transaction and writes `DOCUMENT_RECIPIENT_COMPLETED` audit rows via `createDocumentAuditLogData`. That helper is in `packages/lib/utils/document-audit-logs.ts`; it pulls `ipAddress` and `userAgent` from `requestMetadata` and records the name and email. It also re-checks recipient auth options (`extractDocumentAuthMethods`) before completing. The seal job is `packages/lib/jobs/definitions/internal/seal-document.handler.ts` (`run`). It refuses to seal when required fields are unsigned, generates a certificate PDF and an audit-log PDF (`generateCertificatePdf`, `generateAuditLogPdf`), appends them, and then cryptographically signs the PDF with `signPdf` from `@documenso/signing`. Reuse verdict: study only. Copy the "audit row inside the completing transaction" pattern and the "refuse to seal with unsigned required fields" guard. AGPL network-use obligations make embedding it in Nexus a counsel question. — https://github.com/documenso/documenso/blob/main/packages/lib/server-only/document/complete-document-with-token.ts [VERIFIED]
- **docusealco/docuseal** — AGPL-3.0, 18,769 stars, last push 19/10/2026 (Rails). `SubmissionEvents.create_with_tracking_data` in `lib/submission_events.rb` records each signer event with `ip: request.remote_ip`, `ua: request.user_agent` and the session id. Event types include `send_email`, `view_form`, `start_form` and SMS/2FA events (`app/models/submission_event.rb`). `Submissions::GenerateAuditTrail.call` in `lib/submissions/generate_audit_trail.rb` prints both the original documents' SHA-256 and the result document's SHA-256 on the audit trail. `Submissions::GenerateResultAttachments.build_pdf_attachment` stores the SHA-256 of the signed PDF in blob metadata, and the PDF is PKCS-signed with an optional TSA timestamp. Reuse verdict: study only. The "hash before and hash after" pattern is exactly our `snapshot_sha256` plus `pdf_sha256`. Self-hosting it as a separate service is possible but AGPL. — https://github.com/docusealco/docuseal/blob/master/lib/submission_events.rb [UNCONFIRMED]
- **OpenSignLabs/OpenSign** — GitHub licence NOASSERTION (LICENSE file is AGPL for most code, with other directories licensed separately; check before use), 7,138 stars, last push 21/10/2026. In `apps/OpenSignServer/cloud/parsefunction/pdf/PDF.js`, `generateDocumentHash` computes SHA-256 of the PDF buffer with `node:crypto`. `updateDoc` appends `{ipAddress, SignedOn}` to the document's `AuditTrail` array. `PDF(req)` reads the signer IP from `req.headers['x-real-ip']`. `GenerateCertificate.js` renders "Document hash (sha256)", IP address, and viewed and signed times per signer. Reuse verdict: avoid as a base, study the certificate layout. Trusting a raw `x-real-ip` header is spoofable unless the proxy strips it, which is why AT-06-13 exists. — https://github.com/OpenSignLabs/OpenSign/blob/staging/apps/OpenSignServer/cloud/parsefunction/pdf/PDF.js [VERIFIED]

Build verdict [INFERENCE] (from the three repos and R-06-04 to R-06-12): build the accept step in Nexus (a small route plus `acceptance_evidence` table plus certificate PDF via the existing renderer). Do not embed an AGPL signer. The evidence the ETA summary asks for (identity, intention, reliability, consent) is a handful of fields and two hashes. Documenso and DocuSeal do apply a PKI signature to the finished PDF, but the ETA limbs above do not require one for a simple services agreement, so our first version can leave it out. Adding a PDF signature with a timestamp, as they do, is a later hardening option.

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Composer emits a non-catalogue line or wrong maths | schema plus `PRICE_MISMATCH` check | nothing (not sent) | operator fixes or adds catalogue item | Operator |
| Required fact missing | `missingFacts[]` non-empty | "We need X before we can prepare your proposal" | client supplies fact; redraft | Client / Nexus |
| Catalogue version changed after send | snapshot pins old version | proposal unchanged (snapshot) | none needed; re-issue only on expiry | Nexus |
| Identity not verified at accept | 403 `IDENTITY_NOT_VERIFIED` | "Confirm it's you. We've sent a code" | re-verify, then accept | Client |
| PDF render or storage fails at accept | 5xx in accept transaction; no hashes | "Your acceptance has not been recorded yet" | retry; operator alert after 2 failures | Nexus on-call |
| Certificate email bounces | provider bounce webhook | portal still shows the signed PDF | operator contacts client; correct email via re-verification | Operator |
| Expired link accepted | 410 `PROPOSAL_EXPIRED` | "This proposal has expired, ask us to refresh it" | re-issue at current catalogue | Operator |
| Stored scope tampered or drifted | `checkFulfilment` `scope_mismatch` | job not started; portal "being checked" | investigate; restore from accepted snapshot hash | Founder |
| Double accept (double tap or retry) | idempotency key `proposalId#revision` | same confirmation | none | Nexus |
| Spoofed IP header | trusted-proxy allow-list | none | evidence uses proxy-attested IP | Nexus |
| Q&A agent promises out-of-scope work | transcript scan for price or scope words without a `custom_quote_request` | possibly a wrong expectation | operator correction message; agent prompt fix | Operator |
| Handoff replay creates duplicate job | idempotency `externalRef#scopeRevision` | none | Synthex dedups | Synthex |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Proposal acceptance rate | accepted ÷ sent (excluding superseded) per 30 days | 40% (assumed) | `proposal` states |
| Time to proposal | `review.completed` to `proposal.sent`, median | 1 hour or less for catalogue-only (assumed) | events |
| Time to accept | `proposal.sent` to `proposal.accepted`, median | 3 days or less (assumed) | events |
| Held-for-approval share | held ÷ drafted | 20% or less after 3 months (assumed) | `proposal.held` |
| Evidence completeness | accepted proposals with all R-06-11 fields and both hashes | 100% (hard target) | nightly audit query |
| Scope-hash integrity | admitted jobs whose `scopeHash` recomputes | 100% (hard target) | `checkFulfilment` results |
| Change-order rate | jobs with 1 or more accepted change order ÷ admitted jobs | tracked, no target yet | `changeOrder.accepted` |
| Client metric link (candidate, not decided) | for CARSI or RestoreAssist marketing jobs: days from accepted scope to the first deliverable live that targets paid enrolments (CARSI) or trial sign-ups (RestoreAssist) | 21 days or less (assumed) | `proposal.accepted` to CJ-12 `published` event, then the business's own enrolment or trial counter |

## Australian legal specifics

Not legal advice. Items marked COUNSEL need a lawyer once, for the template, not per proposal.

- **Electronic Transactions Act 1999 (Cth) and electronic signatures.** The AG Department says the ETA "does not require a specific method to make an electronic signature". The method must identify the signer and show their intention. It must be either as reliable as appropriate in the circumstances or proven accurate. An "I accept" box on an online form is given as an example. Our R-06-10 and R-06-11 are designed against these limbs: identity (verified email or SMS code plus name), intention (explicit ticks plus Accept), reliability (hashes and certificate) and consent (separate tick). The exact s10 wording was not retrievable this run: the Federal Register returned only headings, and AustLII returned 403. COUNSEL: confirm the method against the enacted s10 text. — https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/electronic-signatures [VERIFIED]
- **Consent to electronic communication.** The AG guidance says consent can be inferred or express, and "Without consent, the communication might not be valid". The recipient can generally withdraw consent for the future. Our separate `consent_electronic` tick gives express consent; withdrawal must route future notices to paper or email by agreement. COUNSEL: the withdrawal clause. — https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/choice-and-consent-under-eta [VERIFIED]
- **Exemptions and state ETAs.** The Commonwealth ETA applies only to Commonwealth law. Each state and territory has its own ETA, generally similar but possibly with different exemptions. The Regulations exempt some ETA sections from, for example, the Corporations Act 2001. A contract can also override the ETA. Keep the agreement a simple services contract, not a deed. Deeds, powers of attorney and company execution under the Corporations Act carry formalities this flow does not meet. COUNSEL: confirm the governing state's ETA and that no deed is needed. — https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/exemptions-eta [VERIFIED]
- **Unfair contract terms (ACL), standard-form small business contracts.** From 09/11/2023, businesses are prohibited from proposing, using or relying on unfair terms in standard form contracts with consumers and small businesses. The threshold covers small businesses employing fewer than 100 persons or with turnover under $10 million. Our clients will mostly be inside this threshold, and our terms are standard form. Penalties: maximum company penalty is the greatest of $50 million, 3 times the benefit, or 30% of adjusted turnover (from search summaries of ACCC and state sources; the ACCC site returned 403 to this run). Terms to avoid without counsel: unilateral price or scope variation, one-sided termination, broad liability exclusions, auto-renewal without notice. COUNSEL: a review of the terms template before first use. — https://business.sa.gov.au/news/penalties-for-unfair-contract-terms [VERIFIED]
- **Same reform, NSW Small Business Commissioner.** This confirms the changes apply to standard form contracts made or renewed on or after 09/11/2023, or terms varied or added after that date. Change orders count as variations, so each change-order template is in scope. — https://www.smallbusiness.nsw.gov.au/news/new-unfair-contract-penalties-win-small-business [VERIFIED]
- **GST and tax invoices.** The proposal is not a tax invoice. Show ex-GST, GST and incl-GST, and issue the tax invoice at CJ-07. If a customer asks for a tax invoice it must be provided within 28 days (unless the sale is $82.50 incl. GST or less). Invoices for sales of $1,000 or more must also show the buyer's identity or ABN, which the SFC `abn` and `legal_business_name` facts supply. Mixed invoices must show which items are taxable, hence `gst_treatment` per catalogue item. ACCOUNTANT: confirm the GST treatment of each catalogue item, including any overseas clients. — https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices [VERIFIED]
- **Spam Act 2003.** ACMA: marketing messages need consent, must identify the sender and must make unsubscribing easy. "You cannot send an electronic message to ask for consent". Keep a record of who consented, when and how. A proposal email sent because the client asked for it is treated here as transactional (our inference). Keep it free of promotional content, and gate nudges with offers on `consent_marketing`. COUNSEL: confirm the transactional classification of reminders. — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]
- **Cooling-off.** The ACL unsolicited consumer agreement rules (10 business days) target consumer sales from door-to-door or telemarketing approaches. Our proposals are requested by the client online and are B2B, so a statutory cooling-off is generally not expected. However, a sole trader could be a "consumer" under the ACL for some purchases. The ACCC page returned 403 this run. COUNSEL: whether any client segment triggers consumer guarantees or unsolicited-agreement rules. — https://www.accc.gov.au/business/selling-products-and-services/telemarketing-and-door-to-door-sales [UNCONFIRMED]
- **Privacy Act 1988 (APPs).** The evidence record holds personal information (name, email, IP, phone, optional signature image). Provide an APP 5 collection notice at acceptance, keep the data in Nexus only, and set a retention period. See [[cj-x4-privacy-consent-cost]]. COUNSEL: retention period for contract evidence. — https://www.oaic.gov.au/privacy/australian-privacy-principles [UNCONFIRMED]

## Test pack

- **Environments:** Nexus preview deployment with `SFC_ADMISSION_ENABLED=true` on a preview database branch only. A mail sink (provider sandbox or a local SMTP catcher) and an SMS provider in test mode, with no real sends. A Synthex staging handoff endpoint, or a stub that records `sfc.handoff.v1` envelopes and returns `sfc.return.v1 queued`.
- **Seeded catalogue (fixture `catalogue.v1.json`):** `website-redesign` v1 (450,000 cents ex-GST, taxable, one_off, 2 revisions, 8 pages); `web-page-extra` v3 (30,000 cents); `seo-monthly` v1 (monthly cadence); `social-publishing-monthly` v1 (`requires_publishing_authority=true`); `gst-free-test-item` v1 (gst_free, test only). Also one unapproved v5 draft to prove R-06-05.
- **Seeded terms:** `terms v2026-10-01` and `consent-electronic v1` texts with version ids. A `publishing-authority v1` clause.
- **Test ABN:** use an ABN-format number that passes the checksum but is labelled as test data in fixtures. Never a real business's ABN in committed fixtures. Live ABR lookups only against the founder's own business, done manually.
- **Test phone and email:** provider test numbers and `+test` aliases on a Unite Group-controlled mailbox domain.
- **Synthetic personas (fictional):**
  - "Marlee Tran, Tran Coastal Carpets (sole trader, 3 staff)": happy path, accepts on a phone, then a change order for 2 extra pages.
  - "Dev Okafor, Okafor Restorations Pty Ltd (40 staff)": asks the Q&A agent for a discount, triggering the custom quote path and held-for-approval.
  - "Priya Walsh, Walsh Training Co (no ABN supplied yet)": missing-fact path.
  - "Sam Ellery, attacker persona": tampered price, spoofed IP header, expired link, superseded link.
- **Seeded records:** one SFC request (`crm_leads` with `additional_data.website_redesign`) per persona, a completed CJ-05 review, and one accepted proposal with a deliberately altered `fulfilment.scope` byte for AT-06-15.
- **Needs a human:** AT-06-08 visual check on a real phone (one pass per release). Founder approval of catalogue and terms (R-06-05). Admission (AT-06-14), which remains a founder-session act. Reading the certificate PDF for legibility. Counsel sign-off on the terms template (not automatable).
- **Automatable:** all other ATs in Jest/Playwright against the preview. AT-06-15 and AT-06-13 are negative controls and must be watched failing before the fix is trusted.

## Sources

1. https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/electronic-signatures
2. https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/choice-and-consent-under-eta
3. https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/exemptions-eta
4. https://www.legislation.gov.au/C2004A00553/latest/text (headings only; s10 body not retrieved)
5. https://business.sa.gov.au/news/penalties-for-unfair-contract-terms
6. https://www.smallbusiness.nsw.gov.au/news/new-unfair-contract-penalties-win-small-business
7. https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices
8. https://www.acma.gov.au/avoid-sending-spam
9. https://www.accc.gov.au/business/selling-products-and-services/telemarketing-and-door-to-door-sales (403 this run)
10. https://www.oaic.gov.au/privacy/australian-privacy-principles (not fetched this run)
11. https://www.ignitionapp.com/pricing
12. https://www.ignitionapp.com/product/proposals
13. https://qwilr.com/pricing/
14. https://developers.pandadoc.com/reference/limits.md
15. https://developers.pandadoc.com/reference/change-document-status-manually.md
16. https://developers.pandadoc.com/docs/working-with-pricing-tables.md
17. https://www.pandadoc.com/pricing/ (blocked this run)
18. https://www.proposify.com/pricing
19. https://betterproposals.io/pricing
20. https://www.docuseal.com/pricing
21. https://documenso.com/pricing
22. https://github.com/documenso/documenso/blob/main/packages/lib/server-only/document/complete-document-with-token.ts
23. https://github.com/docusealco/docuseal/blob/master/lib/submission_events.rb
24. https://github.com/OpenSignLabs/OpenSign/blob/staging/apps/OpenSignServer/cloud/parsefunction/pdf/PDF.js
