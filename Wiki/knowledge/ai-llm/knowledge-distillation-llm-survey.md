---
title: "A Survey on Knowledge Distillation of Large Language Models"
slug: knowledge-distillation-llm-survey
domain: ai-llm
subtopic: fine-tuning
source_type: paper
institution: "University of Hong Kong / George Mason University / University of Technology Sydney (multi-institution)"
authors: ["Xiaohan Xu", "Ming Li", "Chongyang Tao", "Tao Shen", "Reynold Cheng", "Jinyang Li", "Can Xu", "Dacheng Tao", "Tianyi Zhou"]
url: "https://arxiv.org/abs/2402.13116"
published: 2024
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex, restoreassist]
tags: [knowledge-distillation, model-compression, survey, small-models]
status: verified
---

# A Survey on Knowledge Distillation of Large Language Models

> **Source:** Multi-institution (Hong Kong / George Mason / UTS et al.) · paper · [link](https://arxiv.org/abs/2402.13116) · retrieved 2026-07-12
> **Evidence grade:** B2 — comprehensive peer-reviewed-style survey synthesizing 120+ prior works; strong secondary-source reliability though individual cited techniques vary in maturity

## Why this matters
The fleet should reach for knowledge distillation when the goal is not "adapt a model's behavior" (LoRA/DPO territory) but "shrink a capability into a smaller, cheaper model to serve" — e.g., turning an expensive frontier-model behavior into a distilled small model that can run affordably at high volume.

## Key claims
- **Distillation as capability transfer.** Knowledge distillation in the LLM era is reframed from pure model compression toward transferring advanced capabilities (reasoning, alignment) from proprietary LLMs (e.g., GPT-4) to smaller open-source student models — *§1*.
- **Three-pillar taxonomy.** The survey organizes LLM distillation methods around algorithms, skill distillation (specific capabilities like reasoning or instruction-following), and verticalization/applications — *§2*.
- **Data augmentation synergy.** A central theme is that distillation is increasingly intertwined with data augmentation — using the teacher LLM to generate rich synthetic training data for the student rather than only matching output distributions — *§3*.
- **Soft-label lineage.** The survey traces the technique's roots to Hinton et al.'s original soft-target distillation formulation before covering LLM-era extensions such as chain-of-thought and instruction distillation — *§2*.
- **Ethical/legal framing.** The authors explicitly flag compliance and licensing concerns around distilling proprietary model outputs into open models — *§6*.
- **Open resource.** The survey maintains an associated GitHub repository tracking distillation papers and methods as a living resource — *§1*.

## Durable principles (the teaching)
1. Distillation and fine-tuning solve different problems: fine-tuning changes what a given model does; distillation transfers what a model can do into a smaller, cheaper model.
2. Teacher-generated synthetic data is now often the actual distillation mechanism, not just logit/soft-label matching.
3. Capability distillation (reasoning, tool use) is a distinct and harder problem than classic compression-style distillation, and needs task-specific evaluation, not just perplexity match.
4. Using a frontier model's outputs to train a smaller model raises licensing/ToS questions that must be checked before adoption, not just a technical exercise.

## Key quotes (fair use — short)
> "Knowledge distillation... plays a pivotal role in transferring advanced capabilities from proprietary LLMs to their open-source counterparts." — Abstract

## Applicability
- **Fleet engineering** — Relevant if the fleet ever wants a cheap, low-latency small model for a narrow high-volume task (e.g., routing/classification) distilled from a larger model's behavior, rather than fine-tuning the large model itself for that role.
- **RestoreAssist / Synthex** — Could inform a future cost-reduction path: distilling Margot's grounded-answer behavior on common S500 queries into a smaller model for high-volume, low-stakes triage, reserving the full model for complex cases — with licensing checked first per the survey's own caution.

## Links & further reading
- [A Survey on Knowledge Distillation of Large Language Models (arXiv:2402.13116)](https://arxiv.org/abs/2402.13116)
