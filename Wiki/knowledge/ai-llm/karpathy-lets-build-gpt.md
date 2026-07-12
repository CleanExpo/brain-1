---
title: "Let's Build GPT: From Scratch, in Code, Spelled Out"
slug: karpathy-lets-build-gpt
domain: ai-llm
subtopic: transformers
source_type: lecture
institution: "Andrej Karpathy (independent, ex-OpenAI/Tesla)"
authors: ["Andrej Karpathy"]
url: "https://www.youtube.com/watch?v=kCc8FmEb1nY"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [transformer, self-attention, gpt, nanogpt, tokenization, pytorch, decoder-only]
status: verified
---

# Let's Build GPT: From Scratch, in Code, Spelled Out

> **Source:** Andrej Karpathy · lecture (YouTube, 1h56m) · [link](https://www.youtube.com/watch?v=kCc8FmEb1nY) · retrieved 2026-07-12
> **Evidence grade:** A2 — completely reliable source (Karpathy: founding OpenAI member, former Tesla AI director, "Neural Networks: Zero to Hero" series creator); content is a from-scratch, line-by-line implementation directly reproducing the "Attention Is All You Need" architecture, independently confirmed by Karpathy's own announcement thread and the resulting public nanoGPT repo.

## Why this matters
This is the canonical "read the code, not just the paper" grounding for how a decoder-only transformer actually executes — the same core loop (tokenize → embed → self-attend → MLP → unembed → sample) that underlies every production LLM call the fleet makes.

## Key claims
- **A transformer language model is a next-token predictor trained on cross-entropy loss over a shifted-by-one target sequence** — the entire "intelligence" of GPT reduces to this one objective at training time.
- **Self-attention is a communication mechanism between token positions**, implemented as a weighted aggregation where weights come from query·key affinity, masked to be causal (a token can only "look at" earlier tokens) — *demonstrated live via the `torch.tril` masking trick, ~timestamp 30-45min.*
- **Multi-head attention runs several independent attention "conversations" in parallel** and concatenates the results, giving the model multiple representation subspaces simultaneously rather than one.
- **Scaling depth requires two specific stabilizers**: residual (skip) connections so gradients have an unimpeded path back to the input, and LayerNorm to keep activations well-conditioned as blocks stack — without both, deep transformer training diverges.
- **The feed-forward (MLP) sublayer is where per-token "thinking" happens** — attention moves information between positions, the MLP then processes each position's vector independently and identically.
- **Dropout, weight decay, and learning-rate warmup/decay are not optional extras** — they are load-bearing for getting a small transformer to actually converge on limited data (demonstrated on the tiny Shakespeare corpus).
- **The whole model, trained from random init to a coherent Shakespeare-imitator, is ~100 lines of PyTorch** — nanoGPT — proving the architectural core of GPT-3/4-class models is not exotic, only the scale is.

## Durable principles (the teaching)
1. Build the smallest version that can possibly work first (bigram model), then add exactly one capability at a time (positional embeddings → single-head attention → multi-head → blocks → residual/LayerNorm) and verify loss drops at each step.
2. Causal masking is the single architectural fact that separates a "language model" from a general sequence encoder — get the mask direction wrong and the model silently cheats by seeing the future.
3. Attention scores must be scaled (divide by √d_k) before softmax or gradients vanish/explode as head dimension grows — a small numerical detail with large training consequences.
4. Debugging a transformer training run means watching the loss curve and sampled generations together — a low loss with garbage samples usually means a masking or indexing bug, not a hyperparameter problem.
5. Everything in a transformer is a linear algebra shape-manipulation exercise; the discipline of writing out tensor shapes at every line is what actually prevents bugs, not intuition.

## Key quotes (fair use — short)
> "We build and train a Transformer following the 'Attention Is All You Need' paper... and end up with the core of nanoGPT." — Karpathy's own video announcement

## Applicability
- **Fleet engineering** — grounds why prompt/context-window engineering works the way it does (causal, left-to-right attention over everything already in context) and why token count, not "word count," is the real cost/latency unit.
- **RestoreAssist / Synthex** — informs realistic expectations for fine-tuning or distillation experiments (e.g., a small in-house classifier) versus relying on frontier-model APIs; clarifies what "context" actually does mechanically when designing RAG prompts.

## Links & further reading
- [Let's build GPT (YouTube)](https://www.youtube.com/watch?v=kCc8FmEb1nY)
- [Neural Networks: Zero to Hero series home](https://karpathy.ai/zero-to-hero.html)
- [nanoGPT repository](https://github.com/karpathy/nanoGPT)
