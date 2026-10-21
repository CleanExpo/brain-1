---
title: "CJ-X1 — Voice and conversational layer"
type: framework
stage: "X1"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-X1 — Voice and conversational layer

One assistant the client can talk to at any stage of the journey (intake, profile, review, flashcards, build, hand-over, reporting) by phone call, in-app voice, WhatsApp or SMS voice note, or text chat. It answers "what's happening with my website?", takes edits ("change the headline to ..."), and queues decisions ("approve it", "post it on Friday"). Nexus owns the conversation, identity and channels; Synthex exposes the job state and draft-editing tools behind it. Done, for the client, means: they never have to email or chase anyone to find out where their job is or to make a change, every change they ask for shows up in writing in the portal (CJ-X2) within minutes, and nothing is published, paid for or signed on the strength of a voice command alone.

## What it looks like

1. **One number, one name.** The client saves a single Australian number (local 02/03/07/08 or 1300) plus a WhatsApp contact. The same assistant answers calls, voice notes, SMS and the in-app microphone button in the Nexus portal.
2. **Recognise, then verify.** On an inbound call from a known mobile the assistant greets them by business name as a *hint only*, and says up front: "This call is recorded and transcribed so we can action your requests." Before anything that reads private detail or changes work, it sends a 6-digit code (or a tap-to-confirm push) to the registered mobile/app and asks the caller to read it back. A WhatsApp or in-app session that is already signed in counts as verified.
3. **Status by voice.** "What's happening with my website?" returns a two-sentence answer read from the job timeline: stage, what is waiting on whom, next date (DD/MM/YYYY). The same answer appears as a text card in the portal.
4. **Edits by voice.** "Change the headline to 'Sydney's fastest flood response'." The assistant reads the change back, applies it to a *draft* only, and replies "Done in the draft. I've sent you a preview link to approve."
5. **Decisions are queued, not executed.** "Approve it" / "post it on Friday" produces a written confirmation request (SMS or WhatsApp with a one-tap link into the portal, or an in-app approve button) that names exactly what will happen: which page or post, which account, which date and time (AEST/AEDT), and any cost. The action runs only when the client taps confirm in writing.
6. **Voice notes are first-class.** A client on site sends a 40-second WhatsApp voice note with three changes. The assistant transcribes, splits it into three numbered change requests, and replies in text: "I heard 3 changes: ... Reply 1, 2, 3 to drop any, or OK to keep all."
7. **Hand-off to a person.** "Can I talk to someone?" or two failed understanding turns → warm transfer to the on-duty operator, or a callback booked into the operator's calendar, with the transcript attached.
8. **On a phone, what the client sees afterwards:** a portal notification "Call summary — 3 changes drafted, 1 approval waiting", with the transcript, the before/after preview and the approve button.

## How to build it

**Two runtime shapes, one tool layer.**

- *Cascaded pipeline* (recommended default for phone): telephony (SIP/PSTN) → VAD + streaming STT → LLM with tools → streaming TTS → back to caller. Most controllable: each stage swappable, transcripts are first-class, tool calls are auditable. Frameworks: Pipecat (BSD-2-Clause) or LiveKit Agents (Apache-2.0); hosted equivalents Vapi, Retell, Deepgram Voice Agent, ElevenLabs Agents, Twilio ConversationRelay.
- *Speech-to-speech model* (OpenAI gpt-realtime, Gemini Live native audio): lower perceived latency and better prosody, but a single opaque model; tool calls still work, transcripts are model-generated. Good for the in-app button; weigh against cost (see below).

**Turn-taking and barge-in.** Use semantic end-of-turn detection on top of VAD (Silero VAD or the platform's own), allow the caller to interrupt at any time, and truncate the assistant's context to what was actually spoken when interrupted (LiveKit documents exactly this behaviour). Tune for Australian speech pace; log false-positive interruptions.

**Latency budget (target ≤ 800 ms caller-perceived, stretch 500 ms)** — design target, not a measured figure: endpointing 150–300 ms; STT final 100–200 ms; LLM first token 200–400 ms; TTS first audio 100–200 ms; network/telephony 50–150 ms. Use filler acknowledgements ("Sure, checking that now") for tool calls over ~1 s, and speculative tool calls for status lookups.

**Tools the agent may call (all via a Nexus "assistant API", org-scoped, every call logged):**

| Tool | Class | Voice may... |
|---|---|---|
| `get_job_status(job_id)` | read | do directly after verification |
| `list_pending_approvals()` | read | do directly after verification |
| `create_change_request(job_id, text, attachments?)` | write-draft | do directly; read back first |
| `apply_draft_edit(job_id, field, value)` | write-draft | do directly; draft only, never live |
| `request_approval(item_id, action, schedule?)` | queue | creates a written confirmation; never executes |
| `book_callback(slot)` | write | do directly |
| `publish`, `schedule_post`, `spend`, `accept_terms`, `change_account_details`, `add_user` | gated | **never from voice**; only from a signed-in written confirmation |

**Identity.** Caller ID is a hint, never authentication (numbers can be spoofed). Verified session = (a) OTP read back from SMS/app push to the mobile on file, or (b) an already-authenticated WhatsApp thread/app session. Do not use voice biometrics as a sole factor (voice cloning). Bind every session to `org_id` + `contact_id` + role; a contact without approver role can only create change requests.

**Data read/written.** Reads: job timeline, stage state, draft content, approval queue, contact/role table, brand glossary (for STT keyword boosting: business names, suburbs, product names). Writes: transcript (with redaction of card numbers/IDs), change requests, draft edits, approval requests, call summary, consent-to-record flag, cost per minute per org (for metering).

**Events.** In: `call.started`, `voice_note.received`, `chat.message`, `otp.verified`. Out: `change_request.created`, `approval.requested`, `callback.booked`, `escalation.raised`, `call.summary.ready` → CJ-X2 notification fan-out.

**Recording consent (Australia).** Surveillance/listening-device law is state-based. The ALRC records that Queensland, Victoria and the Northern Territory have participant-monitoring exceptions and the remaining jurisdictions do not. Design for the strictest rule everywhere: announce recording at the start of every call and voice session, get spoken acknowledgement, offer a non-recorded path (a human callback), and store the consent flag with the transcript. Recordings and transcripts are personal information under the Privacy Act 1988, so collection notice, retention and access rules apply. Get legal advice before launch; this note is not legal advice.

**Australian accent ASR.** Published evidence is thin. One vendor-run benchmark shows Deepgram Nova-3 at 4.7% WER on a Common Voice Australian English set; academic work (search snippets only) suggests Whisper does worse on Australian than American English. Before choosing an STT, run a bake-off on 30–60 minutes of real client calls (with consent) including suburb names, trade jargon and background noise; add keyword boosting from the client's glossary.

**Cost per minute (vendor pricing pages fetched 22/10/2026; USD unless stated; excludes telephony unless stated):**

| Option | Listed price | Notes |
|---|---|---|
| Vapi | $0.05/min hosting, models pass-through at cost | plus STT/LLM/TTS and transport |
| Retell AI | $0.07–$0.31/min all-in for agents; $0.055/min voice infra | telephony $0.015/min in selected countries |
| ElevenLabs Agents | $0.08/min | burst $0.16/min above concurrency |
| Deepgram Voice Agent | $0.075/min Standard, $0.163 Advanced, $0.050 BYO LLM+TTS | STT alone Nova-3 $0.0048/min streaming |
| Telnyx Voice AI | $0.05/min | carrier from $0.0032/min |
| Cartesia Managed Agents | $0.06/min | its own numbers $0.014/min |
| Bland | $0.14/min (Start), $0.12 (Build) | telephony separate |
| LiveKit Cloud | $0.01/min agent session after included minutes; SIP $0.003–0.004/min | inference billed separately |
| OpenAI gpt-realtime | $32 / $64 per 1M audio tokens in/out | per-minute depends on tokens; not converted here |
| Gemini 2.5 Flash Native Audio | $3 / $12 per 1M tokens in/out | preview model |
| Synthflow | no per-minute price published | enterprise from $30,000/yr |
| Hume EVI | no public price on pricing page | contact sales |
| Twilio AU numbers | local $3.00/mo, mobile $8.25/mo; inbound local $0.0100/min | page does not state currency and is internally inconsistent; confirm via Twilio CSV |

Rule of thumb [INFERENCE from the table]: a hosted cascaded agent lands near USD $0.07–0.15/min all-in on a phone line; a self-hosted Pipecat/LiveKit stack trades lower per-minute cost for operator time. Meter per organisation either way.

**Failure states (must be visible, never silent).** STT confidence low → read back and ask; tool error → "I couldn't reach your job file just now, I've flagged it and you'll get a text" (and raise an incident), never invent a status; OTP fails twice → read-only general help + human callback; model/provider outage → fall back to voicemail-to-ticket with transcript; recording consent declined → no recording, offer human callback; out-of-hours → same assistant, approvals still queue to written confirmation.

**Real-images rule.** The voice layer never generates imagery. A spoken "make a new photo of the van" becomes a change request routed to the grounded image pipeline (owned photos only), which may come back BLOCKED for missing references; the assistant must say so.

## Who already does it

- **Vapi** — hosted voice-agent orchestration; you bring STT/LLM/TTS and phone numbers and expose "function tools" to your backend. Idea to copy: provider pass-through pricing plus a thin platform fee keeps per-org metering simple — https://vapi.ai/pricing [VERIFIED]
- **Vapi (tools)** — function tools connect the assistant to server-side logic. Idea to copy: our tool table maps 1:1 onto this model — https://docs.vapi.ai/tools/custom-tools [VERIFIED]
- **Retell AI** — hosted voice agents with custom functions that call your API mid-call. Idea to copy: "look up an order, create a ticket" pattern = our `get_job_status` / `create_change_request` — https://docs.retellai.com/build/single-multi-prompt/custom-function [VERIFIED]
- **Retell AI pricing** — itemised voice infra, LLM and telephony per minute. Idea to copy: show the client's org cost per minute itemised in internal metering — https://www.retellai.com/pricing [VERIFIED]
- **ElevenLabs Agents** — speech engine at a flat per-minute rate with native Twilio number connection for inbound and outbound. Idea to copy: strong TTS voice quality for an Australian-accented brand voice — https://elevenlabs.io/docs/agents-platform/phone-numbers/twilio-integration/native-integration [VERIFIED]
- **Deepgram Voice Agent API** — STT+LLM+TTS over one websocket, with a cheap BYO-LLM tier. Idea to copy: keep our own LLM/tool layer and buy only the speech pieces — https://deepgram.com/pricing [VERIFIED]
- **Twilio ConversationRelay** — Twilio handles speech recognition and synthesis and streams text to your app. Idea to copy: keep the number and carrier relationship with Twilio, keep the brain in Nexus — https://www.twilio.com/docs/voice/conversationrelay [VERIFIED]
- **OpenAI Realtime API over SIP** — direct incoming phone calls to a speech-to-speech model. Idea to copy: lowest-latency option for the in-app mic; compare cost before using on PSTN — https://developers.openai.com/api/docs/guides/realtime-sip [VERIFIED]
- **Telnyx Voice AI** — carrier-owned network plus voice AI at a flat per-minute price; sells Australian local numbers (Sydney, Brisbane, Adelaide, Perth, Hobart area codes). Idea to copy: one vendor for numbers and agent reduces latency hops — https://telnyx.com/pricing/voice-ai-agents [VERIFIED]
- **WhatsApp Business Calling API** — businesses can receive and place WhatsApp voice calls over VoIP; Australia is not on the business-initiated exclusion list. Idea to copy: let clients call the assistant inside WhatsApp, already authenticated by their WhatsApp thread — https://developers.facebook.com/docs/whatsapp/cloud-api/calling [UNCONFIRMED]
- **LiveKit Cloud** — hosted rooms, SIP and agent runtime with metered agent-session minutes. Idea to copy: same Apache-2.0 agent code runs self-hosted or on their cloud, so no lock-in — https://livekit.com/pricing [VERIFIED]
- **Cartesia** — low-latency TTS with managed agents at a flat per-minute rate. Idea to copy: candidate TTS for barge-in-heavy calls — https://cartesia.ai/pricing [VERIFIED]
- **Bland** — all-in per-minute phone agents (LLM+STT+TTS in one price). Idea to copy: single-number cost for budgeting — https://www.bland.ai/pricing [VERIFIED]
- **Hume EVI** — emotionally-aware speech-to-speech; pricing page shows no EVI price. Idea to copy: tone detection to escalate frustrated clients to a human — https://www.hume.ai/pricing [UNCONFIRMED]
- **Synthflow** — no-code voice agents; enterprise-only pricing from $30,000/yr. Not a fit for our volume — https://synthflow.ai/pricing [VERIFIED]

## Open-source candidates

- **pipecat-ai/pipecat** — Python framework for voice agents: transports (WebRTC, Twilio/Telnyx websockets), pipelines, interruptions, many STT/LLM/TTS plugins. Strong default for the phone path — BSD-2-Clause, 16,696 stars, last push 2026-10-21 — https://github.com/pipecat-ai/pipecat [VERIFIED]
- **livekit/agents** — realtime voice agent framework with semantic turn detection and SIP via LiveKit server (livekit/livekit, Apache-2.0, 21,719 stars) — Apache-2.0, 14,883 stars, last push 2026-10-21 — https://github.com/livekit/agents [VERIFIED]
- **snakers4/silero-vad** — voice activity detector used by most of the above — MIT, 10,498 stars, last push 2026-09-29 — https://github.com/snakers4/silero-vad [VERIFIED]
- **SYSTRAN/faster-whisper** — fast Whisper inference (CTranslate2) for voice notes and self-hosted STT — MIT, 26,025 stars, last push 2026-10-16 — https://github.com/SYSTRAN/faster-whisper [VERIFIED]
- **openai/whisper + openai/whisper-large-v3-turbo (HF)** — reference ASR model; good for batch transcription of WhatsApp voice notes; test Australian accuracy first — MIT, 111,015 stars, last push 2026-08-31; HF licence mit — https://huggingface.co/openai/whisper-large-v3-turbo [VERIFIED]
- **hexgrad/Kokoro-82M (HF) / hexgrad/kokoro** — small, fast TTS usable commercially — Apache-2.0, 9,566 stars, last push 2025-08-06 — https://huggingface.co/hexgrad/Kokoro-82M [VERIFIED]
- **OHF-Voice/piper1-gpl** — fast local TTS; the old rhasspy/piper (MIT) is ARCHIVED and development moved here under **GPL-3.0** (copyleft: fine as a separate service, risky if linked into our code) — GPL-3.0, 5,946 stars, last push 2026-10-17 — https://github.com/OHF-Voice/piper1-gpl [VERIFIED]
- **coqui/XTTS-v2 (HF)** — voice-cloning TTS. **Do not use commercially**: Coqui Public Model License allows only non-commercial use of the model and its outputs — CPML, Coqui shut down; idiap/coqui-ai-TTS fork (MPL-2.0, 2,336 stars, last push 2026-10-19) maintains the code, not a new model licence — https://huggingface.co/coqui/XTTS-v2 [VERIFIED]
- **fixie-ai/ultravox + fixie-ai/ultravox-v0_5-llama-3_1-8b (HF)** — speech-native LLM (audio in, text out). Repo MIT (4,583 stars, last push 2025-12-12); HF card says MIT but the model is built on Llama 3.1-8B-Instruct, so the Llama 3.1 Community Licence terms also apply [INFERENCE from the model card's backbone statement] — https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_1-8b [VERIFIED]
- **kyutai-labs/moshi + kyutai/moshiko-pytorch-bf16 (HF)** — full-duplex speech-to-speech research model; code Apache-2.0 (11,270 stars, last push 2026-09-09), weights CC-BY-4.0. English only, research grade; not for client calls yet — https://huggingface.co/kyutai/moshiko-pytorch-bf16 [VERIFIED]
- **TEN-framework/ten-framework** — conversational voice agent framework. Licence is Apache-2.0 **with Agora conditions**: no hosting on end-user devices and no deployment that competes with Agora; treat as source-available risk — custom (NOASSERTION), 11,186 stars, last push 2026-10-21 — https://github.com/TEN-framework/ten-framework [VERIFIED]
- **vocodedev/vocode-core** — modular voice LLM agents; effectively dormant (last push 2024-11-15) — MIT, 3,806 stars — https://github.com/vocodedev/vocode-core [VERIFIED]
- **pipecat-ai/pipecat-flows** — structured dialogue flows for Pipecat; now ARCHIVED — BSD-2-Clause, 627 stars, last push 2026-07-05 — https://github.com/pipecat-ai/pipecat-flows [VERIFIED]

## Community signals

- HN "Show HN: I built a sub-500ms latency voice agent from scratch" (153 comments): commenters frame latency as an orchestration problem and recommend model-based endpointing over plain VAD (Deepgram Flux, Soniox) — https://news.ycombinator.com/item?id=47224295 [VERIFIED]
- Cekura (a voice-testing vendor, so commercially interested): "LiveKit wins on infrastructure control and compliance economics", Vapi on speed to a live phone call; the article contradicts itself on which tier gets cold-start prevention — https://www.cekura.ai/blogs/livekit-vs-vapi [VERIFIED]
- Vendor latency blogs (not practitioner threads) put the natural human turn gap around 200–250 ms and say callers start talking over agents past ~1.2 s — https://tianpan.co/blog/2026-05-10-voice-agent-turn-taking-250ms-threshold-reshapes-architecture [UNCONFIRMED]
- Reddit: three searches (r/vapi_ai, r/LiveKit, r/AI_Agents style queries via web search, 22/10/2026) returned **no Reddit threads**, only vendor blogs. Practitioner sentiment on Reddit is therefore unknown, not positive or negative [INFERENCE from the empty search results].
- Discord: Pipecat, LiveKit and Vapi all run community Discords per their sites; not visited.

## What we have
- U ElevenLabs site-agent signed-URL route: dark until an agent ID is set, and no browser widget yet. [UNCONFIRMED]
- U Margot voice for the founder only. U front-desk config lists `elevenlabs|vapi|livekit` but nothing uses it. [UNCONFIRMED]
- S Twilio SMS provider with no callers. No client phone number, no telephony and no client voice channel in either repo. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
No client voice channel exists. Decide the stack (hosted platform versus Pipecat/LiveKit), caller identity checks, and which actions voice may trigger. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle
This note *is* the voice angle for every stage. Per stage, the assistant should support:
- **Intake / sign-up (A):** "I want a new website" → captures business name, URL, goal by voice into a draft intake; sign-up, payment and terms complete only in the written portal flow.
- **Profile, site scan, review (B–C):** "What did you find on my site?" → reads the top three findings; "the phone number is wrong" → change request.
- **Vision flashcards (D):** "I like the second one but warmer" → records preference against the flashcard; the portal shows the updated pick for written confirmation.
- **Build and hand-over (E):** status, draft edits, "approve it" → written confirmation.
- **Answer-engine-ready / reporting (F + after):** "How many enquiries did we get last month?" → reads the report headline with the date range.
Tools: Pipecat or LiveKit Agents over Twilio/Telnyx AU numbers for phone; WhatsApp Cloud API (voice notes + Calling API) for WhatsApp; faster-whisper or Deepgram for voice-note transcription; gpt-realtime or Gemini Live for the in-app mic if cost allows.

## Human checkpoint
- **Approve, publish, schedule a post, or anything in the client's name** — client, in writing (portal tap or signed-in confirmation link). Voice may only *queue* it. Could later allow voice-only approval for low-risk items (e.g. fixing a typo in a draft not yet live) behind a verified session, a read-back, and an undo window; never for first publication or paid placement.
- **Spend (ad budget, paid tools, extra services)** — client approves in writing; founder/operator approves anything over a set threshold. Not to be automated from voice.
- **Legal terms, scope changes, cancellations, adding/removing users, changing contact details** — client in writing; operator reviews. Identity and authority are the risk; keep human.
- **Escalations and complaints** — operator (Nexus), warm transfer or callback within a set SLA.
- **Recording-consent wording, retention period and privacy notice** — founder with legal advice, once; then automated.
- **Voice choice and persona** — founder taste decision; do not clone any real person's voice without written consent.
- **STT/agent quality** — operator reviews a weekly sample of transcripts and failed calls; automatable later with an eval set of real (consented) Australian calls.

## Sources
1. https://vapi.ai/pricing
2. https://docs.vapi.ai/tools/custom-tools
3. https://www.retellai.com/pricing
4. https://docs.retellai.com/build/single-multi-prompt/custom-function
5. https://elevenlabs.io/pricing/api
6. https://elevenlabs.io/docs/agents-platform/phone-numbers/twilio-integration/native-integration
7. https://deepgram.com/pricing
8. https://www.twilio.com/en-us/voice/pricing/au
9. https://www.twilio.com/docs/voice/conversationrelay
10. https://developers.openai.com/api/docs/pricing
11. https://developers.openai.com/api/docs/guides/realtime-sip
12. https://ai.google.dev/gemini-api/docs/pricing
13. https://telnyx.com/pricing/voice-ai-agents
14. https://telnyx.com/phone-numbers/australia
15. https://livekit.com/pricing
16. https://docs.livekit.io/agents/build/turns/
17. https://cartesia.ai/pricing
18. https://www.bland.ai/pricing
19. https://www.hume.ai/pricing
20. https://synthflow.ai/pricing
21. https://developers.facebook.com/docs/whatsapp/cloud-api/calling
22. https://docs.pipecat.ai/getting-started/introduction
23. https://www.alrc.gov.au/publication/serious-invasions-of-privacy-in-the-digital-era-dp-80/13-surveillance-devices/participant-monitoring/
24. https://telnyx.com/resources/phone-recording-law-australia
25. https://superwhisper.com/benchmarks/deepgram-nova-3
26. https://research-repository.griffith.edu.au/items/70934e55-1d55-4077-9dd3-5c92d1658a51 (403, not read)
27. https://github.com/pipecat-ai/pipecat
28. https://github.com/livekit/agents
29. https://github.com/livekit/livekit
30. https://github.com/snakers4/silero-vad
31. https://github.com/SYSTRAN/faster-whisper
32. https://github.com/openai/whisper
33. https://huggingface.co/openai/whisper-large-v3-turbo
34. https://github.com/hexgrad/kokoro
35. https://huggingface.co/hexgrad/Kokoro-82M
36. https://github.com/rhasspy/piper
37. https://github.com/OHF-Voice/piper1-gpl
38. https://huggingface.co/coqui/XTTS-v2
39. https://github.com/idiap/coqui-ai-TTS
40. https://github.com/fixie-ai/ultravox
41. https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_1-8b
42. https://github.com/kyutai-labs/moshi
43. https://huggingface.co/kyutai/moshiko-pytorch-bf16
44. https://github.com/TEN-framework/ten-framework
45. https://github.com/vocodedev/vocode-core
46. https://github.com/pipecat-ai/pipecat-flows
47. https://news.ycombinator.com/item?id=47224295
48. https://www.cekura.ai/blogs/livekit-vs-vapi
49. https://tianpan.co/blog/2026-05-10-voice-agent-turn-taking-250ms-threshold-reshapes-architecture
