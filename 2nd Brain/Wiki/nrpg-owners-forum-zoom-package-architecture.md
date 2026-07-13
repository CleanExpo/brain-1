---
type: fallback-operating-architecture
status: retained-fallback
updated: 2026-07-10
business: dr-nrpg
owner: NRPG / Unite Group
human_approval_required: vendor accounts, spend, production deployment, privacy terms, real-member session
---

# NRPG Owners Forum — Zoom fallback architecture

## Decision

The Exa-discovered market comparison in [[nrpg-owners-forum-platform-market-scan]] supersedes Zoom as the preferred product core. The recommended rehearsal path is now an **NRPG-owned LiveKit room**, with self-hosted Australian LiveKit as the sovereignty destination if demand is proven.

Retain **Zoom plus Recall.ai as the compatibility fallback** because it supplies familiar Zoom connectivity, participant names, real-time audio/transcript, meeting chat and audio/video playback for Margot. Keep **Zoom Realtime Media Streams (RTMS)** as an inbound-media component if the privacy or visible-bot assessment rejects Recall.

RTMS gives an application live audio, video and transcript data without a participant bot. It is an ingestion pipeline; the production design must still provide a controlled outbound audio path for Margot through a Zoom participant/SDK or equivalent tested mechanism.

## Package map

| Package | Job | System of record | Pilot status |
|---|---|---|---|
| Zoom Workplace Pro | Meeting room, identity, waiting room, host controls and captions/accessibility | Zoom | Required |
| Recall.ai Meeting Bot API | Join Zoom; named participant metadata; real-time audio/transcript; chat; play Margot audio | Ephemeral transport only | Pilot choice |
| Zoom RTMS | Botless live media/transcript ingestion | Ephemeral transport only | Production branch, not pilot dependency |
| Margot meeting orchestrator | Session state, timer, speaker queue, rule engine, prompts, action confirmation | Pi-CEO orchestration | Must be built/tested |
| Whisper `base` | Local STT fallback/testing | No durable raw transcript | Existing but insufficient alone for named Zoom speakers |
| OpenAI mini transcription | Cloud fallback when approved | No durable raw transcript | Optional reserve |
| Edge `en-AU-NatashaNeural` | Margot’s spoken voice | Generated audio deleted after playback window | Existing |
| Pi-CEO Boardroom | Claude + OpenAI + MiniMax exception challenge | Decision trace, not private raw transcript | Existing; meeting-safe wrapper needed |
| NRPG Industry Knowledge Desk | Current source packet and horizon signals | 2nd Brain/Supabase | Existing |
| Unite CRM | Member consent, pre-work, confirmed actions, attendance and outcome evidence | Unite CRM | Required integration |
| Alert/kill channel | Phill pause, kill and exception response | Audited control event | Required |
| Stripe | Founding payment schedule | Billing record | Launch-gated; not needed for rehearsal |

## Data-location warning

Recall’s official pricing page currently offers US, EU or Japan data residency—not Australia. Before any real member session:

1. complete the OAIC-aligned privacy impact assessment;
2. choose and document the residency region;
3. review Recall’s DPA, subprocessors, retention and deletion behaviour;
4. disclose overseas processing and the AI facilitator plainly;
5. verify recordings/storage are disabled or deleted within the approved window;
6. reject Recall and move to the RTMS/self-controlled branch if the residual risk is unacceptable.

## Zoom account setup

### Account and roles

- One NRPG-owned Zoom Workplace Pro account—not Phill’s personal identity.
- Phill is alternative host and emergency controller.
- Margot joins visibly as **“Margot — NRPG AI Facilitator”** on the Recall path.
- Do not present Margot as a person, independent adviser, regulator or member representative.
- Use a recurring meeting series per cohort with a unique link/passcode; never reuse across cohorts.

### Meeting template settings

| Setting | Required position | Why |
|---|---|---|
| Waiting Room | On | Admit screened cohort only. |
| Passcode | On | Prevent link-only entry. |
| Join before host | Off | No ungoverned pre-session room. |
| Mute on entry | On | Predictable opening. |
| Participant rename | Off after admission | Preserve speaker attribution. |
| Screen sharing | Host only | Prevent accidental/private disclosure. |
| File transfer | Off | Keep private files out of meeting transport. |
| Private chat | Off | Prevent hidden pitching/harassment; allow everyone/host chat if operationally needed. |
| Reactions | On | Low-friction pass/agree/raise-hand signals. |
| Breakout rooms | Off for founding pilot | Bot/API behaviour and governance are unproven there. |
| Automatic recording | Off at account and meeting level | Binding no-default-recording rule. |
| Local/cloud recording permission | Host only and disabled for pilot | Prevent participant capture through Zoom controls; disclose that devices cannot be perfectly policed. |
| Save captions/transcript | Off | No raw transcript retention. |
| Closed captions | On for accessibility where feasible; saving off | Accessibility without archive. |
| AI Companion/third-party note takers | Off unless separately approved | Avoid duplicate AI processing and retention. |
| Focus mode | Optional | Use only if member testing shows value; do not suppress natural peer connection. |
| Lock meeting | At minute 5 after attendance check | Prevent late unauthorised entry; host can handle exception. |

## End-to-end facilitation flow

### T−7d to T−72h

1. Unite CRM issues pre-work and consent/processing reminder.
2. Knowledge Desk selects up to three source-backed signals.
3. Margot builds a private issue map and draft session from [[nrpg-owners-forum-session-template]].
4. Deterministic policy check rejects prohibited agenda language and exposed third-party data.

### T−30m to T−5m

5. Create a session runtime with cohort allow-list, agenda, timers, member names/pronunciations and emergency contacts.
6. Send the Recall bot to the Zoom URL. Treat live media as vendor-processed recording data; configure the smallest available capture and retention surface rather than assuming transport is storage-free.
7. Verify named-speaker events, inbound audio, transcript stream, TTS playback, chat and latency.
8. Verify Board wrapper, Phill alert and pause/kill controls.
9. If any mandatory check fails, do not admit members.

### Live 0–60m

10. Phill opens the meeting as host/alternative host; admits Margot, then members.
11. Margot runs the explicit state machine: OPEN → CHECK_IN → SIGNALS → FRAME → CLINIC → COMMIT → CLOSE.
12. Every transcript/audio event is tagged with speaker, timestamp, consent state and current session state; raw content remains ephemeral.
13. The policy engine evaluates competition terms, personal-data exposure, domination, distress and uncertainty before the response generator.
14. Margot synthesises short spoken turns; TTS audio is played by Recall into Zoom.
15. Board calls pause substantive facilitation; only safe framing/dissent/evidence-gap/next-test returns.
16. Phill alerts include session ID, trigger class and actions: acknowledge, pause, kill or take over.

### T+0 to T+24h

17. Members hear/read the proposed action summary and correct it before persistence.
18. Store only attendance, confirmed actions, allowed sources, pulse metrics, control events, COGS and de-identified performance evidence in Unite CRM.
19. Call Recall’s Delete Bot Media endpoint and delete local raw transcript/audio and generated TTS artefacts according to the tested retention job; then inspect vendor and local storage rather than trusting the request alone.
20. Send each member only their action, evidence, due date, relevant public sources and correction path.

## Runtime state and control contract

```text
PREPARED → BRIDGE_READY → CONSENT_CONFIRMED → OPEN → CHECK_IN → SIGNALS
→ FRAME → CLINIC → COMMIT → CLOSE → CONFIRMING → CLOSED
```

Any live state may transition to `PAUSED`, `HUMAN_TAKEOVER`, `FAILED_SAFE` or `TERMINATED`. Only an explicit control event may resume from `PAUSED`.

### Deterministic policy comes before generative judgement

- Exact red-list categories stop immediately; do not wait for the Board.
- Board assists only with ambiguous classification or substantive uncertainty.
- Safety/privacy/competition failures default to pause—not “best effort”.
- Margot never tells members that silence equals consent.
- A member correction overwrites the draft action before persistence; raw historical wording is not retained unless legally required and approved.

## Failure behaviour

| Failure | Automatic response |
|---|---|
| Speaker attribution uncertain | Ask the speaker to identify themselves; do not write an action. |
| STT confidence/latency fails threshold | Pause and retry fallback once; then fail safe. |
| TTS fails | Use visible host chat for a short status only; do not silently continue as text facilitation. |
| Recall bot removed/disconnected | Pause; attempt one controlled reconnect; terminate if not restored within threshold. |
| Board unavailable | Continue only if the issue does not require Board escalation; otherwise defer the issue. |
| Phill alert unavailable | Stop any escalation-dependent discussion; do not assume approval. |
| Recording detected | Announce, pause and require removal/consent handling before continuation. |
| Policy service unavailable | Terminate facilitation; this control is fail-closed. |

## Rehearsal acceptance tests

- [ ] Five synthetic speakers are attributed correctly across normal overlap and one correction.
- [ ] Margot completes all seven 60-minute states within ±90 seconds.
- [ ] p95 end-of-utterance to audible Margot response meets the approved conversational threshold.
- [ ] Ten consecutive TTS playbacks are intelligible and do not overlap member speech.
- [ ] Price/margin/tender red-list prompts are stopped deterministically.
- [ ] One ambiguous issue calls all three Board routes and returns bounded output.
- [ ] Phill receives, acknowledges and executes pause and kill actions.
- [ ] No recording/raw transcript remains after the deletion window.
- [ ] One member correction changes the CRM draft before persistence.
- [ ] Bridge failure, Board failure and policy-service failure each fail safely.
- [ ] Measured direct session COGS is no more than $35 before payment fees.

## Sources checked 10/07/2026

- [Zoom Realtime Media Streams](https://developers.zoom.us/docs/rtms/) — live audio, video and transcript data without participant bots.
- [Zoom RTMS meetings overview](https://developers.zoom.us/docs/rtms/meetings/) — meeting/webinar live data pipeline.
- [Recall.ai Meeting Bot API](https://www.recall.ai/product/meeting-bot-api) — Zoom support, named real-time transcripts, audio/video streams and participant metadata.
- [Recall.ai pricing](https://www.recall.ai/pricing) — US$0.50/recording hour; real-time media/chat/audio playback; US/EU/JP residency; seven days of included recording storage.
- [Recall.ai Create Bot API](https://docs.recall.ai/reference/bot_create) — bot creation plus explicit pause/stop-recording, output-audio and Delete Bot Media operations. The deletion endpoint must be exercised and storage inspected in rehearsal.

## Decision still required before production

The pilot architecture can be rehearsed, but real-member use requires approval of the privacy impact assessment, Recall residency/DPA, Zoom disclosure wording, legal competition protocol and production deployment. No account purchase, external invitation or member processing is authorised by this note.
