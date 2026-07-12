---
title: "Finetuned Language Models Are Zero-Shot Learners (FLAN / Instruction Tuning)"
slug: flan-instruction-tuning-zero-shot
domain: ai-llm
subtopic: fine-tuning
source_type: paper
institution: "Google Research"
authors: ["Jason Wei", "Maarten Bosma", "Vincent Y. Zhao", "Kelvin Guu", "Adams Wei Yu", "Brian Lester", "Nan Du", "Andrew M. Dai", "Quoc V. Le"]
url: "https://arxiv.org/abs/2109.01652"
published: 2021
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [instruction-tuning, flan, zero-shot, fine-tuning]
status: verified
---

# Finetuned Language Models Are Zero-Shot Learners (FLAN / Instruction Tuning)

> **Source:** Google Research · paper · [link](https://arxiv.org/abs/2109.01652) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed (ICLR 2022), foundational paper that established instruction tuning as a distinct fine-tuning paradigm, directly preceding and informing InstructGPT/RLHF work

## Why this matters
The fleet should apply instruction tuning (the FLAN approach) when the goal is generalization — making a model reliably follow novel, unseen natural-language instructions/tasks — rather than specializing it to one narrow task, which is the case where LoRA/task-specific fine-tuning is more appropriate.

## Key claims
- **Instruction tuning defined.** Instruction tuning is fine-tuning a language model on a collection of tasks described via natural-language instructions, distinct from single-task fine-tuning — *§1*.
- **Zero-shot generalization emerges.** A 137B-parameter model (FLAN) instruction-tuned on over 60 NLP tasks substantially improves zero-shot performance on held-out, unseen tasks compared to the unmodified base model — *Abstract*.
- **Beats larger few-shot baselines.** FLAN's zero-shot performance surpasses zero-shot GPT-3 175B on 20 of 25 evaluated tasks, and even outperforms few-shot GPT-3 on several tasks (ANLI, RTE, BoolQ, ARC, OpenbookQA, StoryCloze) — *§4*.
- **Task diversity drives generalization.** Ablations show that the number of distinct task clusters used in instruction tuning is a key factor in zero-shot generalization to new tasks — *§5*.
- **Scale interacts with instruction tuning.** The benefit of instruction tuning is shown to depend on model scale — it helps more at larger scale, and can hurt small models on held-out tasks — *§5*.
- **Templates matter.** Verbalizing tasks as natural-language instruction templates (rather than raw task-specific formats) is what enables cross-task transfer — *§2*.

## Durable principles (the teaching)
1. Diversity of tasks during fine-tuning, not just volume of data, is what produces generalization to unseen instructions.
2. Instruction tuning is a precursor/complement to preference tuning (RLHF/DPO): first teach the model to follow instructions broadly, then align its choices among valid completions.
3. Fine-tuning benefits are scale-dependent — the same recipe can help a large model and hurt a small one; don't assume a technique transfers by model size.
4. Framing tasks uniformly as natural-language instructions is itself a fine-tuning-data-design decision with outsized downstream effect.

## Key quotes (fair use — short)
> "Instruction tuning — finetuning language models on a collection of tasks described via instructions — substantially improves zero-shot performance on unseen tasks." — Abstract

## Applicability
- **Fleet engineering** — Informs how the fleet should construct any custom fine-tuning dataset: cover many task types phrased as explicit instructions rather than one narrow task, if the goal is a general-purpose agent skill rather than a single fixed behavior.
- **RestoreAssist / Synthex** — Relevant if either project ever fine-tunes a smaller open model for internal use (e.g., a cheaper triage model): task diversity in the fine-tuning set, not just S500-corpus volume, would drive generalization to new query types.

## Links & further reading
- [Finetuned Language Models Are Zero-Shot Learners (arXiv:2109.01652)](https://arxiv.org/abs/2109.01652)
