---
type: wiki
name: Telemetry — per-machine, per-model spend and quota tracking (D8)
description: Per machine per model spend tracking and quota APIs for an agent-fleet cost telemetry dashboard — Claude Code OpenTelemetry, Anthropic usage API, OpenAI costs API, OpenRouter key endpoint, Gemini limits, Langfuse/Phoenix, ccusage, and how to show honest unknowns instead of fake numbers
updated: 2026-10-22
council: D8
---

# Telemetry — per-machine, per-model spend and quota (D8)

## Bottom line

1. **Subscription lanes (two Claude Max, Codex on ChatGPT) have no dollar API.** Anthropic says Max/Pro usage is "included in their subscription, so the session cost figure isn't relevant for billing" ([costs](https://code.claude.com/docs/en/costs)). The honest metric for those lanes is tokens plus a quota-pressure state, never dollars. Show "$ n/a (subscription)".
2. **Only metered lanes have real dollars** (Anthropic Console, OpenAI API, OpenRouter paid, Gemini paid). Those have authoritative sources. Everything else is an estimate and must be labelled `estimated`.
3. **Collect at the source, one row per model request, tagged with machine + account + run.** The best source on every machine is Claude Code's own OpenTelemetry export (`claude_code.api_request` events carry model, tokens and `session.id`) ([monitoring](https://code.claude.com/docs/en/monitoring-usage)), plus a local log parser (ccusage-style) for Codex.
4. **Store in Supabase (Postgres); do not adopt an observability platform yet.** Langfuse/Phoenix are good later; day one is one `llm_events` table, one `quota_snapshots` table, one view.
5. **Every number carries `source` and `as_of`. Missing = `unknown`, rendered as "unknown (last seen 3h ago)", never 0, never a seed.**

## What each vendor exposes

| Vendor / lane | What you can read | Dollars? | Quota / remaining? | Caveat | Source |
|---|---|---|---|---|---|
| Claude Code (any plan, per machine) | OTel metrics `claude_code.cost.usage`, `token.usage` (by model, type input/output/cacheRead/cacheCreation), `session.count`; event `api_request` with `cost_usd`, tokens, `request_id` | Estimate only | No | Costs are "Estimated", not billing-accurate; subprocesses do not inherit `OTEL_*`; repo settings cannot enable telemetry | [monitoring-usage](https://code.claude.com/docs/en/monitoring-usage) |
| Claude Code `/usage` | Plan usage bars, attribution by skill/subagent/plugin/MCP | Session $ is list-price estimate | Bars for plan windows | "computed from local session history on this machine, so usage from other devices or claude.ai is not included"; can show last-known data up to 60 min old | [costs](https://code.claude.com/docs/en/costs) |
| Claude Max "weekly/session limit hit" | Error message with reset time | n/a | Only on hit (what mesh/quota.py detects) | Shared across models; switching `/model` does not help except family-specific Opus/Sonnet limits | [costs](https://code.claude.com/docs/en/costs) |
| Anthropic Console API | `/v1/organizations/usage_report/messages` (1m/1h/1d buckets, group by model, workspace, key, speed) and `/v1/organizations/cost_report` (daily, USD) | Yes, authoritative | No (separate Rate Limits API) | Needs Admin key; unavailable for individual accounts; data typically within 5 min; Priority Tier excluded from cost endpoint; does not describe Max plans | [usage-cost-api](https://platform.claude.com/docs/en/manage-claude/usage-cost-api) |
| OpenAI API | Organization Usage and Costs endpoints (`/v1/organization/costs`, daily buckets) | Yes | No | Needs Admin key (`sk-admin-`, org owner); OpenAI reference page returned 403 to my fetch, so field list is [UNVERIFIED] beyond third-party descriptions | [cookbook](https://developers.openai.com/cookbook/examples/completions_usage_api), [Sumo Logic summary](https://www.sumologic.com/help/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/openai-source/) |
| Codex (ChatGPT plan) | CLI `/status` and a Codex usage dashboard (per third-party guides) | No | 5-hour window + weekly; local and cloud share one pool | Limits changed repeatedly in 2026 (5h cap lifted July, reinstated for Plus 25 Aug); secondary sources only, [UNVERIFIED] against OpenAI | [community thread](https://community.openai.com/t/codex-rate-limits-discussion-thread/1378553?page=21), [inventivehq](https://inventivehq.com/blog/codex-cli-usage-rate-limits) |
| Gemini API | Limits viewable in AI Studio (RPM, TPM, RPD, per project) | Paid: Cloud billing | Docs mention no API for remaining quota | RPD resets midnight Pacific; 429 is the only live signal | [rate-limits](https://ai.google.dev/gemini-api/docs/rate-limits) |
| OpenRouter | `GET /api/v1/key`: `limit`, `limit_remaining`, `usage`, `usage_daily/weekly/monthly`, and `free_model_daily_requests {used, limit, remaining}` | Yes (credits) | Yes, free-model daily counter | `:free` limits are 20 rpm, 50/day (under $10 ever purchased) or 1000/day; per-minute remaining not reported; 429 + `Retry-After` | [limits](https://openrouter.ai/docs/api-reference/limits) |

Local probe on this MacBook (22/10/2026, read-only `~/.claude/bin/lane-status`, valid only at that moment): cursor OK; codex "TOKEN OK, quota is separate; run the lane to learn it"; deepseek NOT ROUTED; gemini "NO PROBE" (routed, nothing checks it is alive); openrouter "FREE OK (1/3)" with a metered credit figure printed. Two lessons: (a) the tool itself says codex quota is unknown, and the dashboard must say the same; (b) gemini has no probe, so it must render as `unknown`, not green.

## Observability tools

| Tool | Fit for us | Evidence |
|---|---|---|
| OpenTelemetry GenAI semantic conventions | The right wire format for spans/metrics (`gen_ai.*`). The spec page in the OTel docs now says it moved to a separate repo; I could not confirm metric names or stability [UNVERIFIED] | [OTel repo](https://github.com/open-telemetry/semantic-conventions-genai) |
| Langfuse | MIT core, self-hostable, OTel ingest; ingested usage/cost beat inferred; custom model prices; reasoning models need ingested counts; OTel path needs exclusive token buckets (cache subtracted) | [Langfuse docs](https://langfuse.com/docs/observability/features/token-and-cost-tracking); licence/pricing from a comparison blog [UNVERIFIED](https://dupple.com/learn/best-ai-observability-tools) |
| Arize Phoenix | OTel-native, self-host free; Elastic License 2.0 per secondary source [UNVERIFIED] | [comparison](https://dupple.com/learn/best-ai-observability-tools) |
| Helicone | Gateway proxy; sources conflict on maintenance status after a 2026 acquisition [UNVERIFIED] | [comparison](https://www.latitude.so/blog/llm-observability-tools-compared) |
| Braintrust | Eval-centric, self-host enterprise only, paid tiers (per blog) [UNVERIFIED] | [comparison](https://www.braintrust.dev/articles/langfuse-alternatives-2026) |
| ccusage | Local log parser, 18 sources including Claude Code and Codex, `--json`, `blocks` for 5-hour windows. Costs computed locally; accuracy not documented | [ccusage](https://github.com/ryoppippi/ccusage) |

Verdict: those tools answer "what did this prompt do". Our question is "what did each machine/account/run burn and how close is each lane to a wall". That is a small table problem. Add Langfuse later only if prompt-level traces are needed.

## Minimal honest telemetry design

**Collection (per model request, append-only), table `llm_events` in Supabase:**
`event_id`, `ts`, `run_id`, `task_id`, `machine` (macbook | mini | pc), `account` (max-a | max-b | codex-chatgpt | openrouter-free | …), `lane`, `vendor`, `model`, `input_tokens`, `output_tokens`, `cache_read`, `cache_create`, `cost_usd` (nullable), `cost_basis`, `request_id`, `outcome` (ok | 429 | limit_hit | error), `source` (otel | log_parse | api_report | manual), `as_of`.

- `cost_basis` enum: `billed` (Console/OpenAI cost report), `estimated_list` (Claude Code or ccusage list-price maths), `subscription_n/a`, `free_tier`, `unknown`. The dashboard sums only `billed` as "dollars spent"; `estimated_list` is shown as a separate grey figure; subscription lanes show tokens only.
- Claude Code: set `CLAUDE_CODE_ENABLE_TELEMETRY=1` with an OTLP endpoint in managed/user settings on all three machines ([monitoring](https://code.claude.com/docs/en/monitoring-usage)); the `api_request` event gives per-request model, tokens and `request_id`. Add `machine` and `account` as resource attributes (OTel standard `OTEL_RESOURCE_ATTRIBUTES`) [inference; not tested]. Claude Code runs started by the runner are subprocess-launched, so pass `OTEL_*` explicitly.
- Codex and others: a small local parser per machine (ccusage-style) writes the same schema with `source=log_parse`.
- Existing `.harness/llm-cost.jsonl` (budget_tracker.py) becomes one more ingest source with `source=manual`/`log_parse`; do not keep it as a parallel truth.

**Reconciliation (daily, metered lanes only):** pull Anthropic cost_report and OpenAI costs with Admin keys (only if such keys exist; founder-gated, no purchase), OpenRouter `/key` usage. Store in `billed_costs`. Show the drift between `estimated_list` and `billed`; a large drift flags a broken estimator.

**Quota table `quota_snapshots`:** `account`, `lane`, `state` (ok | pressure | limited | unknown), `evidence` (limit_hit_message | api_counter | 429_seen | none), `resets_at`, `observed_at`, `ttl_s`. Writers:
- Claude Max: `limited` with `resets_at` when mesh/quota.py sees the weekly/session message; otherwise `unknown`, not `ok`. Optionally `pressure` from local token totals vs an operator-set ceiling, labelled `estimated`.
- Codex: `/status` scrape or a 429/limit event; else `unknown`.
- OpenRouter free: read `free_model_daily_requests` from `/key` (real counter); `pressure` when remaining < 20%.
- Gemini: only 429 events and midnight-Pacific reset; else `unknown`.

**Honest-unknown rules (the part that prevents the synthetic-as-real failure):**
1. A snapshot older than `ttl_s` renders `unknown (stale 3h)`, greyed, never its last value as if current.
2. A failed probe is a row with `state=unknown, evidence=probe_failed`, not a missing row and not zero.
3. Seed/demo rows get `source=seed` and the UI refuses to total them; production view filters them out entirely.
4. Each tile shows its source chip (`billed`, `estimated`, `observed`, `unknown`) and age.
5. Totals show a coverage line: "3 of 5 lanes reporting" so partial data cannot read as complete.
6. One-screen layout: rows = machine, columns = lane, cell = tokens today + quota state chip; top strip = billed dollars this week against the $20/week law, with `unknown` if any metered lane has not reported.

**Quota-aware signal for the free-model selector:** a single view `lane_availability` returning `lane, state, resets_at, age_s`. Selector rules: choose only `ok` or `pressure`-with-headroom; treat `unknown` as "try, but cap blast radius and record the outcome" for free lanes, and as "do not use" for any lane that could incur spend; on `limited`, skip until `resets_at`. Fail loud, never fall through to a paid lane.

## Musk lens

- **Delete:** the manual env-var quota in provider-usage.ts, the second cost file, and any dollar display for subscription lanes. Dollars on a flat-fee plan are fiction.
- **Simplify:** two tables and one view; one wire format (OTel) plus one parser.
- **Accelerate:** OTel already exists in the binary; turning it on is configuration, not code.
- **Automate last:** reconciliation and alerts only after `llm_events` has real rows for a week.
- Do not build a metrics platform; the constraint is honesty, not volume.

## Trump lens

- **Headline outcome for Phill:** "One screen, three machines, and it says 'unknown' when it does not know." Trust is the win; he stops being shown fake green.
- **Leverage:** the free OpenRouter counter and Anthropic's reports are authoritative and cost nothing; subscription capacity is the real asset, so show it as capacity, not spend.
- **Who loses:** the synthetic tiles. Who wins: the selector, which can finally avoid walls it can see.
- **The deal to refuse:** buying a paid observability SaaS or Admin-key-gated plans to fill a gap that `unknown` honestly covers.

## Open questions

1. Do we hold an Anthropic Admin key or any Console org? The Usage API needs one and is unavailable to individual accounts ([doc](https://platform.claude.com/docs/en/manage-claude/usage-cost-api)); Max accounts likely have neither. Unconfirmed.
2. Is there a machine-readable source for Max plan-bar percentages (the `/usage` endpoint)? `/usage` fetches them, but I found no documented public API; treat as undocumented [UNVERIFIED].
3. Exact Codex quota source and current plan limits, from OpenAI primary docs (only secondary sources reached here).
4. OTel resource-attribute path for `machine`/`account`: not tested here.
5. Whether `claude_code.cost.usage` is emitted meaningfully on Max (the visible doc is silent) — run one session and look.
6. Windows PC: confirm OTLP export and a log parser run there.

## Sources (accessed 2026-10-22)

- https://code.claude.com/docs/en/monitoring-usage
- https://code.claude.com/docs/en/costs
- https://platform.claude.com/docs/en/manage-claude/usage-cost-api
- https://developers.openai.com/cookbook/examples/completions_usage_api
- https://www.sumologic.com/help/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/openai-source/
- https://community.openai.com/t/codex-rate-limits-discussion-thread/1378553?page=21
- https://inventivehq.com/blog/codex-cli-usage-rate-limits
- https://ai.google.dev/gemini-api/docs/rate-limits
- https://openrouter.ai/docs/api-reference/limits
- https://github.com/open-telemetry/semantic-conventions-genai
- https://langfuse.com/docs/observability/features/token-and-cost-tracking
- https://github.com/ryoppippi/ccusage
- https://dupple.com/learn/best-ai-observability-tools
- https://www.latitude.so/blog/llm-observability-tools-compared
- https://www.braintrust.dev/articles/langfuse-alternatives-2026
- Local: `~/.claude/bin/lane-status` output, 22/10/2026
