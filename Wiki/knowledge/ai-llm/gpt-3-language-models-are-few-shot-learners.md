---
title: "Language Models are Few-Shot Learners (GPT-3)"
slug: gpt-3-language-models-are-few-shot-learners
domain: ai-llm
subtopic: prompting
source_type: paper
institution: "OpenAI"
authors: ["Tom B. Brown", "Benjamin Mann", "Nick Ryder", "Melanie Subbiah", "et al."]
url: "https://arxiv.org/abs/2005.14165"
published: 2020
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [gpt-3, few-shot-learning, in-context-learning, scale, prompting, decoder-only]
status: verified
---

# Language Models are Few-Shot Learners (GPT-3)

> **Source:** OpenAI · paper (NeurIPS 2020) · [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed at NeurIPS 2020, the paper that established in-context/few-shot learning as a first-class capability of scaled decoder-only LLMs.

## Why this matters
This is the paper that proved you can steer a large model's behavior purely through the prompt — no gradient update, no fine-tuning — which is the entire premise behind system prompts, few-shot exemplars in agent tool-calling, and every "prompt engineering" practice the fleet relies on.

## Key claims
- GPT-3 is a **175-billion-parameter autoregressive language model**, 10x larger than any prior non-sparse LM at publication — Abstract.
- The model is evaluated **without any gradient updates or fine-tuning**; tasks and few-shot demonstrations are specified purely via text interaction at inference time — Abstract, §1.
- GPT-3 achieves strong performance across translation, question-answering, cloze tasks, and on-the-fly reasoning tasks (word unscrambling, using novel words, 3-digit arithmetic) using only in-context examples — §3.
- The **gap between zero-, one-, and few-shot performance grows with model scale**, suggesting larger models are more proficient in-context (meta-)learners — §3, Fig. 1.1.
- The paper explicitly identifies datasets/settings where few-shot GPT-3 still struggles, and flags methodological concerns from training on large web corpora (contamination) — §4, §5.

## Durable principles (the teaching)
1. Capability can emerge from scale + the right training objective without any change to the learning algorithm itself — a core argument for why "just scale it" was a defensible research bet.
2. In-context learning (showing examples in the prompt) is a distinct skill from supervised fine-tuning, and it strengthens with scale — the theoretical basis for few-shot prompting patterns used across the fleet's agent prompts.
3. Model evaluation must separate "what the base model can do zero-shot" from "what it can do with a few well-chosen exemplars" — informs how the fleet designs prompt templates and evals.

## Applicability
- **Fleet engineering** — directly grounds prompt-engineering practice: few-shot exemplars in system prompts, tool-definition phrasing, and the expectation that larger/better models need less hand-holding per task.
- **RestoreAssist / Synthex** — Margot's grounded S500 answers and Synthex's copy/content generation both lean on in-context steering (exemplars, style guides) rather than fine-tuning, which is exactly the capability this paper demonstrates and measures.

## Links & further reading
- [Language Models are Few-Shot Learners (arXiv:2005.14165)](https://arxiv.org/abs/2005.14165)
