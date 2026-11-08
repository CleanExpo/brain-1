---
title: "CJ-X4 dossier — Privacy, consent and cost control"
type: dossier
stage: "X4"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-X4 dossier — Privacy, consent and cost control

Links: framework [[cj-x4-privacy-consent-cost]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
The framework note lists the rules. This dossier turns them into buildable, testable parts that plug into the SFC v1 spec (`2nd Brain/Specs/sfc-v1-website-redesign/spec.md`, §11.1 privacy classes N/S/C, `redactSubject` → `subject_erased`, consent provenance `{value, capturedAt, source:'lead:<id>'}` from the conversion gate, and §12). It adds: APP-by-APP obligations re-read from the OAIC guidelines on 22/10/2026 (APP 1 guideline v2.0 dated 30/09/2026, which carries the automated-decision duty from 10/12/2026); a consent register data model that replaces the single consent flag on leads; AI and call-recording disclosures; per-client separation with RLS; deletion and de-identification; and per-client spend caps with a true pre-call reservation. The main new finding is about cost: LiteLLM now reserves estimated worst-case cost before the call by default, but when the reservation counter cannot be written it rejects the request (HTTP 503) only if `fail_closed_budget_enforcement` is true, and that parameter defaults to false; it also falls back to read-time checks for models without token prices (images, audio, video). OpenMeter and Langfuse do not reserve at all. Earlier legal research is in [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]. Not legal advice.

## Requirements

**Privacy (APPs)**
- **R-X4-01 (APP 1)** MUST publish a clearly expressed, current privacy policy on Nexus covering the APP 1.4 contents, including likely overseas recipients and countries. Observable: policy page with a version id and `last_reviewed` date.
- **R-X4-02 (APP 1.7–1.9)** **Human checkpoint (founder).** By 10/12/2026 the policy MUST describe the kinds of personal information used by computer programs that make, or do something substantially and directly related to, decisions that could significantly affect individuals, and the kinds of such decisions. Backed by an `automated_decisions` inventory (one row per program, with a founder-signed "significant: yes/no/borderline" verdict). Observable: every inventory row marked yes or borderline appears in the policy text.
- **R-X4-03 (APP 3)** Each capture form MUST declare, per field, why it is reasonably necessary; fields without a purpose are rejected at build time. Observable: catalogue lint fails on a field with no `purpose`.
- **R-X4-04 (APP 5)** At or before collection, the client MUST be shown a collection notice covering the APP 5.2 matters (identity, purposes, consequences of not providing, usual disclosures, overseas recipients and countries, access/complaints via policy). The notice version shown is stored with each `collection.recorded` event. Observable: event row carries `notice_version`.
- **R-X4-05 (APP 6)** Personal information MUST be used only for the purpose recorded at collection; a use with a different `purpose_code` needs a consent row or a recorded "reasonably expected, related" justification. Cross-client reuse (photos, customer lists, transcripts, fine-tuning) is never allowed. Observable: purpose guard refuses with `purpose_not_permitted`.
- **R-X4-06 (APP 8)** Before any personal information goes to an overseas processor (AI model, voice, email, analytics), a `processors` row MUST exist with country, data classes, contract reference, training opt-out, retention setting and founder approval. Observable: gateway refuses calls to a provider not in `processors` with `processor_not_approved`.
- **R-X4-07 (APP 11.1)** MUST apply technical and organisational security: RLS, private buckets, signed URLs, secrets server-side only, redaction before logs. Observable: cross-tenant probe fails (AT-X4-09).
- **R-X4-08 (APP 11.2)** When information is no longer needed, MUST destroy or de-identify every copy it controls; copies it cannot reach (Vercel logs, Supabase backups, provider abuse logs) are listed and put "beyond use" until they expire. Observable: `deletion_jobs` row lists each store and its outcome.

**Consent and disclosures**
- **R-X4-09** MUST keep an append-only consent register: one row per (subject, channel, purpose) grant or withdrawal with wording version, method, evidence ref, actor and time. The current state is a view, never an overwritten flag. Observable: withdrawing then re-granting leaves three rows.
- **R-X4-10** Every commercial send (email, SMS, DM) MUST check the register at send time and refuse with `send.blocked_no_consent` when no current grant exists; it MUST include sender identity (legal name or name plus ABN) and a working unsubscribe. Observable: blocked send produces event, no provider call.
- **R-X4-11** Unsubscribe or "stop" in any channel, including voice, MUST record a withdrawal immediately and be honoured well inside 5 working days (ACMA). Observable: withdrawal row timestamp within 60 s of the inbound message.
- **R-X4-12** Every AI-generated client-facing interaction (chat, voice, emails drafted by AI) MUST disclose that an AI is involved at first contact and offer a human. Observable: first assistant message/utterance contains the disclosure string.
- **R-X4-13** No call or meeting MUST be recorded before a recording notice is played and consent captured; a decline continues unrecorded or transfers to a human. Notice, answer and call id are logged. Observable: recording object has `consent_granted_at` or no recording exists.
- **R-X4-14** **Human checkpoint (client).** Reuse of a recording, transcript or photo beyond its recorded purpose (e.g. a testimonial) MUST need a new purpose-specific consent. Observable: reuse request without consent row → `purpose_not_permitted`.

**Separation and deletion**
- **R-X4-15** Every table holding client data MUST carry `org_id` with forced RLS; storage paths are `org/<org_id>/…` in private buckets; vector namespaces and prompt caches are per `org_id`. Observable: automated RLS coverage check in CI fails on a table without a policy (watch it fail first).
- **R-X4-16** Access and deletion requests by voice or chat MUST pass a second factor (one-time code to the email or phone on file) before disclosure or destruction. Observable: request without OTP stays `pending_verification`.
- **R-X4-17** **Human checkpoint (operator/founder).** Destruction of anything with a possible legal retention duty (invoices, contracts, tax records) MUST be held for human confirmation; everything else follows the schedule automatically. Observable: retention class `legal_hold` items never auto-delete.
- **R-X4-18** Deletion of a subject MUST call `redactSubject(contactId)` so SFC checkpoints return `subject_erased`, and MUST propagate to Synthex via a signed `privacy.erasure_requested` event. Observable: Synthex acknowledges with `privacy.erasure_completed` listing stores.
- **R-X4-19** Text sent to external models or logs MUST pass PII detection and masking for the client's customers' identifiers unless the step declares it needs them. Observable: redaction test corpus shows masked output; detector misses are listed, not hidden.

**Cost control**
- **R-X4-20** Every paid call (LLM, image, video, voice, SMS, data API) MUST go through one gateway that tags `org_id`, `job_id`, `stage`, `provider`, `model` and prices in AUD with a `price_checked_at` date. Observable: spend ledger row per call.
- **R-X4-21** Before each call, the gateway MUST atomically reserve the worst-case cost (max tokens × price, or fixed price for renders) against per-call, per-job, per-client-month and global-day budgets, and settle to actual after. Observable: concurrent test cannot exceed the cap by more than one call's estimate.
- **R-X4-22** If the price is unknown, the call MUST be refused (`price_unknown`); if the counter cannot be written, the call MUST be refused (`meter_unavailable`). Never assume zero, never fail open. Observable: HTTP 503/422 with code, no provider call.
- **R-X4-23** At 50% and 80% of a job budget the operator is notified; at 100% the job enters `budget_exhausted` in the exception queue. **Human checkpoint (founder):** raising a cap. Observable: three events at the thresholds; cap change needs founder session.
- **R-X4-24** Non-functional: the reservation check MUST add ≤ 50 ms p95; the policy and inventory MUST be reviewed at least every 12 months (`privacy_policy.review_due`). Observable: gateway latency metric; scheduled event.

## Acceptance tests

- **AT-X4-01** (R-X4-04) Given a new sign-up, When the form loads, Then the notice with `notice_version` is visible above the submit button, and the `collection.recorded` row stores that version; a submit with no notice version returns HTTP 422.
- **AT-X4-02** (R-X4-02) Given the `automated_decisions` inventory has a row "lead qualification score — borderline", When the policy page renders, Then it lists the kinds of personal information used and the kind of decision; a test fails if any yes/borderline row is missing from the page.
- **AT-X4-03** (R-X4-09, R-X4-10) Given a contact with marketing consent withdrawn, When a campaign email is queued, Then `send.blocked_no_consent` is emitted, the email provider receives zero calls, and the operator sees "Not sent: no consent" (never "Sent").
- **AT-X4-04** (R-X4-11) Given an SMS reply "STOP pls", When received, Then a withdrawal row exists within 60 s and the next scheduled SMS is blocked.
- **AT-X4-05** (R-X4-12) Given a new chat or voice session, Then the first assistant message contains the AI disclosure and the "talk to a person" option.
- **AT-X4-06** (R-X4-13) Given an inbound call, When the caller declines recording, Then no recording file exists, the call continues or transfers, and the log shows `recording_consent: declined`.
- **AT-X4-07** (R-X4-06) Given a model provider not in `processors`, When a step calls it, Then the gateway returns `processor_not_approved` and the job opens a `policy` exception.
- **AT-X4-08** (R-X4-05, R-X4-14) Given client A's photo, When a Synthex job for client B references it, Then `purpose_not_permitted` and no image generation call.
- **AT-X4-09** (R-X4-07, R-X4-15) Given client A's session token, When it selects client B's `cc_tasks`, consent and storage rows, Then zero rows and storage 403; positive control: the same query with client B's token returns rows.
- **AT-X4-10** (R-X4-16) Given a voice request "delete my customer list", When no OTP is confirmed, Then the request stays `pending_verification` and nothing is destroyed.
- **AT-X4-11** (R-X4-08, R-X4-18) Given a verified deletion, When the job runs, Then Postgres rows are destroyed or de-identified, the storage prefix is empty, `redactSubject` makes `checkFulfilment` return `subject_erased`, Synthex returns `privacy.erasure_completed`, and the report lists backups and logs as "beyond use until expiry" rather than "deleted".
- **AT-X4-12** (R-X4-17) Given an invoice record in `legal_hold`, When a deletion request covers it, Then it is not deleted and the client is told why.
- **AT-X4-13** (R-X4-19) Given a transcript containing a fictional customer name, phone and email, When sent to the model step, Then the provider payload contains placeholders; a recall test reports the miss rate.
- **AT-X4-14** (R-X4-21) Given a job budget of AUD 10.00 and 20 concurrent calls each estimated at AUD 1.00, Then at most 10 reservations succeed and the rest return `budget_exceeded`; final settled spend ≤ AUD 10.00.
- **AT-X4-15** (R-X4-22) Given a model with no price row, Then `price_unknown`, no provider call; Given the counter store is down, Then `meter_unavailable`, no provider call.
- **AT-X4-16** (R-X4-23) Given spend reaches 50%, 80% and 100%, Then one notification at each and `budget_exhausted` exception at 100%; an operator attempt to raise the cap returns HTTP 403.
- **AT-X4-17** (R-X4-20) Given an image render via the sanctioned image entry point, Then a ledger row with `org_id`, `job_id`, AUD price and `price_checked_at` exists (non-LLM spend is metered too).
- **AT-X4-18** (R-X4-03) Given a capture field with no `purpose`, Then the catalogue build fails.
- **AT-X4-19** (R-X4-24) Given the policy `last_reviewed` is 366 days old, Then `privacy_policy.review_due` is emitted to the founder.

## Data contract

**`consent_records`** (Nexus, append-only, RLS on `org_id`)

| Field | Type | Req | Source | PII |
|---|---|---|---|---|
| `id` | uuid | yes | system | no |
| `org_id` | uuid | yes | session | no |
| `subject_type` | enum `client_contact, client_customer, lead` | yes | capture | no |
| `subject_id` | uuid | yes | `crm_contacts` / `crm_leads` | yes (link) |
| `channel` | enum `email, sms, voice, whatsapp, social_dm, recording` | yes | capture | no |
| `purpose_code` | text (e.g. `marketing_unite`, `send_on_behalf_of_client`, `call_recording`, `testimonial_reuse`) | yes | catalogue | no |
| `action` | enum `grant, withdraw` | yes | event | no |
| `basis` | enum `express, inferred, existing_relationship` | yes | capture | no |
| `wording_version` | text | yes | notice registry | no |
| `method` | enum `form_checkbox, voice_yes, sms_keyword, email_link, operator_entered` | yes | channel | no |
| `evidence_ref` | text (form submission id, call id + timestamp, message id) | yes | channel | no |
| `actor` | text | yes | session/service | no |
| `occurred_at` | timestamptz | yes | system | no |
| `provenance` | jsonb `{value, capturedAt, source:'lead:<id>'}` | when migrated | conversion gate (spec §11.1) | no |

View `consent_current` = latest row per (`subject_id`, `channel`, `purpose_code`).

**Other tables**: `collection_events (org_id, subject_id, form_id, notice_version, fields[], purpose_codes[], occurred_at)`; `processors (provider, country, data_classes[], contract_ref, training_opt_out, retention_mode, approved_by, approved_at)`; `automated_decisions (program, decision_kind, personal_info_kinds[], significant ∈ yes|no|borderline, human_review, approved_by)`; `privacy_requests (id, org_id, subject_id, kind ∈ access|correction|deletion, channel, otp_verified_at, status, due_at)`; `deletion_jobs (request_id, store, outcome ∈ destroyed|de_identified|beyond_use|legal_hold, completed_at)`; `spend_reservations (id, org_id, job_id, stage, provider, model, est_aud, actual_aud, status ∈ reserved|settled|released, price_checked_at)`; `budgets (scope ∈ call|job|client_month|global_day, scope_id, cap_aud, spent_aud, reserved_aud, set_by)`.

**Events in**: `collection.recorded`, `consent.granted`, `consent.withdrawn`, `unsubscribe.received`, `access_request.received`, `deletion_request.received`, `cost.reserve_requested`, `cost.settled`.
**Events out**: `send.blocked_no_consent`, `budget.threshold_crossed`, `budget.exhausted`, `privacy.erasure_requested` (Nexus → Synthex, signed, ids only), `privacy.erasure_completed` (Synthex → Nexus, stores[]), `deletion.completed`, `privacy_policy.review_due`.
**State transitions this stage owns**: `privacy_requests`: `received → pending_verification → verified → in_progress → completed | partially_completed (legal_hold) | rejected`; job side effect `budget_exhausted` raised into the X3 exception queue (kind `budget`). SFC `fulfilment.state` is not changed except via `redactSubject` → `subject_erased` at the next checkpoint.
**Idempotency keys**: consent `sha256(subject_id|channel|purpose_code|action|evidence_ref)`; reservation `job_id#stepId#attempt`; erasure `privacy_request_id`.

## Vendor and API specifics

All vendor pages read 22/10/2026 unless a page date is shown.

- **LiteLLM proxy budgets** — `max_budget` (USD) with optional `budget_duration`; scopes: proxy, team, team member, internal user, virtual key, customer; requires Postgres; "Budget reservation is enabled by default": estimated max cost is reserved before the call and replaced by actual cost after; zero-priced models skip checks; exceeded budgets fail with `ExceededBudget`. Pricing: open source outside `enterprise/` (MIT); model-specific budgets are Enterprise. Self-hosted, so AU hosting is our choice. Read 22/10/2026 — https://docs.litellm.ai/docs/proxy/users [VERIFIED]
- **Langfuse cost tracking** — cost per generation, ingested or inferred from model price definitions (custom definitions via UI or Models API); dashboards by model, tags or users; spend alerts at thresholds, no hard block described. Use for attribution and audit, not enforcement — https://langfuse.com/docs/observability/features/token-and-cost-tracking [VERIFIED]
- **OpenMeter entitlements** — metered entitlements with a balance and grants; enforcement is explicitly left to the application. No reservation semantics on the overview page — https://openmeter.io/docs/billing/entitlements/overview [VERIFIED]
- **Helicone cost limits** — `Helicone-RateLimit-Policy: 500;w=3600;u=cents;s=user` style header; segment per user or custom property (e.g. `organization`); 429 when exceeded; whether it checks before or after the provider call is not stated, so treat as a backstop only — https://docs.helicone.ai/features/advanced-usage/custom-rate-limits [VERIFIED]
- **Supabase RLS** — enable RLS on every exposed table, revoke default grants, separate policies per operation, wrap `auth.uid()` in `select`, service role keys bypass RLS and stay server-side, test with pgTAP via `supabase test db` — https://supabase.com/docs/guides/database/postgres/row-level-security [VERIFIED]
- **OpenAI API data controls** — API data not used for training by default; abuse-monitoring logs up to 30 days; Zero Data Retention needs approval; Australia listed for regional *storage* (`au.api.openai.com`), not regional processing; retention controls per organisation and per project. Feeds the `processors` row (APP 8) — https://developers.openai.com/api/docs/guides/your-data [VERIFIED]
- **Anthropic Claude API spend limits** — tier monthly caps (Start USD 500, Build USD 1,000, Scale USD 200,000); self-set organisation and workspace spend limits return HTTP 400 `invalid_request_error` when reached; tier cap returns 429 `enforced_spend_limit_reached` with no `retry-after`. Provider caps are a last wall, not per-client control — https://platform.claude.com/docs/en/api/rate-limits [VERIFIED]
- **Presidio** — MIT, PII detection and anonymisation; the framework note records its caveat that it cannot find everything, so R-X4-19 reports miss rates — https://github.com/microsoft/presidio [VERIFIED]

## Competitor teardowns

- **Anthropic Claude Console (provider-side spend control)** — (1) each usage tier has a monthly cap; (2) the organisation sets its own lower limit on the Billing page; (3) per-workspace spend and rate limits protect other workspaces (not on the default workspace); (4) at the limit, requests fail with a distinct error saying when access resumes. Copy: distinct, machine-readable "budget" error separate from rate limiting, so the engine routes it to `budget_exhausted`, not retry. Avoid: limits are monthly and per workspace, so one runaway job can still burn a whole client's month; per-job reservation is ours to build — https://platform.claude.com/docs/en/api/rate-limits [VERIFIED]
- **Vapi (call recording consent)** — (1) a consent assistant runs first on the call; (2) "stay-on-line" or "verbal" consent types; (3) recording starts only after consent; (4) decline ends or transfers the call; (5) the end-of-call webhook carries `recordingConsent` with `grantedAt` only when granted. Enterprise-only feature, price on request. Copy: consent as a separate first agent and a structured consent object in the call record. Avoid: "stay-on-line" implied consent is weaker evidence than a spoken yes; use verbal in Australia until counsel says otherwise — https://docs.vapi.ai/security-and-privacy/recording-consent-plan [VERIFIED]
- **OpenAI API platform (processor posture)** — (1) no training on API data by default; (2) 30-day abuse logs unless ZDR approved; (3) per-project retention controls; (4) AU regional storage but not processing. Copy: per-project retention setting maps neatly to one project per data class. Avoid: assuming "AU storage" means data never leaves Australia; processing may be offshore, so APP 5 notice must still name overseas processing — https://developers.openai.com/api/docs/guides/your-data [VERIFIED]
- **HighLevel (agency platform wallets)** — per third-party support docs: (1) agency pays the platform base cost; (2) each client sub-account has a wallet debited at the agency's rebilling multiplier; (3) clients fund their own wallet and can auto-pay; (4) a zero balance interrupts services. Copy: a per-client prepaid balance that stops work at zero is the same shape as a per-client monthly budget. Avoid: rebilling and client-funded wallets are product billing, out of scope for Synthex (FD-8); keep only the "stop at zero, per client" mechanism — https://mycrmsupport.helpjuice.com/en_US/saas-wallet-complimentary-credits [UNCONFIRMED]

## Reference implementation

- **BerriAI/litellm** — MIT outside `enterprise/` (LICENSE file; GitHub reports NOASSERTION), 61,750 stars, pushed 21/10/2026. `litellm/proxy/spend_tracking/budget_reservation.py` (1,703 lines): `reserve_budget_for_request()` collects every applicable counter (`_get_budget_counters`: key, team, team member, end user, org, project, tag, model access group), calls `estimate_request_max_cost()` and reserves atomically across the batch; `reconcile_budget_reservation()` and `release_budget_reservation()` settle or release after the response; `_raise_reservation_unavailable()` returns HTTP 503 only when `fail_closed_budget_enforcement` is true. Two gaps found in the source: the parameter defaults to `False` (fails open), and when the model has no token price (comment: "image/audio routes") it "fall[s] back to read-time enforcement only". Verdict: adopt for LLM calls with `fail_closed_budget_enforcement: true`; put images, video, voice and SMS through our own reservation counter — https://github.com/BerriAI/litellm/blob/main/litellm/proxy/spend_tracking/budget_reservation.py [VERIFIED]
- **openmeterio/openmeter** — Apache-2.0, 2,397 stars, pushed 21/10/2026. `openmeter/entitlement/metered/connector.go`: `MeteredEntitlementValue.HasAccess()` returns `true` for soft limits and otherwise `Balance > 0`; `GetEntitlementBalance` and `ResetEntitlementUsage` manage balances from ingested usage. There is no reservation: concurrent calls can all see a positive balance. Verdict: study only; use for reporting balances, not as the pre-call gate — https://github.com/openmeterio/openmeter/blob/main/openmeter/entitlement/metered/connector.go [VERIFIED]
- **langfuse/langfuse** — MIT outside `ee/`, `web/src/ee/`, `worker/src/ee/`; copyright ClickHouse, Inc.; 36,146 stars, pushed 21/10/2026. Cost inference from model definitions at ingestion; alerts only. Verdict: adopt for per-`org_id` cost traces and audit, with redaction before export — https://github.com/langfuse/langfuse [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Send without consent evidence | send-time register check | nothing sent; operator sees "Not sent: no consent" | ask for consent via a non-marketing channel only if lawful | operator |
| Unsubscribe missed in free text | classifier + keyword list; weekly audit of inbound | further messages (harm) | backfill withdrawal, apologise, root cause | operator |
| Recording without consent | recording exists with no `consent_granted_at` | nothing | delete recording, incident review | founder |
| Cross-tenant read | RLS probe in CI; anomaly alert on `org_id` mismatch | potentially another client's data (serious) | revoke, assess as eligible data breach within 30 days, notify if required | founder + counsel |
| Overseas processor not approved | gateway `processor_not_approved` | job paused | founder approves or switch provider | founder |
| Deletion incomplete | `deletion_jobs` row not `destroyed/de_identified/beyond_use` | "Partly done; X kept because Y" | retry store; record beyond-use | operator |
| Identity spoof on voice deletion | OTP not verified | "We sent a code to the number on file" | request expires after 7 days | operator |
| Reservation store down | `meter_unavailable` | job shows "Paused: cost control unavailable" | restore store; runs resume | engine |
| Price table stale | `price_checked_at` older than 30 days | nothing | refresh price, re-run | operator |
| Cost overrun via unpriced media call | ledger shows media spend without reservation row | nothing | add price row; refund internal budget | operator |
| Policy out of date at 10/12/2026 | inventory row not in policy (AT-X4-02) | nothing visible | founder updates policy | founder |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Consent coverage | commercial sends with a current consent row ÷ commercial sends | 100% | `consent_current` × send log |
| Unsubscribe latency | inbound stop → withdrawal row | < 60 s p99 (law allows 5 working days) | register timestamps |
| Cross-tenant probe | probes returning another org's rows | 0, with positive control passing | CI job |
| Budget overrun | settled spend above cap ÷ cap, per job | 0% (≤ one call's estimate) | `spend_reservations` |
| Unmetered spend | provider invoices not matched to ledger rows | < 1% of AUD (assumed) | monthly reconciliation |
| Privacy request time | received → completed | ≤ 30 days (assumed; APP 12 access is "within a reasonable period") | `privacy_requests` |
| Client metric guard | CARSI enrolment or RestoreAssist trial sign-up messages blocked for missing consent ÷ sent | trending to 0 as capture improves (candidate) | send log by client |

## Australian legal specifics

- **Privacy Act 1988 and APPs** — APP 1 (policy; APP 1.7–1.9 automated decisions from 10/12/2026), APP 3 (reasonably necessary, lawful and fair, directly from the individual where reasonable), APP 5 (notice at or before collection), APP 6 (primary purpose; related secondary purpose only if reasonably expected; directly related for sensitive), APP 8 (reasonable steps, enforceable contract, s16C accountability; overseas cloud storage can be a "use" if effective control is kept), APP 11 (technical and organisational measures; destroy or de-identify all copies including backups, or put beyond use). OAIC guidelines: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-1-app-1-open-and-transparent-management-of-personal-information and sibling chapters (Sources 1–6). [UNCONFIRMED] (the guideline chapters were not re-read on 22/10/2026)
- **Coverage** — whether Unite Group is an APP entity (AUD 3 million turnover threshold and exceptions) is OPEN; see [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]. Build as if covered. [VERIFIED] (the $3 million threshold and its exceptions, https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business read 22/10/2026)
- **De-identification** — properly de-identified data is not personal information, but the test is contextual; a dataset is not de-identified while the original is held alongside it — https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/handling-personal-information/de-identification-and-the-privacy-act [VERIFIED] (read 22/10/2026)
- **Spam Act 2003** — consent, sender identification, functional unsubscribe; ACMA 5 working days (prior vault note). Applies to messages Synthex sends *for* clients too: the client is the sender of record, so consent evidence must be the client's. [UNCONFIRMED] (prior vault note; the ACMA page timed out on 22/10/2026)
- **Call recording** — Queensland's Invasion of Privacy Act 1971 s43(2)(a) excepts a party to the conversation (read this run). Victoria's Surveillance Devices Act 1999 index was reached (version 048 in force from 10/12/2025) but section text was not; NSW legislation returned 403 last run. Default to notice plus consent from every party nationally. **Counsel needed.** [UNCONFIRMED] (only the Queensland exception was read, in an earlier run; Victoria and NSW section text not reached)
- **Notifiable Data Breaches** — a suspected eligible breach must be assessed within 30 days (prior vault note, unconfirmed this run). **Counsel needed** for the breach response plan. [UNCONFIRMED] (the OAIC breach page read on 22/10/2026 does not state the 30 days)
- **Statutory privacy tort** (from 10/06/2025) reaches non-APP entities; see the prior vault note. [UNCONFIRMED] (prior vault note only; no primary source read this run)

## Test pack

- **Environments**: Nexus preview with a Supabase branch database and forced RLS; Synthex preview; a self-hosted LiteLLM proxy (Postgres-backed) with `fail_closed_budget_enforcement: true` and a fake provider that sleeps and returns fixed token counts; email and SMS sandbox providers that record but never deliver; a voice test number in the provider's test mode.
- **Seeded records**: two orgs (A, B) with one `crm_contacts` row, three `consent_records` histories (granted; granted-then-withdrawn; none), one invoice in `legal_hold`, photos under `org/A/` and `org/B/`, a `processors` table with one approved and one unapproved provider, an `automated_decisions` inventory with yes, no and borderline rows, price table with one model deliberately missing.
- **Redaction corpus**: 50 synthetic transcripts with fictional names, AU-format phone numbers from the ACMA fictional-use ranges, `@example.com` emails, and fictional addresses; expected-mask annotations.
- **Synthetic personas (fictional)**: *Harbourline Carpet Care Pty Ltd* (client org A, consents to marketing by email, declines SMS); *Mulga Ridge Training* (org B, asks by voice to delete its customer list); *"Jordan Test"* (a fictional customer of org A who texts "STOP pls"); *Test Founder*, *Test Operator*.
- **Needs a human**: founder sign-off on the automated-decision inventory (AT-X4-02 setup), listening to the recorded-call notice wording (AT-X4-06), counsel review of notice, recording and Spam Act wording, and a one-off visual check that the collection notice is readable on a phone.

## Sources

1. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-1-app-1-open-and-transparent-management-of-personal-information
2. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-3-app-3-collection-of-solicited-personal-information
3. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information
4. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-6-app-6-use-or-disclosure-of-personal-information
5. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information
6. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-11-app-11-security-of-personal-information
7. https://www.oaic.gov.au/news/media-centre/new-resources-on-transparency-for-use-of-ai-and-automated-decision-making
8. https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/handling-personal-information/de-identification-and-the-privacy-act
9. https://www.legislation.qld.gov.au/view/whole/html/inforce/current/act-1971-050
10. https://www.legislation.vic.gov.au/in-force/acts/surveillance-devices-act-1999 (index only; section text not reached)
11. https://docs.litellm.ai/docs/proxy/users
12. https://langfuse.com/docs/observability/features/token-and-cost-tracking
13. https://openmeter.io/docs/billing/entitlements/overview
14. https://docs.helicone.ai/features/advanced-usage/custom-rate-limits
15. https://supabase.com/docs/guides/database/postgres/row-level-security
16. https://developers.openai.com/api/docs/guides/your-data
17. https://platform.claude.com/docs/en/api/rate-limits
18. https://docs.vapi.ai/security-and-privacy/recording-consent-plan
19. https://mycrmsupport.helpjuice.com/en_US/saas-wallet-complimentary-credits (third-party, not fetched)
20. https://github.com/BerriAI/litellm/blob/main/litellm/proxy/spend_tracking/budget_reservation.py
21. https://github.com/openmeterio/openmeter/blob/main/openmeter/entitlement/metered/connector.go
22. https://github.com/langfuse/langfuse
23. https://github.com/microsoft/presidio
