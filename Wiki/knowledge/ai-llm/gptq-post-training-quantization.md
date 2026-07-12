---
title: "GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers"
slug: gptq-post-training-quantization
domain: ai-llm
subtopic: efficiency
source_type: paper
institution: "IST Austria / ETH Zurich"
authors: ["Elias Frantar", "Saleh Ashkboos", "Torsten Hoefler", "Dan Alistarh"]
url: "https://arxiv.org/abs/2210.17323"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [quantization, gptq, post-training-quantization, model-compression, inference-cost, single-gpu-deployment]
status: verified
---

# GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers

> **Source:** IST Austria / ETH Zurich · paper · [link](https://arxiv.org/abs/2210.17323) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed at ICLR 2023; the method is open-sourced, independently reproduced across thousands of downstream quantized model releases (Hugging Face Hub), and is a de facto industry standard alongside AWQ/bitsandbytes.

## Why this matters
GPTQ is the canonical answer to "how do we shrink a trained model's memory and compute footprint without retraining it," directly explaining the cost/latency lever of running a 4-bit-quantized model on a single consumer or mid-tier GPU instead of a multi-GPU fleet at FP16 — a first-order decision in any model-tier / cost-routing choice.

## Key claims
- **GPTQ is a one-shot weight quantization method using approximate second-order (Hessian) information**, requiring no retraining or fine-tuning — Section 3.
- **A 175B-parameter model can be quantized to 3-4 bits per weight in approximately 4 GPU-hours**, with negligible accuracy degradation on language modeling benchmarks — Section 4.
- **Quantization to 4 bits enables a 175B model to run inference on a single high-end GPU**, versus requiring multiple GPUs at FP16 — Section 1.
- **End-to-end inference speedups of ~3.25x on A100 GPUs and ~4.5x on cost-effective A6000 GPUs** are demonstrated with custom quantized kernels — Section 5.
- **The method remains usable, though lossy, even at extreme 2-bit or ternary quantization**, more than doubling the compression achieved by prior one-shot methods at comparable accuracy — Section 4.3.
- **Quantization is layer-wise and greedy**, correcting for quantization error in later weights using the Hessian of remaining (unquantized) weights, avoiding the cost of full retraining-based quantization-aware training.

## Durable principles (the teaching)
1. Post-training quantization (no retraining required) can recover most of the benefit of quantization-aware training at a fraction of the cost — useful whenever retraining access or budget is unavailable.
2. Second-order (curvature) information about the loss landscape, not just weight magnitude, is what makes aggressive quantization (3-4 bit) preserve accuracy.
3. Precision is a tunable cost dial independent of model capability — the same weights can serve different cost/latency/quality points depending on the bit-width chosen at deploy time.
4. Custom low-bit inference kernels (not just the quantization algorithm) are required to actually realize the wall-clock speedup — quantization without kernel support only saves memory, not time.

## Key quotes (fair use — short)
> "GPTQ can quantize GPT models with 175 billion parameters in approximately four GPU hours... reducing the bitwidth down to 3 or 4 bits per weight." — Abstract

## Applicability
- **Fleet engineering** — Quantization tier (FP16 vs. 4-bit GPTQ/AWQ) is a direct cost-routing lever for any self-hosted model in the build farm; use as the default framing when deciding "do we need a bigger GPU or a smaller model."
- **RestoreAssist / Synthex** — If self-hosting domain-tuned models (e.g., for on-prem or cost-sensitive deployments), GPTQ-style quantization is the mechanism that makes single-GPU or edge deployment of a capable model financially viable rather than a multi-GPU cluster.

## Links & further reading
- [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers (arXiv:2210.17323)](https://arxiv.org/abs/2210.17323)
- [GPTQ reference implementation (GitHub)](https://github.com/IST-DASLab/gptq)
