---
title: "LoRA: Low-Rank Adaptation of Large Language Models"
slug: lora-low-rank-adaptation
domain: ai-llm
subtopic: fine-tuning
source_type: paper
institution: "Microsoft Corporation"
authors: ["Edward J. Hu", "Yelong Shen", "Phillip Wallis", "Zeyuan Allen-Zhu", "Yuanzhi Li", "Shean Wang", "Lu Wang", "Weizhu Chen"]
url: "https://arxiv.org/abs/2106.09685"
published: 2021
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [lora, parameter-efficient-fine-tuning, low-rank-adaptation, peft]
status: verified
---

# LoRA: Low-Rank Adaptation of Large Language Models

> **Source:** Microsoft Corporation · paper · [link](https://arxiv.org/abs/2106.09685) · retrieved 2026-07-12
> **Evidence grade:** A1 — seminal peer-reviewed paper (ICLR 2022), directly reproducible, since become the de facto industry-standard PEFT method with 20,000+ citations and universal library support (Hugging Face PEFT, etc.)

## Why this matters
The fleet should fine-tune (rather than prompt/RAG) when a task needs a stable, repeatable behavioral shift baked into weights — e.g., a fixed output format or domain style — and LoRA is the default mechanism because it makes that shift affordable on commodity hardware instead of requiring full-parameter retraining.

## Key claims
- **Low intrinsic rank hypothesis.** Weight updates during model adaptation have a low "intrinsic rank," so they can be well-approximated by a product of two much smaller low-rank matrices — *§ Introduction*.
- **Frozen base + injected adapters.** LoRA freezes the pre-trained weights and injects trainable rank-decomposition matrices (A, B) into each layer of the Transformer architecture, training only those — *§4*.
- **Massive parameter reduction.** For GPT-3 175B, LoRA reduces trainable parameters by up to 10,000x and GPU memory requirement by 3x compared to full fine-tuning — *§1*.
- **No added inference latency.** Because the low-rank matrices can be merged into the frozen weights at deployment, LoRA introduces no extra inference-time compute compared to a fully fine-tuned model — *§4.2*.
- **Comparable or better quality.** LoRA matches or exceeds full fine-tuning quality on RoBERTa, DeBERTa, GPT-2, and GPT-3 despite training far fewer parameters — *§5*.
- **Task-switching efficiency.** Because adapters are small, many task-specific LoRA modules can be swapped in/out of a single frozen base model, enabling efficient multi-tenant serving — *§1*.

## Durable principles (the teaching)
1. Most of the useful signal in a fine-tuning update lives in a low-dimensional subspace — you rarely need to move every parameter to change model behavior.
2. Freezing the base model and training a small delta is both cheaper and safer (less catastrophic forgetting risk) than full fine-tuning.
3. A fine-tuning method's deployment cost (memory, latency, storage per task) matters as much as its training cost — LoRA optimizes for both.
4. Adapter-style fine-tuning composes: one base model can serve many specialized behaviors as swappable, storage-cheap modules.

## Key quotes (fair use — short)
> "We propose Low-Rank Adaptation, or LoRA, which freezes the pretrained model weights and injects trainable rank decomposition matrices into each layer of the Transformer architecture." — Abstract

## Applicability
- **Fleet engineering** — LoRA is the baseline technique when a fleet agent needs a persistent, low-cost specialization (e.g., a house style, a constrained output schema) that prompting can't reliably enforce at scale; train/store one small adapter per specialization rather than a full model copy.
- **RestoreAssist / Synthex** — Enables cheap, per-brand or per-domain adapters (e.g., a RestoreAssist S500-terminology adapter, a Synthex brand-voice adapter) on a shared base model without the storage/compute cost of separate full-weight models per client.

## Links & further reading
- [LoRA: Low-Rank Adaptation of Large Language Models (arXiv:2106.09685)](https://arxiv.org/abs/2106.09685)
