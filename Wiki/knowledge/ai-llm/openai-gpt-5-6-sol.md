---
title: "GPT-5.6 Sol / Terra / Luna and official prompting guidance"
slug: openai-gpt-5-6-sol
domain: ai-llm
subtopic: models
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://openai.com/index/gpt-5-6/"
published: 2026-07-09
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [gpt-5-6, sol, terra, luna, openai, codex, prompting, reasoning-effort]
status: verified
---

# GPT-5.6 Sol / Terra / Luna and official prompting guidance

> **Source:** OpenAI · launch + API prompting guide + model-routing guide · [launch](https://openai.com/index/gpt-5-6/) · [prompting](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6) · [routing](https://developers.openai.com/api/docs/guides/latest-model) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party product and API documentation.

## Key claims
- **Launched 9 July 2026** in three variants: **Sol** (flagship), **Terra** (balanced), **Luna** (cost-efficient). Launch pricing per 1M tokens: Sol $5/$30, Terra $2.50/$15, Luna $1/$6.
- **Routing rule:** the `gpt-5.6` alias **defaults to Sol**. Pin Terra or Luna explicitly for cost-sensitive workloads.
- **Front-end is an explicitly documented strength:** the model can "inspect and refine the rendered result" rather than merely generating code, and on design tasks "creates tasteful, ergonomic, and functional interfaces." Coding: "a new state of the art at 80" on the Artificial Analysis Coding Agent Index at "less than half the output tokens."
- **Official prompting guidance is in the API docs, not the Cookbook** — there is no GPT-5.6 Cookbook article.

## The four rules worth adopting
1. **Migration:** keep your current reasoning effort as baseline, then **test that setting and one level lower**. 5.6's efficiency gains often mean you can step down. `max` is "reserve for the hardest quality-first workloads; do not recommend it globally."
2. **Diagnose before escalating:** *"Before increasing reasoning effort, check whether the prompt is missing a success criterion, dependency rule, tool-routing rule, or verification loop."*
3. **Verbosity is a parameter, not prose** — `text.verbosity` (`low`/`medium`/`high`). Set globally, override per task.
4. **Sparse tool preambles:** *"Before tool calls for a multi-step task, send a one- or two-sentence user-visible update that states the first step. During the task, update only when a major phase begins or a finding changes the plan."* Do not narrate routine tool calls.

Plus: **describe the destination rather than prescribing every step**, and define stop rules explicitly (retry / fallback / abstain / ask / stop).

## OpenAI's documented front-end stack recommendation
"Next.js (TypeScript), React, HTML" + "Tailwind CSS, shadcn/ui, Radix Themes" + icons "Material Symbols, Heroicons, Lucide" + "Motion" + typefaces "Inter, Geist, Mona Sans, IBM Plex Sans, Manrope". Note this is a **GPT-5-era cookbook document**, not Sol-specific. — https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_frontend

## Unverified
A note on the launch page referenced a **30 July 2026 price reduction (Sol −80%, Terra −20%)** that could not be corroborated against a separate pricing page. **Verify current pricing before budgeting.**

## Cross-cutting convergence
Anthropic and OpenAI now give the same meta-advice: **describe the destination, not the steps**, and invest in success criteria, verification loops and explicit boundaries rather than longer prompts. Prompt libraries written for the previous model generation are likely a **net negative** on both platforms. — see [[anthropic-prompting-claude-fable-5]]
