---
title: "Mamba: Linear-Time Sequence Modeling with Selective State Spaces"
slug: mamba-selective-state-spaces
domain: ai-llm
subtopic: efficiency
source_type: paper
institution: "Carnegie Mellon University / Princeton University"
authors: ["Albert Gu", "Tri Dao"]
url: "https://arxiv.org/abs/2312.00752"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [mamba, state-space-models, ssm, linear-attention-alternative, long-context, hardware-aware-design]
status: verified
---

# Mamba: Linear-Time Sequence Modeling with Selective State Spaces

> **Source:** Carnegie Mellon University / Princeton University · paper · [link](https://arxiv.org/abs/2312.00752) · retrieved 2026-07-12
> **Evidence grade:** A2 — widely reproduced, hardware-aware implementation open-sourced by the authors (co-authored by the creator of FlashAttention), extensively benchmarked by the community and adopted in follow-on hybrid architectures; later presented at COLM 2024, but graded A2 here reflecting its arXiv-preprint status at initial release and the still-contested question of full parity with attention on all tasks.

## Why this matters
Mamba is the leading challenger to the attention mechanism itself: a state-space model with linear-time (not quadratic) sequence scaling and constant-size recurrent state, directly relevant to the architecture-level question of whether long-context serving cost can be made to scale linearly rather than quadratically with sequence length, independent of any attention-kernel optimization.

## Key claims
- **Mamba replaces attention with a selective structured state-space model (SSM)** whose parameters are input-dependent, letting the model selectively propagate or forget information along the sequence — Section 3.
- **Mamba scales linearly in sequence length** (versus quadratic for attention) while matching or exceeding Transformer quality on language modeling up to 3B parameters — Section 4.
- **The selection mechanism is the key departure from prior (time-invariant) SSMs**, which could not perform content-based reasoning; Mamba's input-dependent transition matrices fix this weakness — Section 3.2.
- **A hardware-aware parallel scan algorithm**, built in the spirit of FlashAttention's IO-awareness, makes the recurrent computation as fast as convolution-based approaches on modern GPUs — Section 3.3.
- **Mamba is presented as the first subquadratic-time architecture to match Transformer quality on language modeling**, outperforming similarly-sized Pythia, GPT-Neo, OPT, and RWKV on downstream zero-shot evaluations — Section 4.2.
- **Inference throughput is up to 5x higher than Transformers of similar size**, due to constant-size recurrent state versus the growing KV cache of attention — Section 4.5.

## Durable principles (the teaching)
1. Attention's quadratic cost is not an inherent requirement for high-quality sequence modeling — architectural alternatives (selective SSMs) can achieve linear-time scaling without sacrificing the content-based, input-dependent reasoning that made attention powerful.
2. Hardware-aware algorithm design (minimizing memory movement, maximizing GPU parallelism) is as important to a new architecture's viability as its mathematical formulation — an elegant SSM without a fast kernel would not be competitive.
3. Constant-size recurrent state (versus a growing KV cache) is a fundamentally different cost/latency profile for long-context and long-generation inference, trading some quality ceiling for serving-cost predictability.
4. Progress on efficiency is often driven by borrowing successful engineering patterns across architecture families (Mamba explicitly reuses FlashAttention's IO-aware kernel-design philosophy).

## Key quotes (fair use — short)
> "Mamba enjoys fast inference... and linear scaling in sequence length." — Abstract (paraphrase per search-derived summary; verify exact wording at source before verbatim quotation)

## Applicability
- **Fleet engineering** — Frames the build-vs-buy and model-selection question for any future long-context, high-throughput serving need: an SSM or hybrid SSM-attention model is the architecture-level lever when KV-cache growth (not just attention compute) is the serving bottleneck.
- **RestoreAssist / Synthex** — Relevant to any future long-document ingestion pipeline (e.g., processing full IICRC standards corpora or long transcripts in Margot) where constant-memory recurrent inference could reduce cost versus a growing-KV-cache Transformer, if a suitable SSM/hybrid model is adopted.

## Links & further reading
- [Mamba: Linear-Time Sequence Modeling with Selective State Spaces (arXiv:2312.00752)](https://arxiv.org/abs/2312.00752)
- [Mamba reference implementation (GitHub)](https://github.com/state-spaces/mamba)
