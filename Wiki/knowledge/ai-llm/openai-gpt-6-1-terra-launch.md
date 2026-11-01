---
title: "GPT-6.1 Terra: OpenAI Ships a Terra Tier for GPT-6 After All"
slug: openai-gpt-6-1-terra-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-10-26
retrieved: 2026-11-01
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gpt-6-1-terra, gpt-6, openai, model-release, pricing, computer-use, visual-reasoning]
status: verified
---

# GPT-6.1 Terra: OpenAI Ships a Terra Tier for GPT-6 After All

> **Source:** OpenAI · official SDK changelog (model identifier, date) + independent reporting (pricing, positioning, GA date) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · [OpenAI Ships GPT-6.1 Terra at $1/$5 Per Million, Half of Sol — AI Weekly](https://aiweekly.co/alerts/openai-ships-gpt-61-terra-at-15-per-million-half-of-sol) · [GPT-6.1 Terra: API Pricing, 1M Context, Computer Use and Coding Benchmarks — aicybr](https://aicybr.com/blog/openai-gpt-6-1-terra-api-pricing-computer-use-benchmarks) · retrieved 2026-11-01
> **Evidence grade:** B2 — the `gpt-6.1-terra` model identifier and its Oct 26, 2026 ship date are A2-equivalent (direct-fetched official `openai-python` changelog, v3.39.0); pricing, context window, and positioning claims rest on independent/reseller reporting only, since `platform.openai.com`, `developers.openai.com`, `openai.com`, and `help.openai.com` were all unreachable from this environment (DNS failure, consistent with prior weeks) — re-verify against OpenAI's own pricing/model pages when reachable.

## Why this matters
The Academy's existing page on GPT-6 Sol/Luna (logged 2026-10-25) states as a "durable principle" that **GPT-6 has no Terra tier**, unlike GPT-5.6. That claim is now superseded: OpenAI shipped a `gpt-6.1-terra` model identifier the very next day. Any fleet-eng router/fallback logic that was updated on the strength of the earlier note needs correcting again — this is a live example of why a vendor's tier lineup should be re-checked weekly rather than assumed stable.

## Key claims
- **Model identifier `gpt-6.1-terra` added Oct 26, 2026**, per `openai-python` v3.39.0 (`feat(api): add gpt-6.1-terra model identifier`) — OpenAI, SDK changelog (A2-equivalent for date/identifier, direct-fetched).
- **Reported general availability the same day (Oct 26, 2026)**, with a system card documenting agentic safety evaluations attached at launch — independent reporting (B2, unconfirmed against OpenAI's own announcement).
- **Pricing (secondary-sourced, cross-confirmed across multiple resellers/aggregators):** $1.00 per million input tokens / $5.00 per million output tokens — roughly half of GPT-6.1 Sol's rate. Cached input reads at $0.05/MTok. Above a 272K-token input threshold, rates rise to $2.00 input / $7.50 output / $0.10 cached — independent reporting (B2).
- **Context window (secondary-sourced):** reported at roughly 1.05M tokens total (≈922K input), with up to 128K output tokens — independent reporting (B2).
- **Positioning (secondary-sourced):** marketed for visual reasoning, precise computer use via the Responses API's computer-use tool, coding, and high-volume professional workflows; tool calls are reported to require the Responses API rather than the older Chat Completions API — independent reporting (B2).

## Durable principles (the teaching)
1. A vendor's tier lineup is not a fixed structure to memorise — OpenAI dropped Terra for the initial GPT-6 launch (Astra/Sol/Luna, logged Sept 2026) and then reintroduced it three weeks later as GPT-6.1 Terra. Fleet-eng tier-mapping logic should be re-verified against the current SDK changelog each week, not hard-coded from a single launch announcement.
2. A new mid-tier model landing at roughly half the price of the tier above it (Terra vs Sol, mirroring Sol vs Astra) continues the step-down pricing cadence seen across GPT-6's rollout — useful signal when deciding whether to wait for a cheaper-but-capable tier before committing to a more expensive one for a given workload.
3. As with prior OpenAI launches, the model identifier's existence and ship date are confirmable directly from the official SDK changelog; pricing, context-window, and benchmark specifics lag the identifier and should be treated as provisional until checked against OpenAI's own pricing page.

## Key quotes (fair use — short)
> "feat(api): add gpt-6.1-terra model identifier" — `openai-python` CHANGELOG, v3.39.0, 2026-10-26

## Applicability
- **fleet-eng** — update any router/fallback logic that assumed GPT-6 has no Terra-equivalent tier (per the now-superseded guidance in the Sol/Luna launch page); `gpt-6.1-terra` is a live, callable mid-tier identifier as of Oct 26, 2026.
- **synthex** — if the ~$1/$5 pricing and visual-reasoning/computer-use positioning hold up against OpenAI's own pricing page, Terra is a candidate mid-tier default for agentic/computer-use workloads where Sol would be overkill and Luna underpowered.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- [OpenAI Ships GPT-6.1 Terra at $1/$5 Per Million, Half of Sol — AI Weekly](https://aiweekly.co/alerts/openai-ships-gpt-61-terra-at-15-per-million-half-of-sol)
- [GPT-6.1 Terra: API Pricing, 1M Context, Computer Use and Coding Benchmarks — aicybr](https://aicybr.com/blog/openai-gpt-6-1-terra-api-pricing-computer-use-benchmarks)
- Related: [[knowledge/ai-llm/openai-gpt-6-sol-luna-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-api-oct-2026-delegation-context-compaction-time-awareness]]
