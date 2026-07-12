---
title: "Stanford CS336: Language Modeling from Scratch — Lecture 1: Overview, Tokenization"
slug: stanford-cs336-lecture1-overview-tokenization
domain: ai-llm
subtopic: training
source_type: course
institution: "Stanford University (CS336, Spring 2026)"
authors: ["Percy Liang", "Tatsunori Hashimoto (course staff)"]
url: "https://www.youtube.com/watch?v=JuoVZkPBiKk"
published: 2026
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [training, tokenization, pretraining, data-pipeline, systems, stanford, cs336]
status: verified
---

# Stanford CS336: Language Modeling from Scratch — Lecture 1: Overview, Tokenization

> **Source:** Stanford University, CS336 (Spring 2026) · course lecture (YouTube) · [link](https://www.youtube.com/watch?v=JuoVZkPBiKk) · retrieved 2026-07-12
> **Evidence grade:** A2 — completely reliable source; official Stanford course taught by Percy Liang, course site cs336.stanford.edu confirms syllabus and lecture-by-lecture schedule matching the video title/date exactly.

## Why this matters
CS336 is the most complete "how a production-grade language model is actually built end to end" course publicly available — covering architecture, systems/kernels, data pipelines, and alignment as one integrated engineering discipline rather than isolated topics.

## Key claims
- **The course explicitly frames LLM-building as a full-stack systems problem**: architecture choices cannot be evaluated independently of GPU/TPU throughput, memory accounting, and data pipeline cost — a model design is only "good" in context of what it costs to train and serve.
- **Tokenization is covered as lecture 1, not an afterthought**: the choice of subword vocabulary (e.g., byte-pair encoding) materially affects sequence length, compute cost, and downstream model behavior on non-English/code text.
- **Data pipeline quality (Common Crawl processing, filtering, deduplication, synthetic data) is treated as comparably important to architecture** — course structure allocates entire units to data curation, reflecting the field's shift toward "data-centric" scaling.
- **Post-training (SFT, RLHF, DPO) is presented as a distinct engineering discipline from pretraining**, with its own alignment/safety objectives (e.g., DPO for preference alignment) separate from raw next-token-prediction loss.
- **Systems-level optimization (FlashAttention-style kernels, distributed/parallel training strategies) is core curriculum**, not an optional advanced topic — reflecting that at scale, systems engineering determines what architectures are even feasible to train.

## Durable principles (the teaching)
1. A language model's quality is inseparable from its training data pipeline — architecture research without equal attention to data curation/deduplication produces diminishing returns.
2. Tokenization decisions made at step one propagate cost and behavior consequences through the entire system; treat vocabulary/tokenizer choice as a first-class design decision, not a default.
3. Alignment (SFT/RLHF/DPO) is a separate, deliberate engineering stage with its own failure modes — it does not "fall out" of a good pretraining run.
4. Systems constraints (memory, parallelism, kernel efficiency) should inform architecture choices from the start, not be treated as a deployment-time afterthought.

## Applicability
- **Fleet engineering** — reinforces that any internal fine-tuning/distillation effort must budget for data curation and dedup work at least as heavily as model/architecture work.
- **RestoreAssist / Synthex** — grounds the choice to rely on RAG grounding over frontier APIs rather than attempting from-scratch pretraining; clarifies why the corpus-quality work (standards ingestion, dedup) on the RestoreAssist knowledge tier is the correct place to invest, mirroring CS336's data-centric emphasis.

## Links & further reading
- [CS336 Lecture 1 (YouTube)](https://www.youtube.com/watch?v=JuoVZkPBiKk)
- [CS336 course site](https://cs336.stanford.edu/)
- [CS336 Spring 2026 full playlist](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)
