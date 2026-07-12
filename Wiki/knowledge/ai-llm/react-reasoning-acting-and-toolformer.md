---
title: "ReAct: Synergizing Reasoning and Acting in Language Models & Toolformer"
slug: react-reasoning-acting-and-toolformer
domain: ai-llm
subtopic: agents
source_type: paper
institution: "Princeton University / Google Research (ReAct) · Meta AI (Toolformer)"
authors: ["Shunyu Yao", "Jeffrey Zhao", "Dian Yu", "Nan Du", "et al. (ReAct)", "Timo Schick", "Jane Dwivedi-Yu", "et al. (Toolformer)"]
url: "https://arxiv.org/abs/2210.03629"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [react, agents, tool-use, toolformer, reasoning, function-calling]
status: verified
---

# ReAct: Synergizing Reasoning and Acting in Language Models & Toolformer

> **Source:** Princeton University / Google Research (ReAct, ICLR 2023) · Meta AI (Toolformer, NeurIPS 2023) · papers · [ReAct arXiv:2210.03629](https://arxiv.org/abs/2210.03629) · [Toolformer arXiv:2302.04761](https://arxiv.org/abs/2302.04761) · retrieved 2026-07-12
> **Evidence grade:** A1 — both peer-reviewed (ICLR 2023 / NeurIPS 2023); ReAct is the direct ancestor of today's tool-calling agent loops, Toolformer the direct ancestor of self-supervised tool-use training.

## Why this matters
Every agent in this fleet that alternates between "think," "call a tool," and "observe the result" — MCP tool loops, browser automation, Linear/Supabase/Railway calls — is running the ReAct loop. Toolformer explains how models can learn *when* to call a tool in the first place rather than being hand-prompted every time.

## Key claims
- **(ReAct)** Prompts the LLM to generate **interleaved reasoning traces and task-specific actions**, rather than reasoning-only (chain-of-thought) or acting-only baselines — Abstract, §2.
- **(ReAct)** Reasoning traces help the model **induce, track, and update action plans and handle exceptions**, while actions let it interface with external sources (knowledge bases, environments/APIs) to gather information the model itself doesn't have — Abstract.
- **(ReAct)** Evaluated on four diverse benchmarks (QA, fact verification, text games, web navigation), ReAct **outperforms reasoning-only and acting-only baselines**, and produces more interpretable, human-alignable trajectories — Abstract, §3.
- **(ReAct)** Directly addresses hallucination and error-propagation problems seen in pure chain-of-thought reasoning, because actions ground the trajectory in real external observations instead of the model's own unchecked assumptions — §1.
- **(Toolformer)** Language models can **teach themselves to use external tools** (calculator, Q&A system, two search engines, translation system, calendar) via simple APIs, in a **self-supervised** way requiring only a handful of demonstrations per API — Abstract.
- **(Toolformer)** The model decides **which API to call, when to call it, what arguments to pass, and how to incorporate the result** into future token prediction — Abstract, §2.
- **(Toolformer)** Achieves substantially improved zero-shot performance across downstream tasks, often competitive with much larger models that lack tool access — Abstract.

## Durable principles (the teaching)
1. Interleaving "think" and "act" steps, with real observations fed back in, is strictly more reliable than either pure reasoning or pure action-without-reflection — the formal justification for the observe-plan-act loop every agent framework (including this fleet's dispatcher/tao skills) implements.
2. Grounding a reasoning trajectory in real tool outputs is itself an error-correction mechanism: wrong assumptions get falsified by observations before they compound into a wrong final answer.
3. Tool use doesn't have to be hard-coded into every prompt — a model can learn, from examples, when calling a tool beats guessing, which is the argument for giving agents well-documented tools and trusting selection rather than exhaustively scripting every branch.

## Key quotes (fair use — short)
> "Reasoning traces help the model induce, track, and update action plans as well as handle exceptions, while actions allow it to interface with... external sources... to gather additional information." — ReAct, Abstract

## Applicability
- **Fleet engineering** — the theoretical basis for the fleet's MCP tool-calling loops, browser-driven agents, and multi-step task execution (dispatcher-core, tao-loop) — think, call a tool, observe, correct course.
- **RestoreAssist / Synthex** — Margot's tool-suite (RA Live Teacher confirm-before-write pattern) and Synthex's media/tool pipeline both implement a ReAct-style interleave of reasoning and grounded tool calls rather than one-shot generation.

## Links & further reading
- [ReAct: Synergizing Reasoning and Acting in Language Models (arXiv:2210.03629)](https://arxiv.org/abs/2210.03629)
- [Toolformer: Language Models Can Teach Themselves to Use Tools (arXiv:2302.04761)](https://arxiv.org/abs/2302.04761)
