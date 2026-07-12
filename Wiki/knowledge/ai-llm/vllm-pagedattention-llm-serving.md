---
title: "Efficient Memory Management for Large Language Model Serving with PagedAttention"
slug: vllm-pagedattention-llm-serving
domain: ai-llm
subtopic: efficiency
source_type: paper
institution: "UC Berkeley (Sky Computing Lab) / Stanford / UCSD / Independent"
authors: ["Woosuk Kwon", "Zhuohan Li", "Siyuan Zhuang", "Ying Sheng", "Lianmin Zheng", "Cody Hao Yu", "Joseph E. Gonzalez", "Hao Zhang", "Ion Stoica"]
url: "https://arxiv.org/abs/2309.06180"
published: 2023
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [vllm, pagedattention, kv-cache, llm-serving, throughput, batching, memory-management]
status: verified
---

# Efficient Memory Management for Large Language Model Serving with PagedAttention

> **Source:** UC Berkeley (Sky Computing Lab) et al. · paper · [link](https://arxiv.org/abs/2309.06180) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed at ACM SOSP 2023 (top-tier systems venue); the resulting vLLM system is open-source, independently benchmarked, and now an industry-standard serving engine used by major inference providers.

## Why this matters
PagedAttention is the core reason self-hosted LLM serving can achieve near-GPU-memory-limit throughput: it applies OS-style virtual-memory paging to the KV cache, eliminating the fragmentation and over-allocation that previously wasted 60-80% of GPU memory and capped batch size (and therefore concurrent-user capacity and cost-per-token) on any serving stack.

## Key claims
- **KV cache memory is the dominant constraint on LLM serving throughput**, and existing systems waste 60-80% of it to fragmentation and over-reservation — Section 1.
- **PagedAttention manages the KV cache in fixed-size, non-contiguous blocks**, analogous to OS virtual memory pages, eliminating internal and external fragmentation — Section 4.
- **vLLM achieves near-zero KV cache waste** and enables flexible memory sharing within and across requests (e.g., for beam search or parallel sampling) — Section 4.4.
- **vLLM improves throughput 2-4x over state-of-the-art systems** (FasterTransformer, Orca) at the same latency level, especially pronounced for longer sequences and larger models — Section 6.
- **Copy-on-write block sharing** allows multiple output sequences from the same prompt to share KV cache memory, cutting memory use for parallel sampling and beam search — Section 4.5.
- **The technique is orthogonal to model architecture** — it is a serving-layer memory manager, applicable to any transformer decoder without retraining.

## Durable principles (the teaching)
1. Systems-level resource management (borrowed directly from OS design) can unlock order-of-magnitude serving efficiency gains without touching model weights or architecture.
2. Memory fragmentation, not raw compute, is frequently the true throughput ceiling in production LLM serving — profile memory before assuming you need a bigger or faster GPU.
3. Decoupling logical sequence layout from physical memory layout (paging) enables both efficiency and new capabilities (cache sharing) simultaneously.
4. Serving-engine choice is as consequential to unit economics as model choice — a suboptimal serving stack can erase the cost benefit of a smaller model.

## Key quotes (fair use — short)
> "vLLM improves the throughput of popular LLMs by 2-4x with the same level of latency." — Abstract

## Applicability
- **Fleet engineering** — vLLM (or a PagedAttention-equivalent serving layer) is the default choice for any self-hosted model in the fleet's build farm or model routing layer; it directly determines cost-per-token and max concurrent-request capacity for self-hosted inference.
- **RestoreAssist / Synthex** — If either product ever self-hosts a fine-tuned model (e.g., a domain-tuned RIA/S500 model) instead of calling a hosted API, PagedAttention-based serving is the mechanism that keeps concurrent-session costs from scaling linearly with active users.

## Links & further reading
- [Efficient Memory Management for Large Language Model Serving with PagedAttention (arXiv:2309.06180)](https://arxiv.org/abs/2309.06180)
- [vLLM project (GitHub)](https://github.com/vllm-project/vllm)
