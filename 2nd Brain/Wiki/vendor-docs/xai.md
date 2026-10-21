---
type: wiki
name: xAI (Grok) — developer docs digest
description: xAI Grok developer docs models and pricing, model IDs, context, caching, batch, rate limits, changelog
updated: 2026-10-22
source: official docs fetched 2026-10-22
---

# xAI (Grok) — developer docs digest

All facts fetched 2026-10-22 from docs.x.ai (and x.ai search snippets where noted).

## Current text models, context, pricing
Source: https://docs.x.ai/developers/models
- Per 1M tokens input / cached / output, prompt under 200k (rate for >=200k covers all tokens in the request):
  - `grok-4.7` and `grok-4.6`: 500k context; $2.00 / $0.50 / $6.00; >=200k $4.00 / $1.00 / $12.00.
  - `grok-4.5`: 500k; $2.00 / $0.30 / $6.00; >=200k $4.00 / $0.60 / $12.00.
  - `grok-4.3`: 1M; $1.25 / $0.20 / $2.50; >=200k $2.50 / $0.40 / $5.00.
  - `grok-4.20-0309-reasoning`, `grok-4.20-0309-non-reasoning`, `grok-4.20-multi-agent-0309`: 1M; $1.25 / $0.20 / $2.50 (>=200k $2.50 / $0.40 / $5.00).
  - `grok-build-0.1`: 256k; $1.00 / $0.20 / $2.00 (>=200k $2.00 / $0.40 / $4.00).
- Grok 4.7 knowledge cutoff May 2026; text and image input. Image input JPG/PNG up to 20MiB.
- Imagine: `grok-imagine-image` $0.02/image; `grok-imagine-image-2.0` $0.04; `grok-imagine-image-quality` $0.05; video `grok-imagine-video-1.5-lite` $0.020/sec, `grok-imagine-video` $0.050/sec, `grok-imagine-video-1.5` $0.080/sec.
- Voice: `grok-voice-3.0` $0.08/min; STT $0.10/hr REST, $0.20/hr streaming; TTS $15.00 per 1M chars.
- Aliases: `<model>` = latest stable, `<model>-latest`, `<model>-<date>` = fixed.
- Source: https://docs.x.ai/developers/pricing — tool calls: Web Search $5/1k calls; X Search $5/1k posts, $10/1k profiles; Code Execution $5/1k; Collections Search $2.50/1k. Priority Processing (`service_tier: "priority"`) bills 2x, only when the response confirms the priority tier.

## Prompt caching
Source: https://docs.x.ai/developers/advanced-api-usage/prompt-caching
- Automatic prefix caching; cached tokens billed lower (rates in table above). Set `x-grok-conv-id` header or `prompt_cache_key` to improve hits.

## Batch API
Source: https://docs.x.ai/developers/advanced-api-usage/batch-api
- 20% off standard rates, all token types, for grok-4.7, 4.6, 4.5, 4.3 and the 4.20 variants only (pricing page); other models no discount. Image/video batches at standard rates.
- Unlimited batches (create rate 2/sec); over 100,000 requests/batch may be throttled; request payload up to 25 MB; JSONL upload up to 200 MB and 50,000 requests. Batch requests do not count toward rate limits. Most finish within 24h (best effort).
- Endpoints: `POST /v1/batches`, `/v1/batches/{id}/requests`, `GET .../results`, `:cancel`, `POST /v1/files`. Inputs: `/v1/chat/completions`, `/v1/responses`, image/video endpoints.

## Rate limits and tiers
Source: https://docs.x.ai/developers/rate-limits
- Per model per team: requests per second and tokens per minute (TPM counts prompt, completion, reasoning, cached tokens). 429 on excess.
- Tiers by cumulative spend since 2026-01-01: Tier 0 $0, Tier 1 $50, Tier 2 $250, Tier 3 $1,000, Tier 4 $5,000, Enterprise on request. Never downgrade.
- `grok-4.7`: RPS 150 (Tier 0) to 500 (Tier 4); TPM 50M (Tier 0) to 100M (Tier 4).

## Tool calling, structured output
Sources: https://docs.x.ai/developers/tools/function-calling ; https://docs.x.ai/developers/model-capabilities/text/structured-outputs
- Function calling: `tool_choice` auto/required/none/named; parallel calls on by default (`parallel_tool_calls: false` to disable); up to 350 tools; built-in server-side tools (web search, X search) can mix with custom.
- Structured outputs: `response_format` `json_schema` / `json_object` / `text`; tool arguments always strictly schema-conformant. Limits guaranteed: strings 2,048 chars, arrays 256 items, objects 64 properties.

## Reasoning modes
Source: https://docs.x.ai/developers/model-capabilities/text/reasoning
- `reasoning_effort` on grok-4.7/4.6/4.5: low, medium, high (default), xhigh (4.6+; treated as high on 4.5). Reasoning cannot be turned off. `grok-4.20-multi-agent`: effort sets agent count (4 or 16). `stop`, `presence_penalty`, `frequency_penalty` error on reasoning models. `grok-4.7` always returns encrypted reasoning on Responses API.

## Endpoints and compatibility
Sources: https://docs.x.ai/developers/tools/function-calling ; https://docs.x.ai/developers/rest-api-reference/inference/legacy
- Base URL `https://api.x.ai/v1`; OpenAI SDK works (Responses API shown).
- Anthropic SDK compatibility (`/v1/messages`) is marked fully deprecated in the legacy reference (from a search snippet; page not read in full) [UNVERIFIED]. Marketing pages (x.ai/api) still say both SDKs are compatible.

## Changelog and deprecations (2026)
Source: https://docs.x.ai/developers/release-notes
- Oct: `grok-voice-3.0` live (`grok-voice-latest`); `grok-voice-2.0` deprecated; `grok-voice-transcribe-1.0` end of life 2026-10-02 (routes to `grok-voice-transcribe-2.0`).
- Sep: Grok 4.7 released (500k, low/medium/high/xhigh); "4.7 Fast" (2x rates) only in Cursor and Grok Build, not public API; `safety_identifier` field; `grok-imagine-image-quality` retires 2026-11-02 (moves to `grok-imagine-image-2.0` quality low).
- Aug: Grok 4.6; Jul: Grok 4.5, grok-imagine-video-1.5; Jun: Priority Processing, Files public URLs; May: Context Compaction API, WebSocket Responses mode, `grok-build-0.1`; Apr: cost tracking `cost_in_usd_ticks` in usage; Mar: Grok 4.20 live, Batch expansion; Jan: Batch API released.

## For Nexus Mission Control
- Cost law: Grok waits for a subscription plan; no API spend until then. Tier 0 needs $0 but needs prepaid credits to call, so keep it unwired in Mission Control (show as "waiting").
- If ever enabled, `grok-4.3` ($1.25 / $2.50) is the cheapest 1M-context text model; use `x-grok-conv-id` caching and batch (20% off) for non-urgent jobs, and avoid search tools ($5/1k calls) by default.
- Watch dates: `grok-imagine-image-quality` retires 2026-11-02; `grok-voice-2.0` deprecated; Anthropic-SDK compatibility reported deprecated, so do not build on `/v1/messages`.
