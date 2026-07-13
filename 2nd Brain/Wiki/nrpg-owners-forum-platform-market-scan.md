---
type: market-decision
status: recommended-for-rehearsal
updated: 2026-07-10
business: dr-nrpg
owner: NRPG / Unite Group
research_method: Exa discovery plus official-source verification
human_approval_required: vendor accounts, spend, production deployment, privacy terms, avatar likeness, real-member session
---

# NRPG Owners Forum — AI meeting platform market decision

## Decision

**Do not build the Forum around Zoom by default.** Zoom plus Recall remains a useful fallback and compatibility bridge, but it is not the strongest product architecture.

Use an **NRPG-owned real-time room on LiveKit** as the preferred product direction:

1. **Synthetic rehearsal:** LiveKit Cloud Build, with self-hosted Margot agent logic and no real member data.
2. **Bounded pilot, only after privacy approval:** LiveKit Cloud Ship, with agent compute deployed in the closest approved region, raw observability/recording disabled, and explicit overseas-processing disclosure.
3. **Production sovereignty branch:** self-host LiveKit media and Margot agent compute in Australia once the experience and demand are proven.
4. **Optional visible Margot:** Tavus custom replica rendered through LiveKit, clearly labelled as synthetic. The avatar renders Margot; it does not control policy, Board decisions or safety.
5. **Fallback:** Zoom Workplace Pro plus Recall.ai if browser/device compatibility or a rehearsal failure makes the owned-room path impractical.

This choice moves the Forum from “AI bot inside Zoom” to a reusable Unite-Hub capability: a branded, governed room with a native AI facilitator, member identity, session state, Board escalation, CRM confirmation and a portable media layer.

## Why this is the highest-leverage move

- **Member experience:** Margot is a native named participant, not a generic recording bot.
- **Control:** NRPG owns admission, participant permissions, timers, layouts, chat, captions, recording state, moderation and failure behaviour.
- **Safety:** deterministic competition, privacy, domination and kill controls sit ahead of model output.
- **Product IP:** the same governed-room capability can serve future NRPG cohorts, training, association briefings, client sessions and Unite-Hub.
- **Portability:** LiveKit is open source. Cloud proves the experience; self-hosting removes strategic dependency later.
- **Avatar option:** LiveKit publishes integrations for Tavus, LiveAvatar, Beyond Presence and other avatar systems.
- **No forced recording:** the room can operate as live encrypted media without creating a recording. Any STT stream remains separately governed and ephemeral.

## Research method and evidence standard

Exa agentic search was used on 10/07/2026 to discover and compare:

- programmable real-time rooms with native AI participants;
- meeting-bot and transcription bridges;
- bidirectional audio/video support;
- self-hosting and data-residency options;
- official pricing and retention terms;
- real-time avatar integrations.

Exa results were used for discovery only. Load-bearing conclusions below were checked against official vendor documentation or pricing pages. Marketing claims without a clear technical or commercial contract were penalised.

## Requirements

A complete option must support or permit:

1. 5–10 screened members plus Margot and Phill;
2. named participant identity and speaker-aware events;
3. bidirectional low-latency audio;
4. optional disclosed video avatar;
5. host admission, mute, remove, lock and role controls;
6. deterministic session state and policy enforcement;
7. Board and Knowledge Desk tool calls;
8. Phill pause, kill and takeover controls;
9. captions without default recording;
10. ephemeral raw media/transcript processing;
11. member correction before CRM persistence;
12. Australia/New Zealand usability;
13. recoverable failure behaviour;
14. a portable path away from one vendor.

## Weighted result

Scores are 0–100. Pilot weights favour speed and cost; production weights favour control, privacy, reliability and strategic ownership. Scoring is directional diligence, not a substitute for a rehearsal.

| Complete option | Pilot | Production | Ruling |
|---|---:|---:|---|
| **LiveKit Cloud owned room** | **83.0** | **85.8** | Preferred rehearsal and bounded cloud-pilot path. |
| **LiveKit self-hosted in Australia** | 76.0 | **84.4** | Preferred sovereignty destination after proof. |
| Stream owned room | 78.0 | 78.6 | Strong video infrastructure; agent runtime is more custom. |
| VideoSDK owned room | 77.0 | 74.8 | Best low-cost all-in-one challenger; agent cloud remains beta and Australian residency is unverified. |
| Zoom + Recall | 72.0 | 65.2 | Fast fallback; weakest ownership and data-location story. |
| Zoom RTMS + custom outbound | 67.0 | 70.2 | Useful ingestion component, not a complete facilitator stack. |
| Cloudflare RealtimeKit | 69.0 | 67.2 | Cheap and promising but beta; not the production control plane yet. |
| Meeting BaaS bridge | 66.0 | 61.0 | Credible Recall alternative; capture-first and less mature. |
| Vexa self-hosted capture | 61.0 | 63.8 | Excellent sovereign transcript/knowledge component, not the live venue. |

### Production weights

- facilitator/native experience: 15%
- deterministic control and safety: 18%
- privacy, retention and residency: 16%
- reliability and recovery: 12%
- implementation speed: 10%
- APIs and observability: 10%
- cost: 7%
- ANZ suitability: 5%
- strategic moat and brand ownership: 7%

## Option findings

### 1. LiveKit — preferred

**What it gives us**

- open-source WebRTC media server and managed cloud;
- native agent framework with sessions, workflows, tools, turn detection, interruptions, handoffs, RAG, fallbacks and testing;
- room permissions, JWT identity and end-to-end-encryption support;
- real-time audio/video/data tracks and participant events;
- self-hosted agents or one-command cloud deployment;
- optional virtual avatars through published provider plugins;
- no need to create recordings simply to facilitate a room.

**Commercial facts**

- Build plan includes 1,000 agent-session minutes and 5,000 WebRTC participant-minutes.
- Ship is US$50/month and includes 5,000 agent-session minutes and 150,000 WebRTC minutes.
- Agent sessions above allowance are US$0.01/minute; WebRTC above Ship allowance is US$0.0005/minute.
- Model, STT, TTS and optional observability are separately metered.
- An eight-member cohort plus Margot is 5,400 participant-minutes across ten one-hour sessions, so the room load is tiny relative to Ship allowances.

**Residency constraint**

- Managed network region pinning exists, but LiveKit states it is available on Scale or higher.
- Managed agent deployments currently list Virginia, Frankfurt and Mumbai. Australia is not listed.
- Therefore Cloud is not a guaranteed Australian-residency production answer.
- For Australian sovereignty, self-host both media and the agent runtime on approved Australian infrastructure and separately assess every LLM/STT/TTS/avatar processor.

**Ruling:** choose for rehearsal. Preserve a self-host migration path from the first interface contract.

### 2. VideoSDK — best low-cost challenger

**What it gives us**

- programmable audio/video rooms;
- an AI-agent SDK and agent cloud;
- turn detection, VAD, tools, MCP, multi-agent switching, RAG, memory, recording and avatar surfaces;
- recording disabled by default according to its GDPR page;
- no storage of live audio/video unless recording is explicitly enabled;
- private-cloud/on-premise options marketed for enterprise deployments.

**Commercial facts**

Published rates include US$0.004 per participant-minute, US$0.01 per agent-minute and US$0.02 per transcription-minute. For 5,400 participant-minutes and 600 session minutes, transport + agent + transcription is approximately **US$39.60 for all ten sessions**, before LLM/TTS/avatar charges.

**Constraint:** agent runtime documentation is marked beta. Official GDPR material identifies EU residency but does not establish Australian residency. Private-cloud terms require sales diligence.

**Ruling:** keep as the fallback spike if LiveKit cannot produce a natural rehearsal within the latency/timebox.

### 3. Stream — strong room substrate, weaker integrated agent answer

Stream publishes low-cost video/audio API infrastructure, SDKs, moderation and a global edge network. It is credible for a branded room, but the Forum would own more of the agent-media adapter and lifecycle than with LiveKit.

**Ruling:** no first spike. Reconsider only if its existing React/product tooling materially shortens the Unite-Hub UI build.

### 4. Cloudflare RealtimeKit — watch, do not bet the pilot

RealtimeKit offers custom rooms, UI kits, recording/transcription add-ons and a very low published participant-minute rate. Cloudflare’s network footprint is attractive for ANZ latency.

**Constraint:** the product and AI-agent surface are beta. Global edge execution is not the same as a contractual Australian-residency guarantee.

**Ruling:** watchlist. It may become a strong infrastructure choice, but we should not make the first paid member cohort its production test.

### 5. Zoom + Recall — compatibility fallback

Recall officially supports Zoom, Meet, Teams, Webex, GoTo Meeting and Slack Huddles; participant names; real-time audio/video/transcription; chat; and displaying video or playing audio into a meeting. Pay-as-you-go is US$0.50 per recorded hour.

**Constraints**

- the visible bot and third-party meeting identity weaken the branded experience;
- official residency choices are US, EU or Japan—not Australia;
- the pricing page gives every recording seven days of free storage, so deletion must be actively verified;
- NRPG inherits platform UI and control limitations from both Zoom and Recall.

**Ruling:** retain as an escape hatch and external-meeting adapter, not the product core.

### 6. Zoom RTMS — inbound component only

Zoom RTMS provides real-time meeting media to applications without a participant recording bot. It can improve inbound privacy and speaker processing.

**Constraint:** it does not by itself provide the controlled outbound participant path needed for Margot to speak and appear. A Zoom app/SDK or other participant mechanism is still required.

**Ruling:** do not mistake RTMS for a finished architecture. Use only if an owned room fails or external Zoom compatibility becomes a product requirement.

### 7. Meeting BaaS — bridge challenger

Meeting BaaS offers meeting bots, transcription and self-hosting options at low published prices. It is a legitimate alternative to Recall for testing bot economics.

**Constraint:** published self-serve plans include multi-day data retention, and the product remains capture-first rather than a governed AI venue.

**Ruling:** no current advantage large enough to displace Recall as the bridge fallback.

### 8. Vexa — sovereign capture/knowledge option

Vexa describes its current platform as open-source, self-hosted and air-gappable, with real-time transcripts from Meet, Zoom and Teams and agent workflows over meetings and documents.

**Constraint:** it does not provide the complete native bidirectional video-room experience required for Margot to facilitate.

**Ruling:** possible future self-hosted transcript/knowledge component, not the room.

## Optional visible Margot

LiveKit documents avatar integrations including Tavus, LiveAvatar, Beyond Presence and others.

Tavus is the most commercially legible pilot option:

- Starter: US$22/month;
- 60 conversational-video minutes/month;
- one custom replica slot;
- one concurrent session;
- pay-as-you-go overage;
- custom replica from a single image or approximately two minutes of video.

Ten monthly 60-minute sessions fit the included monthly allowance, producing a ten-month base cost of **US$220**. The avatar must be clearly labelled “Margot — NRPG AI Facilitator” and must never be presented as a human participant.

**Decision:** test voice-only first. Add the avatar only if a blinded rehearsal shows it improves trust, attention or comprehension without producing an uncanny or deceptive experience.

## Cost view

The correct comparison is not simply Zoom licence versus room transport. It is:

- media room;
- agent runtime;
- STT;
- LLM;
- TTS;
- optional avatar;
- monitoring and deletion evidence;
- engineering and support.

### Expected platform shape

| Stage | Platform cash shape | Notes |
|---|---:|---|
| Synthetic LiveKit rehearsal | Near zero to low variable cost | Use Build allowances; synthetic data only. |
| LiveKit Cloud voice-only pilot | US$50/month + model usage | Ten-month fixed base US$500 if kept active continuously. |
| Optional Tavus Margot | +US$22/month | Ten-month base US$220; one custom avatar and 60 minutes/month. |
| VideoSDK challenger | ~US$39.60 core usage across ten sessions | Before LLM/TTS/avatar; agent cloud maturity risk. |
| Zoom + Recall baseline | Existing AUD estimate in [[nrpg-owners-forum-program]] | Cheap and familiar, but poorer product/data-control outcome. |
| AU self-hosted LiveKit | Infrastructure + operations | Price only after capacity, redundancy and support design. |

A US$720 ten-month LiveKit Ship + Tavus base is economically supportable against the cohort revenue, but it is materially above the original Zoom/Recall COGS. The additional spend is justified only if rehearsal evidence confirms stronger trust, retention, product reuse or premium pricing.

## Architecture

```text
NRPG / Unite-Hub branded room
        ↓
LiveKit realtime media + participant identity
        ↓
Self-hosted Margot agent adapter
  ├─ deterministic session state machine
  ├─ competition/privacy/airtime policy engine
  ├─ Knowledge Desk retrieval
  ├─ bounded Pi-CEO Board wrapper
  ├─ Phill pause / kill / takeover controls
  └─ confirmed-action adapter
        ↓
STT → Margot reasoning → Natasha TTS
        ↓
Optional Tavus avatar renderer
        ↓
Ephemeral raw-event deletion
        ↓
Member-confirmed actions + permitted metrics → Unite CRM
```

The media provider does not become the system of record. Unite CRM owns member identity, consent, attendance, confirmed actions and outcome evidence. The 2nd Brain owns approved program knowledge. Raw meeting media remains ephemeral.

## Rehearsal decision gates

The owned-room path wins only if a synthetic rehearsal proves:

1. 5–10 named participants can join without technical coaching;
2. p95 end-of-turn to first Margot audio is within the approved conversational threshold;
3. interruption and double-talk recovery feel natural;
4. Margot can mute, queue, remove, pause and close according to policy;
5. competition red-list and privacy triggers fail closed;
6. Phill can pause, kill or take over from a separate device;
7. captions work without retained recordings;
8. the Board times out safely;
9. no raw media/transcript/TTS artefacts remain after the deletion deadline;
10. confirmed actions—not inferred consensus—reach Unite CRM;
11. voice-only and avatar variants are compared by blinded participants;
12. the browser/device compatibility rate meets the launch threshold.

If LiveKit fails the hard gates, run a timeboxed VideoSDK challenger rehearsal. If both owned-room paths fail, use Zoom + Recall for the bounded founding cohort while the owned-room substrate is repaired.

## 18-move execution path

1. Ratify the owned-room direction and Zoom fallback.
2. Freeze the media-provider-neutral event and control contracts.
3. Complete the data map for media, STT, LLM, TTS, avatar and CRM.
4. Create a LiveKit Cloud synthetic-only project after spend/terms approval.
5. Build a branded minimum room with allow-listed identity and host controls.
6. Connect the self-hosted Margot agent adapter.
7. Implement named-speaker, queue and airtime events.
8. Implement the seven-state facilitation machine plus pause/kill/takeover.
9. Put deterministic policy checks ahead of model output.
10. Connect Knowledge Desk packets through a bounded retrieval contract.
11. Connect the meeting-safe Board wrapper with timeout/deferral.
12. Connect Natasha TTS and measure turn latency.
13. Implement captions and ephemeral STT without recording.
14. Implement CRM draft → member correction → confirmation → persistence.
15. Run voice-only component and chaos tests.
16. Run optional Tavus avatar A/B test with synthetic participants.
17. Run the full 60-minute five-person rehearsal and inspect deletion evidence.
18. Choose LiveKit Cloud pilot, VideoSDK challenger, Zoom fallback or no launch through explicit human/legal/privacy gates.

## Sources — accessed 10/07/2026

- [Exa AI Search](https://exa.ai/search) — discovery across real-time AI meeting and avatar platforms.
- [LiveKit pricing](https://livekit.com/pricing)
- [LiveKit region pinning](https://docs.livekit.io/deploy/admin/regions/region-pinning/)
- [LiveKit agent deployment regions](https://docs.livekit.io/deploy/admin/regions/agent-deployment/)
- [LiveKit Agents](https://livekit.io/agents)
- [LiveKit avatar models](https://docs.livekit.io/agents/models/avatar/)
- [LiveKit security](https://livekit.com/security)
- [LiveKit DPA](https://livekit.com/legal/data-processing-addendum)
- [VideoSDK pricing](https://www.videosdk.live/pricing)
- [VideoSDK AI Agents](https://www.videosdk.live/ai-agents)
- [VideoSDK GDPR and recording defaults](https://docs.videosdk.live/help_docs/security-and-privacy/gdpr)
- [Cloudflare RealtimeKit overview](https://developers.cloudflare.com/realtime/realtimekit/)
- [Cloudflare RealtimeKit pricing](https://developers.cloudflare.com/realtime/realtimekit/pricing/)
- [Stream video pricing](https://getstream.io/video/pricing/)
- [Recall pricing and capabilities](https://www.recall.ai/pricing)
- [Meeting BaaS](https://www.meetingbaas.com/)
- [Vexa documentation](https://docs.vexa.ai/)
- [Tavus pricing](https://www.tavus.io/pricing)

## Related

[[nrpg-owners-forum-program]] · [[nrpg-owners-forum-session-template]] · [[nrpg-owners-forum-session-outlines]] · [[nrpg-owners-forum-forward-plan]] · [[nrpg-owners-forum-zoom-package-architecture]] · [[dr-nrpg]] · [[exit-thesis]]
