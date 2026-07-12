---
title: "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"
slug: chain-of-thought-prompting
domain: ai-llm
subtopic: prompting
source_type: paper
institution: "Google Research, Brain Team"
authors: ["Jason Wei", "Xuezhi Wang", "Dale Schuurmans", "Maarten Bosma", "et al."]
url: "https://arxiv.org/abs/2201.11903"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [chain-of-thought, prompting, reasoning, in-context-learning, emergence]
status: verified
---

# Chain-of-Thought Prompting Elicits Reasoning in Large Language Models

> **Source:** Google Research, Brain Team · paper (NeurIPS 2022) · [arXiv:2201.11903](https://arxiv.org/abs/2201.11903) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed at NeurIPS 2022, the founding paper of the reasoning-prompting literature (self-consistency, tree-of-thought, ReAct all build on it).

## Why this matters
This paper is the empirical basis for "show your work" prompting — every agent in the fleet that is asked to reason step by step, plan before acting, or explain its answer before committing is applying the technique validated here.

## Key claims
- **Chain-of-thought prompting** provides a few exemplars where the reasoning process (intermediate steps) is written out explicitly, not just the final answer — §1, §3.
- This reasoning ability **emerges naturally in sufficiently large models**; the technique showed little to no benefit in small models and substantial benefit only past a certain scale threshold — §3.1, Fig. 4.
- Experiments across arithmetic, commonsense, and symbolic reasoning benchmarks show CoT prompting **significantly improves accuracy** over standard few-shot prompting — §3.
- On the GSM8K arithmetic benchmark, CoT prompting with a sufficiently large PaLM model matched or exceeded prior fine-tuned state-of-the-art approaches, using only prompting — §3.2.
- The gains are attributed to **decomposition**: breaking a multi-step problem into intermediate steps allocates more effective computation to the problem and produces an interpretable trace of the model's reasoning — §1, §5.

## Durable principles (the teaching)
1. How you prompt a model changes what capability it exposes — CoT doesn't add new knowledge, it restructures how existing capability is elicited.
2. Reasoning-eliciting techniques are scale-dependent — a technique validated on a large frontier model may not transfer to a smaller/cheaper model, which matters when picking a model tier for a reasoning-heavy task.
3. An explicit intermediate trace is both a performance lever and an auditability tool — the same trace that improves accuracy also gives a human (or another agent) something concrete to review before acting on the output.

## Key quotes (fair use — short)
> "We explore how generating a chain of thought — a series of intermediate reasoning steps — significantly improves the ability of large language models to perform complex reasoning." — Abstract

## Applicability
- **Fleet engineering** — directly grounds "think step by step before answering" and plan-then-act prompt patterns used across judge/spec/review skills, and explains why reasoning-heavy tasks benefit from a higher-tier model.
- **RestoreAssist / Synthex** — Margot's grounded multi-step answers (retrieve → reason over S500 sections → answer) and any agent workflow that must justify a recommendation (safety engine, PPE derivation) rely on this same explicit-reasoning-trace pattern for both accuracy and auditability.

## Links & further reading
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models (arXiv:2201.11903)](https://arxiv.org/abs/2201.11903)
