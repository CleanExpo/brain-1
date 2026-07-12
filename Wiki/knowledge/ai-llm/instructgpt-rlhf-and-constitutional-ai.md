---
title: "Aligning LLMs with Feedback: InstructGPT (RLHF) and Constitutional AI (RLAIF)"
slug: instructgpt-rlhf-and-constitutional-ai
domain: ai-llm
subtopic: alignment
source_type: paper
institution: "OpenAI / Anthropic"
authors: ["Long Ouyang", "Jeff Wu", "Xu Jiang", "et al. (OpenAI)", "Yuntao Bai", "Saurav Kadavath", "Sandipan Kundu", "Amanda Askell", "et al. (Anthropic)"]
url: "https://arxiv.org/abs/2203.02155"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [rlhf, rlaif, alignment, instructgpt, constitutional-ai, fine-tuning, safety]
status: verified
---

# Aligning LLMs with Feedback: InstructGPT (RLHF) and Constitutional AI (RLAIF)

> **Source:** OpenAI (InstructGPT) · Anthropic (Constitutional AI) · papers · [InstructGPT arXiv:2203.02155](https://arxiv.org/abs/2203.02155) · [Constitutional AI arXiv:2212.08073](https://arxiv.org/abs/2212.08073) · retrieved 2026-07-12
> **Evidence grade:** A1 (InstructGPT, peer-reviewed NeurIPS 2022) / A2 (Constitutional AI, Anthropic arXiv preprint, extensively cited/reproduced) — the two dominant paradigms for turning a raw pretrained LM into a helpful, harmless assistant.

## Why this matters
These two papers define how a base LLM becomes a usable assistant. InstructGPT's RLHF pipeline (SFT → reward model → PPO) is the recipe behind ChatGPT-style models; Constitutional AI's RLAIF pipeline (self-critique against written principles, then AI-labeled preference RL) is the recipe behind Claude. The fleet runs almost entirely on Claude, so understanding RLAIF specifically explains observed model behavior (refusals, tone, self-correction patterns) that founder-facing agents encounter daily.

## Key claims
- **(InstructGPT)** Making language models bigger does not make them better at *following intent*; GPT-3-scale models can be untruthful, toxic, or unhelpful because they are not aligned with users — Abstract, §1.
- **(InstructGPT)** The pipeline is: collect labeler demonstrations → supervised fine-tune (SFT) → collect ranked comparisons of model outputs → train a reward model → fine-tune the SFT model against the reward model via PPO (RLHF) — §3.
- **(InstructGPT)** In human evaluations, outputs from the **1.3B-parameter InstructGPT model were preferred over the 175B GPT-3**, despite having 100x fewer parameters — Abstract.
- **(InstructGPT)** Alignment tuning improved truthfulness and reduced toxic generations with only minimal regressions on public NLP benchmarks — §4.
- **(Constitutional AI)** Trains a harmless assistant using **no human labels of harmful outputs** — the only human input is a list of principles ("the constitution") — Abstract.
- **(Constitutional AI)** Two phases: a supervised phase where the model **self-critiques and revises** its own outputs against the constitution, then an RL phase ("RLAIF") where an AI preference model — not humans — labels which of two responses is better, and that signal drives PPO — §3.
- **(Constitutional AI)** This lets harmlessness scale with a written, inspectable rule set rather than an opaque set of human labels, and allows the assistant to explain *why* it refuses a request rather than issuing evasive non-answers — §1, §4.

## Durable principles (the teaching)
1. A model's raw capability (next-token prediction quality) and its alignment (does it do what the user actually wants, safely) are separable axes — you tune for the second one explicitly, you don't get it for free from scale alone.
2. Preference data (rankings), not just demonstrations, is what lets reward modeling correct subtler failure modes than SFT alone can reach.
3. Written, explicit principles (a "constitution") make an alignment process auditable and steerable in a way that opaque human-labeling pipelines are not — directly relevant to any org (like this one) writing down its own operating rules for agents.
4. Self-critique-and-revise is a cheap, scalable substitute for human red-teaming once a model is capable enough to evaluate its own outputs against stated criteria.

## Key quotes (fair use — short)
> "Making language models bigger does not inherently make them better at following a user's intent." — InstructGPT, Abstract
> "The only human oversight is provided through a list of rules or principles, and so we refer to the method as 'Constitutional AI'." — Constitutional AI, Abstract

## Applicability
- **Fleet engineering** — explains why Claude-based agents in this fleet behave the way they do (principle-driven refusals, self-correction, willingness to explain reasoning) and why writing explicit operating rules (CLAUDE.md, standing memory rules) is a legitimate alignment lever, not just documentation.
- **RestoreAssist / Synthex** — Margot's grounded, non-hallucinatory answer style and CARSI's claim-verification/cite-or-cut gates are downstream applications of the same idea: constrain generation against an explicit, inspectable rule set rather than trusting raw model output.

## Links & further reading
- [Training language models to follow instructions with human feedback (arXiv:2203.02155)](https://arxiv.org/abs/2203.02155)
- [Constitutional AI: Harmlessness from AI Feedback (arXiv:2212.08073)](https://arxiv.org/abs/2212.08073)
