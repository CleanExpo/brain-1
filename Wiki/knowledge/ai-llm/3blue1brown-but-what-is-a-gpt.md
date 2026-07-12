---
title: "But What Is a GPT? Visual Intro to Transformers (Deep Learning, Chapter 5)"
slug: 3blue1brown-but-what-is-a-gpt
domain: ai-llm
subtopic: transformers
source_type: video
institution: "3Blue1Brown (Grant Sanderson)"
authors: ["Grant Sanderson"]
url: "https://www.youtube.com/watch?v=wjZofJX0v4M"
published: 2024
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex, restoreassist]
tags: [transformer, embeddings, attention, mlp, softmax, visualization, gpt]
status: verified
---

# But What Is a GPT? Visual Intro to Transformers (Deep Learning, Chapter 5)

> **Source:** 3Blue1Brown (Grant Sanderson) · video (YouTube, ~27min) · [link](https://www.youtube.com/watch?v=wjZofJX0v4M) · retrieved 2026-07-12
> **Evidence grade:** B2 — usually reliable source; independent educator (Grant Sanderson, mathematician, ex-Khan Academy) rather than an institutional lecture, but content is technically rigorous, widely fact-checked/cited by the ML community, and cross-consistent with the primary Karpathy/Stanford sources in this set — hence one grade below A2 rather than treated as equivalent to a peer-reviewed/institutional course.

## Why this matters
This is the clearest visual/intuitive model of what a transformer forward pass actually does geometrically (vectors moving through high-dimensional space), useful for building correct mental models before diving into code-level implementation.

## Key claims
- **Tokenization breaks text into subword chunks** (example given: "To|date|,|the|cle|ve|rest|thinker...") which are the atomic units the model operates on, not full words or characters.
- **Embeddings place tokens as vectors in very high-dimensional space** (GPT-3 uses 12,288 dimensions) such that the vector's coordinates "somehow encode the meaning" — semantically similar tokens cluster together directionally.
- **The attention block is where vectors "communicate"** — it updates each token's vector based on the context of surrounding tokens, which is how a word's effective meaning shifts with context (e.g., "mole" the animal vs. "mole" the chemistry unit).
- **The MLP/feed-forward block processes each vector independently and identically after attention** — "the vectors don't talk to each other" during this step, only during attention — a clean separation of "mixing across positions" vs. "processing within a position."
- **Final next-token prediction is a probability distribution over the whole vocabulary**, produced by a softmax; a temperature parameter controls how sharply peaked (deterministic) versus flat (random/creative) that distribution is.
- **Generation is iterative sampling**: predict a distribution, sample one token, append it, repeat — the entire appearance of "reasoning" in generated text emerges from this repeated single-token sampling loop.

## Durable principles (the teaching)
1. Separate the two repeating operations inside a transformer block conceptually: attention (cross-position mixing) and MLP (per-position processing) — every capability the model has is built from alternating these two.
2. "Meaning" in an LLM is geometric — proximity and direction in embedding space — which is why arithmetic-like relationships between concepts (analogy vectors) emerge without being explicitly programmed.
3. The temperature/sampling parameter is not a hack but a direct, principled control over the tradeoff between deterministic (low temperature) and creative/diverse (high temperature) output — set it deliberately per use case rather than leaving it at a default.

## Applicability
- **Fleet engineering** — the temperature-as-principled-control framing directly informs per-endpoint sampling parameter choices (deterministic for classification/extraction tasks vs. higher temperature for ideation/copy generation).
- **RestoreAssist / Synthex** — the embedding-space-as-meaning framing underlies why vector search/retrieval works in the RAG corpus (40,717+ chunks) — semantic similarity in embedding space is what retrieval is matching on, not keyword overlap.

## Links & further reading
- [But what is a GPT? (YouTube)](https://www.youtube.com/watch?v=wjZofJX0v4M)
- [3Blue1Brown lesson page](https://www.3blue1brown.com/lessons/gpt)
