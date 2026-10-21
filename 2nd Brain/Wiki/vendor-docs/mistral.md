---
type: wiki
name: Mistral — developer docs digest
description: Mistral developer docs models and pricing, model IDs, context, caching, batch, rate limits, changelog
updated: 2026-10-22
source: official docs fetched 2026-10-22
---

# Mistral — developer docs digest

All facts fetched 2026-10-22 from docs.mistral.ai. The mistral.ai/pricing page only gave Mistral Large ($0.5/$1.5), which conflicts with the docs pricing page; the docs page is used below.

## Current models, IDs, context
Sources: https://docs.mistral.ai/getting-started/models/models_overview/ ; https://docs.mistral.ai/models/mistral-large-4-0.md ; https://docs.mistral.ai/models/mistral-medium-3-5-26-04
- Mistral Large 4 (v26.10, open-weight multimodal MoE): IDs `mistral-large-4`, `mistral-large-4-0`; 1M context; text and image in; reasoning, function calling, structured outputs, batching.
- Mistral Medium 3.5 (v26.04, GA 2026-04-28, open weights, modified MIT): `mistral-medium-3-5`, alias `mistral-medium-latest`; 256k context.
- Mistral Small 4 (v26.03): `mistral-small-2603`, alias `mistral-small-latest`; 256k context; instruct, reasoning, coding in one model.
- Others: Mistral Large 3 (v25.12), Ministral 3 14B/8B/3B (`ministral-14b-latest` etc.), Codestral (`codestral-latest`), Z.ai GLM 5.3 (`zai-glm-5-3`, 1M context), OCR 4.1 (`mistral-ocr-4-1`), Voxtral family, Mistral Moderation 2 (`mistral-moderation-2603`, 128k). The overview page lists display names; exact IDs only where stated above [other IDs UNVERIFIED].

## Pricing per 1M tokens (input / cached input / output)
Source: https://docs.mistral.ai/inference/pricing
- Large 4 $1.36 / $0.14 / $4.18; Large 3 $0.5 / $0.05 / $1.5; Medium 3.5 $1.5 / $0.15 / $7.5; Small 4 $0.15 / $0.015 / $0.6.
- Ministral 3 14B $0.2 / $0.02 / $0.2; 8B $0.15 / $0.015 / $0.15; 3B $0.1 / $0.01 / $0.1; GLM 5.3 $1.4 / $0.14 / $4.4; Codestral $0.3 / $0.03 / $0.9.
- OCR 4.1 $4 per 1000 pages; Moderation 2 free. Standard, Batch and Priority tabs exist but batch values were not visible [UNVERIFIED].
- Changelog (2026-10-06) says Large 4 had 50% launch pricing for 2 weeks; the model card fetched today showed no sale price, so the promo has likely ended [UNVERIFIED].

## Prompt caching
Source: https://docs.mistral.ai/api/
- Optional `prompt_cache_key` on chat completions; reuse it for shared prefixes. Cached tokens billed at 10% of standard input price (matches the cached column above).

## Batch API
Source: https://docs.mistral.ai/capabilities/batch/
- 50% discount on standard price. JSONL file batches up to 1 million requests; inline batching (under 10,000 requests, no file upload, introduced 2026-01-19). One model per batch. Endpoints: embeddings, chat, FIM, moderations, OCR, classifications, conversations, audio transcriptions.

## Rate limits
Source: https://docs.mistral.ai/admin/workspaces/usage-limits
- Per workspace, shared by all keys: RPS (described as concurrency), tokens per minute, tokens per month. Values shown in Admin Panel > API > Limits (not published in docs). Optional monthly spend cap per workspace; at cap access is suspended until next month or raised. Priority Tier is enterprise-only (search snippet, docs.mistral.ai/inference/priority-tier).

## Tool calling, structured output, reasoning
Sources: https://docs.mistral.ai/capabilities/function_calling/ ; https://docs.mistral.ai/capabilities/structured_output/ ; https://docs.mistral.ai/capabilities/reasoning/
- `tool_choice`: auto (default), any, none; `parallel_tool_calls` default true.
- Structured output: custom schema (recommended) or JSON mode (must instruct JSON in prompt).
- Reasoning via `reasoning_effort`: `none` or `high` on Small (`mistral-small-latest`), Medium 3.5, Large 4; GLM 5.3 takes low/high/max. With reasoning, content is a list of thinking and text chunks; replay full assistant message in multi-turn. Magistral deprecated.

## Endpoints
Source: https://docs.mistral.ai/api/
- Base `https://api.mistral.ai`, chat at `/v1/chat/completions`. The page does not mention OpenAI or Anthropic compatibility [UNVERIFIED]. `https://mistral.ai/pricing` and `/getting-started/models/deprecated/` returned thin or 404 results.

## Deprecations and changelog (2026)
Source: https://docs.mistral.ai/getting-started/changelog/
- Retirement table (models overview): `zai-glm-5-2` retires 2026-10-31 (use GLM 5.3); `mistral-ocr-4-0` and `labs-leanstral-1-5` retired 2026-09-30; `mistral-medium-2508`, `mistral-medium-2505` retired 2026-08-31 (use Medium 3.5); `mistral-small-2506` and `devstral-2512` retired 2026-07-31.
- 2026-10-06 Large 4 public preview; 09-28 GLM 5.3 GA; 08-31 OCR 4.1 GA; 05-28 Vibe launched; 04-28 Medium 3.5; 03-16 Small 4; 03-23 Voxtral TTS; 02-04 Voxtral Transcribe 2; 01-27 Devstral 2.0 paid; 01-19 inline batching.

## For Nexus Mission Control
- Cost law: Mistral is unused today; keep it off the routing table. No free API tier is documented on the pages read, so any trial needs a founder decision first [UNVERIFIED free tier].
- If a cheap lane is ever needed: Mistral Small 4 ($0.15 / $0.6) or Ministral 3B ($0.1 / $0.1), batch at 50% off. Open-weight Medium 3.5 / Large 4 could be self-hosted instead of paid.
- Watch: `zai-glm-5-2` retires 2026-10-31; workspace RPS/TPM limits are visible only in the console, so check before any load.
