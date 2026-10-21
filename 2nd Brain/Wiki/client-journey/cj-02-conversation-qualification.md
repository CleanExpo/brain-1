---
title: "CJ-02 — Conversation and qualification"
type: framework
stage: "02"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-02 — Conversation and qualification

Purpose: the prospect's first real conversation, held entirely with an AI that is clearly identified as AI, on the channel they choose (a voice call on their phone, a browser voice session, website chat, SMS or WhatsApp). The AI must understand what they need in their own words, answer their questions truthfully from approved Unite Group facts only, qualify them (is this a service Unite Group delivers, for a business it can help, with a budget and timing that fit), and then either start sign-up (handing into existing website-redesign Stage A intake with every captured fact pre-filled) or book a human call, or politely close out. "Done" for the client: within one conversation they know whether Unite Group can help, what happens next and when, and they never repeat themselves at sign-up. "Done" for Unite Group: a structured, consented qualification record in Nexus with transcript, outcome and next step, with no human needed for the normal path.

## What it looks like

1. **Start from anywhere.** The owner taps "Talk now" on the CJ-01 scorecard, calls the Unite Group number, opens the site chat, or texts/WhatsApps the business number. If they came from CJ-01, the AI already has their scorecard.
2. **Disclosure first line.** "Hi, I'm Unite Group's AI assistant. This call is recorded so we can set up your project; you can ask for a person at any time." (Wording to be approved; see Human checkpoint.)
3. **Understand the need, in their words.** Open question: "What would you like help with?" The AI maps the answer to a service (website redesign, video, SEO, social content, YouTube) and to the client's goal (more calls, bookings, enquiries, trial sign-ups).
4. **Qualify with a short, adaptive script** (not a form read aloud): business name and website (pre-filled from CJ-01), location, what they sell, the outcome they want, timing, rough budget band in AUD, who decides, and whether they own real photos/video of their work (Synthex only produces from owned real imagery, so this is a qualification fact, not a detail). Service-specific extras: website redesign asks about current platform and domain access; video/YouTube asks about owned footage; SEO asks about service area; social asks which platforms and who posts today.
5. **Answer questions from approved facts only.** Process, timelines, what is included, the published price list if one exists, examples of past work. Anything outside the approved facts gets "I don't want to guess; I'll have a person confirm that by [time]" and is logged as an open question. No custom quotes are invented.
6. **Outcome, said back to them.** The AI reads back a three-line summary ("You want a new mobile-friendly site for your plumbing business in Ipswich, live before Christmas, budget around $X; you have your own job photos") and asks "Is that right?" Corrections are captured.
7. **Next step, on their phone.**
   - Qualified and ready: an SMS/email link opens Stage A sign-up with everything pre-filled; the client only confirms and accepts terms themselves.
   - Qualified but wants a person: the AI offers two or three real calendar slots and books one; confirmation by SMS/email.
   - Not a fit: polite close, with a free resource; no follow-up marketing without consent.
8. **Recap message.** Within a minute the client receives a text/email with the summary, the next step and a link to change anything.

## How to build it

**Components:**
- **Channel layer:** phone number and SIP trunk (Twilio/Telnyx or a hosted voice platform's numbers), browser WebRTC voice, web chat widget, SMS and WhatsApp Business. Chatwoot (or Nexus's own inbox) unifies text channels into one conversation per contact.
- **Voice pipeline:** streaming STT -> LLM (with tools) -> streaming TTS, with voice-activity and turn detection and barge-in. Build on Pipecat or LiveKit Agents (self-hosted, provider-agnostic), or buy a hosted platform (Vapi, Retell, Synthflow) for speed. Test the STT on Australian accents and local place names before choosing; add a vocabulary/keyword list (suburbs, trades, "Unite Group", "Synthex").
- **Conversation brain:** one LLM agent with a strict system prompt, a qualification state object, and tools. Text and voice share the same brain and state so a client can switch from chat to call mid-conversation.
- **Tools the agent may call (all server-side, organisation-scoped, validated input):**
  - `get_discovery_result(lead_id)` reads the CJ-01 scorecard.
  - `search_approved_facts(query)` reads a curated, versioned knowledge base of Unite Group services, process and approved prices (no web search, no invented answers).
  - `update_qualification(fields)` writes the state.
  - `check_slots()` / `book_meeting(slot)` via Cal.com or the founder's calendar.
  - `create_signup_link(lead_id)` issues a single-use, expiring link into Stage A with captured facts.
  - `request_human(reason)` raises a handoff task (live transfer during business hours if staffed, otherwise a callback promise with a time).
  - `send_recap(channel)`.
- **Qualification record (Nexus writes):** `conversation` (channel, started/ended, recording/transcript reference, disclosure played: yes/no, consent to record: yes/no), `qualification` (service, goal, location, timing, budget band, decision-maker, owned imagery yes/no, fit score with reasons, open questions), `outcome` (signup_link_sent | meeting_booked | human_requested | not_fit | abandoned).
- **Events:** in: `discovery.free_check.completed`, inbound call/message webhooks. Out: `conversation.qualified`, `conversation.meeting_booked`, `conversation.handoff_requested`, `signup.link_issued` (Stage A consumes this), `conversation.not_fit`.
- **Post-call pass:** a second model reads the full transcript, fills/repairs the structured record, flags low-confidence fields for the operator and checks the AI did not state anything outside the approved facts (a guard, not a decoration: sample failures go to an operator queue).

**Failure states (each must look like a failure, never like success):** STT cannot understand the caller after two tries -> offer SMS link or human callback; LLM/tool timeout -> "Give me a second" once, then fall back to callback capture; calendar unavailable -> do not claim a booking, capture preferred times and say a person will confirm; sign-up link creation fails -> outcome recorded as `failed`, operator alerted; caller asks for a human -> honour immediately; call drops mid-way -> partial record saved as `abandoned` with a resume link, never marked qualified; abuse/spam calls -> rate-limit and end.

**Imagery note:** the agent must not promise AI-generated images or stock imagery; it asks about owned photos/video and explains Unite Group works from the client's real material.

## Who already does it

- **Qualified (Piper AI SDR)** — engages website visitors in real time by chat, voice or video and turns visits into booked meetings; copy "convert a form or button into a live conversation that books" — https://www.qualified.com/ai-sdr [VERIFIED]
- **Intercom Fin** — AI agent across voice, chat, email and social, taking actions via API/MCP and handing off to humans with full context, priced on outcomes; copy "hand off with full context" and outcome pricing as a cost model — https://fin.ai/ [VERIFIED]
- **Vapi** — developer platform for voice agents: pluggable STT/LLM/TTS, phone numbers, tool calls, and "squads" of assistants that transfer while keeping context; copy squads (a qualifier agent hands to a sign-up agent) — https://docs.vapi.ai/quickstart/introduction [VERIFIED]
- **Retell AI** — phone voice agents with availability check and booking, human/AI switching, and post-call analysis; copy the post-call analysis pass — https://www.retellai.com/ [VERIFIED]
- **Bland AI** — enterprise voice platform aimed at regulated, complex inbound/outbound calls; copy its emphasis on guardrails and monitoring for high-stakes calls — https://www.bland.ai/ [VERIFIED]
- **Synthflow** — voice agents that book, qualify, route and update records, connected to CRMs and calendars, across voice, chat and SMS; copy one agent across channels — https://synthflow.ai/ [VERIFIED]
- **Goodcall** — 24/7 AI receptionist for small businesses that captures leads, books and updates the CRM; copy SMB-simple setup — https://www.goodcall.com/ [VERIFIED]
- **Rosie** — AI answering service that answers, books and texts the owner a summary of every call, with recording and transcript; copy the instant text recap — https://heyrosie.com/ [VERIFIED]
- **Smith.ai AI Receptionist** — answers, qualifies, books, and offers paid human live-agent backup per call; copy "AI first, human backup as an explicit escalation" — https://smith.ai/ai-receptionist [VERIFIED]
- **Drift (Salesloft)** — conversational marketing chat that qualifies and routes website visitors to reps; not fetched in this run — https://www.salesloft.com/platform/drift [UNCONFIRMED]
- **Air.ai** — long-form autonomous AI sales/service phone calls; not fetched in this run — https://www.air.ai/ [UNCONFIRMED]
- **OAIC (Australian regulator) guidance on commercial AI products** — public-facing chatbots should be clearly identified as AI, and privacy policies/collection notices should explain AI use; copy as the disclosure line and collection notice — https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products [VERIFIED]

## Open-source candidates

- **pipecat-ai/pipecat** — Python framework for realtime voice/multimodal agents, provider-agnostic, telephony and WebRTC transports — BSD-2-Clause, 16,696 stars, last push 2026-10-21 — https://github.com/pipecat-ai/pipecat [VERIFIED]
- **livekit/agents** — framework for realtime voice agents with telephony (SIP) support, turn detection and many provider plugins — Apache-2.0, 14,883 stars, last push 2026-10-21 — https://github.com/livekit/agents [VERIFIED]
- **dograh-hq/dograh** — self-hosted alternative to Vapi/Retell with visual workflow builder and telephony — BSD-2-Clause, 5,928 stars, last push 2026-10-21 — https://github.com/dograh-hq/dograh [VERIFIED]
- **vocodedev/vocode-core** — modular voice LLM agents — MIT, 3,806 stars, last push 2024-11-15 (stale: about two years without a push; avoid for new work) — https://github.com/vocodedev/vocode-core [VERIFIED]
- **RasaHQ/rasa** — NLU and dialogue management for text and voice assistants — Apache-2.0, 21,353 stars, last push 2026-07-24 — https://github.com/RasaHQ/rasa [VERIFIED]
- **botpress/botpress** — hub to build and deploy LLM agents for chat — MIT, 14,962 stars, last push 2026-10-19 — https://github.com/botpress/botpress [VERIFIED]
- **chatwoot/chatwoot** — open-source omni-channel inbox (web chat, WhatsApp, email, social, voice via Twilio) with an AI agent "Captain" — licence NOASSERTION on GitHub (risk: core is reported as MIT with separately licensed enterprise code; confirm before use), 38,069 stars, last push 2026-10-21 — https://github.com/chatwoot/chatwoot [VERIFIED]
- **calcom/cal.com** — scheduling infrastructure with an API for booking from the agent — MIT, 49,209 stars, last push 2026-10-19 — https://github.com/calcom/cal.com [VERIFIED]
- **SYSTRAN/faster-whisper** — fast Whisper transcription (self-hosted STT) — MIT, 26,025 stars, last push 2026-10-16 — https://github.com/SYSTRAN/faster-whisper [VERIFIED]
- **openai/whisper-large-v3-turbo (Hugging Face)** — multilingual STT model; test Australian accents — licence mit — https://huggingface.co/openai/whisper-large-v3-turbo [VERIFIED]
- **nvidia/parakeet-tdt-0.6b-v2 (Hugging Face)** — fast English STT — licence cc-by-4.0 (commercial use allowed with attribution) — https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2 [VERIFIED]
- **hexgrad/Kokoro-82M (Hugging Face)** — small, fast self-hosted TTS — licence apache-2.0; GitHub repo hexgrad/kokoro last push 2025-08-06 (slow-moving) — https://huggingface.co/hexgrad/Kokoro-82M [VERIFIED]
- **fixie-ai/ultravox-v0_5-llama-3_1-8b (Hugging Face)** — speech-native LLM (skips separate STT) — card licence mit, but built on Llama 3.1, so the Llama community licence likely also applies (inference from the model name) — https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_1-8b [INFERENCE]
- **livekit/turn-detector (Hugging Face)** — end-of-turn detection model used by LiveKit Agents — licence field "other" (not checked; read the model card before commercial use) — https://huggingface.co/livekit/turn-detector [UNCONFIRMED]
- **Avoid or treat as risk:** rhasspy/piper (TTS) is archived on GitHub (MIT, last push 2025-08-26); coqui-ai/TTS is MPL-2.0 with last push 2024-08-16 (stale) — https://github.com/rhasspy/piper [VERIFIED]

## Community signals

- Hacker News, "I built an AI receptionist for a mechanic shop" (320 points, 319 comments): many callers say they hang up on bots; former service advisors warn an LLM cannot quote non-standard jobs accurately; the callback capture was seen as the most useful part; people prefer bots that are honest about being bots and their limits — https://news.ycombinator.com/item?id=47487536 [VERIFIED]
- Hacker News, Speko launch thread: practitioners report cascaded STT -> LLM -> TTS still dominates for observability and reliability; turn-taking is still painful; domain words get mis-transcribed ("Claude Code" -> "Cloud Code"); list price differs from real cost by prompt caching — https://news.ycombinator.com/item?id=49332751 [VERIFIED]
- Hacker News link to a Guardian story: GP patients in Yorkshire hang up because an AI receptionist cannot understand their accent. Directly relevant to Australian accents; test STT on real local speech before launch — https://news.ycombinator.com/item?id=49374304 [VERIFIED]
- Reddit (r/AI_Agents, r/VoiceAI) first-hand reports on Vapi/Retell lead qualification were not surfaced in this run; search returned vendor and freelancer pages only, which describe agents that loop without qualifying or qualify but never book — https://www.retellai.com/blog/best-ai-voice-agents-sales-teams [UNCONFIRMED]

## What we have
- U `app/api/frontdesk/chat`: AI front desk that returns 404 when switched off and 503 "not provisioned" when on, so it is a stub. [VERIFIED]
- U `lib/crm/qualify-lead.ts`: lead scoring behind `/api/contacts/[id]/score`. [UNCONFIRMED]
- U WhatsApp webhook: wired, but it files founder ideas into Linear; it is not client intake. [UNCONFIRMED]
- Synthex has no chat or voice intake. `retell`/`deepgram` return 0 hits in both repos. [VERIFIED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
The whole stage is missing: no live chat or voice intake, no approved-facts knowledge base, no qualification record. The U front-desk stub is the place to build it. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

This stage is the voice stage. The client rings a normal Australian number (or taps "Talk now") and talks.
- **Fastest route:** a hosted voice platform (Vapi or Retell) with an Australian number, the Nexus tools above exposed as HTTPS function calls, and a post-call webhook into Nexus. Weeks, not months; per-minute cost to be checked against current pricing (not researched here).
- **Owned route:** Pipecat or LiveKit Agents on Unite Group infrastructure, a SIP trunk for the number, STT from a hosted provider or faster-whisper/Parakeet, TTS from a hosted provider or Kokoro, the same LLM agent as web chat. More control, data stays in Australia if hosted there, more engineering.
- **Same brain on text:** web chat, SMS and WhatsApp through Chatwoot or Nexus's inbox use the same agent and state, so a client can start by voice in the car and finish by text later.
- **Must-haves for voice:** AI disclosure in the first sentence, barge-in, a spoken read-back of captured facts, an always-available "talk to a person" path, and an SMS recap so the client has it in writing.

## Human checkpoint

- **Accepting terms and paying — client, never the AI.** The AI sends the Stage A link; the client reviews and accepts terms and enters payment themselves in Nexus. The AI must not "agree" on the client's behalf or take card details by voice.
- **Prices and custom quotes — founder/operator.** The AI may state only approved, published prices. Any custom quote, discount or scope promise is a financial and Australian Consumer Law matter and goes to a human. Could later be automated within a founder-approved price table with hard limits.
- **Disclosure, recording and collection-notice wording — founder (legal).** OAIC guidance supports clearly identifying chatbots as AI and updating collection notices. Whether and how calls may be recorded (federal and state laws on recording and consent) was not researched in this run and must be confirmed before recording is switched on.
- **Fit decisions at the edge — operator.** Clear fits and clear non-fits can be automated; borderline cases (unusual service, very large or very small budget, sensitive industries) go to an operator queue with the transcript.
- **Identity — operator, when it matters.** The AI cannot confirm a caller is authorised to act for the business. Sign-up happens through the client's own verified email/phone in Stage A, not by voice claim.
- **Outbound follow-up — founder.** Calling or texting a prospect who did not ask (cold outbound) brings in the Spam Act 2003 and the Do Not Call Register; keep this stage inbound-only and send messages only with consent.
- **Fully automatable now:** greeting, need discovery, qualification questions, answering from approved facts, read-back, booking into real calendar slots, sending the sign-up link and recap, and the post-call record.

## Sources

1. https://www.qualified.com/ai-sdr
2. https://fin.ai/
3. https://docs.vapi.ai/quickstart/introduction
4. https://www.retellai.com/
5. https://www.bland.ai/
6. https://synthflow.ai/
7. https://www.goodcall.com/
8. https://heyrosie.com/
9. https://smith.ai/ai-receptionist
10. https://www.salesloft.com/platform/drift (not fetched)
11. https://www.air.ai/ (not fetched)
12. https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products
13. https://docs.pipecat.ai/getting-started/introduction
14. https://docs.livekit.io/agents/
15. https://cal.com/docs/api-reference/v2/introduction
16. https://www.chatwoot.com/
17. https://github.com/pipecat-ai/pipecat
18. https://github.com/livekit/agents
19. https://github.com/dograh-hq/dograh
20. https://github.com/vocodedev/vocode-core
21. https://github.com/RasaHQ/rasa
22. https://github.com/botpress/botpress
23. https://github.com/chatwoot/chatwoot
24. https://github.com/calcom/cal.com
25. https://github.com/SYSTRAN/faster-whisper
26. https://github.com/rhasspy/piper
27. https://github.com/coqui-ai/TTS
28. https://github.com/hexgrad/kokoro
29. https://huggingface.co/openai/whisper-large-v3-turbo
30. https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
31. https://huggingface.co/hexgrad/Kokoro-82M
32. https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_1-8b
33. https://huggingface.co/livekit/turn-detector
34. https://news.ycombinator.com/item?id=47487536
35. https://news.ycombinator.com/item?id=49332751
36. https://news.ycombinator.com/item?id=49374304
37. https://www.retellai.com/blog/best-ai-voice-agents-sales-teams (search snippet only)
