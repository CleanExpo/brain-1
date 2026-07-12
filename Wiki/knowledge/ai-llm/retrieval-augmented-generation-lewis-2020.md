---
title: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"
slug: retrieval-augmented-generation-lewis-2020
domain: ai-llm
subtopic: rag
source_type: paper
institution: "Facebook AI Research / UCL / NYU"
authors: ["Patrick Lewis", "Ethan Perez", "Aleksandra Piktus", "Fabio Petroni", "et al."]
url: "https://arxiv.org/abs/2005.11401"
published: 2020
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [rag, retrieval, grounding, hallucination-reduction, dense-retrieval, knowledge-intensive]
status: verified
---

# Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

> **Source:** Facebook AI Research / UCL / NYU · paper (NeurIPS 2020) · [arXiv:2005.11401](https://arxiv.org/abs/2005.11401) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed at NeurIPS 2020, the paper that coined and formalized "RAG" as a named architecture.

## Why this matters
This is the direct architectural ancestor of every grounded-answer system the fleet operates — Margot's S500-grounded answers, CARSI's claim-substantiation pipeline, and any agent that must cite a source rather than generate from parametric memory alone.

## Key claims
- **RAG combines a pre-trained parametric memory (a seq2seq generator) with a non-parametric memory** (a dense vector index over a retrieval corpus, e.g. Wikipedia) accessed via a pre-trained neural retriever — Abstract, §2.
- Two formulations are compared: **RAG-Sequence** (condition on the same retrieved passages for the whole generated sequence) and **RAG-Token** (can use different passages per generated token) — §2.2.
- RAG models **generate more specific, diverse, and factual** language than purely parametric seq2seq baselines — Abstract.
- RAG achieves **state-of-the-art results on open-domain QA tasks**, outperforming both parametric-only seq2seq models and task-specific retrieve-and-extract architectures at the time — §4.1.
- The retrieval index can be **swapped or updated without retraining the generator**, meaning the model's factual knowledge can be revised by updating the document store rather than fine-tuning — §1, §5.

## Durable principles (the teaching)
1. Separating "what the model knows how to say" (parametric) from "what the model knows to be true right now" (retrieval index) is the core move that makes an LLM's knowledge auditable and updatable without retraining.
2. Grounding generation in retrieved passages measurably reduces the ungrounded, fabricated content that pure parametric generation produces — the formal basis for treating RAG as a hallucination-mitigation technique, not just a knowledge-injection one.
3. Retrieval granularity (whole document vs. per-token) is itself a design choice with accuracy/cost tradeoffs — informs chunking and reranking strategy, not just "add a vector DB."

## Key quotes (fair use — short)
> "We build RAG models where the parametric memory is a pre-trained seq2seq model and the non-parametric memory is a dense vector index... accessed with a pre-trained neural retriever." — Abstract

## Applicability
- **Fleet engineering** — the formal basis for every "ground the answer in retrieved documents, don't let the model free-associate" design decision across the fleet's knowledge-base and wiki-query skills.
- **RestoreAssist / Synthex** — Margot's 40,717-chunk S500/RIA-manual corpus and CARSI's claim-verification pipeline are direct production implementations of this architecture: retrieve relevant passages, generate an answer conditioned on them, and keep the answer traceable to a specific source.

## Links & further reading
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv:2005.11401)](https://arxiv.org/abs/2005.11401)
- [Retrieval-Augmented Generation for LLMs: A Survey, Gao et al. 2023 (arXiv:2312.10997)](https://arxiv.org/abs/2312.10997)
