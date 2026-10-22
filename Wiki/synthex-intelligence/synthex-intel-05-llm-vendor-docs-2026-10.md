---
title: "LLM vendor developer docs, October 2026"
type: wiki
updated: 2026-10-22
tags: [synthex-intelligence, llm, models, deprecations, routing]
evidence: web research 22/10/2026 by a research agent; links are the evidence, agent prose is a lead until a link is opened
---

# LLM vendor developer docs, October 2026

> Part of [[synthex-intel-00-hub|Synthex intelligence]]. Synthex is Unite Group's internal AI marketing agency, not a SaaS; nothing here is launch, pricing or customer framing for Synthex.

> **Checked by the coordinator on 22/10/2026 (opened the pages directly):**
> - OpenAI's [deprecations page](https://developers.openai.com/api/docs/deprecations) lists Sora 2 and the Videos API shut down on 24/09/2026 with no replacement; `gpt-image-1`, `o1`, `o3-mini` and `o4-mini` shut down on 23/10/2026; Agent Builder, reusable prompts and Evals on 30/11/2026; `dall-e-2`/`dall-e-3` were shut down on 12/05/2026.
> - Anthropic's [versions page](https://platform.claude.com/docs/en/api/versioning) confirms that API version `2026-10-21` removes `temperature`, `top_p` and `top_k` (400 error on every model). This applies only to requests sent with that version header. Synthex's raw calls send `anthropic-version: 2023-06-01` (6 call sites) and use `@anthropic-ai/sdk` ^0.92.0, so nothing breaks today; the risk is an SDK upgrade or header change, which must drop those parameters first.
> - Anthropic's [model deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations) lists `claude-haiku-4-5-20251001` as **Active** with tentative retirement "not sooner than October 15, 2026". It has not been retired; any line below saying otherwise is corrected by this note. `claude-sonnet-4-5-20250929` retires 30/11/2026; `claude-3-opus`, `claude-3-haiku` and `claude-3-sonnet` are retired and requests to them fail. The same page says earlier API versions already reject a non-default `temperature` on Claude 4.7 and later models. Synthex's Anthropic provider already omits sampling for Claude 5.x and Opus 4.6+ (`lib/ai/providers/anthropic-provider.ts:27-30`); its other call sites that set `temperature` were not checked.
> - Everything else on this page is the research agent's reading of fetched vendor pages: treat it as a lead until the linked page is opened.

**Purpose:** record what each model vendor's own developer documentation says today, so Synthex (Unite-Group's internal AI marketing agency) skills and agents stop using retired models, removed parameters and shut-down APIs.

**Rules used:** every model ID, price, limit and date below comes from a page fetched on 22/10/2026, with its URL beside it. Where a fetched page did not state something, the cell says "not stated". All prices are **USD per million tokens (MTok)** unless marked otherwise, and they are for our own cost planning. Dates are dd/mm/yyyy.

---

## 1. Anthropic (Claude)

Sources: [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview) · [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [Deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [Release notes](https://platform.claude.com/docs/en/release-notes/overview) · [API 2026-10-21 migration](https://platform.claude.com/docs/en/api/migration-2026-10-21) · [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview)

### Current models

| Model | API ID | Released | Context / max output | Input / output | Cache read | Notes |
|---|---|---|---|---|---|---|
| Claude Fable 5.1 | `claude-fable-5-1` | 01/09/2026 | 1M / 128K | $10 / $50 | $0.25 | For demanding reasoning and long-horizon agentic work. `tool_choice` `any`/`tool` not supported |
| Claude Opus 5.5 | `claude-opus-5-5` | 22/09/2026 | 1M / 128K | $4 / $20 | $0.20 | The overview says to start here for most workloads. Thinking is always on and cannot be disabled |
| Claude Sonnet 5.5 | `claude-sonnet-5-5` | 28/09/2026 | 1M / 128K | $2 / $10 | $0.10 | Described as "best combination of speed and intelligence" |
| Claude Haiku 5.5 | `claude-haiku-5-5` | 07/10/2026 | 1M / 128K | $0.10 / $0.50 (prompts ≤100K); $0.50 / $2.50 (>100K) | $0.01 / $0.05 | For high-volume classification, extraction and routing |

- **Modalities:** all current models take text and image input and produce text. They all support tool use and vision. The overview lists no audio, image or video generation.
- **Legacy but still available:** Fable 5, Opus 5, Opus 4.8, 4.7, 4.6 and 4.5, Sonnet 5, Sonnet 4.6 and Haiku 4.5.
- **Batch API:** 50% off input and output. For example, Haiku 5.5 batch is $0.05 / $0.25. Batch and caching discounts stack.
- **Cache writes:** 5-minute writes cost 1.25× base input and 1-hour writes cost 2× (for Opus 5.5, $5 and $8). Cache reads cost 5% of base input on Opus 5.5 and Sonnet 5.5, and 2.5% on Fable 5.1.
- **Long context:** for 4.6-and-later models other than Haiku 5.5, the full 1M window is billed at standard rates.
- **Batch output:** up to 300K output tokens with the `output-300k-2026-03-24` beta header.
- **US-only inference:** `inference_geo: "us"` multiplies prices by 1.1.
- **Server tools:** web search costs $10 per 1,000 searches. Code execution is free when used together with `web_search_20260209` or `web_fetch_20260209`.

### Agent and tool features (all from the release notes)

- **Skills API:** out of beta on 19/08/2026; the `skills-2025-10-02` header is no longer needed.
- **Files API:** out of beta on 19/08/2026.
- **Computer use:** `computer_toolset_20260801` became generally available (GA) on 19/08/2026. The older `computer_20251124` returns a 400 error on some models.
- **Browser use:** `browser_toolset_20260801` launched on 19/08/2026.
- **Memory tool:** no longer needs a beta header.
- **Other headers dropped:** code execution, web fetch and tool search also no longer need beta headers (17/02/2026).
- **Structured outputs:** GA on 29/01/2026. `output_format` moved to `output_config.format`.
- **MCP connector:** MCP toolsets in inline tools use the beta header `mcp-client-2026-09-15` (22/09/2026). MCP tunnels are managed at `/v1/tunnels`.
- **Managed Agents:** public beta from 08/04/2026. Multi-agent orchestration was added on 06/05/2026, session budgets on 07/08/2026 and dynamic workflows (`multiagent_20261001`) on 09/10/2026.
- **Agent SDK:** "Claude Code as a library" for Python and TypeScript. It includes built-in tools, hooks, subagents, MCP, sessions, skills and plugins. A migration guide covers moving from the old Claude Code SDK package names.

### Breaking changes in API version `2026-10-21` (released 21/10/2026)

New major SDK versions ship with it, for example Python 2.0.0 and TypeScript 1.0.0.

- `temperature`, `top_p` and `top_k` are **removed** and return a 400 error.
- Document blocks in assistant messages and citations in user messages now return errors.
- Text Completions is removed from the SDKs.
- API keys are sent as `Authorization: Bearer`.
- `betas` is removed from the non-beta Models methods.

### Deprecations and retirements in 2026

| Model | Status | Retirement |
|---|---|---|
| `claude-sonnet-4-5-20250929` | Deprecated 30/09/2026 | **30/11/2026**. Replacement: `claude-sonnet-5-5` |
| `claude-opus-4-1-20250805` | Retired | 05/08/2026 |
| `claude-opus-4-20250514`, `claude-sonnet-4-20250514` | Retired | 15/06/2026 |
| `claude-3-haiku-20240307` | Retired | 20/04/2026 |
| `claude-3-5-haiku-20241022`, `claude-3-7-sonnet-20250219` | Retired | 19/02/2026 |
| `claude-3-opus-20240229` | Retired | 05/01/2026 |
| `claude-mythos-preview` | Deprecated 09/06/2026 | To be announced |
| `claude-haiku-4-5-20251001` | Still listed Active | Its retirement date ("not sooner than 15/10/2026") **has already passed**, so treat it as at risk now |
| `claude-opus-4-5-20251101` | Active | Not sooner than 24/11/2026, so at risk soon |

---

## 2. OpenAI

Sources: [Models](https://developers.openai.com/api/docs/models) · [Pricing](https://developers.openai.com/api/docs/pricing) · [Deprecations](https://developers.openai.com/api/docs/deprecations) · [Changelog](https://developers.openai.com/api/docs/changelog) · [Tools guide](https://developers.openai.com/api/docs/guides/tools) · [Video generation](https://developers.openai.com/api/docs/guides/video-generation)

Note: `platform.openai.com/docs` now redirects to `developers.openai.com/api/docs`.

### Current models

| Model | API ID | Released | Context / max output | Input / cached / output | Notes |
|---|---|---|---|---|---|
| GPT-6 Astra | `gpt-6-astra` | 03/09/2026 | 1.05M / 128K | $10 / $1.00 / $50 | Most capable. No custom `temperature`/`top_p`, no `logprobs`, no `none` reasoning effort |
| GPT-6.1 Sol | `gpt-6.1-sol` | 29/09/2026 | 1.05M / 128K | $2 / $0.10 / $10 | Near-Astra performance at lower cost. Multi-agent support in beta |
| GPT-6 Sol | `gpt-6-sol` | 22/09/2026 | not stated | $2 / $0.20 / $10 | Superseded by 6.1 Sol |
| GPT-6 Luna | `gpt-6-luna` | 22/09/2026 | 1.05M / 128K | $0.10 / $0.01 / $0.50 | "Most efficient… focused, high-volume". Supports `none` reasoning effort |
| GPT Image 2.5 Sunburst | `gpt-image-2.5-sunburst` | 08/09/2026 | n/a | Text in $5; image in $8; image out $30 | Most capable image generation and editing |
| GPT Image 2.5 Flare | `gpt-image-2.5-flare` | 08/09/2026 | n/a | Same token rates | Fast everyday image generation |
| GPT-Live 1 | `gpt-live-1` | GA 10/09/2026 | n/a | $0.05 per minute | Voice conversation |
| GPT-Realtime-2.1 and mini | `gpt-realtime-2.1`, `gpt-realtime-2.1-mini` | 06/07/2026 | n/a | Audio $32 / $64 (mini $10 / $20) | Realtime reasoning with tools |

- **Modalities:** the three GPT-6 models take text and image input and produce text. They support function calling, web search, file search and computer use. Image generation is done through GPT Image.
- **Video:** there is **no video generation API**. The Videos API and Sora 2 (`sora-2`, `sora-2-pro`) were shut down on 24/09/2026, and the docs name no replacement.
- **Discounts:** Batch is about 50% off, and Flex is priced the same as Batch. Prompts over 272K input tokens cost more (Astra: $20 / $75).
- **Tool prices:** web search $10 per 1,000 calls; file search $2.50 per 1,000 calls plus $0.10 per GB per day of storage.
- **Built-in tools in the Responses API:**
  - web search, file search, remote MCP (connectors), computer use, shell, Skills, image generation, tool search (`gpt-5.4`+) and programmatic tool calling;
  - the tools guide does not mention code interpreter or memory.
- **Agents:**
  - The Agents SDK (Python, and TypeScript from 06/05/2026) supports sandboxed runs and memory control.
  - The **Agents API** has been in public beta since 10/09/2026, with computer use added on 29/09/2026.
  - "AgentKit" did not appear on any page fetched. **Agent Builder** is deprecated, with shutdown on 30/11/2026; the replacement is the Agents SDK. ChatKit remains.

### Deprecations announced or taking effect in 2026

| Item | Shutdown | Replacement |
|---|---|---|
| **Assistants API** | 26/08/2026 (already shut down) | Responses API plus Conversations API |
| Realtime API beta (`OpenAI-Beta: realtime=v1`) | 12/05/2026 | Realtime GA |
| DALL·E 2 and 3 | 12/05/2026 | GPT Image |
| `gpt-image-1` (and legacy `gpt-3.5-turbo`, `gpt-4`, `gpt-4-turbo`, `o1`, `o3-mini`, `o4-mini`) | 23/10/2026 (**tomorrow**) | `gpt-5.6-*` models; `gpt-image-2.5` |
| `gpt-image-1-mini`, `gpt-image-1.5`, `chatgpt-image-latest` | 01/12/2026 | `gpt-image-2.5-sunburst` or `-flare` |
| Sora 2 and the Videos API | 24/09/2026 | None |
| `gpt-5` (2025-08-07), `gpt-5-pro`, `o3`, `o3-pro` snapshots | 11/12/2026 | `gpt-5.6-sol`, `-terra` or `-luna` |
| Reusable Prompts (`v1/prompts`), Evals platform, Agent Builder | 30/11/2026 | Prompts move into code; Evals moves to Promptfoo; Agent Builder moves to the Agents SDK |
| GPT-4o, GPT-4o mini, GPT-4.1 and 4.1 mini snapshots | 14/01/2027 | `gpt-6-luna` |
| `gpt-5.1`, `gpt-5.3-codex`, `gpt-5.4-nano` | 01/04/2027 | `gpt-6-sol` or `gpt-6-luna` |
| `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts` | 06/01/2027 | `gpt-realtime-2.1-mini` |
| `whisper-1`, `gpt-4o-transcribe` and `/v1/audio/translations` | 26/02/2027 | `gpt-transcribe` or `gpt-live-transcribe` |

---

## 3. Google (Gemini API)

Sources: [Models](https://ai.google.dev/gemini-api/docs/models) · [Gemini 4 Argon](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon) · [Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) · [Pricing](https://ai.google.dev/gemini-api/docs/pricing) · [Deprecations](https://ai.google.dev/gemini-api/docs/deprecations) · [Changelog](https://ai.google.dev/gemini-api/docs/changelog) · [Video](https://ai.google.dev/gemini-api/docs/video) · [ADK](https://adk.dev/)

### Current models

| Model | API ID | GA date | Context / max output | Input / output | Cache | Notes |
|---|---|---|---|---|---|---|
| Gemini 4 Argon | `gemini-4-argon` | 13/10/2026 | 1,048,576 / 65,536 (up to 1M with long decode) | $2 / $10 (**rises to $4 / $20 on 01/12/2026**) | $0.10 (implicit caching only) | Flagship reasoning model. Input: text, image, video, audio, PDF. Output: text |
| Gemini 3.8 Flash | `gemini-3.8-flash` | 02/09/2026 | 1,048,576 / 65,536 | $0.75 / $3.75 (doubles in 2027) | $0.075 | For long-horizon coding and agents. Thinking level `minimal` returns an error |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` | 21/07/2026 | not stated (model page not fetched) | $0.30 / $2.50 | $0.03 | "Fastest, most cost-effective" |
| Gemini 3.1 Flash-Lite | `gemini-3.1-flash-lite` | released 07/05/2026 | not stated | $0.25 / $1.50 | $0.025 | Shutdown 07/05/2027 |
| Gemini 3.1 Pro (preview) | `gemini-3.1-pro-preview` | n/a | not stated | $2 / $12 (≤200K) | $0.20 | Preview only |
| Nano Banana 2.1 | `gemini-nano-banana-2.1` | 06/10/2026 | n/a | $1.50 in; about $0.034 per 1K image | n/a | Image generation and editing |
| Nano Banana Pro | `gemini-3-pro-image` | stable | n/a | $2 in; about $0.134 per 1K/2K image, $0.24 per 4K image | n/a | 4K images and precise text rendering |
| Nano Banana 2 Lite | `gemini-3.1-flash-lite-image` | stable | n/a | about $0.034 per image | n/a | Low-cost image model |
| Gemini Omni Flash | `gemini-omni-1.1-flash` | 27/08/2026 | n/a | $1.50 in; $17.50 per MTok video output | n/a | **The only video-generation model in the Gemini API.** Generates, edits and extends video |
| Gemini 3.8 Live | `gemini-3.8-live` | 15/09/2026 | n/a | Audio $3 in / $12 out | n/a | Live API voice |

- **Agent features on Argon and 3.8 Flash:** function calling, code execution, Google Search grounding, Google Maps grounding, URL context, file search, structured outputs and computer use (preview).
- **Not available on Argon or 3.8 Flash:** image and audio output, and the Live API. These use separate models.
- **Discounts:** Batch is about 50% off. Flex and Priority inference tiers also exist.
- **Search grounding:** $14 per 1,000 requests after 5,000 free per month (Gemini 3 and newer).
- **MCP:** server integration added to the Deep Research agent on 21/04/2026.
- **ADK:** Python, TypeScript, Go, Java and Kotlin. ADK TypeScript 2.0 is GA with graph workflows. ADK supports MCP tools and A2A, and deploys to Agent Runtime, Cloud Run or GKE.

### Shutdowns in 2026

| Model | Shutdown | Replacement |
|---|---|---|
| Veo 3.1 previews (`veo-3.1-generate-preview`, `-fast-`, `-lite-`) and `gemini-omni-flash-preview` | **22/10/2026 (today)** | `gemini-omni-1.1-flash` |
| `veo-2.0-*`, `veo-3.0-*` | 30/06/2026 | Same as above |
| All `imagen-4.0-*` models | 17/08/2026 (preview IDs 17/02/2026) | `gemini-nano-banana-2.1` |
| `gemini-2.0-flash`, `-lite` | 01/06/2026 | `gemini-3.6-flash` or `gemini-3.1-flash-lite` |
| `gemini-3-pro-preview` | 09/03/2026 | `gemini-3.1-pro-preview` |
| `gemini-2.5-computer-use-preview-10-2025` | 28/07/2026 | `gemini-3.8-flash` |
| `gemini-3.1-flash-image-preview`, `gemini-3-pro-image-preview` | 25/06/2026 | `gemini-nano-banana-2.1`, `gemini-3-pro-image` |
| `gemini-3.1-flash-live-preview`, 2.5 native-audio and all TTS previews | 17/11/2026 | `gemini-3.8-live`, `gemini-3.8-flash-tts` |
| `deep-research-pro-preview-12-2025` | 23/10/2026 | `deep-research-preview-04-2026` |
| `text-embedding-004` | 14/01/2026 | `gemini-embedding-2` |
| `gemini-3.5-flash`, `gemini-3.7-flash` | Deprecated 08/10/2026; requests are now routed to 3.6 Flash and 3.8 Flash | Name the replacement explicitly |
| Gemini 2.5 Pro, Flash and Flash-Lite | Limited access "until further notice" | 3.5 Flash-Lite or 3.8 Flash for new work |

- **Interactions API schema change:** `outputs` became `steps`, and the legacy schema was removed on 08/06/2026.

---

## 4. DeepSeek

Sources: [Models and pricing](https://api-docs.deepseek.com/quick_start/pricing) · [Context caching](https://api-docs.deepseek.com/guides/kv_cache) · [News](https://api-docs.deepseek.com/news/news)

| API name | Serves | Context / max output | Input (cache hit / miss) peak | Output peak | Notes |
|---|---|---|---|---|---|
| `deepseek-flash` | DeepSeek-V4.1-Flash-1017 | 1M / 384K | $0.006 / $0.30 | $1.20 | Supports vision. 2,500 concurrency |
| `deepseek-v4-pro` | DeepSeek-V4-Pro-0813 | 1M / 384K | $0.044 / $1.32 | $3.96 | No vision. 500 concurrency |

- **Off-peak pricing:** half the peak rate. Peak hours are 01:00–04:00 and 06:00–10:00 UTC, Monday to Friday, which is roughly 11:00–14:00 and 16:00–20:00 AEST.
- **Features:** thinking mode is on by default. JSON output and tool calls are supported, along with OpenAI-format and **Anthropic-format** endpoints (`/anthropic`).
- **Search and Fetch:** $0.75 per 1,000 requests. Calls through Claude Code or Codex are free until 01/11/2026.
- **Caching:** automatic, best-effort, with no fixed TTL. Usage is reported in `prompt_cache_hit_tokens` and `prompt_cache_miss_tokens`.
- **Legacy names:** `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` are still accepted, but they now point to retired models served by V4.1-Flash.
- **Not on the fetched pages:** the status of `deepseek-chat` and `deepseek-reasoner`.
- **Release dates:** not stated. The `-0813` and `-1017` suffixes suggest dates, but that is inference from the version string only.

---

## 5. Other vendors (brief)

| Vendor | Current models seen (exact IDs) | Prices per MTok (in / out) | Notes and deprecations | Source |
|---|---|---|---|---|
| **xAI (Grok)** | `grok-4.7`, `grok-4.6`, `grok-4.5` (500K context); `grok-4.3`, `grok-4.20-0309-reasoning`/`-non-reasoning`/`multi-agent` (1M); `grok-build-0.1` (256K) | grok-4.7: $2 / $6 (doubles for prompts ≥200K); grok-4.3: $1.25 / $2.50 | Images: `grok-imagine-image-2.0` at $0.04 per image. Video: `grok-imagine-video-1.5` at $0.08 per second, `-1.5-lite` at $0.02 per second. Server tools for web and X search. `grok-voice-2.0` deprecated (no date). Release dates not stated | [docs.x.ai/docs/models](https://docs.x.ai/docs/models) |
| **Mistral** | Mistral Large 4 (v26.10, page dated 06/10/2026, 1M context; **exact API ID unconfirmed**, the page shows "mistral-large-4+1" and "mistral-large-4-0"); Medium 3.5; Small 4; Ministral 3 | Large 4: $1.36 / $4.18 (cached $0.14) | Retired in 2026: `mistral-large-2411`, `pixtral-large-2411` (31/05/2026); `mistral-small-2506`, `devstral-2512`, `magistral-*-2509`, `open-mistral-nemo-2407` (31/07/2026); `mistral-medium-2505`/`2508` (31/08/2026). `zai-glm-5-2` retires 31/10/2026 | [Models overview](https://docs.mistral.ai/getting-started/models/models_overview/), [Large 4](https://docs.mistral.ai/models/mistral-large-4) |
| **Alibaba Qwen** | `qwen3.8-max`, `qwen3.7-plus`, `qwen3.8-flash`, `qwen3.8-omni-flash`; image models `qwen-image-3.0-pro` and `wan2.7-image-pro`; video `wan3.0-video` | not stated (Singapore per-model pages not fetched) | No deprecations listed | [Model Studio models](https://www.alibabacloud.com/help/en/model-studio/models) |
| **Meta** | **Llama has been replaced by "Muse" on Meta's Model API**: `muse-spark-1.3` (recommended, 1M context, input text/image/video/audio/PDF, output text), `muse-wonder-1.0` (preview), `muse-image-1.0`. Open weights: Muse Spark Open, Muse Glimmer | not stated (pricing page not fetched) | `llama.developer.meta.com` now redirects to `dev.meta.ai`. "Contributor" variants are cheaper but allow Meta to train on your content, **so do not use them for client or brand data** | [dev.meta.ai/docs/models.md](https://dev.meta.ai/docs/models.md) |
| **MiniMax** | `MiniMax-M3`, `MiniMax-M3.1-Flash`; video `MiniMax-H3`/`-H3-Max`; image `image-01`; speech `speech-2.8-hd`/`-turbo` | M3: $0.30 / $1.20 (≤512K); M3.1-Flash: $0.15 / $0.60 | H3 video costs $0.08 per second at 768P. Hailuo 2.3/02 are legacy. Music APIs closed to new users from 20/08/2026 | [Pricing](https://platform.minimax.io/docs/guides/pricing) |
| **Moonshot Kimi** | `kimi-k3` (1M context, text and vision input, thinking always on, `reasoning_effort` low/high/max); K2.7 Code, K2.6 | not stated (pricing tables did not load) | 5-minute or 1-hour cache TTL. Web search "not recommended for production use for now". Domain moved to `platform.kimi.ai` | [K3 quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-quickstart) |
| **Zhipu / Z.ai GLM** | GLM-5.3, GLM-5.3-Flash, GLM-5.3-FlashX (display names; **API IDs not stated**); GLM-Image; CogVideoX-3 | GLM-5.3: $1.40 / $4.40; 5.3-Flash: $0.15 / $0.50 | GLM-Image $0.015 per image. CogVideoX-3 $0.20 per video. GLM-4.7-Flash is free | [Z.ai pricing](https://docs.z.ai/guides/overview/pricing) |

---

## 6. Model routing for marketing work

These choices go by each vendor's own description of the model and by the published price. **No benchmark or output-quality comparison was run**, so each choice is a starting hypothesis to test on real Synthex tasks before adoption.

| Task | Best fit | Cheapest adequate | One-line reason (source) |
|---|---|---|---|
| Strategy and briefs | `claude-opus-5-5` ($4 / $20) | `claude-sonnet-5-5` ($2 / $10) | The Anthropic overview says to start with Opus 5.5 for most workloads and calls Sonnet 5.5 the speed/intelligence balance; reserve Fable 5.1 for long-horizon work where Opus falls short ([overview](https://platform.claude.com/docs/en/about-claude/models/overview)) |
| Long-form copy | `claude-opus-5-5` | `gpt-6.1-sol` ($2 / $10) or `claude-sonnet-5-5` | Both have 1M context and 128K output. 6.1 Sol is described as "near-Astra performance… at lower cost" ([OpenAI models](https://developers.openai.com/api/docs/models)) |
| Short social copy | `claude-sonnet-5-5` | `claude-haiku-5-5` ($0.10 / $0.50) or `gpt-6-luna` (same price) | Both cheap models are described for high-volume work. Send drafts through batch (50% off) where turnaround allows ([Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)) |
| Brand-voice consistency | `claude-sonnet-5-5` with the brand guide in a cached prefix | `claude-haiku-5-5` as checker | Cached reads cost 5% of input on Sonnet 5.5 and Opus 5.5, and 1-hour cache writes are available. Skills became GA on 19/08/2026, so the voice guide can live in a Skill ([pricing](https://platform.claude.com/docs/en/about-claude/pricing), [release notes](https://platform.claude.com/docs/en/release-notes/overview)) |
| Image generation | `gemini-3-pro-image` (Nano Banana Pro) for text-in-image and 4K; `gpt-image-2.5-sunburst` for editing | `gemini-nano-banana-2.1` or `gemini-3.1-flash-lite-image` (about $0.034 per image); `grok-imagine-image` ($0.02) | The Gemini docs describe Nano Banana Pro as having "precise text rendering", and GPT Image 2.5 Sunburst as the most capable OpenAI image editor ([Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing), [OpenAI models](https://developers.openai.com/api/docs/models)) |
| Video generation | `gemini-omni-1.1-flash` (generate, edit, extend) | `grok-imagine-video-1.5-lite` ($0.02 per second) or `MiniMax-H3-Max` ($0.05 per second at 480P) | Sora is shut down and Veo previews end today, so Omni Flash is Google's only API path. **Prices are not directly comparable**: Google charges per video-output token ($17.50 per MTok), while xAI and MiniMax charge per second ([Gemini video](https://ai.google.dev/gemini-api/docs/video), [xAI](https://docs.x.ai/docs/models), [MiniMax](https://platform.minimax.io/docs/guides/pricing)) |
| Research with web search | `claude-opus-5-5` + `web_search_20260209` (code execution is then free); or `gemini-4-argon` with Search grounding | `gemini-3.8-flash` with grounding (5,000 free requests per month); DeepSeek Search ($0.75 per 1,000) | Search costs $10 per 1,000 at both Anthropic and OpenAI, versus $14 per 1,000 at Google after the free tier. **Argon's price doubles on 01/12/2026** ([Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing), [DeepSeek](https://api-docs.deepseek.com/quick_start/pricing)) |
| Cheap classification and tagging | `claude-haiku-5-5` (batch $0.05 / $0.25) | `deepseek-flash` off-peak ($0.15 / $0.60; cache hit $0.003) or `gpt-6-luna` with effort `none` | Haiku 5.5 is described for "classification, extraction, and routing". Haiku 5.5 prices rise above 100K-token prompts, so keep prompts short |
| Code for the harness | `claude-opus-5-5` via the Agent SDK | `claude-sonnet-5-5`; `gemini-3.8-flash` | Opus 5.5 is described for "long-running agentic coding". The Agent SDK provides Claude Code's tools, hooks and subagents. 3.8 Flash is described as "for long-horizon coding and agents" ([Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), [Gemini models](https://ai.google.dev/gemini-api/docs/models)) |

**Data caution:** do not send client or brand material to Meta "Contributor" models, which allow Meta to train on your content.

---

## 7. Staleness checklist

### Signs that a skill, prompt or config is stale

1. **Retired or at-risk Claude IDs:** `claude-3-*`, `claude-opus-4-20250514`, `claude-sonnet-4-20250514`, `claude-opus-4-1-20250805` (all retired). Also flag `claude-sonnet-4-5-20250929` (retires 30/11/2026), `claude-haiku-4-5-20251001` (its retirement date has passed) and `claude-opus-4-5-20251101` (not sooner than 24/11/2026).
2. **Sampling parameters on Claude:** `temperature`, `top_p` or `top_k` in Claude calls. They return 400 under API version `2026-10-21`, and on Claude 4.7+ under the older version whenever they are set to a non-default value.
3. **Old thinking settings:** `thinking: {type: "enabled", budget_tokens: …}`, or any attempt to disable thinking on Opus 5.5 or Fable 5.1. Manual budgets are deprecated on 4.6 and rejected on later models.
4. **Old field and tool names:** `output_format` (now `output_config.format`); `tool_choice: any/tool` on Fable 5.1; `computer_20251124`; leftover `skills-2025-10-02`, `files-api-2025-04-14` or `context-1m-2025-08-07` headers. These are harmless but are a sign the skill was not updated.
5. **Old Anthropic version and SDKs:** `anthropic-version: 2023-06-01`, the `x-api-key` assumption in proxies, pre-2.0 Python SDK or pre-1.0 TypeScript SDK, and Text Completions calls.
6. **Shut-down OpenAI surfaces:** any Assistants API use (`/v1/assistants`, threads and runs were shut down 26/08/2026); the `OpenAI-Beta: realtime=v1` header; `/v1/videos` or `sora-2*`; `dall-e-*`; and `gpt-image-1` (shuts down 23/10/2026).
7. **Dying OpenAI features:** use of `v1/prompts` reusable prompts, the Evals platform or Agent Builder, all of which shut down on 30/11/2026.
8. **Old OpenAI models:** `gpt-4o*`, `gpt-4.1*`, `o3`, `o4-mini`, `gpt-3.5*`, `gpt-4-turbo`, `whisper-1`, `tts-1`. Also custom `temperature` sent to `gpt-6-astra`, which does not support it.
9. **Retired or dying Google models:** `veo-*` (all Gemini API Veo is gone as of 22/10/2026), `imagen-*`, `gemini-2.0-*`, `gemini-3-pro-preview` and `*-preview` image IDs. Also Live and TTS previews, which shut down 17/11/2026.
10. **Silently rerouted Google IDs:** `gemini-3.5-flash` and `gemini-3.7-flash` are rerouted to a different model, so the output changes without any error.
11. **Old Gemini Interactions schema:** code that reads the `outputs` field instead of `steps`.
12. **DeepSeek legacy names:** `deepseek-v4-flash*` (served by a different model), plus any assumption of a 128K context or fixed cache TTL.
13. **Meta Llama references:** `llama-*` model IDs or `llama.developer.meta.com` URLs. Meta's API now serves Muse models.
14. **Retired Mistral IDs:** `mistral-large-2411`, `pixtral-large-2411`, `mistral-small-2506`, `mistral-medium-25xx`, `magistral-*-2509`, `open-mistral-nemo-2407`, `zai-glm-5-2`.
15. **Prices hard-coded in prompts or budgets:** Gemini 4 Argon doubles on 01/12/2026, Gemini Flash prices double in 2027, and Sonnet 5.5 cache-read pricing changed on 07/10/2026.
16. **Any model ID without a lookup:** prefer reading limits from Anthropic's Models API (`max_input_tokens`, `capabilities`) or `GET https://api.meta.ai/v1/models` rather than hard-coding them.

### Pages to re-check every week

- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/release-notes/overview
- https://developers.openai.com/api/docs/deprecations
- https://developers.openai.com/api/docs/changelog
- https://ai.google.dev/gemini-api/docs/deprecations
- https://ai.google.dev/gemini-api/docs/changelog
- https://api-docs.deepseek.com/news/news
- https://docs.mistral.ai/getting-started/models/models_overview/ (deprecated table)
- https://docs.x.ai/docs/models
- https://platform.minimax.io/docs/guides/pricing (legacy section)

### Pages to re-check every month

- Pricing pages for all vendors above
- https://dev.meta.ai/docs/models.md
- https://www.alibabacloud.com/help/en/model-studio/models
- https://docs.z.ai/guides/overview/pricing
- https://platform.kimi.ai/docs/pricing/chat

---

## What I could not verify / did not look at

**Gaps in what I read:**
- **Anthropic release notes:** I read only the first 100,000 of 130,585 characters, so some January 2026 entries were not read.
- **Claude API and SDK pages:** I did not open the per-feature pages for Skills, the MCP connector, prompt caching, batch, Files or computer use. Those facts come from the release notes and pricing page.
- **OpenAI:**
  - the models page gave no release dates; the dates in this report come from the changelog;
  - context and output limits for `gpt-6-sol` were not shown;
  - the tools guide does not mention code interpreter or memory, and gives no GA or beta status for any tool;
  - "AgentKit" was not found on any page fetched.
- **Google:**
  - limits for `gemini-3.5-flash-lite` were not stated, because I did not fetch its model page;
  - knowledge cutoffs were not stated for Argon or 3.8 Flash;
  - Omni Flash maximum duration, resolution and audio output were not stated;
  - the status of the old `google-generativeai` SDK is not on the changelog.

**Vendor details not found on the pages fetched:**
- **DeepSeek:** release dates and the status of `deepseek-chat` and `deepseek-reasoner` were not on the pages fetched.
- **xAI:** I did not fetch a deprecation page, and release dates were not stated.
- **Mistral:** the exact API ID for Large 4 is unconfirmed, because I did not check the API reference.
- **Qwen:** context windows and prices were not fetched, because the Singapore per-model pages were not opened.
- **Meta:** I did not fetch the Muse pricing page.
- **Kimi:** the pricing tables came back empty.
- **Z.ai:** API IDs and context windows were not stated.

**Checks not done:**
- Nothing here was tested against a live API or Synthex's own account. Account access, rate limits and actual model availability are UNPROVEN.
- The routing table is untested on real Synthex tasks, so it is a starting hypothesis only.

## Related

[[synthex-intel-00-hub]] · [[synthex-intel-01-synthex-as-built]] · [[synthex-intel-02-agency-groups]] · [[synthex-intel-03-ai-marketing-platforms]] · [[synthex-intel-04-automation-stacks]] · [[synthex-intel-06-trends-and-signals]] · [[synthex]]
