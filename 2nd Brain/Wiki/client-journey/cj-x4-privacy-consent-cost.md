---
title: "CJ-X4 — Privacy, consent and cost control"
type: framework
stage: "X4"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-X4 — Privacy, consent and cost control

One-paragraph purpose: these are the rules that must hold at every stage, whoever or whatever is doing the work. Personal information about the client, their staff and their customers is collected only for a stated purpose, told to them at collection, kept inside that client's own data boundary, protected, sent overseas only with reasonable steps, and destroyed or de-identified when no longer needed (Australian Privacy Principles). Messages sent for or to clients follow the Spam Act (consent, sender identity, working unsubscribe). Calls are recorded only after notice and consent. From 10/12/2026 Nexus's privacy policy must also describe any automated decisions that significantly affect individuals. On the cost side, every AI model, render or API call is metered to a client and a job, and hard caps stop an unattended flow before it overspends. "Done" for the client means: they were told what is collected and why, they can ask (by voice) what we hold and have it removed where the law allows, their data never appears in another client's work, and their job cannot run up a bill nobody approved.

## What it looks like

1. **At sign-up (Nexus, Stage A)** the client sees a short collection notice on their phone: who Unite Group is, what is collected, why, which overseas services process it (for example US-hosted AI models), and a link to the privacy policy. Consent to marketing messages is a separate, unticked choice, stored with time, channel and wording.
2. **Per-client data boundary** is created: one organisation ID that every row, file, vector, log and model trace carries. Real photos go to that client's private storage path only.
3. **During production (Synthex)**, any client-supplied text passes through PII detection before it is sent to an external model or stored in logs; names, phone numbers and emails of the client's customers are masked unless the step needs them.
4. **Before any call is recorded** (voice agent or human), the caller hears a recording notice and can opt out; the notice and answer are logged with the call ID.
5. **Before any message is sent in the client's name** (email, SMS, social DM), the send step checks the recipient's consent record, inserts sender identity and an unsubscribe link, and refuses if consent evidence is missing.
6. **Every paid call** is tagged `org_id`, `job_id`, `stage`, `provider`, `model` and priced in AUD. The client job has a budget; at 50% and 80% the operator is notified; at 100% the next call is refused and the job goes to `budget_exhausted` in the exception queue.
7. **On request**, the client says "what do you hold about me?" or "delete my customer list"; Nexus produces an access summary or schedules destruction or de-identification, subject to records that must be kept (tax, contracts), and confirms back.
8. **At job close**, retention timers start; data no longer needed is destroyed or de-identified on schedule.

## How to build it

**Privacy layer (Tier 1 law)**
- APP 1: a clearly expressed, current privacy policy in Nexus. From 10/12/2026 it must list the kinds of personal information used by computer programs that make or substantially and directly inform decisions significantly affecting individuals, and the kinds of such decisions (OAIC). Action: inventory every automated decision in the journey (for example automated lead scoring, automated eligibility for an offer, automated rejection of a request) and decide whether each is "significant". Most Synthex content production is unlikely to qualify, but lead qualification or anything that denies a client's customer something may. Treat borderline cases as in scope.
- APP 3 and APP 5: collect only what is reasonably necessary; notify at collection (identity, purposes, overseas recipients). Store the notice version shown with each collection event.
- APP 6: use only for the purpose collected, or a reasonably expected related purpose. Never reuse one client's data (photos, customer lists, call transcripts) for another client or for training shared models.
- APP 8: before sending personal information to an overseas AI provider, take reasonable steps that the recipient will not breach the APPs (contractual terms, zero-retention or no-training settings where offered, data processing addenda). Record which providers receive which data classes.
- APP 11: protect against misuse, interference, loss and unauthorised access; destroy or de-identify when no longer needed and not required to be kept. Australia has no general "right to erasure" equivalent to GDPR; the practical answer to "delete on request" is APP 11.2 destruction plus honouring any legal retention duty, plus correction under APP 13.
- Spam Act 2003: s16 (no unsolicited commercial messages), s17 (accurate sender information), s18 (functional unsubscribe). Consent evidence is the sender's burden; ACMA guidance says unsubscribes must be honoured within 5 working days (unconfirmed this run, see Sources).
- Call recording: governed by state and territory surveillance or listening device laws, which differ. Safe default for a national client base: notify every party and get consent before recording, and treat later reuse (marketing, publishing) as a separate purpose needing its own consent. Not verified against primary legislation this run; needs legal review.

**Data separation per client**
- Postgres row-level security on every table in exposed schemas, keyed on `org_id` claims; service-role keys only server-side, because the service role bypasses RLS (Supabase docs). Synthex already scopes data by organisation in application code; RLS is the second wall.
- Storage: per-client prefixes in private buckets, signed URLs only.
- Vector stores and prompt caches: namespace per client; never a shared retrieval index across clients.
- Logs and traces (Langfuse/Helicone): redact before export; tag `org_id`; apply retention.
- Test: a cross-tenant probe that tries to read client B's row with client A's token must fail; watch it fail on purpose before trusting it.

**Cost metering and caps**
- One gateway in front of all model and API calls (LiteLLM proxy, Helicone gateway, or an in-house wrapper). Every call carries a per-client virtual key or `org_id` header and `job_id`.
- Budget enforcement is a separate authoritative layer with an atomic reserve-then-settle counter: reserve worst-case cost (max tokens times price) before the call, release the unused part after. An in-memory check fails under concurrency (OpenAI community thread).
- Tiers: per-call ceiling, per-job budget, per-client monthly budget, global daily kill switch. LiteLLM supports budgets per key, team and team member with reset periods; Helicone supports cost-based rate limits per user or custom property returning HTTP 429; OpenMeter offers metered entitlements with balances that the application enforces.
- Non-LLM spend (video renders, image generation, paid data APIs, SMS) goes through the same reservation counter, priced from a provider price table with a `price_checked_at` date.
- Failure states: `budget_exhausted` (exception to operator), `price_unknown` (refuse the call; never assume zero), `meter_unavailable` (fail closed: no paid call proceeds if the counter cannot be read).

**Events**: in `collection.recorded`, `consent.granted/withdrawn`, `unsubscribe.received`, `access_request.received`, `deletion_request.received`, `cost.reserved/settled`; out `budget.threshold_crossed`, `budget.exhausted`, `send.blocked_no_consent`, `deletion.completed`, `privacy_policy.review_due`.

## Who already does it

- **OAIC (regulator)** — publishes the APPs; APP 8 requires reasonable steps so an overseas recipient does not breach them, APP 11 requires security and destruction or de-identification — https://www.oaic.gov.au/privacy/australian-privacy-principles/read-the-australian-privacy-principles [VERIFIED]
- **OAIC (automated decisions)** — from 10/12/2026 APP entities must describe in their privacy policy the personal information and kinds of decisions made or substantially and directly informed by computer programs; guidance, fact sheet and flowchart released — https://www.oaic.gov.au/news/media-centre/new-resources-on-transparency-for-use-of-ai-and-automated-decision-making [VERIFIED]
- **Federal Register of Legislation (Spam Act 2003)** — sections 16, 17 and 18 set the consent, sender-identity and unsubscribe rules — https://www.legislation.gov.au/C2004A01214/latest/text [VERIFIED]
- **ACMA** — guidance that senders must prove consent and honour unsubscribes within 5 working days (search snippet; page timed out three times) — https://www.acma.gov.au/avoid-sending-spam [UNCONFIRMED]
- **LiteLLM proxy** — budgets per key, team and team member with reset durations; requests fail once a key exceeds its budget; copy "virtual key per client" — https://docs.litellm.ai/docs/proxy/users [VERIFIED]
- **Helicone** — cost-based rate limits segmented per user or custom property, returning 429 when exceeded; copy "segment by org_id" — https://docs.helicone.ai/features/advanced-usage/custom-rate-limits [VERIFIED]
- **Langfuse** — cost from per-model price definitions, cost dashboards by user or tag, and spend-threshold alerts (alerts, not hard caps) — https://langfuse.com/docs/observability/features/token-and-cost-tracking [VERIFIED]
- **OpenMeter** — metered entitlements with balances, explicitly to be enforced in your application to control LLM cost — https://openmeter.io/docs/billing/entitlements/overview [VERIFIED]
- **Supabase** — RLS on every table in exposed schemas as defence in depth; service role bypasses RLS so keep it server-side — https://supabase.com/docs/guides/database/postgres/row-level-security [VERIFIED]
- **Presidio** — detection and anonymisation of PII in text and images, with the explicit caveat that it cannot find everything — https://presidio.dataprivacystack.org/ [VERIFIED]
- **Sprintlaw (law firm blog)** — summary of state-by-state call recording rules, recommending notice and consent for all parties on interstate calls — https://sprintlaw.com.au/articles/business-call-recording-laws/ [UNCONFIRMED]

## Open-source candidates

- **BerriAI/litellm** — AI gateway with per-key and per-team budgets and cost tracking; MIT outside the `enterprise/` directory — MIT with enterprise carve-out (GitHub reports NOASSERTION), 61,748 stars, last push 2026-10-21 — https://github.com/BerriAI/litellm [VERIFIED]
- **Helicone/helicone** — LLM observability and gateway, cost tracking and limits — Apache-2.0, 6,231 stars, last push 2026-10-20 — https://github.com/Helicone/helicone [VERIFIED]
- **langfuse/langfuse** — tracing, evals and cost tracking; MIT outside `ee/` directories; copyright now held by ClickHouse, Inc., so watch licence direction — MIT with ee carve-out (GitHub reports NOASSERTION), 36,145 stars, last push 2026-10-21 — https://github.com/langfuse/langfuse [VERIFIED]
- **openmeterio/openmeter** — usage metering and entitlements for AI and API usage — Apache-2.0, 2,397 stars, last push 2026-10-21 — https://github.com/openmeterio/openmeter [VERIFIED]
- **microsoft/presidio** — PII detection, redaction and anonymisation for text, images and structured data — MIT, 11,455 stars, last push 2026-10-19 — https://github.com/microsoft/presidio [VERIFIED]

## Community signals

- Practitioners report agent loops burning credits before account limits react, and converge on a pre-call budget check with atomic reservation in a separate authoritative layer — https://community.openai.com/t/how-are-you-handling-runaway-agent-costs/1383593 [UNCONFIRMED]
- Reddit-sourced reports (via search snippet) of a LangChain agent re-reading a PDF 60+ times and spending about USD 380 in ten minutes despite an iteration cap, and that provider caps lag by minutes to hours — https://reddit.sentinel-team.org/view/post/13192203 [UNCONFIRMED]
- Compliance blogs disagree on which states are one-party versus all-party for call recording; the shared advice is notify everyone and get consent — https://sprintlaw.com.au/articles/is-it-illegal-to-record-a-phone-call-in-australia/ [UNCONFIRMED]

## What we have
- S `lib/ai/budget-enforcer.ts` (`OrgBudgetPolicy`, `PipelineCostLedger`) and `media-spend-gate.ts` (per-organisation video quota). [UNCONFIRMED]
- S organisation scoping; the `rls:coverage` script exists but was not found in CI. U cost-ingest cron, site-agent quota, RLS on 66 migrations. [UNCONFIRMED]
- Consent is a flag on leads only; no consent-record table in Unite-Group. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Per-organisation cost metering exists in Synthex. Missing: a consent register, AI and recording disclosures, and automated-decision transparency before 10/12/2026. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

Privacy and consent must work by voice because the client will use voice for everything else. The voice agent (Vapi, Retell AI, ElevenLabs Agents, OpenAI Realtime or Twilio ConversationRelay) opens every recorded call with a short notice and a real opt-out, and logs the answer. It exposes tools: `record_consent(channel, scope)`, `withdraw_consent(channel)`, `request_access_summary()`, `request_deletion(scope)`, `get_budget_status(job_id)`. "Stop texting me" or "unsubscribe" said in any words triggers withdrawal immediately and is confirmed back. "What have you spent on my job?" reads the meter, in AUD. Identity matters here: access and deletion requests by voice need a second factor (one-time code to the email or phone on file) before anything is disclosed or destroyed, because a voice alone is not proof of identity. Transcripts are redacted (Presidio) before they reach logs or a model that does not need the raw text.

## Human checkpoint

- **Founder**: setting and raising budget caps, approving any new overseas processor, the 10/12/2026 privacy policy update and the automated-decision inventory, and any decision about whether a use is a "significant" automated decision. Not to be automated: legal and spend authority.
- **Operator**: `budget_exhausted` exceptions (approve top-up request to founder or stop), `send.blocked_no_consent`, and confirming identity on unusual access or deletion requests. Could be partly automated later once the second-factor flow and audit log are proven.
- **Client**: giving or withdrawing marketing consent, confirming the scope of a deletion, approving any reuse of a call recording or photo beyond the stated purpose.
- **Lawyer (external, one-off)**: call recording rules per state, Spam Act wording, APP 8 provider terms, and the automated-decision wording. This research is not legal advice and several legal points here are UNCONFIRMED.
- **Never fully automated**: raising spend caps, destroying records that may have a legal retention duty, sending to a recipient without consent evidence, and releasing personal information on an unverified identity.

## Sources

1. https://www.oaic.gov.au/privacy/australian-privacy-principles/read-the-australian-privacy-principles
2. https://www.oaic.gov.au/news/media-centre/new-resources-on-transparency-for-use-of-ai-and-automated-decision-making
3. https://www.legislation.gov.au/C2004A01214/latest/text
4. https://www.acma.gov.au/avoid-sending-spam (timed out; snippet only)
5. https://docs.litellm.ai/docs/proxy/users
6. https://docs.helicone.ai/features/advanced-usage/custom-rate-limits
7. https://langfuse.com/docs/observability/features/token-and-cost-tracking
8. https://openmeter.io/docs/billing/entitlements/overview
9. https://supabase.com/docs/guides/database/postgres/row-level-security
10. https://presidio.dataprivacystack.org/
11. https://github.com/BerriAI/litellm
12. https://github.com/Helicone/helicone
13. https://github.com/langfuse/langfuse
14. https://github.com/openmeterio/openmeter
15. https://github.com/microsoft/presidio
16. https://community.openai.com/t/how-are-you-handling-runaway-agent-costs/1383593
17. https://reddit.sentinel-team.org/view/post/13192203 (snippet only)
18. https://sprintlaw.com.au/articles/business-call-recording-laws/ (snippet only)
19. https://sprintlaw.com.au/articles/is-it-illegal-to-record-a-phone-call-in-australia/ (snippet only)
20. https://legislation.nsw.gov.au/view/html/inforce/current/act-2007-064 (HTTP 403, not read)
