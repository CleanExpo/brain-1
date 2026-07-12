---
title: "Mixture-of-Agents Enhances Large Language Model Capabilities"
slug: moa-mixture-of-agents-arxiv-2406-04692
domain: agent-engineering
subtopic: moa
source_type: paper
institution: "Together AI / Duke University / University of Chicago / Stanford University"
authors: ["Junlin Wang", "Jue Wang", "Ben Athiwaratkun", "Ce Zhang", "James Zou"]
url: "https://arxiv.org/abs/2406.04692"
published: 2024
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [mixture-of-agents, moa, layered-ensemble, multi-model, swarm]
status: verified
---

# Mixture-of-Agents Enhances Large Language Model Capabilities

> **Source:** arXiv (preprint) · paper · [link](https://arxiv.org/abs/2406.04692) · retrieved 2026-07-12
> **Evidence grade:** A2 — original peer-reviewable arXiv preprint with reproducible benchmarks (AlpacaEval 2.0, MT-Bench, FLASK); primary source, methodology and results independently checkable, single-paper corroboration only.

## Why this matters
This is the paper the operator was referencing when describing the "MoA / nexus swarm" model: a layered architecture where multiple LLM agents propose in parallel and successive layers refine prior outputs, beating single-frontier-model baselines using only open models. It is the canonical citation for why Pi-CEO's fan-out-then-synthesize pattern (Board/council-style deliberation) outperforms a single large call.

## Key claims
- **Layered construction.** MoA stacks multiple layers, each containing several LLM "agents"; each agent in layer *n+1* takes all agents' outputs from layer *n* as auxiliary context when generating its own response — *§3, Methodology*.
- **Collaborativeness-of-LLMs phenomenon.** Models tend to generate better responses when they can see other models' outputs, even weaker models tend to improve strong models' final answers when used as intermediate proposers — *§2*.
- **State-of-the-art result with open models only.** The MoA configuration achieves 65.1% on AlpacaEval 2.0 versus 57.5% for GPT-4 Omni, using only open-source models as agents — *Abstract, §4*.
- **Role specialization: proposers vs. aggregators.** Some models are more effective as "proposers" (generating diverse candidate answers) while others are more effective as "aggregators" (synthesizing candidates into a single high-quality response) — *§3.2*.
- **Diminishing returns with layer depth.** Performance gains from adding more layers plateau after a small number of layers, informing how deep a MoA/swarm stack needs to be before returns flatten — *§4.3*.
- **Cost/latency tradeoff is explicit.** The paper reports both quality and cost/latency implications of multi-agent layering versus a single large-model call — *§5*.

## Durable principles (the teaching)
1. Parallel proposal + synthesis beats a single best model, even when the synthesizer is not the strongest individual model.
2. Diversity of proposers matters more than raw individual model strength — a swarm of moderate models plus a good aggregator can out-perform one frontier model.
3. Layering has diminishing returns — design for 2-4 effective layers, not unbounded depth.
4. Role differentiation (proposer vs. aggregator) should be an explicit architectural choice, not incidental.

## Key quotes
> "MoA... achieves a score of 65.1% compared to 57.5% by GPT-4 Omni" — Abstract.

## Applicability
- **Fleet engineering (Pi-CEO/Pi-Dev-Ops)** — Directly grounds the Board/boardroom-style fan-out-then-synthesize skill: multiple panellist agents propose, a synthesizer agent aggregates; justifies why fan-out to 2-4 models beats a single high-effort call for high-stakes decisions.
- **Synthex** — Motivates using cheaper/diverse proposer models for content variant generation with a stronger aggregator model doing final selection/synthesis, reducing cost while preserving or improving quality versus one large model call.

## Links & further reading
- [Mixture-of-Agents Enhances Large Language Model Capabilities (arXiv:2406.04692)](https://arxiv.org/abs/2406.04692)
