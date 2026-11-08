---
type: wiki
updated: 2026-10-24
sources: [https://platform.claude.com/docs/en/models/overview, https://platform.claude.com/docs/en/about-claude/pricing, https://platform.claude.com/docs/en/about-claude/model-deprecations, https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5, https://www.anthropic.com/claude-opus-5-5]
---

# Models, pricing and deprecations (live pages read 2026-10-24)

Related: [[api-release-notes]], [[opportunities-2026-10-24]], older [[claude-fable-5-launch-2026-06-10]].

## Current lineup (models overview)

All four current models: 1M context, 128K max output, adaptive thinking, knowledge cutoff Jun 2026. Source: https://platform.claude.com/docs/en/models/overview

| Model | API ID | Input / Output per MTok | Cache read | Default effort | Retirement (earliest) |
|---|---|---|---|---|---|
| Fable 5.1 | `claude-fable-5-1` | $10 / $50 | $0.25 (2.5%) | high | 2027-09-01 |
| Opus 5.5 | `claude-opus-5-5` | $4 / $20 | $0.20 (5%) | medium | 2027-09-22 |
| Sonnet 5.5 | `claude-sonnet-5-5` | $2 / $10 | $0.10 (5%) | high | 2027-09-28 |
| Haiku 5.5 | `claude-haiku-5-5` | $0.10 / $0.50 up to 100k prompt, $0.50 / $2.50 above | $0.01 / $0.05 | medium | 2027-10-07 |

Pricing page: https://platform.claude.com/docs/en/about-claude/pricing. Batch is 50% off. 5-minute cache write is 1.25x input, 1-hour write is 2x. US-only inference (`inference_geo: "us"`) costs 1.1x. Fast mode for Opus 5.5 is $8 / $40 (up to about 2.5x faster).

Anthropic's own guidance on the page: start with Opus 5.5 for most work; use Fable 5.1 for the hardest reasoning and long agentic runs, or when Opus 5.5 at higher effort still fails your evals.

Legacy but still available: Fable 5, Opus 5 ($5/$25), Opus 4.8, 4.7, 4.6, 4.5, Sonnet 5 ($2/$10), Sonnet 4.6, Haiku 4.5 ($1/$5).

## Dated launches (from the release notes and news)

- 2026-06-09: Fable 5 (with Mythos 5 for Project Glasswing). https://www.anthropic.com/news/claude-fable-5 not re-fetched; date from release notes.
- 2026-06-30: Sonnet 5, intro $2/$10 (made permanent 08-10).
- 2026-07-24: Opus 5, $5/$25, "close to Fable 5 intelligence at half the price" per the launch page https://www.anthropic.com/news/claude-opus-5
- 2026-09-01 (news page dates it Sep 15): Fable 5.1 and Mythos 5.1. https://www.anthropic.com/claude-fable-and-mythos-5-1
- 2026-09-22: Opus 5.5, about 40% cheaper to run than Opus 5, near Fable 5.1 on most work. https://www.anthropic.com/claude-opus-5-5
- 2026-09-28: Sonnet 5.5, faster and cheaper than Sonnet 5. https://www.anthropic.com/claude-sonnet-5-5
- 2026-10-07: Haiku 5.5, for classification, extraction, routing, sub-agents, browser use. https://www.anthropic.com/claude-haiku-5-5

## Breaking changes that bite existing code (5.x generation)

- Thinking: on Fable 5/5.1, Opus 5.5 it is always on; `thinking: disabled` and manual `budget_tokens` return 400. Omit the field and steer with `effort`. Sonnet 5.5 turns off up-front thinking with `between_tools`.
- `tool_choice` types `any` and `tool` (forced tool use) return 400 on Fable 5.1, Opus 5.5, Sonnet 5.5. Use `auto` plus strict tool use or structured outputs.
- `temperature`, `top_p`, `top_k` and assistant prefill return 400 on Haiku 5.5 and the 4.7-and-later Opus line.
- Thinking blocks are tied to the producing model and conversation; a changed system prompt, tools or earlier turn can 400 on accounts created from 2026-08-31.
- Opus 5.5 effort default is medium (Opus 5 was high). Re-run effort sweeps. Text between tool calls arrives as empty `thinking` blocks unless `thinking.display` is set.
- `computer_20251124` rejected on the API for Opus 5.5 / Sonnet 5.5 / Haiku 5.5; use `computer_toolset_20260801`.
- Tokenizer from Opus 4.7 onward makes the same text about 30% more tokens than older models.

## Deprecations and retirements (https://platform.claude.com/docs/en/about-claude/model-deprecations)

- Retired: Opus 4 and Sonnet 4 (2026-06-15), Opus 4.1 (2026-08-05), Claude 3 Haiku (2026-04-20), 3.5 Haiku and 3.7 Sonnet (2026-02-19).
- Deprecated, retiring 2026-11-30: `claude-sonnet-4-5-20250929` (use Sonnet 5.5).
- Active but dated: Opus 4.5 not sooner than 2026-11-24; Haiku 4.5 not sooner than 2026-10-15 (that date has passed; the page still lists it Active, so retirement can be announced at any time with notice).
- `claude-mythos-preview` deprecated 2026-06-09.
