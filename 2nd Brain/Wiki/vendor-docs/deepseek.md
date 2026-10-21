---
type: wiki
name: DeepSeek — developer docs digest
description: DeepSeek developer docs models and pricing, model IDs, context, caching, batch, rate limits, changelog
updated: 2026-10-22
source: official docs fetched 2026-10-22
---

# DeepSeek — developer docs digest

All facts fetched 2026-10-22 from api-docs.deepseek.com. The pricing page says prices may change.

## Current models, context, pricing
Source: https://api-docs.deepseek.com/quick_start/pricing
- `deepseek-flash` = DeepSeek-V4.1-Flash-1017; `deepseek-v4-pro` = DeepSeek-V4-Pro-0813. Both: non-thinking and thinking (thinking is default), 1M context, max output 384K.
- Vision: `deepseek-flash` yes, `deepseek-v4-pro` not supported. JSON output, tool calls, Responses API and Anthropic API on both. Chat prefix completion (beta) on both; FIM (beta) non-thinking only.
- Per 1M tokens, cache hit / cache miss / output, off-peak: flash $0.003 / $0.15 / $0.6; v4-pro $0.022 / $0.66 / $1.98.
- Per 1M tokens, peak (exactly 2x off-peak): flash $0.006 / $0.3 / $1.2; v4-pro $0.044 / $1.32 / $3.96.
- Peak hours: 01:00-04:00 and 06:00-10:00 UTC, Mon-Fri, excluding Chinese public holidays; all else is off-peak. No other discounts listed.
- Granted balance is spent before topped-up balance.
- Search and Fetch: $0.75 per 1,000 successful requests each; free via DeepSeek Harness, Claude Code or Codex; per-request billing starts 00:00 Beijing time 2026-11-01.

## Context caching
Source: https://api-docs.deepseek.com/guides/kv_cache
- Disk-based prefix cache, on by default for all users, no code change. Best-effort, builds in seconds, unused entries cleared in hours to days. Minimum prefix size not stated on the page.
- Response `usage` reports `prompt_cache_hit_tokens` and `prompt_cache_miss_tokens`. Prices are on the pricing page (above).

## Batch API
Source: https://api-docs.deepseek.com/
- The docs home page does not mention a batch API. None found in the pages read: treat as not offered [UNVERIFIED beyond that scope].

## Rate limits
Source: https://api-docs.deepseek.com/quick_start/rate_limit
- Concurrency limits, per account (not per key): `deepseek-flash` 2500, `deepseek-v4-pro` 500. Over limit returns HTTP 429.
- No tiers; higher concurrency by capacity-expansion request, no extra cost. Optional per-`user_id` limits for accounts with raised quota.

## Tool calling, JSON output
Sources: https://api-docs.deepseek.com/guides/json_mode ; https://api-docs.deepseek.com/guides/anthropic_api
- Tool calls supported on both models (pricing page). The function-calling guide fetched did not describe strict mode [UNVERIFIED: strict-mode support not confirmed].
- JSON output: `response_format={'type': 'json_object'}`, the prompt must contain the word "json" with an example, set sufficient `max_tokens`; empty content can occasionally occur. No JSON-schema mode documented on that page.
- Anthropic-format `tools` take `name`, `description`, `input_schema`; `tool_choice` accepts `none`, `auto`, `any`, `tool`.

## Reasoning modes
Source: https://api-docs.deepseek.com/guides/thinking_mode
- Thinking on by default at effort `high`. OpenAI format: `{"thinking": {"type": "enabled" | "disabled"}}` (via `extra_body` in the OpenAI SDK); effort via `reasoning_effort` = `low`, `high`, `max`. Anthropic format: `output_config.effort`; `reasoning.effort` `none` disables.
- Mapping: minimal/low to low; medium/high/xhigh to high; max/ultra to max.
- `temperature`, `presence_penalty`, `frequency_penalty` accepted but ignored in thinking mode.
- Chain of thought returned in `reasoning_content`. With `tools`, you must pass back `reasoning_content` from all prior turns or you get a 400.

## OpenAI / Anthropic compatible endpoints
Sources: https://api-docs.deepseek.com/guides/anthropic_api ; https://api-docs.deepseek.com/guides/function_calling
- OpenAI base URL `https://api.deepseek.com`; Anthropic base URL `https://api.deepseek.com/anthropic`. Responses API also supported.
- Anthropic endpoint model mapping: `claude-opus*` to `deepseek-v4-pro`; `claude-haiku*`, `claude-sonnet*` and other `claude*` to `deepseek-flash`; non-`claude` names return 400.
- Ignored there: `top_k`, `container`, `mcp_servers`, `service_tier`, `anthropic-version`, `cache_control`; `budget_tokens` ignored. Documents, `redacted_thinking`, code-execution and MCP blocks unsupported.

## Deprecations and changelog (2026)
Source: https://api-docs.deepseek.com/updates
- 2026-10-17: `deepseek-flash` upgraded to V4.1-Flash-1017, calling method and price unchanged; in-house search API opened.
- 2026-09-10: V4.1-Flash released (native multimodal vision); V4 Flash and V4 Flash Vision Exp retired. `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` still accepted, routed to V4.1 Flash at Flash price. V4 Pro API continues after 2026-09-14, billing unchanged. API prices reduced.
- 2026-08-21: V4-Flash-Vision-Exp (experimental). 2026-08-13: V4-Pro GA, Responses API, low/high/max effort; peak/off-peak pricing from 2026-08-16 16:00 UTC. 2026-07-31: V4-Flash public beta.
- 2026-04-24: V4 launch (Pro and Flash). `deepseek-chat` and `deepseek-reasoner` were slated to stop on 2026-07-24; the page does not confirm the shutdown took effect [UNVERIFIED].

## For Nexus Mission Control
- Cost law: DeepSeek sits on a $5 prepaid account. `deepseek-flash` off-peak ($0.15 miss / $0.6 out per 1M) is the only model worth routing to; schedule bulk work in off-peak UTC windows and read `prompt_cache_hit_tokens` to track savings.
- Hard stops: no batch API and no tiers; concurrency caps (2500 flash / 500 pro) are the only throttle. Budget guard must be ours, since the prepaid balance is the real limit. Never default to `deepseek-v4-pro` (about 4x flash cost).
- Retired names (`deepseek-v4-flash`, `deepseek-chat`, `deepseek-reasoner`) may silently reroute; pin `deepseek-flash` and re-check pricing before each budget cycle.
