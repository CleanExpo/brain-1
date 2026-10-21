---
type: wiki
name: Model fabric — vendors, models, limits and subscription terms (D3)
description: Model vendors (Anthropic, OpenAI, Gemini, DeepSeek, xAI, Mistral, Qwen, OpenRouter :free) with model IDs, context limits, caching, batch, quota APIs, and whether Claude Max and Codex/ChatGPT subscriptions may drive an automated harness on own machines, for the Mission Control free-model selector
updated: 2026-10-22
council: D3
---

# Model fabric (D3)

Fetched 2026-10-22 from official pages unless tagged. Builds on [[vendor-docs/anthropic]], [[vendor-docs/openai]], [[vendor-docs/gemini]], [[vendor-docs/claude-code-codex]]. Sibling digests: [[vendor-docs/deepseek]], [[vendor-docs/xai]], [[vendor-docs/mistral]] (written by another agent; not duplicated here). Prices are list prices; under the founder cost law they matter only as "what a fallback would cost", never as a budget.

## Bottom line

- **Two sanctioned programmatic lanes exist inside subscriptions already paid for.** Claude Max 20x includes $200/month of Claude API credits covering the Claude API, Agent SDK and Managed Agents (not Claude Code), no payment method needed; when they run out, "API requests stop" and usage "is never charged to your Claude plan" ([credits page](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers)). Codex on a ChatGPT plan is an official sign-in method, and ChatGPT-managed auth in CI is allowed only on trusted private infrastructure ([Codex CI/CD auth](https://learn.chatgpt.com/docs/auth/ci-cd-auth)).
- **Never harvest a subscription token.** Anthropic forbids routing requests "through Free, Pro, or Max plan credentials on behalf of their users" and collecting or intermediating Claude.ai credentials ([legal](https://code.claude.com/docs/en/legal-and-compliance)). Google says third-party tools using Gemini CLI OAuth are "a violation" ([Gemini CLI terms](https://geminicli.com/docs/resources/tos-privacy)). The selector shells out to the vendor's own unmodified CLI; it never reads or replays its tokens.
- **Free lanes that are genuinely free:** Gemini API free tier (3.8 Flash, Flash-Lite), OpenRouter `:free` (17 models live today), Qwen free quota (1M tokens, 90 days, then metered). Everything else is subscription-included or prepaid-capped (DeepSeek $5).
- **Only three live meters are documented:** Claude Code statusline `rate_limits` (5-hour and 7-day), OpenRouter `GET /api/v1/key`, DeepSeek `GET /user/balance`. OpenAI, Gemini, xAI publish no usage API for subscription or free quota. Unknown quota = ineligible (fail closed).
- **Model IDs churn weekly** (Gemini auto-routes retired Flash IDs; OpenRouter dropped 4 free models in 9 days). The selector must read `/v1/models` lists at startup, not hardcode IDs from this page.

## Vendor table

| Vendor | Flagship (ID) | Cheap (ID) | Context / max out | Caching | Batch | Limits / free lane |
|---|---|---|---|---|---|---|
| Anthropic ([models](https://platform.claude.com/docs/en/models/overview)) | Fable 5.1 `claude-fable-5-1` $10/$50; **Opus 5.5 `claude-opus-5-5` $4/$20 (estate default)** | Sonnet 5.5 `claude-sonnet-5-5` $2/$10; Haiku 5.5 `claude-haiku-5-5` from $0.10/$0.50 (>100K prompts $0.50/$2.50) | all 1M / 128K | Min 512 tokens; 5m write 1.25x, 1h write 2x; read 0.05x (Opus/Sonnet 5.5), 0.025x (Fable 5.1), 0.1x others ([caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)) | 50% off, stacks with caching | API Start tier 1,000 RPM, 2M ITPM (Opus/Sonnet/Haiku 5.5) ([limits](https://platform.claude.com/docs/en/api/rate-limits)). Max: 5-hour and weekly windows |
| OpenAI ([models](https://developers.openai.com/api/docs/models)) | `gpt-6-astra` $10/$50; `gpt-6.1-sol` $2/$10 | `gpt-6-luna` $0.10/$0.50 | 1.05M / 128K (page figures) | Auto; min 1,024 tokens; read 0.1x, 0.05x on 6.1 Sol; write 1.25x (30 min) ([caching](https://developers.openai.com/api/docs/guides/prompt-caching)) | 50% off, 24h window, 50,000 req/batch ([batch](https://developers.openai.com/api/docs/guides/batch)) | Tiers Free/Build/Launch/Grow by credit purchase ([rate limits](https://developers.openai.com/api/docs/guides/rate-limits)). Codex on Plus: Luna 350-3,000, Sol 15-160, Astra 5-45 local messages per 5h ([pricing](https://learn.chatgpt.com/docs/pricing)) |
| Google Gemini ([models](https://ai.google.dev/gemini-api/docs/models), [pricing](https://ai.google.dev/gemini-api/docs/pricing)) | `gemini-4-argon` $2/$10 (rises to $4/$20 on 2026-12-01) | `gemini-3.8-flash` $0.75/$3.75 (free tier yes); `gemini-3.5-flash-lite` $0.30/$2.50 (free yes) | Argon 1M unified; others not listed on fetched page | Implicit on; min 4,096 tokens (Argon, 3.8 Flash); no % stated ([caching](https://ai.google.dev/gemini-api/docs/caching)) | About 50% of standard | RPM/TPM/RPD "vary by model and account", numbers only in AI Studio ([rate limits](https://ai.google.dev/gemini-api/docs/rate-limits)) |
| DeepSeek ([pricing](https://api-docs.deepseek.com/quick_start/pricing)) | `deepseek-v4-pro` $0.66/$1.98 off-peak (peak 2x) | `deepseek-flash` $0.15/$0.60 off-peak | 1M / 384K | Cache hit billed separately ($0.003 Flash, $0.022 Pro off-peak) | [UNVERIFIED] not on fetched page | 2,500 concurrent (Flash), 500 (Pro), per account ([rate limit](https://api-docs.deepseek.com/quick_start/rate_limit)) |
| xAI ([models](https://docs.x.ai/docs/models)) | `grok-4.7` $2/$6 | `grok-4.3` $1.25/$2.50; `grok-build-0.1` $1/$2 | 4.7: 500K; 4.3: 1M; build: 256K | Cached input $0.50 (4.7), $0.20 (4.3) | Cheaper, % not stated; batches "don't count towards rate limits" ([batch](https://docs.x.ai/docs/guides/batch-api)) | Per-tier RPS/TPM by cumulative spend ([limits](https://docs.x.ai/docs/key-information/consumption-and-rate-limits)). Founder: Grok waits for a subscription |
| Mistral ([pricing](https://docs.mistral.ai/inference/pricing)) | Large 4 $1.36/$4.18; Medium 3.5 $1.50/$7.50 | Small 4 $0.15/$0.60; Ministral 3B $0.10/$0.10 | [UNVERIFIED] not on fetched pages | Cached input $0.14 (Large 4), $0.015 (Small 4) | Column exists, figures not captured [UNVERIFIED] | API IDs not shown ([overview](https://docs.mistral.ai/getting-started/models/models_overview/)); free-tier limits [UNVERIFIED] |
| Qwen / Alibaba ([pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing)) | `qwen3.8-max` $2/$6 | `qwen3.8-flash` $0.15/$0.47; `qwen3.7-plus` $0.40/$1.60 (<=256K) | Request tiers to 1M; window not stated | Context cache, input only | 50% in Beijing region only; cannot combine with cache | Free quota 1M tokens per model, 90 days (Singapore) |
| OpenRouter ([limits](https://openrouter.ai/docs/api-reference/limits)) | n/a | 17 `:free` IDs from the public models list today, e.g. `nvidia/nemotron-3-ultra-550b-a55b:free` (1M), `poolside/laguna-s-2.1:free` (262K), `thinkingmachines/inkling:free` (1M), `google/gemma-4-31b-it:free` (262K) | 65K-1M | n/a | n/a | 20 req/min; 50/day under $10 lifetime credits, 1,000/day at $10+ |

## Subscription vs API terms (quoted)

**Claude Max (Anthropic).**
- "OAuth authentication is intended exclusively for purchasers of Claude Free, Pro, Max, Team, and Enterprise subscription plans and is designed to support ordinary use of Claude Code and other native Anthropic applications." ([legal](https://code.claude.com/docs/en/legal-and-compliance))
- "Developers building products or services that interact with Claude's capabilities, including those using the Agent SDK, should use API key authentication... Anthropic does not permit third-party developers to offer Claude.ai login into their own applications, or to route requests through Free, Pro, or Max plan credentials on behalf of their users. Moreover, developers may not collect, store, or intermediate Claude.ai credentials or session tokens."
- "Advertised usage limits for Pro and Max plans assume ordinary, individual usage of Claude Code and the Agent SDK." Same page: nothing "prevent[s] an end user from signing in to the unmodified Claude Code binary with their own Claude subscription."
- Consumer Terms: automated or non-human access (bot, script) is prohibited "except when you are accessing our Services via an Anthropic API Key or where we otherwise explicitly permit it." Also: "You may not share your Account login information, Anthropic API key, or Account credentials with anyone else." ([consumer terms](https://www.anthropic.com/legal/consumer-terms))
- Agent SDK note: "Unless previously approved, Anthropic does not allow third party developers to offer claude.ai login or rate limits for their products, including agents built on the Claude Agent SDK." ([SDK overview](https://code.claude.com/docs/en/agent-sdk/overview))
- **Reading:** our own machines, our own login, the unmodified `claude` binary (interactive or `claude -p`) is within the quoted carve-out. A selector that reads the OAuth token and calls the Messages API itself, or one Max login feeding several people or products, is not. Whether unattended 24/7 `claude -p` loops count as "ordinary, individual usage" is not defined on any page read; this is the one grey zone (see Open questions).

**Codex / ChatGPT (OpenAI).**
- "Codex supports two sign-in methods for OpenAI models: ChatGPT for subscription access, or an API key for usage-based access." "API keys are still the recommended default for automation." ([auth](https://learn.chatgpt.com/docs/auth))
- ChatGPT-managed auth in CI: "The right way to authenticate automation is with an API key", with a narrow exception when the runner is "trusted private infrastructure", only one machine or serialized job stream uses a given `auth.json`, and "Do not use this workflow for public or open-source repositories." "Do not share the same file across concurrent jobs or multiple machines." ([CI/CD auth](https://learn.chatgpt.com/docs/auth/ci-cd-auth))
- OpenAI Terms of Use ban "Automatically or programmatically extract data or Output"; the openai.com terms page returned 403, so this is from search-result excerpts of the Dec 2024 revision [UNVERIFIED current wording] ([search excerpt](https://open.windriver.com/info/uni-license-list/licenses/openai-tou-20241211.html)).
- **Reading:** Codex CLI on our own Mac/Mini under ChatGPT sign-in is the supported product use. Each machine needs its own login (or one serialized auth.json); do not copy `auth.json` between the three machines.

**Gemini plans (Google).** "using third-party software, tools, or services (for example, using OpenClaw with Gemini CLI OAuth) is a violation" of terms; "may be grounds for suspension or termination of your account." Quotas: 1,000/day free Google login, 1,500 AI Pro, 2,000 AI Ultra; API key free tier 250/day, Flash only ([quota](https://geminicli.com/docs/resources/quota-and-pricing)). The same page says Gemini CLI was replaced by Antigravity CLI on 2026-06-18 for unpaid and Google One users; what that means for our lane is [UNVERIFIED]. Verdict: use the Gemini **API key free tier** (explicit API terms), not a Google-login subscription, for harness work.

**xAI, Mistral, Qwen, DeepSeek.** xAI terms page returned 403 and the API docs do not say whether a SuperGrok subscription includes API access: [UNVERIFIED], keep Grok off. Mistral and Qwen consumer-plan terms not fetched: [UNVERIFIED]. DeepSeek and OpenRouter are API-key products; no subscription question arises.

## Quota visibility per vendor

| Vendor | Live read the selector can do | Source |
|---|---|---|
| Claude Max | Inside a Claude Code session only: statusline JSON `rate_limits.five_hour.used_percentage`, `.seven_day.used_percentage`, `.resets_at` (epoch s). `/usage` shows plan bars, computed from local history. Plan-condition for the field [UNVERIFIED]. No public Max-usage API found | [statusline](https://code.claude.com/docs/en/statusline), [costs](https://code.claude.com/docs/en/costs) |
| Claude API credits | Console Billing page only (no balance endpoint found) | [credits](https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) |
| Claude API | Response headers `anthropic-ratelimit-{requests,tokens,input-tokens,output-tokens}-{limit,remaining,reset}`; Rate Limits API `GET /v1/organizations/rate_limits` needs an Admin key and returns configured limits, not remaining | [rate limits API](https://platform.claude.com/docs/en/manage-claude/rate-limits-api) |
| OpenAI API | Headers `x-ratelimit-*`; the rate-limits page documents no usage/cost API | [guide](https://developers.openai.com/api/docs/guides/rate-limits) |
| Codex plan | None documented; changelog shows app widgets and "Track remaining usage and reset times" only | [changelog](https://learn.chatgpt.com/docs/changelog) |
| Gemini | None documented; AI Studio dashboard only | [rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) |
| DeepSeek | `GET /user/balance` returns `is_available` and `balance_infos[].total_balance` | [balance](https://api-docs.deepseek.com/api/get-user-balance) |
| OpenRouter | `GET /api/v1/key` returns `free_model_daily_requests {used, limit, remaining}`; per-minute is not reported | [limits](https://openrouter.ai/docs/api-reference/limits) |
| xAI, Mistral, Qwen | Console only / not checked [UNVERIFIED] | |

## Selector rules for Mission Control

Cost law: subscription or free only; no metered fallback; any lane with unknown or zero quota is skipped, and the run fails loud rather than escalating.

| Job | Lane (first choice, then next) | Meter read before dispatch |
|---|---|---|
| Plan, build, hard reasoning | Opus 5.5 via `claude` CLI on Max account A, then account B | statusline `rate_limits.*` below 85% |
| Cheap triage, classify, route (Jev-sized) | Haiku 5.5 via Max API credits (`claude-haiku-5-5`, Agent SDK, API key from the credit-linked Console org), then Codex `gpt-6-luna` | Console balance (manual) / Codex unknown |
| Independent review | Codex `gpt-6.1-sol` via `codex exec`, own-machine ChatGPT login, one auth.json per machine | none: treat 429 as exhausted, switch lane |
| Bulk, low-stakes drafts | Gemini API key free tier `gemini-3.8-flash`, then `gemini-3.5-flash-lite` | 429 handling only |
| Zero-cost overflow | OpenRouter `:free` from the live models list (never `openrouter/free` for review: random model) | `/api/v1/key` remaining > 5 |
| Prepaid burst, long context | `deepseek-flash` off-peak, only while `balance_infos.total_balance` > floor | `/user/balance` |
| Grok, Mistral, Qwen paid | Excluded from v1 | n/a |

Hard rules: (1) no Anthropic/OpenAI/Gemini key that bills per token, except the credit-linked Console org that stops at zero; (2) free-tier data (OpenRouter, Gemini free) never receives client or secret data; (3) review model must differ from the builder's vendor; (4) the selector stores lane state, never tokens.

## Musk lens

Delete first: of eight vendors, only four have a lane that costs nothing extra today (Claude Max, Codex, Gemini free, OpenRouter free) plus one capped prepaid (DeepSeek). Drop xAI, Mistral and Qwen from v1; each adds an adapter and no free quota. Delete the quota-scraper idea: three meters are real, the rest is "429 means stop". Simplify: one adapter per CLI (`claude`, `codex`) plus one OpenAI-compatible adapter that covers Gemini, DeepSeek and OpenRouter. Automate last.

## Trump lens

Who wins: Phill, because the leverage is already paid for. Two Max 20x plans carry $200/month each in API credits, Codex rides an existing plan, Gemini and OpenRouter are free. The headline outcome is "four vendors, zero extra dollars, fails loud at the limit." The deal risk is a ban, not a bill: one token-harvesting shortcut puts a Max account at risk under Anthropic's stated enforcement ("may do so without prior notice").

## Open questions

1. Is unattended continuous `claude -p` on Max "ordinary, individual usage"? Ask Anthropic sales via the contact link the legal page offers; until answered, cap automated Max usage and prefer the credit-funded API lane for headless work.
2. Do two Max 20x accounts each link a separate Console org for credits ("each plan links to one Console organization")? Confirm the second account's credits are claimable and that rotating accounts to dodge limits is not treated as sharing.
3. Is Google AI Pro/Ultra usable through the Antigravity CLI headless, and under which terms? [UNVERIFIED]
4. Mistral and Qwen model IDs, context windows and consumer-plan terms; xAI ToS and SuperGrok API entitlement (403 on fetch).
5. Whether Codex plan usage can be read programmatically (app-server or analytics endpoint not found in docs).
6. OpenRouter 1,000/day needs $10 lifetime credits: that is spend, so it needs Phill's approval. Stay on 50/day until then.
7. Statusline `rate_limits` plan condition (Pro/Max only?) not confirmed from the page text.

## Sources (accessed 2026-10-22)

1. https://platform.claude.com/docs/en/models/overview
2. https://platform.claude.com/docs/en/build-with-claude/prompt-caching
3. https://platform.claude.com/docs/en/api/rate-limits
4. https://platform.claude.com/docs/en/manage-claude/rate-limits-api
5. https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers
6. https://code.claude.com/docs/en/legal-and-compliance
7. https://code.claude.com/docs/en/agent-sdk/overview
8. https://code.claude.com/docs/en/costs
9. https://code.claude.com/docs/en/statusline
10. https://www.anthropic.com/legal/consumer-terms
11. https://developers.openai.com/api/docs/models
12. https://developers.openai.com/api/docs/guides/prompt-caching
13. https://developers.openai.com/api/docs/guides/batch
14. https://developers.openai.com/api/docs/guides/rate-limits
15. https://learn.chatgpt.com/docs/pricing
16. https://learn.chatgpt.com/docs/auth
17. https://learn.chatgpt.com/docs/auth/ci-cd-auth
18. https://learn.chatgpt.com/docs/changelog
19. https://ai.google.dev/gemini-api/docs/models
20. https://ai.google.dev/gemini-api/docs/pricing
21. https://ai.google.dev/gemini-api/docs/rate-limits
22. https://ai.google.dev/gemini-api/docs/caching
23. https://geminicli.com/docs/resources/tos-privacy
24. https://geminicli.com/docs/resources/quota-and-pricing
25. https://api-docs.deepseek.com/quick_start/pricing
26. https://api-docs.deepseek.com/quick_start/rate_limit
27. https://api-docs.deepseek.com/api/get-user-balance
28. https://docs.x.ai/docs/models
29. https://docs.x.ai/docs/key-information/consumption-and-rate-limits
30. https://docs.x.ai/docs/guides/batch-api
31. https://docs.mistral.ai/inference/pricing
32. https://docs.mistral.ai/getting-started/models/models_overview/
33. https://www.alibabacloud.com/help/en/model-studio/model-pricing
34. https://www.alibabacloud.com/help/en/model-studio/models
35. https://openrouter.ai/docs/api-reference/limits
36. https://openrouter.ai/docs/faq
37. https://openrouter.ai/api/v1/models (public list, `:free` filter, 17 of 468 models)
38. https://open.windriver.com/info/uni-license-list/licenses/openai-tou-20241211.html (secondary, OpenAI ToU excerpt)
