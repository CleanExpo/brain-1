---
title: "Attention Is All You Need"
slug: attention-is-all-you-need
domain: ai-llm
subtopic: transformers
source_type: paper
institution: "Google Brain / Google Research / University of Toronto"
authors: ["Ashish Vaswani", "Noam Shazeer", "Niki Parmar", "Jakob Uszkoreit", "Llion Jones", "Aidan N. Gomez", "Lukasz Kaiser", "Illia Polosukhin"]
url: "https://arxiv.org/abs/1706.03762"
published: 2017
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [transformer, self-attention, architecture, seq2seq, positional-encoding, foundational]
status: verified
---

# Attention Is All You Need

> **Source:** Google Brain / Google Research / University of Toronto · paper (NeurIPS 2017) · [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed at NeurIPS 2017, the single most-cited paper in modern AI, independently reproduced in every major LLM codebase in existence.

## Why this matters
Every model the fleet calls (Claude, GPT, Gemini, Llama) is a descendant of the architecture introduced here. Understanding self-attention and why it replaced recurrence is the baseline literacy needed to reason about context windows, latency, positional limits, and why "just add more context" has real compute costs.

## Key claims
- **The Transformer** is a sequence-transduction architecture built entirely on attention mechanisms, dispensing with recurrence and convolutions — §1, §3.
- **Scaled dot-product attention**, `Attention(Q,K,V) = softmax(QK^T/√d_k)V`, lets every token attend directly to every other token in a sequence in O(1) sequential operations, versus O(n) for RNNs — §3.2.
- **Multi-head attention** runs several attention functions in parallel over learned linear projections, letting the model jointly attend to information from different representation subspaces — §3.2.2.
- **Positional encodings** (sinusoidal) are injected additively because the architecture has no inherent notion of token order — §3.5.
- The base model reached **28.4 BLEU** on WMT 2014 En→De (a >2 BLEU improvement over prior best) and a new single-model state of the art of **41.8 BLEU** on WMT 2014 En→Fr, trained in 3.5 days on 8 GPUs — §4, Table 2.
- Self-attention layers are more parallelizable and connect all positions with a constant number of sequential operations, directly enabling the training-throughput gains that made large-scale pretraining economical — §4, Table 1.

## Durable principles (the teaching)
1. Replacing sequential recurrence with parallel attention is what made training on today's data/compute scale possible — this is the architectural unlock behind every subsequent scaling result.
2. Attention is a general mechanism for relating arbitrary positions in a sequence — it generalizes beyond text to images, audio, and tool-call sequences (why "attention" reappears across every modality).
3. Context length and quadratic attention cost are two sides of the same design choice — every engineering tradeoff around long-context and retrieval traces back to this O(n²) cost.
4. Architecture-level decisions (how tokens see each other) determine what an entire ecosystem of downstream techniques (fine-tuning, RAG, agents) can and cannot do cheaply.

## Key quotes (fair use — short)
> "We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely." — Abstract

## Applicability
- **Fleet engineering** — grounds every architectural decision about context-window budgeting, why longer prompts cost more compute quadratically, and why chunking/retrieval (not just "bigger context") is the right lever for large corpora.
- **RestoreAssist / Synthex** — the S500-grounded RAG pipeline and Synthex's media/agent tooling both sit on top of transformer-based encoders and generators; this paper is the reason retrieval + attention-based generation composes cleanly.

## Links & further reading
- [Attention Is All You Need (arXiv:1706.03762)](https://arxiv.org/abs/1706.03762)
- [HTML full text, latest revision](https://arxiv.org/html/1706.03762v7)
