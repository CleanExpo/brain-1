---
title: "CJ-06 — Proposal, scope and agreement"
type: framework
stage: "06"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-06 — Proposal, scope and agreement

This stage turns what Nexus already knows about the client (intake from Stage A, profile, brand persona and site scan from Stage B, initial review from Stage C) into one fixed-scope proposal the client can read, question and accept on a phone. The proposal names the deliverables, timeline, acceptance criteria, revision allowance, exclusions, assumptions and price (AUD, GST shown). Done, for the client, means: they have signed it electronically, they hold a PDF copy, and they know exactly what they will get, by when, and what counts as "extra". Done, for Unite Group, means: the accepted scope is frozen as an immutable, versioned job contract that CJ-07 (payment) and Synthex production read from, and every later change goes through a priced change request rather than an email.

## What it looks like

1. **Proposal appears, not requested.** When Stage C (initial review) closes, Nexus drafts the proposal automatically and sends the client a text/email with a single link: "Your website redesign proposal is ready." No human writes it.
2. **Phone-first proposal page.** The client opens a mobile web page (Nexus client portal) showing, top to bottom: a one-paragraph summary in plain English; a deliverables list with quantities (for example "up to 8 pages", "1 homepage concept, 2 revision rounds"); a timeline with dated milestones (DD/MM/YYYY); acceptance criteria per deliverable ("page passes the agreed checklist and you approve it in the portal"); revision allowance; exclusions; assumptions (what the client must supply, for example their own real photos, since imagery comes only from owned photos); price in AUD with GST; and payment terms (handed to CJ-07).
3. **Optional add-ons as toggles.** Pre-priced extras (for example extra pages, a YouTube channel set-up, monthly SEO retainer) are tick-boxes that recalculate the total live. This is the Ignition/Qwilr pattern of letting the client shape the package inside fixed limits.
4. **Ask questions in place.** A "Ask about this proposal" button opens chat or a voice call. The AI answers only from the proposal, the service catalogue and the terms. If the client asks for something outside scope, the AI offers a priced add-on or a "request a custom quote" path; it never silently expands scope.
5. **Accept and sign.** The client types or draws their name, ticks "I have read and accept the scope and terms", and taps Accept. Nexus records the signer identity evidence (verified email or SMS one-time code, IP, timestamp, document hash).
6. **Frozen contract.** The signed PDF plus an audit certificate is emailed to the client and stored. The scope becomes read-only version 1 of the job contract. The client is handed straight to CJ-07 to pay the deposit.
7. **Later changes.** Any new request during delivery becomes a change request: the AI drafts a short addendum (what changes, cost, timeline impact), the client accepts it the same way, and the contract moves to version 2.

## How to build it

**Components (Nexus side):**
- **Service catalogue** (data): per service (website, video, SEO, social, YouTube) a template of deliverables, default quantities, revision allowance, standard exclusions, acceptance-criteria checklist, base price and add-on prices. The AI fills a template; it does not invent pricing.
- **Proposal composer** (LLM): reads intake, profile, brand persona, site scan and Stage C findings; selects a catalogue template; writes the summary, maps findings to deliverables, and drafts assumptions. Output is structured JSON validated against a schema (every deliverable must come from the catalogue; price must equal catalogue maths), then rendered to HTML and PDF (pdfme or react-pdf).
- **Proposal Q&A agent** (LLM, retrieval over the proposal, catalogue and terms only), shared between chat and voice.
- **E-signature service**: self-hosted DocuSeal or Documenso (both AGPL; see Open-source candidates) or a hosted provider via API. Must return a signed PDF, a completion certificate and a webhook.
- **Contract store**: table `job_contract` (id, client_id, version, status draft|sent|viewed|accepted|superseded|void, scope_json, price_aud_ex_gst, gst_aud, pdf_url, doc_sha256, signer_name, signer_email, signer_verification_method, signed_at, ip). Accepted rows are immutable; changes create a new version linked by `supersedes_id`.
- **Change-request flow**: same composer in "addendum" mode, limited to the delta.

**Events:**
- In: `review.completed` (from Stage C), `client.question` (chat/voice), `changeRequest.created`.
- Out: `proposal.sent`, `proposal.viewed`, `proposal.accepted` (consumed by CJ-07 to start payment), `proposal.expired`, `contract.versioned` (consumed by Synthex as the brief it must build to).

**Which AI does what:** a drafting model composes the proposal from templates; a separate checker pass (deterministic code plus a second model) verifies every deliverable, price and date against the catalogue and flags anything that is not a catalogue item for human approval. The Q&A agent is retrieval-only.

**Failure states (must look like failures, never success):**
- Missing intake data: proposal stays `draft` with a named gap ("we need your current domain login"), not sent with blanks.
- Price or deliverable not in the catalogue: blocked for operator approval.
- E-sign provider down or webhook not received: status stays `sent`, client sees "signature not yet recorded", retry and alert. Never mark accepted without the signed artifact and hash.
- Proposal expiry (for example 14 days): status `expired`; re-issue requires a fresh price check.
- Signer identity not verified (no email/SMS code): acceptance not recorded.

**Legal notes (Australia):** The Attorney-General's Department says the Electronic Transactions Act 1999 does not require a specific signature method if it identifies the signer and indicates their intention, is as reliable as appropriate or proven, and an "I accept" tick-box is given as an example. Consent of the recipient is part of the rule. The same page notes the ETA has exemptions and covers Commonwealth law; state laws and specific document types can differ, so keep the standard terms a simple services agreement and have a lawyer confirm the e-sign method once [INFERENCE from the AG page]. Australian Consumer Law unfair contract terms rules for standard-form small business contracts were not researched in this run; the terms template needs a lawyer's review once (not per proposal). The exact s10 wording was not retrieved in this run (see Sources).

**Service-specific differences:** Website: pages, templates, integrations, hand-over format. Video: number and length of videos, aspect ratios, rounds of edit, footage supplied by client. SEO: retainer with monthly deliverables and reporting, no ranking guarantees in acceptance criteria. Social: posts per week per platform, approval window. YouTube: channel set-up plus videos per month; publishing rights explicitly granted.

## Who already does it

- **Ignition** — proposals, engagement letters and payments in one flow; the client enters payment details inside the proposal and billing starts on signature; also markets "Manage Scope Creep". Copy: payment details captured in the proposal itself. Where Ignition is headquartered is not stated on the fetched page. — https://www.ignitionapp.com/ [VERIFIED]
- **Qwilr** — Australian company (Qwilr Pty Ltd); interactive web proposals, a "Smart Proposal Engine" that generates personalised proposals from your rules, legally binding e-sign, QwilrPay in-proposal payments, and a Qwilr MCP for working inside AI tools. Copy: rules-bound generation plus MCP access for agents. — https://qwilr.com/ [VERIFIED]
- **Proposify** — drag-and-drop proposals and quotes with templates, AI and e-signatures; content library reuse. Copy: reusable content blocks per service. — https://www.proposify.com/ [VERIFIED]
- **Better Proposals** — proposals, quotes, contracts and "Client Sign-offs", with automatic follow-up nudges to get documents signed. Copy: automated nudges on unsigned proposals. — https://betterproposals.io/ [VERIFIED]
- **Bonsai** — proposals, agreements, forms and client portal in one tool, plus connecting Claude, ChatGPT or Gemini to create projects and invoices by request. Copy: agent-operable back office. — https://www.hellobonsai.com/ [VERIFIED]
- **SPP.co** — productised-service portal where order forms and checkout start intake and delivery; "Every payment starts intake and delivery workflows". Copy: fixed packages replace bespoke proposals for repeat services. — https://spp.co/ [VERIFIED]
- **ManyRequests** — agency client portal with branded checkout forms, retainers/subscriptions and onboarding flows with self-signup. Copy: catalogue-style service ordering for small, repeatable jobs. — https://www.manyrequests.com/ [VERIFIED]
- **Moxo** — client portals and agentic workflows "with human control" for professional-services processes. Copy: agent does the steps, human approves exceptions. — https://www.moxo.com/ [VERIFIED]
- **Stripe Quotes** — quotes with recurring and one-off line items and taxes; once accepted they convert into a subscription or invoice. Copy: acceptance directly creating the billing object CJ-07 needs. — https://docs.stripe.com/quotes [VERIFIED]
- **PandaDoc AI** — AI-assisted proposal and document generation with e-sign; pages could not be fetched in this run (blocked). — https://www.pandadoc.com/ai/ [UNCONFIRMED]
- **Productize** — productised-service storefront; page returned no content in this run. — https://www.productize.com/ [UNCONFIRMED]

## Open-source candidates

- **docusealco/docuseal** — self-hostable signing with API, embedded and React signing, and "collect payments during signing"; AGPL means any modification offered over a network must be published — AGPL-3.0, 18,768 stars, last push 2026-10-19 — https://github.com/docusealco/docuseal [VERIFIED]
- **documenso/documenso** — "The Open Source DocuSign Alternative" with API and embeddable signing; AGPL risk as above — AGPL-3.0, 15,501 stars, last push 2026-10-21 — https://github.com/documenso/documenso [VERIFIED]
- **OpenSignLabs/OpenSign** — free DocuSign alternative; GitHub reports NOASSERTION, the LICENSE file says AGPL for most code with separately licensed directories (check before use) — NOASSERTION (AGPL per LICENSE), 7,138 stars, last push 2026-10-21 — https://github.com/OpenSignLabs/OpenSign [VERIFIED]
- **pdfme/pdfme** — TypeScript PDF generation with a WYSIWYG template designer, good for rendering the frozen proposal PDF — MIT, 4,927 stars, last push 2026-10-21 — https://github.com/pdfme/pdfme [VERIFIED]
- **diegomura/react-pdf** — "Create PDF files using React"; render proposals from the same React components as the portal — MIT, 16,837 stars, last push 2026-10-20 — https://github.com/diegomura/react-pdf [VERIFIED]
- **invoiceninja/invoiceninja** — quotes and proposals with client portal and conversion to invoices; source-available under Elastic License 2.0 (not open source; restricts offering it as a managed service) — NOASSERTION (ELv2 per LICENSE), 10,311 stars, last push 2026-10-20 — https://github.com/invoiceninja/invoiceninja [VERIFIED]
- **Gurkha-Technology-Open-Source/client-proposal-generator-tool** — small agency proposal generator from budget, scope and goals into branded templates; tiny project, idea reference only — MIT, 12 stars, last push 2025-12-03 — https://github.com/Gurkha-Technology-Open-Source/client-proposal-generator-tool [VERIFIED]
- **stripe-samples/subscription-use-cases** — reference for turning an accepted proposal into a fixed-price subscription — MIT, 904 stars, last push 2026-05-01 — https://github.com/stripe-samples/subscription-use-cases [VERIFIED]

GitHub search for "proposal generator" returned mostly unrelated or tiny repos; there is no strong open-source AI proposal generator, so the composer should be built in-house on the catalogue plus an LLM.

## Community signals

- A Reddit-sourced summary reports a designer adding an "Assumptions" section to every proposal so gaps are settled before work starts, and notes "small" requests grow if accommodated (Tier 3, secondary summary of Reddit) — https://painonsocial.com/blog/freelance-scope-management-reddit [VERIFIED]
- Agency guides recommend capped revision rounds, explicit exclusions and short written change orders with price and timeline as the default response to new requests (search snippets only) — https://agiled.app/hub/agencies/scope-creep-real-cost [UNCONFIRMED]
- Agency Management Institute argues paid extra revisions turn free rounds into a courtesy, not an entitlement (search snippet only) — https://agencymanagementinstitute.com/scope-creep-killing-bottom-line-heres-prevent/ [UNCONFIRMED]
Note: Reddit itself (r/agency, r/freelance) blocked automated access in this run; no first-hand threads were read.

## What we have
- S `app/api/quotes` (Prisma `Quote`): quote records, no client-facing flow found. [UNCONFIRMED]
- U `signDeliveryApproval`: HMAC-signed approval, currently for the software lane only; the SFC v1 spec reuses it for `fulfilment_admission`. [UNCONFIRMED]
- No e-signature in either repo (searched DocuSign, SignWell, PandaDoc, e-signature). [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
No client-facing proposal, no e-signature, no frozen scope record for marketing jobs. The SFC v1 admission record is the frozen scope; it needs a proposal and acceptance step in front of it. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

The client can call or tap "Talk it through" on the proposal page. A voice agent (Vapi, Retell, or OpenAI Realtime/ElevenLabs agents behind a Twilio AU number) reads the summary, answers questions from the proposal only, and can toggle catalogue add-ons ("add two more pages" changes the total and re-reads it). It cannot accept on the client's behalf by voice alone: when the client says "I accept", the agent sends an SMS link with a one-time code and the client taps Accept, so the signature record has a verified identity and an explicit act. Calls are recorded and transcribed only with notice, and the transcript is attached to the proposal record (Privacy Act 1988 APP 5 notice). Out-of-scope asks from the call become a draft custom-quote request.

## Human checkpoint

- **Client (signer):** acceptance must always be the client's own explicit act with verified identity. Never automated, never by voice alone.
- **Founder, once:** approve the service catalogue prices and the standard terms (lawyer-reviewed for ACL unfair contract terms). After that, catalogue-only proposals can send automatically.
- **Operator, per exception:** any proposal containing a non-catalogue item, a discount, a custom price, a non-standard term, or a total above an agreed threshold is held for approval before sending. Could be automated later only with a price-rule engine plus an audit log, and the threshold stays a founder decision.
- **Operator, change requests above a set amount or that move the deadline:** approve before the addendum is sent.
- **Rights:** if the scope involves publishing in the client's name (website go-live, YouTube, social), the proposal must contain an explicit publishing authority clause; the act of publishing itself stays a separate later checkpoint.

## Sources

1. https://www.ignitionapp.com/
2. https://qwilr.com/
3. https://www.proposify.com/
4. https://betterproposals.io/
5. https://www.hellobonsai.com/
6. https://spp.co/
7. https://www.manyrequests.com/
8. https://www.moxo.com/
9. https://docs.stripe.com/quotes
10. https://www.pandadoc.com/ai/ (not reachable)
11. https://www.productize.com/ (not reachable)
12. https://www.ag.gov.au/legal-system/electronic-signatures-documents-and-transactions/electronic-signatures
13. https://www.legislation.gov.au/C2004A00553/latest/text (Electronic Transactions Act 1999; section text not retrieved, contents page only)
14. https://github.com/docusealco/docuseal
15. https://github.com/documenso/documenso
16. https://github.com/OpenSignLabs/OpenSign
17. https://github.com/pdfme/pdfme
18. https://github.com/diegomura/react-pdf
19. https://github.com/invoiceninja/invoiceninja
20. https://github.com/Gurkha-Technology-Open-Source/client-proposal-generator-tool
21. https://github.com/stripe-samples/subscription-use-cases
22. https://painonsocial.com/blog/freelance-scope-management-reddit
23. https://agiled.app/hub/agencies/scope-creep-real-cost
24. https://agencymanagementinstitute.com/scope-creep-killing-bottom-line-heres-prevent/
25. https://vapi.ai/
