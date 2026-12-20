---
title: "OpenAI Agents/Responses SDK, Dec 14–18 2026: Agent Session Budget Warnings & Fleet Filtering, Prompt-Cache Breakpoints for Video, Live Speech/WebRTC Video, GPT-6.3 Astra Law Model ID, Org Webhook Endpoints"
slug: openai-agents-api-dec-2026-session-controls-video-caching-live-speech
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-12-14
retrieved: 2026-12-20
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [openai, responses-api, agents, agent-sessions, prompt-caching, video, live-speech, webrtc, sdk-changelog]
status: verified
---

# OpenAI Agents/Responses SDK, Dec 14–18 2026: Agent Session Budget Warnings & Fleet Filtering, Prompt-Cache Breakpoints for Video, Live Speech/WebRTC Video, GPT-6.3 Astra Law Model ID, Org Webhook Endpoints

> **Source:** OpenAI · `openai-python` CHANGELOG (direct-fetched) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · retrieved 2026-12-20
> **Evidence grade:** A2 — official SDK changelog, direct-fetched. `openai.com`, `platform.openai.com` and `developers.openai.com` were unreachable from this environment this cycle (DNS failure, the same recurring egress pattern noted in prior weeks' entries), so this page covers only what the changelog itself states; it does not independently corroborate mechanism, defaults or rollout scope beyond the bullet text.

## Why this matters
Six `openai-python` releases (v3.69.1–v3.74.1, Dec 14–18) extend the agent-session/Responses surface that supports OpenAI's Agents and Managed Agents-style workloads: per-fleet session filtering and spend-warning events, a named addition to the Responses model roster for legal work, prompt-cache breakpoints extended to video inputs, and a Live-speech/WebRTC-video tool cluster — none a new flagship model, but together the API-contract surface a fleet running agent sessions or video/voice tools against OpenAI needs to check this cycle.

## Key claims
- **`gpt-6.3-astra-law` added to Responses models (v3.70.0, Dec 16)** — OpenAI, SDK changelog (A2-equivalent for existence/date; capability, pricing and availability detail UNVERIFIED — independent search found only OpenAI's Sept 17, 2026 "Astra for Law" announcement naming `gpt-6-astra-law` on the GPT-6 Astra base, with no corroborating public source yet for a `6.3` variant on the [Dec 11 GPT-6.3 Astra base](<knowledge/ai-llm/openai-gpt-6-3-astra-launch>)).
- **Agent session budget warning event added (v3.70.0, Dec 16)** — OpenAI, SDK changelog (A2-equivalent for existence; trigger threshold and payload schema UNVERIFIED, not detailed in the changelog entry itself).
- **Agent sessions can now be filtered by fleet (v3.70.0, Dec 16)** — OpenAI, SDK changelog (A2-equivalent; "fleet" as a first-class filter dimension, no further schema detail given).
- **Prompt cache breakpoints extended to video inputs (v3.70.0, Dec 16)** — OpenAI, SDK changelog (A2-equivalent). Extends existing text/image prompt-caching mechanics to video content.
- **Web search tool can now return image results (v3.70.0, Dec 16).**
- **Organization webhook endpoints can now be managed via the API (v3.71.0, Dec 16)** — OpenAI, SDK changelog (A2-equivalent; CRUD scope UNVERIFIED beyond "manage").
- **Agent session outcome status, commands and events added (v3.72.0, Dec 16)** — OpenAI, SDK changelog (A2-equivalent for existence; outcome taxonomy UNVERIFIED).
- **Audio support added to Responses tool results (v3.73.0, Dec 18).**
- **Live speech eagerness, audio delegation and WebRTC video added (v3.74.0, Dec 18)** — OpenAI, SDK changelog (A2-equivalent for existence; "eagerness" tuning and "delegation" mechanics UNVERIFIED, not detailed in the changelog entry).
- **Responses tool updates now preserve replayed fields (v3.74.0, Dec 18).**
- **Two deprecated Responses model aliases documented (v3.69.1, Dec 14)** — identifiers not given in the changelog entry; UNVERIFIED which aliases.
- **v3.74.1 (Dec 18) is an internal performance release** (streaming/parsing efficiency, lazy imports) with no new API surface — noted for completeness, not treated as material.

## Durable principles (the teaching)
1. OpenAI's agent-session primitives are maturing from single-session accounting toward fleet-level operations (per-fleet filtering, budget-warning events, outcome status/commands) — a cost or reliability dashboard built only around individual session IDs will miss the fleet-level signals this cycle adds; re-check whether a fleet filter or budget-warning subscription should be added once these roll out.
2. Prompt-cache breakpoints are being extended modality-by-modality (text/image, now video) rather than ported to all input types at once — when adding a new input modality to a cached prompt, verify cache-breakpoint support for that specific modality rather than assuming parity with text/image.
3. A narrowly-named model ID addition (here, `gpt-6.3-astra-law`) in an SDK changelog, with no matching vendor blog post reachable from this environment, should be treated as existence-only (A2 for the commit, UNVERIFIED for everything else) until a primary docs/pricing page can be fetched directly — do not infer capability or pricing parity with an earlier similarly-named release.

## Key quotes (fair use — short)
> "api: add gpt-6.3-astra-law to Responses models" — `openai-python` CHANGELOG, v3.70.0, 2026-12-16
> "api: add agent session budget warning event" — `openai-python` CHANGELOG, v3.70.0, 2026-12-16
> "api: support prompt cache breakpoints for video inputs" — `openai-python` CHANGELOG, v3.70.0, 2026-12-16
> "api: add Live speech eagerness, audio delegation and WebRTC video" — `openai-python` CHANGELOG, v3.74.0, 2026-12-18

## Applicability
- **fleet-eng** — if a cost dashboard or alerting pipeline tracks OpenAI agent sessions, evaluate adding the new fleet filter and budget-warning event once documented; if a workload caches long video prompts, check whether the new video cache breakpoints reduce cost before assuming today's text/image-only caching behaviour still applies. Do not route any workload to `gpt-6.3-astra-law` on the assumption it matches `gpt-6-astra-law`'s reported Legal Search Index or benchmark figures — re-verify against OpenAI's own docs once reachable.
- **synthex** — Live speech/WebRTC-video and image web-search results are only relevant if a product surface adds live voice or video interaction; otherwise this cycle is a drop-in API surface addition, not an integration change.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- [OpenAI — Astra for Law announcement](https://openai.com/index/astra-for-law/) (Sept 17, 2026; names `gpt-6-astra-law`, not the Dec 16 `gpt-6.3-astra-law` SDK entry)
- Related: [[knowledge/ai-llm/openai-gpt-6-3-astra-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-api-dec-2026-responses-healthcare-watermarking-cyber-access]]
