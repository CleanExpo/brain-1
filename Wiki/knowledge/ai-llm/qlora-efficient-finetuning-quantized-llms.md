---
title: "QLoRA: Efficient Finetuning of Quantized LLMs"
slug: qlora-efficient-finetuning-quantized-llms
domain: ai-llm
subtopic: fine-tuning
source_type: paper
institution: "University of Washington"
authors: ["Tim Dettmers", "Artidoro Pagnoni", "Ari Holtzman", "Luke Zettlemoyer"]
url: "https://arxiv.org/abs/2305.14314"
published: 2023
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [qlora, quantization, parameter-efficient-fine-tuning, lora, 4-bit]
status: verified
---

# QLoRA: Efficient Finetuning of Quantized LLMs

> **Source:** University of Washington · paper · [link](https://arxiv.org/abs/2305.14314) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed (NeurIPS 2023), reproducible with open-sourced code (artidoro/qlora) and open Guanaco model weights, widely replicated across the field

## Why this matters
The fleet should reach for QLoRA specifically when it wants to fine-tune a large (tens-of-billions-parameter) model on hardware that could never hold the full-precision weights plus gradients — it is the practical answer to "we want LoRA-style fine-tuning but the base model itself doesn't fit in memory."

## Key claims
- **4-bit frozen base, 16-bit adapters.** QLoRA backpropagates gradients through a frozen, 4-bit quantized pretrained model into Low-Rank Adapter (LoRA) weights kept in higher precision — *§1*.
- **65B on a single 48GB GPU.** QLoRA reduces memory use enough to fine-tune a 65B-parameter model on one 48GB GPU while preserving full 16-bit fine-tuning task performance — *Abstract*.
- **NF4 data type.** Introduces 4-bit NormalFloat (NF4), an information-theoretically optimal quantization data type for normally distributed weights — *§3*.
- **Double quantization.** Quantizes the quantization constants themselves to further shrink average memory footprint — *§3*.
- **Paged optimizers.** Uses NVIDIA unified memory paging to manage GPU memory spikes during gradient checkpointing without crashing training — *§3*.
- **Guanaco results.** The resulting Guanaco model family reaches 99.3% of ChatGPT's performance level on the Vicuna benchmark after only 24 hours of fine-tuning on a single GPU — *§5*.

## Durable principles (the teaching)
1. Quantization and parameter-efficient adaptation are complementary, not competing — you can shrink the frozen base and still train a full-rank-equivalent adapter on top of it.
2. Numerically-informed quantization schemes (matching the data type to the actual weight distribution) preserve far more quality than naive uniform quantization.
3. Systems-level memory management (paging, double quantization) is often what turns an algorithmic idea into something that actually runs on available hardware.
4. Extreme compute/memory reduction does not have to trade away fine-tuning quality if the reduction is applied carefully to the right components (base weights, not the trained delta).

## Key quotes (fair use — short)
> "QLoRA backpropagates gradients through a frozen, 4-bit quantized pretrained language model into Low Rank Adapters." — Abstract

## Applicability
- **Fleet engineering** — Enables the fleet to consider fine-tuning larger open-weight base models on modest single-GPU infrastructure rather than defaulting to smaller models or API-only fine-tuning, when a task genuinely needs it.
- **RestoreAssist / Synthex** — Makes domain fine-tuning of a large open base model (e.g., for deep S500/IICRC terminology grounding) financially and infrastructurally feasible without renting multi-GPU clusters.

## Links & further reading
- [QLoRA: Efficient Finetuning of Quantized LLMs (arXiv:2305.14314)](https://arxiv.org/abs/2305.14314)
- [Official code (artidoro/qlora)](https://github.com/artidoro/qlora)
