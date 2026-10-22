---
title: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"
slug: lewis-retrieval-augmented-generation
domain: game-development
subtopic: knowledge-grounded-generation
source_type: paper
institution: "NeurIPS 2020 (arXiv preprint)"
authors: ["Patrick Lewis", "Ethan Perez", "Aleksandra Piktus", "Fabio Petroni", "Vladimir Karpukhin", "Naman Goyal", "Heinrich Kuttler", "Mike Lewis", "Wen-tau Yih", "Tim Rocktaschel", "Sebastian Riedel", "Douwe Kiela"]
url: "https://arxiv.org/abs/2005.11401"
published: 2020
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [decision, curriculum]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [rag, retrieval, knowledge-grounding, neurips, vault]
status: draft
---
# Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

> **Source:** NeurIPS 2020 · paper · [arXiv:2005.11401](https://arxiv.org/abs/2005.11401) · retrieved 2026-10-22
> **Evidence grade:** B1 — peer-reviewed conference paper (NeurIPS 2020 per the arXiv page); abstract page read, not the full text.

## Why this matters
Our content must come from the sourced vault notes. RAG is the named method for making a generator read a document store before it answers, and for showing which passages it used.

## Key claims
- arXiv page: v1 22 May 2020, last revision v4 12 April 2021, accepted at NeurIPS 2020.
- Abstract: language models store facts in their parameters but struggle to access and precisely manipulate that knowledge, cannot easily give sources and cannot easily update their knowledge.
- RAG combines a pre-trained seq2seq model (parametric memory) with a dense vector index of Wikipedia reached through a pre-trained neural retriever (non-parametric memory).
- Two variants are compared: one conditions on the same retrieved passages for the whole output, the other can use different passages per token.
- The authors report state-of-the-art results on three open-domain question answering tasks.
- On generation tasks, RAG output was more specific, diverse and factual than a parametric-only baseline.
- Jurisdiction note: the paper's index was Wikipedia; our index would be AU/NZ vault notes, so retrieval quality there is untested.

## Durable principles
1. Separate what the model knows from what the knowledge base says; the base is the authority.
2. Retrieval makes sources visible and the base updatable without retraining.
3. Retrieval does not make a model faithful by itself; verify citations.

## In the game
- **Vault-grounded tutor, build team year 4 (our design):** the in-game coach answers only from retrieved vault notes and shows the note title; if retrieval finds nothing it says so rather than guessing.
- **Scenario drafting from notes (our design):** an authoring tool retrieves the relevant standard or regulation note and drafts a scenario whose correct answer cites that note for a human to check.
- **Update path (our design):** when a source note changes (new edition), the coach changes the next day with no retraining; log which note version each answer used.

## Links
- Source: [arXiv abstract](https://arxiv.org/abs/2005.11401)
- Related: [[ji-hallucination-survey]], [[gallotta-llms-and-games-survey]], [[zheng-llm-as-a-judge]]
