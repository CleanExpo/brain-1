---
title: "MIT 6.S191: Recurrent Neural Networks, Transformers, and Attention"
slug: mit-6s191-rnn-transformers-attention
domain: ai-llm
subtopic: transformers
source_type: lecture
institution: "Massachusetts Institute of Technology (6.S191, 2026 edition)"
authors: ["Ava Amini", "Alexander Amini (course co-instructors)"]
url: "https://www.youtube.com/watch?v=d02VkQ9MP44"
published: 2026
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [rnn, attention, transformer, sequence-modeling, mit, deep-learning]
status: verified
---

# MIT 6.S191: Recurrent Neural Networks, Transformers, and Attention

> **Source:** MIT, 6.S191 Introduction to Deep Learning (2026) · course lecture (YouTube) · [link](https://www.youtube.com/watch?v=d02VkQ9MP44) · retrieved 2026-07-12
> **Evidence grade:** A2 — completely reliable source; official MIT for-credit course (6.S191), materials open-sourced under MIT license at introtodeeplearning.com, lecture date (Apr 6, 2026) matches the course's published 2026 schedule ("Deep Sequence Modeling," lecture 2).

## Why this matters
This lecture is the pedagogical bridge from classical sequence models (RNNs) to attention/transformers, making explicit *why* attention replaced recurrence — a foundational grounding for evaluating when simpler sequence architectures are still the right engineering choice.

## Key claims
- **RNNs process sequences step-by-step with a hidden state**, which creates two structural problems at scale: it cannot parallelize across time steps during training, and long sequences suffer vanishing/exploding gradients that erode long-range memory.
- **Attention solves the long-range dependency problem directly** by letting every position attend to every other position in one step, rather than passing information through a chain of recurrent updates.
- **Self-attention's parallelizability across sequence positions**, not just its modeling quality, is presented as a primary reason it displaced RNN/LSTM architectures for large-scale training — hardware utilization is a first-class design criterion.
- **Positional information must be explicitly injected** (positional encodings) in transformer architectures precisely because, unlike RNNs, attention itself has no inherent notion of sequence order.
- **The lecture frames attention as a generally applicable primitive** (query/key/value) rather than an NLP-specific trick, consistent with the field's broader move toward transformer-based architectures across modalities.

## Durable principles (the teaching)
1. Architectural choices should be evaluated on both statistical quality (does it model the dependency structure of the data) and systems efficiency (does it parallelize on modern hardware) — the second criterion is what actually drove the RNN-to-transformer transition historically.
2. Any architecture without inherent sequence-order awareness (like self-attention) requires an explicit mechanism to encode position; forgetting this is a common and subtle implementation bug.
3. Understand what a newer architecture specifically fixes about its predecessor (here: vanishing gradients and lack of parallelism) before assuming it should always be the default choice.

## Applicability
- **Fleet engineering** — informs when a lighter-weight sequence model (rather than a full transformer call) is architecturally appropriate for simple, short, low-latency internal classification/sequence tasks.
- **RestoreAssist / Synthex** — the parallelism-vs-recurrence tradeoff framing is relevant to designing latency-sensitive pipeline stages (e.g., streaming transcription/media-worker steps) where a full attention model may be unnecessary overhead.

## Links & further reading
- [MIT 6.S191 lecture (YouTube)](https://www.youtube.com/watch?v=d02VkQ9MP44)
- [Course site: introtodeeplearning.com](https://introtodeeplearning.com/)
- [MIT 6.S191 full playlist](https://www.youtube.com/playlist?list=PLtBw6njQRU-rwp5__7C0oIVt26ZgjG9NI)
