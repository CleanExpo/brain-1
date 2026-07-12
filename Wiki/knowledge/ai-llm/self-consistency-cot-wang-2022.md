---
title: "Self-Consistency Improves Chain of Thought Reasoning in Language Models"
slug: self-consistency-cot-wang-2022
domain: ai-llm
subtopic: reasoning
source_type: paper
institution: "Google Research"
authors: ["Xuezhi Wang", "Jason Wei", "Dale Schuurmans", "Quoc Le", "Ed H. Chi", "Sharan Narang", "Aakanksha Chowdhery", "Denny Zhou"]
url: "https://arxiv.org/abs/2203.11171"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [self-consistency, chain-of-thought, decoding-strategy, majority-vote, reasoning, sampling]
status: verified
---

# Self-Consistency Improves Chain of Thought Reasoning in Language Models

> **Source:** Google Research · paper · [link](https://arxiv.org/abs/2203.11171) · retrieved 2026-07-12
> **Evidence grade:** A1 — Seminal, ICLR-2023-published, highly cited (Google Research); reproducible benchmark results (GSM8K, SVAMP, AQuA, StrategyQA, ARC-challenge).

## Why this matters
Self-consistency is the foundational technique for improving Chain-of-Thought reliability without any model retraining: instead of taking one greedy reasoning path, sample many diverse reasoning paths and take the majority (marginalized) answer. It underpins most modern "reasoning" and test-time-compute methods, including majority-vote and best-of-N sampling used in production agent pipelines.

## Key claims
- **Core method.** Replace greedy single-path decoding in chain-of-thought prompting with sampling a diverse set of reasoning paths, then select the answer most consistent across paths by marginalizing out the sampled reasoning — *Abstract/§3.*
- **Intuition.** Complex reasoning problems typically admit multiple distinct reasoning paths that converge on the same correct answer; correct answers show more path-agreement than incorrect ones — *§1.*
- **GSM8K improvement.** Self-consistency boosts GSM8K accuracy by +17.9 points over standard chain-of-thought prompting — *§4.*
- **Broad benchmark gains.** Also improves SVAMP (+11.0), AQuA (+12.2), StrategyQA (+6.4), and ARC-challenge (+3.9) — *§4.*
- **No extra training or auxiliary model required.** The method is entirely inference-time and unsupervised — it uses only sampling plus a final aggregation/voting step — *§3.*
- **Works across model scales and prompting styles.** Gains hold across multiple LLMs and are complementary to other CoT-improvement techniques — *§4-5.*

## Durable principles (the teaching)
1. Diversity of reasoning traces, aggregated via majority vote, is a cheap and robust way to trade inference compute for accuracy.
2. A single greedy decode from an LLM is a noisy estimate of its "true" answer; sampling reveals the underlying answer distribution.
3. Test-time compute (more samples) can substitute for model-side improvements when task correctness is verifiable or aggregable.
4. This is the direct ancestor of later test-time-compute / deliberation techniques (e.g., o1-style reasoning, best-of-N with reward models).

## Key quotes (fair use — short)
> "We first sample a diverse set of reasoning paths instead of only taking the greedy one... then select the most consistent answer by marginalizing out the sampled reasoning paths." — Abstract

## Applicability
- **Fleet engineering** — Use majority-vote / multi-sample aggregation for any agent decision that is verifiable or has a clear answer format (classification, extraction, numeric answers) to cheaply raise reliability without fine-tuning.
- **RestoreAssist / Synthex** — Applicable to safety-critical scope/equipment-calculation outputs (RA) or content-generation quality gates (Synthex): sample N reasoning paths for a report section and take the consensus answer before it reaches a human-approval gate.

## Links & further reading
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models (arXiv:2203.11171)](https://arxiv.org/abs/2203.11171)
- [Hugging Face paper page](https://huggingface.co/papers/2203.11171)
