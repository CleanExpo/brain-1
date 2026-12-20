---
title: "Google python-genai SDK v3.8.0–v3.12.0 (Dec 8–18 2026): cache_control on GenerateContentConfig, service_tier on Usage Metadata, Live Interactions Audio/Transcript Surface Public, Video Processing AUTO Mode"
slug: google-genai-sdk-dec-2026-cache-control-service-tier-live-interactions
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Google DeepMind"
authors: ["Google"]
url: "https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md"
published: 2026-12-08
retrieved: 2026-12-20
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [google, gemini, genai-sdk, prompt-caching, service-tier, interactions-api, live-api, video-processing, sdk-changelog]
status: verified
---

# Google python-genai SDK v3.8.0–v3.12.0 (Dec 8–18 2026): cache_control on GenerateContentConfig, service_tier on Usage Metadata, Live Interactions Audio/Transcript Surface Public, Video Processing AUTO Mode

> **Source:** Google · `python-genai` CHANGELOG (direct-fetched) · [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) · retrieved 2026-12-20
> **Evidence grade:** A2 — official SDK changelog, direct-fetched. `ai.google.dev` and `deepmind.google` were unreachable from this environment this cycle (DNS failure), so this page covers only what the changelog itself states; it does not independently corroborate wording, defaults or rollout scope beyond the bullet text. This continues directly from the prior cycle's [v3.7.0 (Dec 2) Agent Templates/Interactions API entry](<knowledge/agent-engineering/google-genai-sdk-dec-2026-agent-templates-interactions-api>); the releases below (v3.8.0–v3.12.0) had not yet been logged.

## Why this matters
Five `python-genai` releases (v3.8.0–v3.12.0, Dec 8–18) add a direct prompt-caching control surface (`cache_control` on `GenerateContentConfig` and on the Interactions API), expose the serving `service_tier` on usage metadata, and move the Live Interactions real-time audio/transcript surface from internal to public SDKs alongside a new video-processing `AUTO` mode — together a meaningful inference/serving-contract update for any fleet calling the Gemini API or the newer Interactions API.

## Key claims
- **`cache_control` exposed on `GenerateContentConfig` (v3.9.0, Dec 9)** — Google, SDK changelog (A2). Gives direct control over prompt-cache behaviour on standard `generate_content` calls, not just the Interactions API.
- **Interactions API gains request-level `cache_control` with a `mode = "off"` option (v3.9.0, Dec 9)** — Google, SDK changelog (A2). Lets a caller explicitly disable caching per request.
- **`service_tier` exposed on `GenerateContentResponseUsageMetadata` (v3.8.0, Dec 8)** — Google, SDK changelog (A2). Surfaces which serving tier handled a given response in the usage data returned to the caller.
- **HTTP 529 now retried by default; 429 continues to be retried (v3.8.0, Dec 8).** The changelog notes the related feature "will be ready after January 15, 2027" — Google, SDK changelog (A2, exact feature UNVERIFIED pending that date).
- **`ImageConfig.background`, `ImageConfig.task` and `Part.image_metadata` added (v3.8.0, Dec 8);** image config, metadata and citation fields added to the Interactions API — Google, SDK changelog (A2).
- **Live Interactions audio, transcript, standby and `input_mode` surface published to public SDKs (v3.11.0, Dec 16),** after being internal-only; `MediaProcessing.AUTO` enum value added for video processing (v3.10.0, Dec 15; exposed further in v3.11.0) — Google, SDK changelog (A2). `multiSpeakerVoiceConfig` in Live API `speechConfig` fixed in the same release.
- **`Agent.environment`, `Agent.environment_id` and `AgentEnvironment` exposed in the GenAI SDKs (v3.9.0, Dec 9)** — Google, SDK changelog (A2). Extends the Agent Templates surface added the prior cycle (v3.7.0, Dec 2) with explicit environment binding.
- **`language_code` added to `AudioTranscription` and `WordInfo` (v3.9.0, Dec 9).**
- **Decisions API documentation refreshed (v3.10.0, Dec 15):** score/confidence descriptions and a platform-neutral `CreateDecisionRequest.model` description updated — Google, SDK changelog (A2, documentation-only; no new Decisions model identifier is named in the changelog itself). Independent reporting of a "Gemini Decision 2" model release on Dec 15, 2026 could not be corroborated from an official Google source reachable this cycle and is **not** carried into this page as a verified claim.
- **SDK automatically redacts sensitive fields in Python `repr`/`str` and Java `toString` (v3.9.0, Dec 9).**

## Durable principles (the teaching)
1. Prompt-cache controls are being generalised from the Interactions API to the standard `generate_content` path (`cache_control` on `GenerateContentConfig`) in the same release window that added an explicit per-request opt-out (`mode = "off"`) — when a workload needs caching behaviour pinned down, check both the request-level and config-level cache_control surfaces rather than assuming one implies the other.
2. Exposing `service_tier` on usage metadata is a signal that Google's Gemini serving now routes requests across distinguishable tiers visible to the caller — a cost or latency dashboard that doesn't yet read `service_tier` from usage metadata should be updated once this is adopted, so tier-driven cost/latency variance isn't misattributed to the model itself.
3. A capability moving from "internal" to "public SDKs" (here, the Live Interactions audio/transcript/standby/input_mode surface) is a distinct, checkable milestone from the capability's original announcement — track the public-SDK-availability date separately from the feature's first internal/beta mention when assessing whether a workload can actually depend on it.
4. Treat a third-party model-launch claim (e.g. "Gemini Decision 2") as UNVERIFIED when the vendor's own SDK changelog in the same window shows only documentation/description updates and no new model identifier — a docs refresh is not evidence of a new model.

## Key quotes (fair use — short)
> "Expose cache_control on GenerateContentConfig" — `python-genai` CHANGELOG, v3.9.0, 2026-12-09
> "Publish Live Interactions audio, transcript, standby, and input_mode surface to public SDKs" — `python-genai` CHANGELOG, v3.11.0, 2026-12-16
> "Expose service_tier on GenerateContentResponseUsageMetadata" — `python-genai` CHANGELOG, v3.8.0, 2026-12-08

## Applicability
- **fleet-eng** — if a cost dashboard reads Gemini usage metadata, add `service_tier` to avoid misattributing tier-driven cost/latency variance to the model; re-check prompt-caching configuration on any `generate_content` call now that `cache_control` is config-level, not just request-level via Interactions.
- **synthex** — the public Live Interactions audio/transcript/standby surface and video `AUTO` processing mode are only relevant if a product surface adds real-time voice/video interaction; do not report a "Gemini Decision 2" model as shipped without independent confirmation from an official Google source.

## Links & further reading
- [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- Related: [[knowledge/agent-engineering/google-genai-sdk-dec-2026-agent-templates-interactions-api]]
- Related: [[knowledge/agent-engineering/google-gemini-decisions-api-nov-2026]]
