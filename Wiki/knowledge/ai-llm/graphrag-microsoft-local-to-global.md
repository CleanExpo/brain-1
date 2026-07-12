---
title: "From Local to Global: A Graph RAG Approach to Query-Focused Summarization (GraphRAG)"
slug: graphrag-microsoft-local-to-global
domain: ai-llm
subtopic: rag
source_type: paper
institution: "Microsoft Research (arXiv)"
authors: ["Darren Edge", "Ha Trinh", "Newman Cheng", "Joshua Bradley", "Alex Chao", "Apurva Mody", "Steven Truitt", "Jonathan Larson"]
url: "https://arxiv.org/abs/2404.16130"
published: 2024
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [rag, graphrag, knowledge-graph, community-detection, summarization, microsoft]
status: verified
---

# From Local to Global: A Graph RAG Approach to Query-Focused Summarization (GraphRAG)

> **Source:** Microsoft Research (arXiv) · paper · [link](https://arxiv.org/abs/2404.16130) · retrieved 2026-07-12
> **Evidence grade:** A2 — arXiv preprint from Microsoft Research with an accompanying open-source production implementation (microsoft/graphrag on GitHub), corroborating the method beyond the paper alone.

## Why this matters
GraphRAG targets exactly the query class that flat/chunk RAG fails on — "what are the main themes across this whole corpus" — which matters for wiki-wide synthesis questions (e.g., "what do we know about RAG engineering across the fleet") rather than single-fact lookups.

## Key claims
- **Standard RAG fails on "global sensemaking" questions** directed at an entire corpus (e.g. "what are the main themes in the dataset?") because these are query-focused summarization tasks, not explicit retrieval tasks — § Introduction.
- **GraphRAG builds an LLM-constructed knowledge graph** where nodes are key entities extracted from the source text and edges are LLM-identified relationships between them.
- **The graph is partitioned into a hierarchy of "communities"** of closely related entities, and an LLM generates summaries for each community, bottom-up, with higher levels recursively incorporating lower-level summaries.
- **At query time, GraphRAG can answer at different levels of the community hierarchy** depending on how global or local the question is, giving it a built-in way to trade off comprehensiveness vs. specificity.
- **On global sensemaking questions over ~1-million-token datasets, GraphRAG substantially outperforms a conventional RAG baseline** on both comprehensiveness and diversity of generated answers.
- **GraphRAG is released as open-source software** by Microsoft, not just described in the paper, allowing direct engineering reuse.

## Durable principles (the teaching)
1. Retrieval-based RAG structurally cannot answer whole-corpus "sensemaking" questions — a graph/community summarization layer is a different mechanism, not a tuning fix to retrieval.
2. Building an entity-relationship graph and summarizing at multiple community-hierarchy levels lets one system serve both local factual queries and global thematic queries.
3. Community-detection-based summarization is a reusable pattern for any corpus where cross-document relationships (not just per-document content) carry meaning.

## Key quotes (fair use — short)
> "RAG fails on global questions directed at an entire text corpus... since this is inherently a query-focused summarization (QFS) task, rather than an explicit retrieval task." — abstract summary

## Applicability
- **Fleet engineering** — GraphRAG-style entity/relationship graphs over the Brain-1 wiki (people, projects, decisions, businesses) could answer portfolio-wide sensemaking questions ("what's the state of RAG engineering across the fleet") that flat wiki-query cannot.
- **RestoreAssist / Synthex** — a knowledge graph over standards/manuals entities (hazard classes, drying methods, equipment, PPE requirements) could support cross-standard synthesis questions Margot currently can't answer from chunk retrieval alone (e.g., "how do mould and Cat 3 water requirements interact").

## Links & further reading
- [arXiv:2404.16130](https://arxiv.org/abs/2404.16130)
- [Official GraphRAG implementation (microsoft/graphrag)](https://github.com/microsoft/graphrag)
