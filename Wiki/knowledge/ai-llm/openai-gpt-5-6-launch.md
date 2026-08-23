---
title: "GPT-5.6 Launch: Sol/Terra/Luna Family, Programmatic Tool Calling & Multi-Agent Orchestration"
slug: openai-gpt-5-6-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://openai.com/index/gpt-5-6/"
published: 2026-07-09
retrieved: 2026-08-23
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [gpt-5.6, openai, model-release, context-window, pricing, tokenization, programmatic-tool-calling, multi-agent, prompt-caching, reasoning-effort, fast-mode, ultrafast-mode]
status: verified
---

# GPT-5.6 Launch: Sol/Terra/Luna Family, Programmatic Tool Calling & Multi-Agent Orchestration

> **Source:** OpenAI · official product announcement + API docs · [GPT-5.6 announcement](https://openai.com/index/gpt-5-6/) · [Jul 30 price-drop announcement](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/) · [Aug 13 Ultrafast preview announcement](https://openai.com/index/previewing-ultrafast/) · [API changelog](https://developers.openai.com/api/docs/changelog) · [API pricing](https://developers.openai.com/api/docs/pricing) · [Fast mode guide](https://developers.openai.com/api/docs/guides/fast-mode) · retrieved 2026-08-23
> **Evidence grade:** A2 — official first-party vendor announcement and API reference documentation; independent-benchmark claims (Artificial Analysis, Agents' Last Exam) are OpenAI-reported, not third-party verified.

## Why this matters
GPT-5.6 (GA July 9, 2026) is OpenAI's direct frontier competitor to Claude Fable 5/Opus 4.8, and it ships alongside two agent-engineering-relevant API primitives — Programmatic Tool Calling and beta Multi-agent orchestration in the Responses API — that the fleet's own multi-agent/orchestration work (Workflow tool, subagent dispatch) should track against as a competing reference design.

## Key claims
- **Three-tier family, GA.** OpenAI released `gpt-5.6-sol` (frontier), `gpt-5.6-terra` (balanced intelligence/cost), and `gpt-5.6-luna` (cost-efficient, high-volume); the bare `gpt-5.6` alias routes to Sol — OpenAI API changelog, July 9, 2026.
- **1.05M token context window, 128K max output** — all three tiers share a 1,050,000-token context window and 128,000-token max output; knowledge cutoff Feb 16, 2026 — developers.openai.com model reference pages.
- **Pricing per 1M tokens (standard tier):** Sol $5 input / $0.50 cached-input / $30 output; Terra $2.50 / $0.25 / $15; Luna $1 / $0.10 / $6 — Batch API pricing is 50% of standard — platform.openai.com/docs/pricing.
- **New reasoning-effort ceiling.** GPT-5.6 adds `max` above the existing `none/low/medium/high/xhigh` ladder, "tuned for long-running agentic and coding tasks" needing more exploration and verification before acting — OpenAI model guidance.
- **Persisted reasoning across turns.** A `reasoning.context` field (`auto` / `all_turns` / `current_turn`) controls whether prior-turn reasoning stays available to the model; `all_turns` requires resending `previous_response_id` or (under ZDR) replaying `reasoning.encrypted_content` — OpenAI model guidance.
- **Programmatic Tool Calling (Responses API).** GPT-5.6 "can write and run lightweight programs that coordinate tools, process intermediate results, monitor progress, and choose the next action as work unfolds," filtering large intermediate outputs before they hit the model's context — openai.com/index/gpt-5-6.
- **Multi-agent orchestration (beta, Responses API).** A new `ultra` reasoning/execution mode "coordinates four agents in parallel by default" (configurable up to 16 in evaluated configs), trading higher token spend for faster wall-clock completion on demanding tasks; developers can build equivalent multi-agent flows directly via the beta API — openai.com/index/gpt-5-6.
- **Explicit prompt-caching controls + Pro mode** also shipped in this release, alongside support for `original`/`auto` image detail (images accepted at native dimensions) — OpenAI API changelog, July 9, 2026.
- **OpenAI-reported benchmarks (not independently verified):** Sol scores 53.6 on "Agents' Last Exam" (a 55-field long-horizon agentic-workflow eval), stated as 13.1 points above Claude Fable 5's adaptive-reasoning score; on the Artificial Analysis Coding Agent Index, Sol (max reasoning) scores 80, described as 2.8 points above Fable 5 while using under half the output tokens and roughly one-third the cost — openai.com/index/gpt-5-6.
- **Jul 30, 2026 price cut (Terra/Luna) + Fast mode rename.** OpenAI says it used GPT-5.6 to optimise its own serving stack ("20% lower serving costs through production kernel improvements" and "more than 15% better token-generation efficiency through improved speculative decoding") and passed the savings on: Terra dropped from $2.50/$15 to $2.00/$12 per MTok (input/output, short context), Luna dropped from $1/$6 to $0.20/$1.20 — an 80% output-price cut; Sol's standard pricing is unchanged at $5/$30 — OpenAI, Jul 30 2026 price-drop announcement; developers.openai.com/api/docs/pricing.
- **"Priority Processing" renamed "Fast mode."** Same mechanism (`service_tier: "priority"` or the new alias `"fast"`, backward compatible), but for Sol the max speed rose to up to 2.5x standard processing at 2x the standard per-token price, with no change in intelligence; long context, fine-tuned models, and embeddings are not supported in Fast mode — developers.openai.com/api/docs/guides/fast-mode.
- **Aug 5, 2026: Fast mode extended to long-context requests.** Fast mode (all three tiers — Sol, Terra, Luna) now supports prompts exceeding 272K tokens, delivering up to 2.5x standard-tier speed on long-context calls that were previously excluded from Fast mode — OpenAI API changelog, Aug 5 2026.
- **Aug 13, 2026: Ultrafast mode — a third, faster service tier for Sol.** A new API service tier, "Ultrafast," powered by Cerebras hardware, runs GPT-5.6 Sol up to 14x faster than Standard processing, generating up to 750 output tokens/second; launched first via the OpenAI API in limited preview to a select group of customers only (waitlist/signup, no public pricing yet) — OpenAI API changelog + [Previewing Ultrafast](https://openai.com/index/previewing-ultrafast/), Aug 13 2026. This sits alongside, not in place of, the existing Fast mode (up to 2.5x speed, ~2x price) shipped Jul 30 — Sol now has three speed/cost tiers (Standard, Fast, Ultrafast).
- **Aug 21-22, 2026: Sol standard pricing cut ~20%/33%.** Sol's standard-tier price dropped from $5/$30 to $4/$20 per MTok (input/output) — a 20% cut on input, 33% on output — as introductory/promotional pricing guaranteed at least through November 21, 2026 (after which it may revert). OpenAI attributed the cut to competitive pressure from Anthropic and Chinese frontier models; the reduction applies to API pricing and ChatGPT Work/Codex credit consumption, not to Pro/Plus/Business subscription prices — OpenAI API changelog, Aug 2026; corroborated by contemporaneous reporting ([Business Standard](https://www.business-standard.com/technology/tech-news/openai-cuts-developer-pricing-for-gpt-5-6-sol-model-by-more-than-20-126082200107_1.html), Aug 22 2026). Terra and Luna pricing (cut Jul 30) is unchanged.

## Durable principles (the teaching)
1. Frontier-model releases now routinely bundle three things at once — a model-capability jump, a token-efficiency claim (fewer tokens/lower cost for equivalent output), and a new agent-orchestration primitive — so any competitive read of a launch has to separate "is it smarter" from "is it cheaper per unit of work" from "what new agentic composition does the API now permit."
2. A dedicated high/max reasoning-effort tier plus persisted cross-turn reasoning state is converging across vendors (compare Anthropic's `effort` parameter and adaptive thinking) as the standard way to trade latency/cost for depth on agentic tasks — worth designing fleet prompting/routing logic around this shared vocabulary rather than one vendor's flags.
3. Vendor-reported benchmark deltas against a named competitor model (here, explicit comparisons to Claude Fable 5) should be logged as directional signal only — grade them no higher than the source's own evidence grade, and re-verify against independent leaderboards before acting on them for model-routing decisions.
4. Post-launch price cuts on the cheaper tiers of a model family (here, Terra -20%/Luna -80% three weeks after GA, funded by the vendor's own inference-efficiency work) are common enough that cost-sensitive routing logic should re-check vendor pricing pages periodically rather than hardcoding launch-day prices.
5. A single flagship model is increasingly offered at multiple speed/cost tiers post-launch (Standard → Fast → Ultrafast for Sol, five weeks apart) rather than as one fixed serving configuration — treat "which tier" as a routing dimension independent of "which model," and expect new tiers to launch in limited preview with no public pricing before general availability.
6. Flagship-tier ("Sol") pricing is now cut too, not just the cheaper tiers — six weeks after the Terra/Luna cut, competitive pressure reached the top-of-line model as well; cost-sensitive routing logic should not assume the most expensive tier is price-stable just because it launched at a premium.

## Key quotes (fair use — short)
> "GPT‑5.6 can write and run lightweight programs that coordinate tools, process intermediate results, monitor progress, and choose the next action as work unfolds." — OpenAI, GPT-5.6 announcement
> "`ultra` goes further by coordinating four agents in parallel by default, trading higher token use for stronger results and faster time-to-result on demanding tasks." — OpenAI, GPT-5.6 announcement

## Applicability
- **fleet-eng** — Programmatic Tool Calling and beta multi-agent orchestration are directly comparable reference designs for the Workflow tool's `pipeline()`/`parallel()` primitives and for any cross-model-routing decision that currently assumes Claude-only cost/latency curves.
- **synthex** — the reasoning-effort ladder (`none`→`max`) and persisted-reasoning-context controls are a template for tuning content-pipeline agents that need cheap drafts most of the time but deeper verification passes occasionally.

## Links & further reading
- [GPT-5.6 announcement](https://openai.com/index/gpt-5-6/)
- [Advancing the price-performance frontier with GPT-5.6 (Jul 30, 2026)](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)
- [OpenAI API changelog — July 2026](https://developers.openai.com/api/docs/changelog)
- [Model guidance — GPT-5.6](https://developers.openai.com/api/docs/guides/latest-model)
- [API pricing](https://developers.openai.com/api/docs/pricing)
- [Fast mode guide](https://developers.openai.com/api/docs/guides/fast-mode)
- Related: [[knowledge/agent-engineering/openai-agents-sdk-orchestration-docs]]
- Related: [[knowledge/agent-engineering/frugalgpt-llm-cascade-routing]]
