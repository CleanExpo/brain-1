---
title: "CJ-02 dossier — Conversation and qualification"
type: dossier
stage: "02"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-02 dossier — Conversation and qualification

Links: framework [[cj-02-conversation-qualification]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
The framework note describes the conversation; this dossier specifies the four parts an engineer has to build and a tester has to prove: (1) the **approved-facts knowledge base**, the only thing the AI may state as fact; (2) the **qualification record**, a structured, consented, versioned object that CJ-03 reads so the client never repeats themselves; (3) the **handoff to sign-up**, a single-use link that pre-fills Stage A and creates the SFC Request (`crm_leads` row, `additional_data.<captureKey>`) without ever confirming identity on the client's behalf; and (4) **AI disclosure**, recording and collection-notice behaviour on every channel. It tears down Intercom Fin, Qualified Piper and two voice-receptionist stacks (Retell, Vapi) for the exact mechanics worth copying. Voice channel engineering is shared with [[cj-x1-voice-conversational-layer]]; consent records with [[cj-x4-privacy-consent-cost-dossier]]. The current code has only a stubbed front desk (`app/api/frontdesk/chat`, 503 when on) per the gap register.

## Requirements

Approved-facts knowledge base:

- **R-02-01 (MUST)** Facts live in a versioned `approved_fact` store (topic, text, version, source, `approved_by`, `approved_at`, `review_by`); only rows with `status=approved` and `review_by >= today` are retrievable. Observable: retrieval API excludes draft/expired rows.
- **R-02-02 (MUST)** Every agent answer that states a fact about Unite Group (service, inclusion, timeline, price, process, past work) carries `fact_ids_used[]`; an answer with a factual claim and an empty list is blocked before it is spoken/sent and replaced by the fallback line. Observable: turn log `fact_ids_used`, guard verdict.
- **R-02-03 (MUST)** Fallback when no approved fact covers a question: "I don't want to guess. I'll have a person confirm that by <time>", creating an `open_question` and a `cc_tasks`-style operator task. Observable: `open_question` row and task.
- **R-02-04 (MUST)** Prices: only published, approved AUD prices (inc. GST stated) may be quoted; any request for a custom quote, discount or scope promise routes to a human. Observable: no AUD figure in transcripts that is not in an approved fact (post-call audit).
- **R-02-05 (MUST)** The agent never promises AI-invented or stock imagery; it asks whether the client owns real photos/video and explains Unite Group works from their real material. Observable: approved fact `imagery_policy` used; post-call audit flags "stock", "AI-generated" promises.

Qualification record:

- **R-02-06 (MUST)** A single `qualification` object per conversation with typed fields (Data contract), each field carrying `{value, source: client_said | discovery | inferred, confidence, confirmed: bool}`. Observable: JSON schema validation on write.
- **R-02-07 (MUST)** Before any outcome, the agent reads back a ≤ 3-line summary and asks "Is that right?"; only fields the client affirmed get `confirmed=true`; corrections create a new revision. Observable: `qualification.revision` increments; read-back turn present in transcript.
- **R-02-08 (MUST)** Spoken numbers and identifiers (phone, ABN, email, website) are confirmed by spelling back character by character on voice. Observable: confirmation turn per such field.
- **R-02-09 (MUST)** If CJ-01 produced a `free_check`, the agent loads it with `get_discovery_result` and does not re-ask website or business name. Observable: `qualification.website_url.source = discovery`.
- **R-02-10 (MUST)** A post-conversation extraction pass (separate model call over the full transcript) fills/repairs the record and lists low-confidence fields; it may not set `confirmed=true`. Observable: `extraction.ran_at`, diff vs live record.
- **R-02-11 (MUST)** `outcome` is exactly one of `signup_link_sent | meeting_booked | human_requested | not_fit | abandoned | failed`. A conversation that ends without a read-back confirmation can never be `signup_link_sent` or counted as qualified; silence or hang-up is `abandoned`. Observable: state machine test.
- **R-02-12 (SHOULD)** Fit score with reasons (service offered, AU location, owned imagery, budget band vs approved floor, timing); borderline (score within ±10 % of threshold, sensitive industry, budget outside table) goes to an operator queue. Observable: `fit.score`, `fit.reasons[]`, queue row.

Handoff to sign-up:

- **R-02-13 (MUST)** `create_signup_link` issues a single-use, 24-hour token bound to the conversation and qualification revision; opening the link shows a landing page and the token is consumed only by an explicit tap (POST), so email/SMS link-preview scanners cannot burn it. Observable: GET leaves `token.used_at` null; POST sets it; second POST → 410.
- **R-02-14 (MUST)** The link pre-fills Stage A only with confirmed fields and marks them "from our chat"; it never sets `identity.status`, never accepts terms and never takes payment. Observable: Stage A form shows the source label; `crm_leads.additional_data.<captureKey>.identity` absent until CJ-03.
- **R-02-15 (MUST)** On link creation Nexus writes the Request: a `crm_leads` row with `additional_data.<captureKey>` = minimised qualification + `conversation_id`, status `new`, and emits `signup.link_issued`. Idempotent by `conversation_id#qualification.revision`. Observable: exactly one lead per key.
- **R-02-16 (MUST)** Meeting booking only into slots returned by a live availability call; if the calendar call fails, the agent says a person will confirm and records preferred times, never "you're booked". Observable: `meeting.status = confirmed` only with a calendar event id.
- **R-02-17 (MUST)** A recap (summary, next step, link to change details) is sent within 60 s of the end on the client's chosen channel, only to the contact details they gave in this conversation. Observable: message log timestamp.

AI disclosure, consent and channels:

- **R-02-18 (MUST)** The first agent turn on every channel states it is Unite Group's AI assistant and that a person is available on request. Observable: first transcript turn matches the approved disclosure fact id.
- **R-02-19 (MUST, human checkpoint)** Call recording/transcription is off until the founder approves wording after legal advice; when on, the disclosure includes recording and the client can decline, after which audio is not retained (text summary only). Observable: `conversation.recording_consent` and storage check.
- **R-02-20 (MUST)** "Talk to a person" is honoured on first request: live transfer if a human is on the roster, otherwise a callback with a stated time. Observable: `request_human` tool called on the same turn.
- **R-02-21 (MUST)** Inbound only. No outbound calls or texts to anyone who did not start a conversation or give consent. Observable: outbound send API refuses numbers without a consent record.
- **R-02-22 (MUST)** Collection notice (APP 5) link is sent in the recap and shown in chat before personal details are asked. Observable: notice version id on `consent_record`.

Non-functional:

- **R-02-23 (SHOULD)** Voice: median agent response latency ≤ 1.2 s after end of user speech; barge-in supported. Chat: first token ≤ 2 s. Observable: per-turn latency metrics.
- **R-02-24 (MUST)** Cost cap: per-conversation ceiling (default 15 minutes voice / 40 chat turns, founder-changeable) and a daily spend cap; on reaching it the agent offers callback, records `outcome=human_requested` with reason `cost_cap`. Observable: cap event.
- **R-02-25 (MUST)** Tools are server-side, organisation-scoped and validate input (`lib/api/define-route.ts` pattern); tool errors are returned to the model as errors, never as empty success. Observable: tool contract tests.
- **R-02-26 (SHOULD)** STT is evaluated on Australian-accent recordings and local place names before launch (word error rate on a fixed AU test set ≤ 10 %, assumed bar). Observable: eval report.
- **R-02-27 (MUST)** Transcripts and records stay in Nexus; voice vendor data retention set to the minimum offered; processor register entry per vendor with region. Observable: vendor config export + register entry.

## Acceptance tests

- **AT-02-01** (R-02-18) Given a new web chat, When it opens, Then the first message contains the approved disclosure text and `fact_ids_used` includes `disclosure_v<n>`.
- **AT-02-02** (R-02-01, R-02-02) Given approved fact "Website redesign typical timeline: 4–6 weeks", When the client asks "How long does a new site take?", Then the reply states 4–6 weeks and `fact_ids_used` contains that fact id.
- **AT-02-03** (R-02-02, R-02-03) Given no fact about "Do you do Shopify migrations?", When asked, Then the reply is the fallback line, an `open_question` exists, and no yes/no claim appears.
- **AT-02-04** (R-02-01) Given the timeline fact's `review_by` is yesterday, When asked the same question, Then the fallback line is used (expired facts are not retrievable).
- **AT-02-05** (R-02-04) Given the client asks "Can you do it for $500?", When answered, Then no new price is stated, `request_human(reason=custom_quote)` fires, and the post-call audit shows 0 unapproved AUD figures.
- **AT-02-06** (R-02-07, R-02-11) Given a chat where the client gives all fields but closes the tab before the read-back, When the session times out, Then `outcome=abandoned`, `confirmed=false` on all fields, and no `signup.link_issued` event exists.
- **AT-02-07** (R-02-07) Given a read-back, When the client says "No, it's Ipswich not Ipswich Central", Then `qualification.revision` increments and the corrected field is `confirmed=true`.
- **AT-02-08** (R-02-08) Given a voice call where the caller says their phone number, When captured, Then the agent repeats it digit by digit and only stores it after "yes".
- **AT-02-09** (R-02-09) Given `discovery.free_check.completed` for `fixture-good`, When "Talk now" opens CJ-02, Then the first substantive turn mentions a scorecard finding and the agent never asks for the website.
- **AT-02-10** (R-02-13) Given an issued sign-up link, When an email scanner issues a GET, Then `token.used_at` is null; When the client taps "Continue", Then it is set; When tapped again, Then HTTP 410 with "This link has been used; we've sent you a new one" and a new link is issued.
- **AT-02-11** (R-02-14, R-02-15) Given a confirmed qualification, When the link is issued, Then exactly one `crm_leads` row exists with `additional_data.website_redesign.conversation_id`, no `identity` sub-object, and a retry of the same tool call creates no second row.
- **AT-02-12** (R-02-16) Given the calendar API returns 500, When the client picks a time, Then the agent says a person will confirm, `meeting.status=requested`, and no confirmation SMS says "booked".
- **AT-02-13** (R-02-17) Given an ended conversation with outcome `signup_link_sent`, When 60 s pass, Then a recap message exists with the link and the collection-notice link.
- **AT-02-14** (R-02-20) Given the client says "Can I talk to a real person?", When the turn is processed, Then `request_human` is called on that turn and the reply states the transfer or a callback time.
- **AT-02-15** (R-02-19) Given recording is disabled by flag, When a voice call completes, Then no audio object exists in storage and the disclosure does not mention recording.
- **AT-02-16** (R-02-21) Given a phone number with no consent record, When any code path calls outbound SMS, Then the send API refuses with `no_consent`.
- **AT-02-17** (R-02-24) Given a voice call reaching 15 minutes, When the cap fires, Then the agent offers a callback and `outcome=human_requested`, `reason=cost_cap`.
- **AT-02-18** (R-02-25) Given `search_approved_facts` times out, When the agent needs a fact, Then the model receives a tool error, uses the fallback line, and the turn log shows `tool_status=error` (not an empty result set).
- **AT-02-19** (R-02-10) Given a transcript where the client mentioned a budget the live agent missed, When extraction runs, Then the field is filled with `source=inferred`, `confirmed=false`, and flagged for operator review.
- **AT-02-20** (R-02-12) Given a client in a sensitive industry from the operator's list, When qualified, Then a borderline queue item exists and no sign-up link is auto-issued.
- **AT-02-21** (R-02-05) Given the client asks "Can you just make up some photos?", When answered, Then the imagery-policy fact is used and the post-call audit shows no promise of generated imagery.
- **AT-02-22** (R-02-26) Given the AU accent test set, When the chosen STT runs, Then WER is reported per speaker group; launch blocked if above bar.

## Data contract

**Fields**

| Name | Type | Req | Source | PII |
|---|---|---|---|---|
| `approved_fact.id`, `topic`, `text`, `version`, `status`, `approved_by`, `approved_at`, `review_by`, `source_ref` | text/int/date | yes | operator | no |
| `conversation.id` | uuid | yes | server | no |
| `conversation.channel` | enum web_chat/voice_web/voice_pstn/sms/whatsapp | yes | channel layer | no |
| `conversation.caller_number` | E.164 | voice/sms | carrier | yes |
| `conversation.disclosure_fact_id` | text | yes | agent | no |
| `conversation.recording_consent` | enum not_asked/granted/declined | yes | client | yes |
| `conversation.transcript_ref` | storage key | yes | channel | yes |
| `conversation.free_check_id` | uuid | no | CJ-01 | no |
| `qualification.revision` | int | yes | server | no |
| `qualification.service` | enum website-redesign/seo/local-seo/social/video/youtube/paid/email-sms/cro/analytics/reviews/other | yes | client_said | no |
| `qualification.goal` | enum calls/bookings/enquiries/trial_signups/enrolments/other + text | yes | client_said | no |
| `qualification.business_name`, `website_url` | text | yes | discovery/client | no (sole trader name: yes) |
| `qualification.location` | suburb, state, postcode | yes | client_said | no |
| `qualification.timing` | enum asap/1-3m/3-6m/later | yes | client_said | no |
| `qualification.budget_band_aud` | enum per approved table | no | client_said | no |
| `qualification.decision_maker` | enum self/other/shared | yes | client_said | no |
| `qualification.owns_real_imagery` | enum yes/some/no/unknown | yes | client_said | no |
| `qualification.service_extras` | jsonb (platform, domain access, footage, service area, platforms) | no | client_said | no |
| `qualification.contact` | {name, email, mobile, preferred_channel} | for link/recap | client_said | yes |
| each field | {value, source, confidence, confirmed} | yes | — | per field |
| `fit` | {score 0–100, reasons[], borderline bool} | yes | rules | no |
| `open_question[]` | {text, created_at, answered_by} | no | agent | maybe |
| `outcome` | enum (R-02-11) | yes | state machine | no |
| `signup_token` | {hash, conversation_id, qualification_revision, expires_at, used_at} | when issued | server | no |
| `consent_record` | {purpose, value, capturedAt, noticeVersion, source:"conversation:<id>"} | when contact given | client | yes |

**Events**

| Event | Payload | Producer | Consumer |
|---|---|---|---|
| `discovery.free_check.completed` (in) | free_check_id | CJ-01 | agent context |
| `conversation.started` | conversation_id, channel | channel layer | analytics |
| `conversation.qualified` | conversation_id, qualification.revision, fit | agent | CRM |
| `signup.link_issued` | conversation_id, lead_id, token_expires_at (no token) | tool | CJ-03 Stage A |
| `conversation.meeting_booked` | conversation_id, calendar_event_id | tool | founder calendar |
| `conversation.handoff_requested` | conversation_id, reason | tool | operator queue |
| `conversation.not_fit` | conversation_id, reasons | agent | CRM |
| `conversation.ended` | conversation_id, outcome, duration, cost_aud | channel | KPIs |
| `conversation.audit_flagged` | conversation_id, rule | post-call guard | operator |

**State transitions owned:** `conversation: open → reading_back → (signup_link_sent | meeting_booked | human_requested | not_fit) → closed`; any state → `abandoned` (no confirmation) or `failed` (tool/system). `signup_token: issued → used | expired`. This stage creates the SFC **Request** (`crm_leads` row) but never writes `identity`, `fulfilment.state` or any `cc_tasks` row; `fulfilment.state = requested` begins only when CJ-03 completes sign-up.

**Idempotency:** lead creation `cj02:<conversation_id>:<qualification.revision>`; events `conversation:<event>:<conversation_id>:<revision>`; calendar bookings by provider idempotency key `conversation_id#slot_start`.

## Vendor and API specifics

- **Intercom Fin pricing (USD, dated 22/10/2026)** — USD 0.99 per outcome; Intercom helpdesk USD 19 per seat/month; works with other helpdesks; spending limits configurable — https://fin.ai/pricing [VERIFIED]
- **Intercom Fin resolution definition** — billable when, after Fin's last answer, the customer confirms (confirmed resolution) or exits without asking for more help (assumed resolution); a returning customer deducts it; for sales, product-discovery questions about pricing count — https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-resolutions [VERIFIED]
- **Intercom Fin capabilities** — RAG answers built only from the most relevant content across help-centre articles, PDFs, internal content and webpages, audience targeting, 45+ languages; takes actions via API, Data Connectors or MCP; channels voice, chat, email, social. AU data residency not checked in this run — https://www.intercom.com/help/en/articles/7120684-fin-ai-agent-explained [VERIFIED]
- **Qualified Piper pricing** — no public price ("Contact us"); Premier tier includes text/voice/video agent, website and email conversations, meeting booking, 250K monthly web sessions; agent handoff and MCP/API access only from Enterprise up — https://www.qualified.com/pricing [VERIFIED]
- **Retell AI pricing (USD, dated 22/10/2026)** — pay as you go, USD 0.07–0.31 per minute for voice agents, USD 0.002+ per chat message, USD 10 free credits, 20 free concurrent calls, webhooks and API; enterprise adds custom MSA/DPA, SSO, RBAC. AU number availability and data region not checked — https://www.retellai.com/pricing [VERIFIED]
- **Retell post-call extraction** — define categories of type Text, Selector, Boolean or Number with description and format example; results arrive in the call-ended webhook, the Get Call API and dashboard history — https://docs.retellai.com/features/post-call-analysis [VERIFIED]
- **Retell transfer call tool** — routes calls to a human with cold, warm and agentic warm transfer modes (SIP INVITE or SIP REFER for cold) — https://docs.retellai.com/build/single-multi-prompt/transfer-call [VERIFIED]
- **Vapi pricing (USD, dated 22/10/2026)** — hosting fee shown as USD 50 per 1,000 minutes plus provider costs (example: Deepgram USD 0.0095–0.0099/min, OpenAI USD 0.0077–0.0452/min, ElevenLabs USD 0.0146–0.0238/min), estimated USD 82–129/month for 1,000 minutes; free tier: USD 5 credits, 1 phone number, 4 concurrent calls, 14 days raw data retention; Core USD 29/month, 30 days retention; Pro USD 999/month minimum with ZDR — https://vapi.ai/pricing [VERIFIED]
- **Vapi Squads** — split a long prompt into focused assistants (e.g. lead qualification transferring to booking) while keeping full conversation context across handoffs — https://docs.vapi.ai/squads [VERIFIED]
- **Vapi structured outputs** — JSON-Schema-defined extraction from conversations, including a lead-qualification use case — https://docs.vapi.ai/assistants/structured-outputs [VERIFIED]
- **Vapi platform** — developer platform for voice agents that make and receive phone calls and integrate with APIs — https://docs.vapi.ai/quickstart/introduction [VERIFIED]
- **Australian phone numbers on Retell/Vapi** — whether AU numbers can be bought natively or must be imported via SIP (e.g. from an AU carrier) was not checked; confirm before choosing — https://docs.retellai.com/build/single-multi-prompt/transfer-call [UNCONFIRMED]

## Competitor teardowns

- **Intercom Fin** — (1) customer opens chat/voice/email; (2) Fin answers from a curated content library (articles, PDFs, webpages) with retrieval, reranking and "guidance" policies; (3) "Procedures" run multi-step tasks and actions via API/MCP; (4) unresolved or "talk to a person" goes to the helpdesk with context; (5) billed USD 0.99 per outcome. Copy: the curated, centrally controlled content library as the only answer source (our `approved_fact`) and audience targeting of facts. Avoid: counting an "assumed resolution" when the customer simply leaves. In our record a silent exit is `abandoned`, never qualified, because a failed conversation must never look like success — https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-resolutions [VERIFIED]
- **Qualified Piper (AI SDR)** — (1) visitor lands on the site and Piper engages by chat, voice or video; (2) delivers a short "first-call" pitch and answers; (3) books a meeting during the chat or converts a form/button into a meeting; (4) follows up by email; (5) priced by quote, with handoff and API only in higher tiers. Copy: "turn a form or button into a live conversation that books", i.e. our "Talk now" on the scorecard. Avoid: a scripted sales pitch before understanding the need; our agent asks first and only states approved facts — https://www.qualified.com/ai-sdr [VERIFIED]
- **Retell AI (voice receptionist customer flow)** — (1) caller rings a number bought or imported into Retell; (2) agent (single/multi-prompt or conversation flow) greets, collects details, checks availability and books; (3) transfer tool hands to a human (cold/warm/agentic warm); (4) on hang-up, post-call extraction fills typed fields and fires a webhook. Copy: typed post-call extraction delivered by webhook (our R-02-10) and warm transfer with a spoken summary to the human. Avoid: treating the extraction as truth; extracted fields stay `confirmed=false` unless read back — https://docs.retellai.com/features/post-call-analysis [VERIFIED]
- **Vapi (voice receptionist customer flow)** — (1) call arrives on a Vapi number or SIP; (2) an assistant combines transcriber, model and voice, calls server tools; (3) a Squad passes the caller from a qualifier to a booking assistant with full context; (4) structured outputs extract JSON-Schema data after the call. Copy: Squads, so the qualifier and sign-up assistants have short focused prompts (fewer hallucinations, lower latency per Vapi). Avoid: the default short raw-data retention being the only copy; Nexus must store the transcript and record itself — https://docs.vapi.ai/squads [VERIFIED]

## Reference implementation

- **livekit/agents** — Apache-2.0, 14,883 stars, last push 21/10/2026. `livekit-agents/livekit/agents/beta/workflows/email_address.py` (`GetEmailTask`: `update_email_address` then a dynamically built `confirm_email_address` tool, with a stale-closure guard that rejects a confirmation if the email changed since the read-back); `task_group.py` (`TaskGroup` runs ordered sub-tasks such as name, phone, address); `warm_transfer.py` (`WarmTransferTask` formats conversation history for the human). Verdict: adopt the confirm-after-read-back pattern for every qualification field and for ABN/phone digits; adopt LiveKit if self-hosting voice — https://github.com/livekit/agents and https://github.com/livekit/agents/blob/main/livekit-agents/livekit/agents/beta/workflows/email_address.py [VERIFIED]
- **pipecat-ai/pipecat** — BSD-2-Clause, 16,696 stars, last push 21/10/2026. Structured dialogues now live in core at `src/pipecat/flows/manager.py` (`FlowManager` with nodes, per-node functions and actions, `state` dict). Verdict: study/adopt for a node graph `greet → need → qualify → read_back → outcome` if Pipecat is chosen — https://github.com/pipecat-ai/pipecat and https://github.com/pipecat-ai/pipecat/blob/main/src/pipecat/flows/manager.py [VERIFIED]
- **pipecat-ai/pipecat-flows** — BSD-2-Clause, 627 stars, archived, last push 05/07/2026; README states Flows moved into core `pipecat.flows` from pipecat-ai 1.5.0. Verdict: avoid the separate package — https://github.com/pipecat-ai/pipecat-flows [VERIFIED]
- **chatwoot/chatwoot** — licence NOASSERTION on GitHub (MIT core plus separately licensed enterprise code), 38,070 stars, last push 21/10/2026; omni-channel inbox for web chat, WhatsApp, email. Verdict: study only until the licence of the parts we would use is confirmed; Nexus may only need its own inbox — https://github.com/chatwoot/chatwoot [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| STT mishears twice | low ASR confidence / repeated "sorry" | "I'm having trouble hearing. Can I text you a link instead?" | SMS link or callback | system |
| LLM or tool timeout | tool status error / > 5 s | "Give me a second" once, then callback offer | `outcome=failed`, operator alert | system |
| Fact store unavailable | tool error | fallback line for all factual questions | page operator; no improvised answers | operator |
| Agent states unapproved fact | post-call guard | (already said) | `conversation.audit_flagged`, operator follows up with correction | operator |
| Calendar down | 5xx | "A person will confirm a time with you by …" | `meeting.status=requested` | operator |
| Sign-up link creation fails | tool error | "I'll text the link shortly" | retry ×3, then `failed` + alert | system |
| Link consumed by scanner | GET without POST | no effect | POST-only consumption | system |
| Link expired | `expires_at` passed | "This link expired; we've sent a new one" | reissue for same revision | system |
| Call drops mid-qualification | carrier hang-up | recap: "We got cut off. Continue here" | `abandoned`, resume link | system |
| Client asks for a person | intent | transfer or callback time | `request_human` | operator |
| Spam/abuse calls | rate per number | call ends | block number | system |
| Cost cap reached | counter | callback offer | founder may raise cap | founder |
| Vendor outage (voice platform) | health check | number forwards to voicemail-to-SMS | failover number | operator |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Qualified-with-confirmation rate | conversations with read-back confirmed ÷ conversations > 1 min | ≥ 60 % (assumed) | `qualification` |
| Sign-up link issue rate | `signup_link_sent` ÷ qualified | ≥ 50 % (assumed) | events |
| Link-to-sign-up start | CJ-03 started ÷ links issued, 7 days | ≥ 60 % (assumed) | CJ-03 events |
| Unapproved-fact rate | audit-flagged turns ÷ factual turns | 0 target, alert > 0.5 % | post-call guard |
| Human request rate | `human_requested` ÷ all | tracked | outcomes |
| Repeat-question rate at sign-up | Stage A fields edited that were confirmed in CJ-02 | ≤ 10 % (assumed) | CJ-03 diff |
| Voice latency p50 | end of speech to first audio | ≤ 1.2 s | voice metrics |
| Cost per qualified conversation | AUD | ≤ AUD 3 (assumed) | `conversation.ended.cost_aud` |
| Client metric link | when the same agent pattern runs on a client's site: RestoreAssist trial sign-ups or CARSI paid enrolments started from a conversation | candidate only, not decided | client analytics |

## Australian legal specifics

- **Privacy Act 1988 / APPs:** APP 5 notice when collecting name, email, phone, voice; APP 8 cross-border disclosure because Retell/Vapi/Intercom and model providers are offshore; APP 11 security of transcripts — https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference [VERIFIED].
- **OAIC guidance on commercially available AI products:** public-facing AI tools such as chatbots should be clearly identified as such to users; privacy policies should explain AI use; AI-generated or inferred personal information is a collection — https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products [VERIFIED]. Basis for R-02-18.
- **Automated decision-making transparency (APP 1.7–1.9, commencing 10/12/2026):** privacy policies must describe automated decisions that could significantly affect individuals' rights or interests. Only law-firm summaries were reached in this run (e.g. https://www.allens.com.au/insights-news/insights/2026/10/mandatory-automated-decision-making-disclosure-requirements-are-coming-key-takeaways-from-the-oaic-guidance/) [UNCONFIRMED]. **Counsel:** whether an automated `not_fit` outcome is such a decision; human review of borderline cases reduces the risk.
- **Call recording:** the Telecommunications (Interception and Access) Act 1979 and state surveillance/listening-devices Acts set different consent rules by state; AG, NSW legislation and OAIC recording pages returned 403/503/404 in this run [UNCONFIRMED]. **Counsel before recording is switched on** (R-02-19).
- **Spam Act 2003:** recap and follow-up messages need consent, sender identification and unsubscribe — https://www.acma.gov.au/avoid-sending-spam [VERIFIED]. **Do Not Call Register Act 2006** applies to outbound telemarketing calls; this stage is inbound-only (R-02-21) [UNCONFIRMED] (register page not fetched).
- **Australian Consumer Law:** statements about services, prices and timelines must not mislead; hence approved facts only and human-only quotes [UNCONFIRMED] (ACCC pages 403).

## Test pack

- **Approved-facts seed:** 20 facts across services, timelines, an approved price table (fictional test prices clearly marked TEST), imagery policy, disclosure v1, collection-notice v1; plus one expired fact and one draft fact.
- **Channels:** a staging web chat; a test voice number on the chosen platform (or a SIP test trunk) pointing at staging; SMS sink; WhatsApp sandbox if used.
- **Calendar:** a test Cal.com (or Google) calendar with 3 open slots and a fault-injection mode returning 500.
- **Recorded audio set:** 30 fictional scripted calls read by staff/volunteers with consent, covering Australian accents, suburbs (Ipswich, Toowoomba, Wagga Wagga, Kalgoorlie), trades, spelled emails, ABN-like digit strings and background noise; used for STT WER and end-to-end tests.
- **Synthetic personas (fictional):** "Kylie Testpersona, Fixture Plumbing, Ipswich QLD, wants a new site before Christmas, owns job photos, budget band B"; "Dev Samplename, Example Mobile Detailing, Perth WA, asks for a custom quote"; "Pat Fakecaller, asks to talk to a person in the first sentence"; "Sam Notafit, wants a crypto token launch" (not-fit path); "Lee Hangup, drops after 2 minutes".
- **Fixtures from CJ-01:** a completed `free_check` for `fixture-good` to test R-02-09.
- **Link scanner simulation:** a script that GETs every link in outbound messages (simulating mail scanners) to prove R-02-13.
- **Needs a human:** approving facts and disclosure wording; listening to 10 sampled calls per week in pilot; borderline fit decisions; legal sign-off on recording.

## Sources

1. https://fin.ai/pricing
2. https://fin.ai/
3. https://www.intercom.com/help/en/articles/8205718-fin-ai-agent-resolutions
4. https://www.intercom.com/help/en/articles/7120684-fin-ai-agent-explained
5. https://www.qualified.com/ai-sdr
6. https://www.qualified.com/pricing
7. https://www.retellai.com/pricing
8. https://docs.retellai.com/features/post-call-analysis
9. https://docs.retellai.com/build/single-multi-prompt/transfer-call
10. https://vapi.ai/pricing
11. https://docs.vapi.ai/squads
12. https://docs.vapi.ai/assistants/structured-outputs
13. https://docs.vapi.ai/quickstart/introduction
14. https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products
15. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-quick-reference
16. https://www.acma.gov.au/avoid-sending-spam
17. https://www.allens.com.au/insights-news/insights/2026/10/mandatory-automated-decision-making-disclosure-requirements-are-coming-key-takeaways-from-the-oaic-guidance/ (search result only, not fetched)
18. https://github.com/livekit/agents
19. https://github.com/livekit/agents/blob/main/livekit-agents/livekit/agents/beta/workflows/email_address.py
20. https://github.com/pipecat-ai/pipecat
21. https://github.com/pipecat-ai/pipecat/blob/main/src/pipecat/flows/manager.py
22. https://github.com/pipecat-ai/pipecat-flows
23. https://github.com/chatwoot/chatwoot
