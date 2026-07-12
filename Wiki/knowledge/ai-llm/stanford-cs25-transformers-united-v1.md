---
title: "Stanford CS25: V1 I Transformers United — DL Models That Have Revolutionized NLP, CV, RL"
slug: stanford-cs25-transformers-united-v1
domain: ai-llm
subtopic: transformers
source_type: course
institution: "Stanford University (CS25, instructed under Chris Manning)"
authors: ["Stanford CS25 course staff and guest speakers (incl. Mark Chen/OpenAI, Lucas Beyer/Google Brain, Aditya Grover/FAIR, Andrew Jaegle/DeepMind)"]
url: "https://www.youtube.com/watch?v=P127jhj-8-Y"
published: 2021
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [transformer, cs25, stanford, gpt-3, vision-transformer, reinforcement-learning, scaling]
status: verified
---

# Stanford CS25: V1 I Transformers United — DL Models That Have Revolutionized NLP, CV, RL

> **Source:** Stanford University, CS25 seminar · course lecture (YouTube) · [link](https://www.youtube.com/watch?v=P127jhj-8-Y) · retrieved 2026-07-12
> **Evidence grade:** A2 — completely reliable source; official Stanford course (first university course dedicated to transformers), publicly free to audit, guest lectures from named researchers at OpenAI/DeepMind/FAIR/Google Brain, course site at web.stanford.edu/class/cs25.

## Why this matters
CS25 is the university-level survey that establishes transformers as a *general-purpose* architecture — not just an NLP trick — spanning vision, RL, and multimodal domains, which grounds how far the same substrate can be pushed beyond text generation.

## Key claims
- **The transformer's attention mechanism generalizes far beyond language**: the same architecture (with input tokenization changes) powers vision (ViT-style patch tokens), reinforcement learning (Decision Transformer treating RL as sequence modeling), and audio/speech.
- **Framing RL as sequence modeling** (predict the next action token conditioned on past states/actions/rewards) lets transformers replace bespoke RL algorithms with the same next-token-prediction machinery used for text.
- **Scale and sparse/mixture-of-experts variants** were, even in this 2021 cohort, already identified as the primary lever for further capability gains — a claim later validated by every subsequent frontier model generation.
- **Cross-domain transfer**: course framing treats "which modality" as primarily a tokenization/embedding design choice sitting on top of one shared attention core, not a fundamentally different model family per domain.
- **Interpretability was already flagged as a first-class open problem** in 2021 (guest lecture track with Chris Olah), not an afterthought bolted on after capability work.

## Durable principles (the teaching)
1. Treat "transformer" as a general sequence-processing substrate, not an NLP-specific tool — the question for any new domain is "what is the right tokenization," not "does attention apply here."
2. Architecture research and applied deployment are best learned together — CS25's format (weekly guest researchers presenting frontier work) models how fast-moving the field is and why fixed textbook knowledge decays quickly.
3. Interpretability and safety questions should be raised alongside capability questions from the start of a system's design, not retrofitted.

## Applicability
- **Fleet engineering** — supports architecture decisions when considering non-text agent inputs (e.g., screenshots, sensor/telemetry streams) as "just another tokenization" rather than requiring a separate model family.
- **RestoreAssist / Synthex** — the tokenization-is-the-design-choice framing is directly relevant to multimodal ingestion (floor plans, site photos, video via the Railway media worker) into the same LLM-based reasoning pipeline.

## Links & further reading
- [CS25 V1 lecture (YouTube)](https://www.youtube.com/watch?v=P127jhj-8-Y)
- [CS25 course site](https://web.stanford.edu/class/cs25/)
- [CS25 full playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM)
