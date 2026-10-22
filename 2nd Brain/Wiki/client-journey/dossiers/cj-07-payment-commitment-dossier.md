---
title: "CJ-07 dossier — Payment and commitment"
type: dossier
stage: "07"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-07 dossier — Payment and commitment

Links: framework [[cj-07-payment-commitment]] · hub [[client-journey-map]] · gaps [[cj-gap-register]] · upstream [[cj-06-proposal-scope-agreement]] · engine [[cj-x3-orchestration-exceptions]] · portal [[cj-x2-client-portal-notifications]] · privacy and cost [[cj-x4-privacy-consent-cost]]

This dossier turns the CJ-07 framework into something an engineer can build and a tester can prove. Payment is not a new state in the SFC v1 machine. It is a **required fact** (`payment_cleared`, class N, `neededBy: admission`, `clientOnly`) that `checkFulfilment(taskId, 'admission')` re-reads from the database and that the `nFactsHash` in the signed admission record commits to. No cleared payment means no admission, so nothing is handed to Synthex. Synthex never sees money, card, bank or invoice data, and never takes payment (FD-8). The build starts from what already exists. Unite-Group's `POST /api/webhooks/stripe` already verifies signatures and writes each event once to a `stripe_events` ledger (`UNIQUE(stripe_event_id)`). It has "NO domain dispatch yet" (read at Unite-Group `origin/main` `e4d92d8ff`, 22/10/2026). This stage adds the dispatcher, the payment schedule, the tax-invoice issuer, the Xero writer and the failed-payment path. Use the Requirements and Acceptance tests as the test plan. The Data contract gives the schema. The Test pack lists what a sandbox run needs.

## Requirements

Human checkpoints are marked **[HUMAN]**. Defaults marked PRESCRIBED are proposals the founder may change. They are not decisions.

- **R-07-01 (MUST)** Production gating reads only provider-confirmed payment. A Checkout success redirect, a `payment_status` read from the browser or a client claim never sets `payment_cleared`. Observable: `payment_cleared` is written only by the webhook dispatcher, with `source:'stripe:<event.id>'`.
- **R-07-02 (MUST)** `payment_cleared` is a class-N required fact with `neededBy: admission`. `checkFulfilment(…, checkpoint:'admission')` returns `{ok:false, code:'missing_fact'}` when it is absent. Observable: a `cc_task_events` failure row with id `fulfilment:admission:missing_fact:<scopeRev>:<contextRev>:<bindingRev>`.
- **R-07-03 (MUST)** The webhook endpoint verifies the `Stripe-Signature` over the raw body. It uses a non-zero tolerance (library default 300 s) and returns 400 on failure, with no ledger row and no domain effect. Observable: HTTP 400 `invalid_signature`, and the `stripe_events` count is unchanged.
- **R-07-04 (MUST)** Ingest is idempotent on `event.id`. This is the existing `stripe_events` unique constraint. A duplicate returns 200 `{idempotent:true}` and causes no second domain effect.
- **R-07-05 (MUST)** Domain effects are idempotent a second way, because Stripe sometimes sends two distinct Event objects for one change. Each effect writes one `cc_task_events` row through `appendTaskEventOnce` with the deterministic id `payment:<data.object.id>:<event.type>`.
- **R-07-06 (MUST)** The endpoint returns 2xx after persisting and before any domain logic. Dispatch runs asynchronously from the ledger (`processed_at IS NULL`). Observable: p95 endpoint latency under 1 s. Ledger-to-dispatch lag p95 is under 60 s (PRESCRIBED).
- **R-07-07 (MUST)** The dispatcher never depends on event order. On any payment event it re-retrieves the Checkout Session, Invoice or Subscription from the Stripe API and decides from that current object, never from the event's `created` time.
- **R-07-08 (MUST)** Delayed-notification methods (BECS, PayTo) set `payment_schedule.status = 'pending'`, never `paid`, until `checkout.session.async_payment_succeeded` or `invoice.paid` arrives. The portal shows "Payment pending — your bank usually confirms within 3 business days" for BECS.
- **R-07-09 (MUST)** Each charge amount equals the signed CJ-06 contract version, re-read from `cc_tasks.metadata.fulfilment.scope` by `scope.revision` and sha256 at the time the Checkout Session or Invoice is created. If they differ, nothing is issued and the job moves to `paused` with reason `amount_mismatch`.
- **R-07-10 (MUST)** Outbound Stripe create calls send an `Idempotency-Key` of `<externalRef>#<scopeRevision>#<scheduleItemId>`. A retried create never makes a second Checkout Session or Invoice.
- **R-07-11 (MUST)** Every invoice carries all the ATO details needed for sales of $1,000 or more, whatever the amount: the words "Tax invoice", seller identity, seller ABN, issue date, description with quantity and price, GST amount or "Total price includes GST", the extent each item is taxable, and the buyer's identity or ABN. Observable: the rendered PDF text contains each field.
- **R-07-12 (MUST)** Only one system writes invoices to Xero, either the Stripe-Xero connector or Nexus via the Xero API. Never both. A Nexus write sends `Idempotency-Key = invoice.number`. Observable: zero duplicate Xero invoices for one `invoice.number` in the reconciliation report.
- **R-07-13 (MUST)** A Xero sync failure marks the invoice `xero_sync = 'unsynced'`, enqueues a retry, and appears in a daily reconciliation report. It never blocks or reverses a cleared payment. It never shows as "synced".
- **R-07-14 (MUST)** A failed retainer or milestone payment (`invoice.payment_failed`) sends the client a one-tap link to update their payment method. Smart Retries runs at 8 tries within 2 weeks (Stripe's recommended default; PRESCRIBED). Work continues through a grace period of 7 days (PRESCRIBED).
- **R-07-15 (MUST) [HUMAN]** The first pause for non-payment with each client is notified to the founder before it takes effect. After the grace period, the job moves to `paused` with `{reason:'payment_failed', owner:'founder', restartCondition:'invoice paid'}`. Synthex receives only a pause signal, never the reason detail.
- **R-07-16 (MUST)** On `invoice.paid` for the overdue invoice, a paused job returns to its prior state only through `checkFulfilment(…,'resume')`. Nothing re-dispatches without that check passing.
- **R-07-17 (MUST) [HUMAN]** Refunds, credits, waivers, write-offs and dispute responses are never automated. `charge.dispute.created` or `charge.refunded` freezes the job (`paused`, reason `dispute` or `refund`) and opens a founder exception.
- **R-07-18 (MUST) [HUMAN]** The client enters card or bank details only on Stripe-hosted pages (Checkout, hosted invoice page, customer portal). No Nexus page, voice agent or AI agent takes, stores or logs a PAN, BSB or account number.
- **R-07-19 (MUST) [HUMAN]** Prices, deposit percentage, milestone structure, grace period and refund policy come from a founder-owned catalogue file. Agents cannot change them.
- **R-07-20 (MUST)** No card surcharge line is added for eftpos, Visa or Mastercard. The RBA removed surcharging from 01/10/2026.
- **R-07-21 (MUST)** The BECS mandate and its Direct Debit Request Service Agreement are collected through Stripe. The mandate id is stored as a C-class grant reference, never as account details.
- **R-07-22 (SHOULD)** The client can see paid and upcoming invoices, receipts and the payment schedule in the portal, with dates as DD/MM/YYYY and amounts in AUD with GST shown.
- **R-07-23 (MUST)** Ledger rows keep the raw event for 7 years (PRESCRIBED, pending counsel against the ATO's 5-year record rule and the APPs). Rendered client-facing text never includes the raw payload.
- **R-07-24 (MUST)** The live and test webhook secrets are separate and environment-scoped. If either is unset, the endpoint returns 503 `webhook not configured`, never 200 (the existing behaviour, kept).
- **R-07-25 (SHOULD)** Fees: domestic card (1.65% + A$0.30) and Invoicing Starter 0.4% per paid invoice, or Billing 0.7% for subscriptions, are recorded per invoice in `payment_event.fee_aud`. Per-client processing cost is then visible in X4 cost attribution.
- **R-07-26 (MUST)** Availability: if the webhook is down for up to 3 days, no payment is lost, because Stripe retries delivery for up to 3 days. A daily reconciler lists Stripe objects paid in the last 72 h with no `payment_cleared` and replays them through the dispatcher.

## Acceptance tests

- **AT-07-01** (R-07-01, R-07-02) Given an accepted CJ-06 scope and a completed card Checkout, but the webhook endpoint is disabled. When the client lands on the success URL. Then the page shows "Confirming your payment…". `payment_cleared` is absent. `checkFulfilment(admission)` returns `missing_fact`. `fulfilment.state` stays `identity_confirmed`.
- **AT-07-02** (R-07-03) Given a valid event body with one byte changed after signing. When it is POSTed. Then the response is HTTP 400 `{"error":"invalid_signature"}` and the `stripe_events` row count is unchanged.
- **AT-07-03** (R-07-03) Given a correctly signed event whose `t=` is 10 minutes old. When it is POSTed. Then HTTP 400, and no row.
- **AT-07-04** (R-07-04) Given event `evt_A` already in `stripe_events`. When Stripe redelivers `evt_A`. Then HTTP 200 `{"received":true,"idempotent":true}`, there is still one `stripe_events` row, and one `cc_task_events` row `payment:<cs_id>:checkout.session.completed`.
- **AT-07-05** (R-07-05) Given two distinct events `evt_A` and `evt_B` with the same `data.object.id` and `type`. When both are dispatched. Then there is exactly one `cc_task_events` payment row and one `payment_cleared` write.
- **AT-07-06** (R-07-07) Given `invoice.paid` delivered before `invoice.created`. When dispatch runs. Then the dispatcher retrieves the invoice from the API, marks the schedule item `paid`, and the later `invoice.created` does not regress it to `scheduled`.
- **AT-07-07** (R-07-08) Given a BECS Checkout using Stripe's BECS test account for a delayed success. When `checkout.session.completed` arrives with `payment_status:'unpaid'`. Then `payment_schedule.status = 'pending'`, the portal shows the pending text, and admission still returns `missing_fact`. When `checkout.session.async_payment_succeeded` arrives: `paid`, `payment_cleared` is written, and admission passes check 5.
- **AT-07-08** (R-07-08) Given a BECS payment set to fail. When `checkout.session.async_payment_failed` arrives. Then status is `failed`, the client is sent the update-method link, and no admission happens.
- **AT-07-09** (R-07-09) Given a scope at revision 3 for A$5,500 incl. GST, and a schedule item computed from revision 2 (A$4,400). When the billing orchestrator tries to create the deposit session. Then no Stripe call is made, the job is `paused` with reason `amount_mismatch`, and a founder exception is open.
- **AT-07-10** (R-07-10) Given a network timeout after the Checkout Session create was sent. When the orchestrator retries with the same `Idempotency-Key`. Then Stripe returns the same session id, and there is one session in the dashboard for that `externalRef#scopeRevision#item`.
- **AT-07-11** (R-07-11) Given a A$330 invoice (under $1,000). When its PDF is rendered. Then the text contains "Tax invoice", Unite Group's ABN, the buyer's name or ABN, the issue date in DD/MM/YYYY, the line description, quantity and price, and "GST" with an amount. The test fails if any one is missing.
- **AT-07-12** (R-07-12, R-07-13) Given the Xero API returns 429 or 500 for `createInvoices`. When sync runs. Then the invoice shows `xero_sync='unsynced'`, the retry is queued, and the daily report lists it. After the retry succeeds, Xero holds one invoice with that number, not two.
- **AT-07-13** (R-07-14) Given a retainer subscription whose test card starts failing (Stripe's "attach succeeds, charge fails" test card). When the renewal invoice fails. Then `invoice.payment_failed` is recorded, the client gets an SMS or email with the customer-portal link, the job is still running, and `payment_schedule.status='failed'`.
- **AT-07-14** (R-07-15) Given the 7-day grace period has expired on a client's first-ever failure. When the pause job runs. Then a founder approval request exists and `fulfilment.state` is unchanged until the founder approves. After approval: `paused`, with `{reason:'payment_failed', restartCondition:'invoice paid'}`.
- **AT-07-15** (R-07-16) Given a job paused for non-payment. When `invoice.paid` arrives. Then `checkFulfilment(resume)` runs and returns ok, and the state goes back to its pre-pause value. If resume returns `stale_scope`, the job stays paused and shows that code.
- **AT-07-16** (R-07-17) Given a delivered deposit. When `charge.dispute.created` arrives. Then the job is `paused` (reason `dispute`), a founder exception exists, and no automatic refund or evidence submission happened.
- **AT-07-17** (R-07-18) Given a full sandbox run with logging at debug level. When the logs, `stripe_events.payload` rendering and the Nexus database are searched for the Stripe test PAN and BECS test account number. Then there are zero matches outside Stripe-hosted objects. This is the positive control: the same search finds the planted string in a fixture file.
- **AT-07-18** (R-07-20) Given any card Checkout. When the line items are inspected. Then there is no surcharge line.
- **AT-07-19** (R-07-24) Given `STRIPE_WEBHOOK_SECRET` unset in a preview environment. When any POST arrives. Then HTTP 503 `{"error":"webhook not configured"}`, never 200.
- **AT-07-20** (R-07-26) Given the webhook was down for 6 hours and 2 payments completed in that time. When the daily reconciler runs. Then both get `payment_cleared` through the same dispatcher, and the reconciler's report lists them as "recovered by reconciliation".
- **AT-07-21** (R-07-02, separation of duties) Given a Synthex service principal. When it attempts to write `payment_cleared` or call the admission route. Then it is refused: `action_not_allowed` or the founder-table check fails, and the attempt is logged.

## Data contract

**Fields (Nexus only; Synthex receives none of these)**

| Name | Type | Required | Source | PII |
|---|---|---|---|---|
| `payment_cleared` (required fact) | `{value:true, scheduleItemId, amountAud, clearedAt, source:'stripe:<event.id>'}` | yes, at admission | webhook dispatcher | no (commercial) |
| `payment_schedule.id` | uuid | yes | billing orchestrator | no |
| `payment_schedule.contract_ref` | `externalRef#scopeRevision` + scope sha256 | yes | CJ-06 accepted scope | no |
| `payment_schedule.kind` | `deposit \| milestone \| retainer` | yes | catalogue | no |
| `payment_schedule.amount_aud_inc_gst` / `gst_aud` | integer cents | yes | scope × catalogue | no |
| `payment_schedule.due_date` | date (DD/MM/YYYY in UI) | yes | catalogue | no |
| `payment_schedule.status` | `scheduled \| pending \| paid \| failed \| void` | yes | dispatcher | no |
| `payment_schedule.provider_ref` | Checkout Session, Invoice or Subscription id | yes once issued | Stripe | no |
| `invoice.number`, `issued_at`, `pdf_url` | string, timestamptz, url | yes | issuer | no |
| `invoice.buyer_name` / `buyer_abn` | string | yes (always issue the ≥$1,000 format) | ABR-checked CJ-03 facts | **yes** for a sole trader (personal name) |
| `invoice.xero_id`, `xero_sync` | string, `synced \| unsynced \| n/a` | yes | Xero writer | no |
| `payment_method_grant` | C-class grant `{granted, method:'stripe_mandate'\|'stripe_card', provider:'stripe', vaultRef:<pm_ or mandate id>, grantedAt}` | for milestones and retainers | Stripe | reference only; never PAN, BSB or account |
| `stripe_events` row | `{stripe_event_id UNIQUE, type, api_version, livemode, payload jsonb, processed_at}` | yes | existing U route | payload may contain billing name and email: **yes** |
| `payment_event.fee_aud` | integer cents | SHOULD | balance transaction | no |

**Events**

| Event | Payload | Producer | Consumer |
|---|---|---|---|
| `proposal.accepted` (in) | `externalRef, scopeRevision, scopeHash` | CJ-06 | billing orchestrator |
| `milestone.accepted` (in) | `externalRef, milestoneId, acceptedBy` | CJ-11 portal | orchestrator → finalise the next invoice |
| Stripe `checkout.session.completed`, `checkout.session.async_payment_succeeded` / `_failed`, `invoice.paid`, `invoice.payment_failed`, `customer.subscription.updated` / `deleted`, `charge.refunded`, `charge.dispute.created` (in) | Stripe Event | Stripe | `stripe_events` → dispatcher |
| `payment.cleared` (out, `cc_task_events`) | `{scheduleItemId, amountAud, providerRef}`; id `payment:{objectId}:{type}` | dispatcher | admission checkpoint (re-read, not trusted) |
| `payment.failed` / `job.paused_for_payment` / `job.resumed` (out) | `{externalRef, reasonCode}` only | dispatcher | X3 engine; Synthex gets `paused` or `resumed` via `sfc.handoff.v1` state, never the reason detail |
| `invoice.issued` / `invoice.xero_synced` (out) | `{number, xeroId?}` | issuer, Xero writer | portal, reconciliation report |

**State transitions this stage owns.** None in `fulfilment.state` directly. It writes the `payment_cleared` fact, which unblocks `identity_confirmed → admitted` (the founder admission still performs the transition). It also requests `→ paused` (reason `payment_failed | dispute | refund | amount_mismatch`) and `paused → <prior>` via the resume checkpoint. It owns `payment_schedule.status`: `scheduled → pending → paid`, `scheduled|pending → failed → paid`, `* → void`.

**Idempotency keys.** Inbound: `stripe_events.stripe_event_id` (existing UNIQUE), then the `cc_task_events` id `payment:<data.object.id>:<event.type>`. Outbound to Stripe: `Idempotency-Key: <externalRef>#<scopeRevision>#<scheduleItemId>`. Stripe v1 keys can be pruned after 24 h, so a retry later than that must first look up `provider_ref`. Outbound to Xero: `Idempotency-Key: <invoice.number>`.

## Vendor and API specifics

- **Stripe webhooks** — HMAC-SHA256 `Stripe-Signature` over the raw body. Live-mode delivery is retried for up to three days with exponential backoff (a sandbox retries 3 times over a few hours). Order is not guaranteed. Track event ids for duplicates. Up to 16 event destinations. Read 22/10/2026 — https://docs.stripe.com/webhooks [UNCONFIRMED]
- **Stripe Checkout fulfilment** — webhooks are required, not just the landing page. The fulfil function "might be called multiple times, possibly concurrently". Delayed methods emit `checkout.session.async_payment_succeeded`. Checkout waits up to 10 s for the webhook response before redirecting. Read 22/10/2026 — https://docs.stripe.com/checkout/fulfillment?payment-ui=stripe-hosted [VERIFIED]
- **Stripe idempotent requests** — an `Idempotency-Key` header. v1 saves the first response, including 500s. Keys can be pruned after at least 24 h, and changed parameters with the same key raise an error. Read 22/10/2026 — https://docs.stripe.com/api/idempotent_requests [VERIFIED]
- **Stripe subscription and invoice events** — `invoice.paid` ("Sent when the invoice is successfully paid") gates retainer months. A failed payment leaves the invoice `open` and emits `invoice.payment_failed`. Read 22/10/2026 — https://docs.stripe.com/billing/subscriptions/webhooks [VERIFIED]
- **Stripe Smart Retries** — recommended default of 8 tries within 2 weeks; windows from 1 week to 2 months. There is no retry when no payment method exists or the issuer returned a hard decline. Read 22/10/2026 — https://docs.stripe.com/billing/revenue-recovery/smart-retries [VERIFIED]
- **Stripe AU BECS Direct Debit** — needs a mandate (name, BSB, account) and acceptance of the Service Agreement. Up to 3 business days for notification. New users default to A$10,000 per transaction and A$10,000 per week, a limit that matters for website deposits. Read 22/10/2026 — https://docs.stripe.com/payments/au-becs-debit [VERIFIED]
- **Stripe PayTo** — real-time AU payments. The customer approves a mandate in their banking app. Final status usually arrives within 60 s of mandate authorisation, and it is available through Checkout Sessions. Read 22/10/2026 — https://docs.stripe.com/payments/payto [VERIFIED]
- **Stripe AU pricing** (read 22/10/2026, fees include GST) — domestic cards 1.65% + A$0.30, international 3.5% + A$0.30, both with "lower pricing" from 01/04/2027. BECS and PayTo 1% + A$0.30, capped at A$3.50. Invoicing Starter 0.4% per paid invoice. Billing pay-as-you-go 0.7%. Dispute fee A$25.00 — https://stripe.com/au/pricing [VERIFIED]
- **Stripe account tax IDs** — `au_abn` is a supported account tax ID and renders on invoices. Whether Stripe's PDF is titled "Tax invoice" for AU was not confirmed. AT-07-11 must check the rendered PDF, or the tax invoice must come from Xero instead — https://docs.stripe.com/invoicing/taxes/account-tax-ids [VERIFIED]
- **Xero Accounting API limits** — the limits page did not render without JavaScript. Third-party sources report 60 calls/min and 5,000 calls/day per tenant, 5 concurrent calls, and 10,000/min app-wide. A 19/10/2026 article reports a Starter tier capped at 1,000 calls/day and a 2026 usage-based pricing change. All need confirming on Xero's own site before we rely on them — https://developer.xero.com/documentation/guides/oauth2/limits/ [UNCONFIRMED]
- **Xero OAuth 2.0 and idempotency** — the official SDK sends an `Idempotency-Key` header (128 characters max) on `createInvoices` and `createPayment`, so Nexus can retry safely (see Reference implementation) — https://github.com/XeroAPI/xero-node [VERIFIED]
- **GoCardless AU (alternative bank rail)** — 1% + $0.40 per transaction, capped at $4, plus 0.3% above $3,000, ex GST. PayTo marked "coming soon". Xero integration collects invoice payments automatically. Read 22/10/2026 — https://gocardless.com/en-au/pricing/ [VERIFIED]

## Competitor teardowns

- **Ignition** (proposal → payment → billing for professional-services firms) — https://www.ignitionapp.com/ [VERIFIED] — Steps:
  1. The firm builds a proposal from its service library.
  2. The client reviews and signs online.
  3. On the same page the client enters a card or bank account, under the promise "Collect client payment details upfront in the proposal. Once signed, billing and payment happen automatically".
  4. Invoices are then raised on the agreed schedule and synced to the accounting system. It brands itself "Trusted by 4,000+ Xero partners".
  5. Pricing: see [[cj-06-proposal-scope-agreement-dossier]], Vendor and API specifics. The AUD plan prices (Solo $49 to Pro+ $599 a month, ex-tax) are loaded by script, so a plain-text read of the pricing page shows only the trial, "Custom enterprise pricing" and add-ons.
  **Copy:** no gap between signing and payment authority. The mandate is captured in the same session as acceptance. **Avoid:** an all-in-one where payment, proposal and ledger live in a third-party SaaS. We would lose the `externalRef#scopeRevision` binding that our admission check needs, and pay a per-seat fee for a two-person business
- **Stripe Quotes** — https://docs.stripe.com/quotes [UNCONFIRMED] — Steps:
  1. Create a draft quote with recurring and one-off lines plus tax.
  2. Finalise it, which assigns a number like `QT-…-0001-1`; a revision increments the last part.
  3. Send the PDF.
  4. **The merchant marks it accepted** (Dashboard "Convert to invoice/subscription", or `POST /v1/quotes/:id/accept`). "Accepted quotes automatically generate an invoice, subscription or subscription schedule". One-off quotes create a draft invoice with `auto_advance:false`.
  5. Requires the **Invoicing Plus** plan.
  **Copy:** the quote-revision numbering, which maps cleanly to our `scope.revision`. **Avoid:** using Quotes as the acceptance record. The client has no native accept button, so acceptance must stay in CJ-06's captured "I accept" with consent fields. The extra plan cost is not justified when Checkout plus Invoicing covers deposits, milestones and retainers
- **HoneyBook** (creative-services CRM) — https://www.honeybook.com/pricing [VERIFIED] — Steps:
  1. A service and pricing guide.
  2. A proposal that combines selection, contract and invoice, which the page sums up as "Let clients book, sign, and pay from a single file".
  3. Invoices on one-time, recurring or custom schedules.
  4. Automations (Essentials and up) for reminders.
  5. Pricing (USD/month, billed yearly, read 22/10/2026): Starter $29, Essentials $49, Premium $109. Card fees "start at 2.7% + 10¢". The page conflicts on whether Australia is supported.
  **Copy:** one artefact that holds scope, signature and payment schedule. **Avoid:** US-centric fees and ACH, and no evidence of ATO-compliant tax invoices or BECS
- **GoCardless + Xero** (bank-debit retainers for AU SMEs) — https://gocardless.com/en-au/pricing/ [VERIFIED] — Steps:
  1. The client completes a branded mandate form once.
  2. Invoices raised in Xero are collected automatically on the due date.
  3. Failed payments are recovered with the "Success+" add-on.
  4. Fees 1% + $0.40, capped at $4 (ex GST). This beats card fees on retainers above roughly A$300/month (our inference from the two price lists).
  **Copy:** Xero as the invoice source of truth, with the payment rail as collector, which gives one Xero writer by design. **Avoid:** adding a second rail before Stripe BECS or PayTo is proven, because it doubles webhook surfaces and reconciliation

## Reference implementation

- **CleanExpo/Unite-Group** `apps/web/src/app/api/webhooks/stripe/route.ts` (no licence file, public, 1 star, pushed 21/10/2026). `POST` reads `request.text()` (the raw body) and runs `stripe.webhooks.constructEvent`. It returns 400 `invalid_signature` on failure and 503 if the secret is unset. It inserts into `stripe_events`, where a `23505` unique violation → 200 `{idempotent:true}`, with `runtime='nodejs'` and `maxDuration=30`. **Verdict: adopt.** It is already the ingest half. Add `processed_at` and an async dispatcher; do not rewrite — https://github.com/CleanExpo/Unite-Group/blob/main/apps/web/src/app/api/webhooks/stripe/route.ts [VERIFIED]
- **stripe/stripe-node** (MIT, 4,537 stars, pushed 21/10/2026). `src/Webhooks.ts` → `createWebhooks()` exposes `constructEvent` and `constructEventAsync`, with `DEFAULT_TOLERANCE: 300 // 5 minutes`. Tolerance is passed through to the header check. **Verdict: adopt** (already a dependency). Tests can use the library's test-header generator to sign fixtures instead of hand-rolled HMAC — https://github.com/stripe/stripe-node/blob/master/src/Webhooks.ts [UNCONFIRMED]
- **stripe-samples/checkout-one-time-payments** (MIT, 1,063 stars, pushed 08/06/2026). `server/node/server.js` keeps `req.rawBody` via `express.json({verify})` for signature checks. `POST /create-checkout-session` and `GET /checkout-session` show the success-page lookup. **Verdict: study only.** It is the pattern for the deposit session; Next.js already gives the raw body — https://github.com/stripe-samples/checkout-one-time-payments [VERIFIED]
- **vercel/nextjs-subscription-payments** (MIT, 7,711 stars, **archived**, last push 23/01/2025). `app/api/webhooks/route.ts` has a `relevantEvents` Set, a `switch` on type, and `manageSubscriptionStatusChange` on `checkout.session.completed` and `customer.subscription.*`. It does **no event-id dedupe** and processes synchronously before replying. **Verdict: avoid as a base**, because it is archived and breaks R-07-04, R-07-06 and R-07-07. Study the event allow-list only — https://github.com/vercel/nextjs-subscription-payments [VERIFIED]
- **XeroAPI/xero-node** (MIT, 264 stars, pushed 21/09/2026). In `src/gen/api/accountingApi.ts`, `createInvoices(xeroTenantId, invoices, summarizeErrors?, unitdp?, idempotencyKey?, …)` and `createPayment(xeroTenantId, payment, idempotencyKey?)` set the `Idempotency-Key` header. `updateOrCreateInvoices` is the upsert. **Verdict: adopt** if Nexus is the Xero writer — https://github.com/XeroAPI/xero-node [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Paid, but webhook not received | Reconciler: Stripe paid objects older than 15 min with no `payment_cleared` | "Confirming your payment…" (never "started") | Stripe retries for 3 days; daily reconciler replays | Nexus dispatcher |
| Forged or modified webhook | 400 `invalid_signature` rate alert above 5/h | Nothing | Rotate the secret (24 h overlap); review IPs | Founder |
| Duplicate delivery or duplicate Event objects | `23505` on ledger; `appendTaskEventOnce` no-op | Nothing | None needed | Dispatcher |
| Out-of-order events | Dispatcher always re-retrieves the object | Correct status | n/a | Dispatcher |
| BECS or PayTo pending, then failed | `async_payment_failed` / `invoice.payment_failed` | "Payment didn't go through — update your details" with a link | Update method; retry | Client, then dispatcher |
| Amount ≠ signed scope | Pre-issue comparison | "We're finalising your invoice" (no charge) | Founder fixes the catalogue or re-signs scope | Founder |
| BECS over the A$10,000 new-user limit | Stripe error on create | Offered card or PayTo for the deposit | Ask Stripe support to raise the limit | Founder |
| Xero 429/5xx or token expired | Sync error → `unsynced` | Nothing (the invoice email comes from the issuer) | Retry with backoff; re-consent OAuth if refresh fails | Nexus, then founder |
| Duplicate Xero invoices (two writers) | Daily report: count by `invoice.number` > 1 | Possibly a duplicate email, so suppress client email from the second writer | Disable one writer; void the duplicate in Xero | Founder |
| Tax invoice missing a field | AT-07-11 PDF text check in CI on a sandbox invoice | n/a (blocked before send) | Fix the template or issuer | Nexus |
| Dispute or chargeback | `charge.dispute.created` | "Your project is on hold — we'll be in touch" | Founder responds in the Stripe dashboard | Founder |
| Retainer cancelled by the client | `customer.subscription.deleted` | Confirmation, and when work ends | Job → `paused` at period end; CJ-13 offboarding | Founder |
| Stripe outage | Create fails 5xx | "Payments are temporarily unavailable, we'll text you a link" | Retry, then SMS a link when restored | Nexus |

## KPIs

| Metric | Definition | Target (assumed unless stated) | Where measured |
|---|---|---|---|
| Unpaid admissions | Jobs reaching `admitted` without a `payment_cleared` row | **0** (hard invariant) | SQL over `cc_tasks` × `cc_task_events` |
| Accept-to-cleared time | median(`payment_cleared.clearedAt` − `proposal.accepted`) for card | < 10 min card; < 4 business days BECS | `cc_task_events` |
| Webhook ingest latency | p95 of the endpoint's response time | < 1 s | Vercel logs |
| Dispatch lag | p95 of `processed_at − stripe_events.created_at` | < 60 s | `stripe_events` |
| Recovered failed payments | `invoice.paid` after `invoice.payment_failed` ÷ failed invoices, 30-day window | ≥ 50% (no baseline yet) | Stripe + ledger |
| Xero sync completeness | Invoices `synced` within 24 h ÷ issued | 100%; any `unsynced` > 24 h is an exception | Reconciliation report |
| Tax-invoice validity | Invoices passing the 8-field check ÷ issued | 100% | AT-07-11 run on every template change |
| Processing cost share | Σ `fee_aud` ÷ Σ paid | < 2% | `payment_event` |
| **Client-metric link (candidate, not decided)** | Days in the month a CARSI or RestoreAssist pilot job is *not* paused for payment. Paused months produce no content, so no enrolments or trial sign-ups come from it | ≥ 97% of days | `fulfilment.state` history, next to the CJ-13 client metric |

## Australian legal specifics

Not legal advice. Items marked *counsel* need a lawyer or the accountant before we rely on them.

- **GST tax invoices (ATO, Tier 1).** If asked, issue within 28 days unless the sale is $82.50 incl. GST or less. Under $1,000, seven details are required. At $1,000 or more, the buyer's identity or ABN is also required, and the ATO says invoices meeting the $1,000+ requirements "can also" be used for smaller sales. Page last updated 18/09/2026 — https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices (fetched with a browser user agent; WebFetch got 403). [UNCONFIRMED] (WebFetch got 403 again on 22/10/2026; only the earlier browser read supports it)
- **GST registration** is required at $75,000 GST turnover — https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst. *Accountant:* confirm Unite Group's registration and that the invoicing entity's ABN matches the Stripe account. [UNCONFIRMED] (ATO page returned 403 on 22/10/2026)
- **Card surcharging.** The RBA's Conclusions Paper (31/03/2026) removes surcharging on eftpos, Mastercard and Visa debit, prepaid and credit cards, with most changes effective 01/10/2026 — https://www.rba.gov.au/media-releases/2026/mr-26-10.html [VERIFIED] (release read 22/10/2026). Amex arrangements are unchanged pending further review [UNCONFIRMED] (the release does not mention Amex). Hence R-07-20.
- **BECS direct debit.** A Direct Debit Request and Service Agreement must be accepted (Stripe generates the mandate). *Counsel:* the wording of our pre-debit notice and the notice period for milestone and retainer debits. [UNCONFIRMED] (no source cited or fetched this run)
- **Australian Consumer Law: unfair contract terms in small-business contracts** (penalties in force since 09/11/2023) cover deposit forfeiture, pause-for-non-payment and auto-renewal clauses. ACCC page blocked automated reads (403) — https://www.accc.gov.au/business/business-rights-and-protections/unfair-contract-terms. *Counsel* before the grace period and pause terms are fixed. [UNCONFIRMED] (ACCC page returned 403 again on 22/10/2026)
- **ACL consumer guarantees** apply to services bought by a business for under $100,000 (*counsel* to confirm the current threshold and refund obligations). [UNCONFIRMED] (no source cited or fetched this run)
- **Privacy Act 1988 / APPs.** Billing name, email, buyer ABN for a sole trader and the raw `stripe_events.payload` are personal information. APP 11 requires security and destruction or de-identification when the information is no longer needed, so set the retention in R-07-23 with the accountant against the ATO 5-year record rule (ATO page not reached in this run). Stripe and Xero are overseas-hosted sub-processors and need an APP 8 entry in the X4 processor register. [UNCONFIRMED] (no source cited; the ATO record rule page was not reached)
- **Spam Act 2003.** Payment-failure and receipt messages are transactional and factual. *Counsel:* confirm they are not "commercial electronic messages" if they carry any promotional line. Keep them free of marketing content. [UNCONFIRMED] (no source cited; classification is for counsel)
- **PCI DSS.** Using only Stripe-hosted pages keeps Nexus to the lightest self-assessment scope [INFERENCE] (from R-07-18; PCI SSC documents not fetched).

## Test pack

- **Stripe sandbox account** (test mode) with:
  - the webhook endpoint registered for exactly the events in the Data contract, and a separate `whsec_` secret;
  - Stripe CLI `stripe listen --forward-to` for local runs and `stripe trigger` for single events;
  - Stripe's published test cards (success, decline, "attach succeeds, charge fails") and BECS and PayTo test accounts. Use the docs' own values; never put them in prose or logs except the AT-07-17 fixture;
  - a test clock for retainer renewals (AT-07-13, AT-07-14).
- **Signed-fixture generator** using stripe-node's test-header helper. It needs valid, tampered-byte and 10-minute-old variants (AT-07-02, AT-07-03), plus a duplicate pair with different `evt_` ids and the same object (AT-07-05).
- **Xero Demo Company (AU)** connected through a test OAuth app, plus a fault-injection proxy that returns 429 and 500 on demand (AT-07-12).
- **Nexus preview environment:**
  - `STRIPE_WEBHOOK_SECRET` set and, for AT-07-19, a second preview with it unset;
  - seeded `cc_tasks` rows with `external_ref = 'sfc:website-redesign:test-0001'` at `identity_confirmed`, with an accepted scope at revision 2 and revision 3 for AT-07-09;
  - seeded binding and context.
- **Catalogue fixture:** deposit 50%, two milestones, retainer A$1,100/month incl. GST, 7-day grace. All of these are fixture values, not prices.
- **Test ABNs:** fictional, checksum-valid ABNs generated by the ABN algorithm for "Seller Pty Ltd (test)" and "Buyer" fixtures. Never a real business's ABN.
- **PDF text extractor** for AT-07-11 (pdf text → field assertions).
- **Synthetic personas (fictional):**
  - *Mia Kowalczyk*, sole trader dog groomer, Ballarat VIC. Card deposit A$330 (sub-$1,000 invoice, buyer is a personal name → PII path).
  - *Harbourline Plumbing Pty Ltd*, Wollongong NSW. Website deposit A$5,500 by BECS (pending path; near the A$10,000 limit if the amount is raised).
  - *Saltbush Training Co*, Darwin NT. Monthly retainer, card fails on month 2 (dunning, grace, founder-approved pause, resume).
- **Tests needing a human:**
  - AT-07-14 (founder approves the first pause);
  - AT-07-16 (founder handles the dispute);
  - a one-off review of the rendered tax-invoice PDF by the accountant before the first live invoice;
  - founder sign-off of the catalogue values (R-07-19).
  Everything else runs unattended in the sandbox.

## Sources

1. https://docs.stripe.com/webhooks
2. https://docs.stripe.com/checkout/fulfillment?payment-ui=stripe-hosted
3. https://docs.stripe.com/api/idempotent_requests
4. https://docs.stripe.com/billing/subscriptions/webhooks
5. https://docs.stripe.com/billing/revenue-recovery/smart-retries
6. https://docs.stripe.com/payments/au-becs-debit
7. https://docs.stripe.com/payments/payto
8. https://stripe.com/au/pricing
9. https://docs.stripe.com/invoicing/taxes/account-tax-ids
10. https://docs.stripe.com/quotes
11. https://developer.xero.com/documentation/guides/oauth2/limits/
12. https://github.com/XeroAPI/xero-node
13. https://gocardless.com/en-au/pricing/
14. https://www.ignitionapp.com/
15. https://www.ignitionapp.com/pricing
16. https://www.honeybook.com/pricing
17. https://github.com/CleanExpo/Unite-Group/blob/main/apps/web/src/app/api/webhooks/stripe/route.ts
18. https://github.com/stripe/stripe-node/blob/master/src/Webhooks.ts
19. https://github.com/stripe-samples/checkout-one-time-payments
20. https://github.com/vercel/nextjs-subscription-payments
21. https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices
22. https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst
23. https://www.rba.gov.au/media-releases/2026/mr-26-10.html
24. https://www.accc.gov.au/business/business-rights-and-protections/unfair-contract-terms
25. https://www.activepieces.com/blog/xero-api-setup-authentication-and-limits-2026 (secondary, for Xero limits only)
26. https://truto.one/blog/how-do-i-integrate-with-the-xero-api-a-guide-for-b2b-saas/ (secondary, for Xero limits only)
