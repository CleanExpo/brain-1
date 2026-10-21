---
type: wiki
name: Token economy — levers that measurably cut token spend (D4)
description: Token economy for an agentic build pipeline - prompt caching saves up to 90-95% on re-read input tokens (Anthropic/OpenAI list prices), batch API 50% (API only), small-model triage (RouteLLM 35-85% by benchmark), compaction and context editing, retrieval not stuffing (tool search 85%), and quota per shipped change as the metric
updated: 2026-10-22
council: D4
---

## Bottom line

Our cost is quota, not dollars, and the biggest lever is not a clever API feature. It is keeping each session's context small, because every turn re-sends the whole conversation. Anthropic says so directly: Claude Code "sends your full conversation with every request" and a one-line question in an all-day session "still draws usage for the whole conversation" ([costs](https://code.claude.com/docs/en/costs)). Our own measurement agrees: 8 of 1,271 sessions were 36.4% of all cache-read tokens (internal, 23/09, lead only, not re-verified today: memory `eight-sessions-are-36-percent-of-all-token-spend`).

Prompt caching is already automatic in Claude Code, so the job is to not break it (model switches, tool-set changes, long idle gaps). Batch APIs, per-token cache prices and RouteLLM-style routing are real but mostly dollar levers that do not apply to a Max or Codex subscription. Whether cache reads count less against subscription quota is [UNVERIFIED]. Anthropic's pages give prices, not quota weights.

Order of attack: (1) clear and cap sessions, (2) protect the cache, (3) subagent isolation for noisy work, (4) one-section retrieval, (5) route cheap work to small or free models, (6) trim tool output, (7) effort levels. Batch is last for us.

## Levers ranked

Ranking = saving times ease, for quota-per-shipped-change on subscriptions.

| # | Lever | Measured saving | Source | Effort for us |
|---|---|---|---|---|
| 1 | `/clear` between tasks, hard context ceiling | No vendor percentage. Vendor says stale context "wastes tokens on every subsequent message"; ours: 8 sessions = 36.4% of cache reads [internal] | [Claude Code costs](https://code.claude.com/docs/en/costs) | Done (ceiling hook live 03/09); add auto-clear per task in Mission Control |
| 2 | Protect the prompt cache | Cache reads priced 0.1x base input (0.05x on Opus 5.5 / Sonnet 5.5); writes 1.25x (5m) or 2x (1h); 1h TTL on subscription main conversation by default | [Anthropic caching](https://platform.claude.com/docs/en/docs/build-with-claude/prompt-caching), [Claude Code caching](https://code.claude.com/docs/en/prompt-caching) | Low: avoid mid-task `/model` switches, MCP add/remove, `opusplan` toggles. Each model has its own cache |
| 3 | Subagent isolation for verbose work (tests, docs fetch, logs) | No percentage published. Vendor: verbose output "stays in the subagent's context while only a summary returns". Cost: Anthropic's multi-agent system used about 15x chat tokens vs about 4x for single agents | [costs](https://code.claude.com/docs/en/costs), [multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system) | Low. Cuts main-context growth but adds total tokens, so use only for noisy tasks. Agent teams about 7x in plan mode |
| 4 | Retrieval, not stuffing: deferred tool loading and one-section docs | Tool Search: about 77K to about 8.7K tokens before work starts (85%); Opus 4.5 accuracy 79.5% to 88.1% on MCP evals (Anthropic internal) | [advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use) | Low: deferral is default in Claude Code. For docs, serve indexes plus one page (our 11 vendor llms-full files total about 61 MB, lead from memory) |
| 5 | Context editing / compaction | Anthropic: 100-turn web-search eval, context editing cut tokens 84% and let tasks finish that would otherwise exhaust context (vendor-internal, not replicated) | [context management](https://claude.com/blog/context-management), [search summary](https://www.anthropic.com/news/context-management) | Medium. In Claude Code, compact at task boundaries: mid-session `/compact` while the cache is warm costs "a fraction of what the context size suggests" |
| 6 | Small-model triage / routing | RouteLLM (self-reported): over 85% cost cut on MT Bench, 45% MMLU, 35% GSM8K, each at 95% of GPT-4 quality; only 14% to 26% of calls to the strong model on MT Bench. Savings vs random router are 14% to 75%, and MMLU needed augmentation | [LMSYS RouteLLM](https://lmsys.org/blog/2024-07-01-routellm/) | Medium. Jev (System One) as sorter: no published Jev saving found [UNVERIFIED]. Measure ours before claiming |
| 7 | Tool-result trimming (hooks, programmatic tool calling) | Programmatic tool calling: 43,588 to 27,297 tokens (37%) on research tasks. Hook example: "tens of thousands" to "hundreds" of tokens, no measured study | [advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use), [costs](https://code.claude.com/docs/en/costs) | Low for filter hooks on test and log output |
| 8 | Effort and thinking budget | No percentage. Thinking bills as output tokens; "tens of thousands" default budget possible. On Opus 5.5 / Sonnet 5.5 changing effort keeps the cache | [costs](https://code.claude.com/docs/en/costs), [caching](https://code.claude.com/docs/en/prompt-caching) | Low: default high, `low` for triage and formatting |
| 9 | Model choice (Sonnet default, Haiku subagents) | No percentage; vendor says Sonnet handles most coding, Opus for architecture | [costs](https://code.claude.com/docs/en/costs) | Low. Matches Opus-5.5-default ruling, so tier per task |
| 10 | Batch APIs | 50% cost cut, most batches under 1 hour (Anthropic). API only, so no help on Max or Codex subscriptions | [Anthropic batch](https://platform.claude.com/docs/en/docs/build-with-claude/batch-processing) | Skip unless spend rules change; any API spend is founder-gated |

Other vendors' caching, for reference when D3 picks lanes. OpenAI: cached input up to 95% off, GPT-5.6+ reads at 0.1x, writes 1.25x (30-min) or 2.5x (12h) ([OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching)). DeepSeek: automatic prefix-unit caching, hits reported in `usage`; list price $0.003 vs $0.15 per 1M for deepseek-flash off-peak ([KV cache](https://api-docs.deepseek.com/guides/kv_cache), [pricing](https://api-docs.deepseek.com/quick_start/pricing)). Gemini: implicit caching passes savings on automatically, minimum 2,048 to 4,096 tokens by model, percentage not stated on that page ([Gemini caching](https://ai.google.dev/gemini-api/docs/caching)).

Also note: token use drives result quality. Anthropic found token usage alone explained about 80% of performance variance on BrowseComp ([source](https://www.anthropic.com/engineering/multi-agent-research-system)). Cutting tokens blindly can cut quality, so every lever must be tested against pass rate.

## Five rules for Mission Control

1. **One task, one session.** Mission Control starts every dispatched task in a fresh session (`/clear` equivalent) and carries state through the handoff file, never a long window. Hard stop at the existing 450k/500k ceiling; target far lower.
2. **Freeze the prefix.** Pick model and effort at task start. No mid-task model switch, MCP add/remove or `opusplan` toggling. Use the 1h TTL main-conversation cache the subscription gives by default. Read the `/usage` "Prompt cache (main)" line; a miss streak is a defect.
3. **Noisy work goes to subagents; chatty subagents get small models.** Test runs, doc fetches and log reads run in a subagent returning a summary under a size cap, on Haiku or Sonnet. Do not spawn agent teams for work one session can do (about 7x tokens).
4. **Pull one section, then drop.** Agents get a docs index and fetch a single page by question (nexus-recall), not a vendor dump. Filter hooks cap test and log output before it enters context.
5. **Triage before spend.** The sorter (Jev, or Haiku fallback) routes each idea to instant, small-model or Claude-build plus Codex-check. Keep it only if the measured metric improves against a no-router baseline on the same task set.

## The one metric

**Quota per shipped change** = (subscription quota consumed by all runs for a change, in tokens weighted by input, cache-read, cache-write and output, split by machine and model) divided by (changes that reached "live proven"). Proxy until quota weights are known: total tokens (input + cache creation + cache read + output) per merged PR, plus cache-hit share from `/usage`. Count abandoned and reworked runs against the change they were for. Track median and p90, because our waste sits in the tail. Never report a per-token saving without the pass rate beside it.

## Musk lens

First principles: the cheapest token is the one never sent. Delete before optimising: delete the long session, the 349-skill-dir startup load (lead: median session starts at 113K tokens, memory `mission-control-llm-docs-library-and-token-waste`), the duplicate docs fetchers. Simplify: one cache-friendly prefix per task. Speed up and automate last: routing and batching add moving parts and the vendor evidence for them is dollar-denominated or self-reported. Do not build a router before the clear-and-cap rules are measurably working.

## Trump lens

The deal: the vendors already built the discount (cached reads at 5-10% of price, 1h TTL included in the subscription) and we only have to stop breaking it. Leverage: the headline outcome is "one change shipped for X% fewer quota", a single number Phill can read. Winners: Phill (longer Max runway, no overage), the Board (one metric). Losers: marathon sessions and agent-team sprawl. Closing the deal costs almost nothing, so do the free moves first and make paid or API-only levers (batch, direct Jev) wait for the founder's approval.

## Open questions

- Do cache-read tokens count less than fresh input against Max and Codex quota? Anthropic's pages state prices only, so this is [UNVERIFIED]; measure by comparing `/usage` plan bars before and after a controlled run.
- Jev's real saving: no published figure found. Needs an A/B on our own task set.
- Vendor figures (84%, 85%, 37%, RouteLLM) are self-reported on vendor tasks; none replicated on our workload.
- Does the idle-compaction setting help or hurt our fleet runners? Not tested.
- Codex subscription: how quota is metered per token is not covered here; D3/D8 should check.
- Today's internal numbers (36.4%, 62%) come from memory leads dated 23/09 and 16/09 and were not re-measured in this run.

## Sources (accessed 2026-10-22)

1. https://code.claude.com/docs/en/costs
2. https://code.claude.com/docs/en/prompt-caching
3. https://platform.claude.com/docs/en/docs/build-with-claude/prompt-caching
4. https://platform.claude.com/docs/en/docs/build-with-claude/batch-processing
5. https://developers.openai.com/api/docs/guides/prompt-caching
6. https://api-docs.deepseek.com/guides/kv_cache
7. https://api-docs.deepseek.com/quick_start/pricing
8. https://ai.google.dev/gemini-api/docs/caching
9. https://lmsys.org/blog/2024-07-01-routellm/
10. https://www.anthropic.com/engineering/advanced-tool-use
11. https://www.anthropic.com/engineering/multi-agent-research-system
12. https://claude.com/blog/context-management and https://www.anthropic.com/news/context-management (84% claim confirmed via search summary only; page itself not fetched)
13. Internal leads (not proof): memory files `eight-sessions-are-36-percent-of-all-token-spend`, `context-ceiling-enforced-2026-09-03`, `mission-control-llm-docs-library-and-token-waste`, `jev-approved-via-vercel-ai-gateway`
