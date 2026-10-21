---
title: "CJ-07 — Payment and commitment"
type: framework
stage: "07"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-07 — Payment and commitment

**Unite-Group commercial layer; Synthex never handles payment (FD-8).**

This stage turns an accepted proposal (CJ-06) into a paid commitment without a person chasing money. At the moment of acceptance the client pays a deposit, sets up milestone payments, or starts a monthly retainer, using card, BECS direct debit or PayTo. Nexus issues valid Australian tax invoices, records everything in the accounting system (Xero), recovers failed payments automatically, and only then releases the job to Synthex. Done, for the client, means: one tap to pay on their phone, an emailed tax invoice that meets ATO rules, and a clear message that work has started. Done, for Unite Group, means: payment confirmed by the payment provider's webhook (not by a redirect page), invoice reconciled in Xero, and a `job.funded` event that is the only thing allowed to start production.

## What it looks like

1. **Straight from signature to payment.** After tapping Accept in CJ-06, the client lands on a payment screen showing the deposit (for example 50% of a website project), the remaining milestones with dates (DD/MM/YYYY), or the monthly retainer amount, all in AUD with GST shown.
2. **Pick a method.** Apple Pay / Google Pay / card for the deposit; card, BECS direct debit or PayTo for later milestones and retainers. Card details or bank mandate are saved once so later milestones charge automatically.
3. **Confirmation.** The client sees "Payment received, your project has started" and gets an emailed tax invoice/receipt (PDF) with ABN, GST and the words "Tax invoice". If a bank debit is used, they see "Payment pending, usually confirmed within 3 business days" and work starts on confirmation (or on deposit-by-card policy).
4. **Milestones.** When a milestone is accepted by the client in the portal (acceptance criteria from CJ-06), the next instalment is charged automatically to the saved method, with an emailed notice beforehand.
5. **Retainers.** Monthly services (SEO, social, YouTube) bill on a fixed day; the client can update their card or bank details from a self-serve billing page.
6. **Failed payment.** The client gets a friendly text/email with a one-tap link to update their payment method; retries run automatically; production pauses only after a clear grace period and warning, and the client is told exactly what is paused.
7. **Everything in one place.** The portal shows paid and upcoming invoices, receipts and the payment schedule.

## How to build it

**Components (Nexus side only):**
- **Payment provider:** Stripe is the most complete single option: Checkout (hosted, mobile-ready pages for one-off and subscription payments), Invoicing (hosted invoice page, automatic charging), Billing (subscriptions), Quotes (accepted quote converts into a subscription or invoice), Australia BECS Direct Debit, the customer portal for self-serve payment method updates, and Smart Retries. Alternatives for AU bank payments: GoCardless (BECS and PayTo, Xero integration), Airwallex (invoicing and subscription management), Pin Payments (Australian gateway with recurring payments and Xero invoice payments).
- **Accounting:** Xero as the ledger of record. Either use the provider's Xero integration or push invoices and payments through the Xero Accounting API (xero-node SDK, MIT). Choose one writer to avoid duplicate invoices.
- **Billing orchestrator** (Nexus service): on `proposal.accepted` it creates the customer, the deposit Checkout Session or invoice, the milestone schedule (draft invoices) or the subscription, and stores `payment_schedule` rows against the `job_contract` version.
- **Tax invoice renderer:** enforce ATO content rules in code (see below). Store Unite Group's ABN as an account tax ID and the client's ABN when supplied.
- **Webhook consumer:** idempotent handler keyed on event id. Production gating listens only to provider-confirmed events (checkout completed with paid status, invoice paid, invoice payment failed, subscription updated/cancelled). Delayed-notification methods (BECS) stay `pending` until confirmed.
- **Recovery:** Stripe Smart Retries or a custom schedule (Stripe's recommended default is 8 tries within 2 weeks), plus Nexus-sent reminders with the self-serve update link; optional third-party dunning (Churn Buster).

**Data:** `payment_schedule` (contract_id, kind deposit|milestone|retainer, amount_aud_ex_gst, gst_aud, due_date, status scheduled|pending|paid|failed|void, provider_ref), `invoice` (number, issued_at, tax-invoice fields, pdf_url, xero_id), `payment_event` (raw provider event, processed_at).

**Events:** In: `proposal.accepted`, `milestone.accepted`, `contract.versioned` (change request adds a line). Out: `job.funded` (Synthex may start), `milestone.paid`, `payment.failed`, `job.paused_for_payment`, `job.resumed`, `subscription.cancelled`. Synthex receives only `job.funded` / `job.paused_for_payment` / `job.resumed`; it never sees card, bank or invoice data.

**Australian GST and tax invoice rules (ATO, Tier 1):** if a customer asks for a tax invoice it must be provided within 28 days unless the sale is $82.50 (including GST) or less. Under $1,000 it must show seven details: that it is intended to be a tax invoice, seller identity, seller ABN, issue date, brief description with quantity and price, GST amount (or "Total price includes GST" when GST is exactly one-eleventh), and the extent each item is taxable. At $1,000 or more it must also show the buyer's identity or ABN. A PDF by email is acceptable. GST registration is required at $75,000 GST turnover. Practical rule: always issue the $1,000+ format so every invoice is valid regardless of amount.

**Failure states (never look like success):**
- Redirect to "success" page without webhook: show "confirming payment", do not emit `job.funded`.
- BECS pending: `pending`, not `paid`; inform client honestly of up to 3 business days.
- Webhook signature invalid or event out of order: reject, alert, reconcile from the provider API.
- Xero sync failure: invoice marked `unsynced`, retry queue, daily reconciliation report; never silently drop.
- Refund or dispute (chargeback): freeze job state and route to founder.
- Amount mismatch between contract and invoice: block issuing, alert operator.

**Service-specific differences:** Website: deposit plus 1-2 milestones (design approved, launch). Video: deposit plus delivery. SEO/social/YouTube: monthly retainer subscription, first month at acceptance; change requests become extra line items or plan changes.

## Who already does it

- **Ignition** — collects client payment details inside the proposal; once signed, billing and payment run automatically, and it markets accounting integrations (Xero app partner). Copy: no gap between signature and payment. HQ location not stated on the fetched page. — https://www.ignitionapp.com/ [VERIFIED]
- **Stripe Checkout** — prebuilt payment page (hosted or embedded) for one-time and subscription payments. Copy: deposit capture without building card forms. — https://docs.stripe.com/payments/checkout [VERIFIED]
- **Stripe Invoicing** — hosted invoice page, automatic charging, payment plans and automatic collection/dunning. Copy: milestone invoices that charge the saved method. — https://docs.stripe.com/invoicing [VERIFIED]
- **Stripe Smart Retries / revenue recovery** — automatic retries of failed subscription and invoice payments; recommended default 8 tries within 2 weeks; custom retry rules possible. Copy: default recovery schedule. — https://docs.stripe.com/billing/revenue-recovery/smart-retries [VERIFIED]
- **Stripe Australia BECS Direct Debit** — debit from Australian bank accounts with a collected mandate (BSB and account); delayed notification of up to three business days. Copy: lower-fee rail for retainers, with honest pending state. — https://docs.stripe.com/payments/au-becs-debit [VERIFIED]
- **Stripe Tax (Australia)** — GST support; lists the AUD 75,000 registration threshold. — https://docs.stripe.com/tax/supported-countries/asia-pacific/australia [VERIFIED]
- **Stripe customer portal** — lets customers update billing information, payment methods and subscription status themselves. Copy: one-tap "update card" link in dunning messages. — https://docs.stripe.com/customer-management [VERIFIED]
- **GoCardless (AU)** — automated recurring BECS direct debit and PayTo instant bank payments, with a Xero integration to collect invoice payments automatically. — https://gocardless.com/en-au/ [VERIFIED]
- **Airwallex Billing** — invoicing, subscription management and usage-based billing. — https://www.airwallex.com/au/billing [VERIFIED]
- **Pin Payments** — gateway with recurring/subscription payments and Xero invoice payments with automated reconciling. — https://www.pinpayments.com/ [VERIFIED]
- **SPP.co / ManyRequests** — productised-service checkouts where payment triggers intake and delivery; ManyRequests offers branded checkout forms and retainers. Copy: "payment starts the job" gate. — https://spp.co/ [VERIFIED]
- **Churn Buster** — dunning for failed payment recovery plus cancel flows. — https://churnbuster.io/ [VERIFIED]
- **Afterpay** — consumer "Pay in 4" instalments; the fetched business page lists a Services industry, but fit for B2B agency services is doubtful (inferred from its consumer focus on the page). — https://www.afterpay.com/en-AU/business [INFERENCE]
- **Xero + Stripe** — Xero's Stripe page did not load usable content in this run. — https://www.xero.com/au/accept-payments/stripe/ [UNCONFIRMED]

## Open-source candidates

- **killbill/killbill** — "Open-Source Subscription Billing & Payments Platform"; mature, pluggable payment providers; heavy (Java) for our size — Apache-2.0, 5,812 stars, last push 2026-10-19 — https://github.com/killbill/killbill [VERIFIED]
- **getlago/lago** — metering and usage-based billing, subscriptions, payment orchestration; AGPL risk if modified and offered over a network — AGPL-3.0, 10,704 stars, last push 2026-10-21 — https://github.com/getlago/lago [VERIFIED]
- **invoiceninja/invoiceninja** — invoices, quotes, recurring auto-billing, client portal, many gateways including Stripe and GoCardless; source-available under Elastic License 2.0, not open source — NOASSERTION (ELv2 per LICENSE), 10,311 stars, last push 2026-10-20 — https://github.com/invoiceninja/invoiceninja [VERIFIED]
- **InvoiceShelf/InvoiceShelf** — active open-source invoicing app with the same description as Crater (relationship not checked) — AGPL-3.0, 1,865 stars, last push 2026-10-21 — https://github.com/InvoiceShelf/InvoiceShelf [VERIFIED]
- **crater-invoice/crater** — open-source invoicing; inactive since 2024 — AGPL-3.0, 8,355 stars, last push 2024-08-10 — https://github.com/crater-invoice/crater [VERIFIED]
- **stripe-samples/checkout-one-time-payments** — "Use Checkout to quickly collect one-time payments." (deposit) — MIT, 1,063 stars, last push 2026-06-08 — https://github.com/stripe-samples/checkout-one-time-payments [VERIFIED]
- **stripe-samples/subscription-use-cases** — fixed-price and usage subscriptions (retainers) — MIT, 904 stars, last push 2026-05-01 — https://github.com/stripe-samples/subscription-use-cases [VERIFIED]
- **stripe-samples/accept-a-payment** — payment methods reference including local methods — MIT, 855 stars, last push 2026-10-18 — https://github.com/stripe-samples/accept-a-payment [VERIFIED]
- **XeroAPI/xero-node** — official Xero Node SDK for OAuth 2.0 (push invoices and payments) — MIT, 264 stars, last push 2026-09-21 — https://github.com/XeroAPI/xero-node [VERIFIED]

Recommendation from this list: use Stripe (hosted) plus the MIT samples and xero-node; avoid self-hosting AGPL or ELv2 billing engines for a single-tenant internal flow.

## Community signals

- HN discussion of a Stripe failed-payment recovery tool: the founder says Stripe retries a few times then cancels, and commenters push back that charging a backup card without consent feels unethical (Tier 3) — https://news.ycombinator.com/item?id=45348730 [VERIFIED]
- HN "Ask HN: Who is running a profitable productized service business?" thread: operators describe automating everything except the high-value parts (Tier 3) — https://news.ycombinator.com/item?id=16356666 [UNCONFIRMED]
- Freelancer and agency forums (including Australian Flying Solo) describe 25-50% deposits before work starts, with larger projects split into thirds (search snippets only; pages blocked) — https://www.flyingsolo.com.au/forums/topic/web-designers-what-are-your-payment-terms/page/2/ [UNCONFIRMED]
Note: Reddit (r/agency, r/freelance) blocked automated access in this run; no first-hand threads read.

## What we have
- U Stripe webhook records events to a ledger with "NO domain dispatch yet". [VERIFIED]
- U Xero routes for founder bookkeeping; U offers are read-only discovery. [UNCONFIRMED]
- S has working Stripe subscription, entitlement and invoice code. Under FD-8 that code does not make Synthex the payment system; client payment belongs to Unite-Group. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Unite-Group's Stripe webhook does not act on payments yet. Payment-to-job gating belongs in Unite-Group (FD-8), not Synthex. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

A voice agent (Vapi, Retell or OpenAI Realtime behind an AU phone number) can explain the payment schedule, answer "what's this charge?", tell the client a payment failed and why, and send an SMS link to the hosted payment or update-card page. It must never take card numbers or bank details by voice (PCI DSS scope and fraud risk); the client always enters them on the provider's hosted page. It can confirm status from Nexus ("your deposit cleared on 22/10/2026, design starts Monday"). Refund or dispute requests by voice are logged and routed to the founder, not actioned.

## Human checkpoint

- **Founder, once:** set prices, deposit percentage, milestone structure, retainer terms, grace period before pausing work, and refund policy. These are financial decisions and stay founder-owned.
- **Founder, per event:** refunds, credits, waivers, payment plans outside policy, write-offs, and chargeback responses. Never automated.
- **Automatable now (with guards):** deposit capture at acceptance, milestone charging after client acceptance, retainer billing, tax invoice issue, Xero sync and retry-based recovery, because the client agreed the amounts in CJ-06 and the provider confirms each payment. Guard: amounts must equal the signed contract version; any mismatch blocks.
- **Operator:** pausing production for non-payment should notify an operator before taking effect for the first time with a client; later could be automatic after a documented grace period.
- **Client:** the client enters payment details themselves on hosted pages; Nexus and its agents never handle raw card or bank data.

## Sources

1. https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices
2. https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst
3. https://www.ignitionapp.com/
4. https://docs.stripe.com/payments/checkout
5. https://docs.stripe.com/invoicing
6. https://docs.stripe.com/billing/revenue-recovery/smart-retries
7. https://docs.stripe.com/payments/au-becs-debit
8. https://docs.stripe.com/tax/supported-countries/asia-pacific/australia
9. https://docs.stripe.com/customer-management
10. https://docs.stripe.com/billing/subscriptions/webhooks
11. https://docs.stripe.com/invoicing/taxes/account-tax-ids
12. https://docs.stripe.com/quotes
13. https://gocardless.com/en-au/
14. https://www.airwallex.com/au/billing
15. https://www.pinpayments.com/
16. https://spp.co/
17. https://www.manyrequests.com/
18. https://churnbuster.io/
19. https://www.afterpay.com/en-AU/business
20. https://www.xero.com/au/accept-payments/stripe/
21. https://github.com/killbill/killbill
22. https://github.com/getlago/lago
23. https://github.com/invoiceninja/invoiceninja
24. https://github.com/InvoiceShelf/InvoiceShelf
25. https://github.com/crater-invoice/crater
26. https://github.com/stripe-samples/checkout-one-time-payments
27. https://github.com/stripe-samples/subscription-use-cases
28. https://github.com/stripe-samples/accept-a-payment
29. https://github.com/XeroAPI/xero-node
30. https://news.ycombinator.com/item?id=45348730
31. https://news.ycombinator.com/item?id=16356666
32. https://www.flyingsolo.com.au/forums/topic/web-designers-what-are-your-payment-terms/page/2/
33. https://vapi.ai/
