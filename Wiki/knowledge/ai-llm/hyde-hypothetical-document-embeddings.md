---
title: "Precise Zero-Shot Dense Retrieval without Relevance Labels (HyDE)"
slug: hyde-hypothetical-document-embeddings
domain: ai-llm
subtopic: rag
source_type: paper
institution: "Carnegie Mellon University / University of Waterloo (arXiv)"
authors: ["Luyu Gao", "Xueguang Ma", "Jimmy Lin", "Jamie Callan"]
url: "https://arxiv.org/abs/2212.10496"
published: 2022
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [rag, hyde, dense-retrieval, zero-shot, query-rewriting, embeddings]
status: verified
---

# Precise Zero-Shot Dense Retrieval without Relevance Labels (HyDE)

> **Source:** arXiv (published ACL 2023) · paper · [link](https://arxiv.org/abs/2212.10496) · retrieved 2026-07-12
> **Evidence grade:** A2 — arXiv preprint later published at ACL 2023 (peer-reviewed venue), widely reproduced technique now a standard RAG query-transformation baseline.

## Why this matters
HyDE is the canonical fix for the "short query / long document" embedding mismatch that hurts zero-shot retrieval in RAG systems — directly relevant to any fleet RAG pipeline (wiki-query, Margot corpus search) where user queries are terse but the target documents are long technical passages (S500 sections, standards text).

## Key claims
- **HyDE has two steps**: an instruction-following LLM (e.g. InstructGPT) zero-shot generates a "hypothetical document" answering the query, then an unsupervised contrastive encoder (e.g. Contriever) embeds that hypothetical document to search the real corpus by vector similarity — § Method.
- **The hypothetical document need not be factually correct** — it only needs to capture the relevance pattern/style of a real answer; the encoder's job is to filter out incorrect details while retaining the semantic neighborhood.
- **HyDE requires no relevance-labeled training data**, making it a genuinely zero-shot dense retrieval method, unlike supervised dense retrievers that need query-document relevance pairs.
- **HyDE significantly outperforms the unsupervised state-of-the-art dense retriever Contriever** and is competitive with fine-tuned retrievers across web search, QA, and fact verification tasks.
- **The method generalizes across languages** (evaluated on Swahili, Korean, Japanese among others) without language-specific relevance training.
- **HyDE effectively separates the "what does a good answer look like" step from the "find similar real text" step**, letting the LLM's generative knowledge substitute for a labeled retrieval-training signal.

## Durable principles (the teaching)
1. When a query is too short or too different in style from the target documents to embed well, generate a hypothetical answer first and embed that instead — closing the query-document distribution gap.
2. Zero-shot generative capability of an LLM can substitute for missing relevance-labeled training data in retrieval.
3. Hallucinated content in the intermediate hypothetical document is tolerable and even useful, as long as the downstream encoder captures the right semantic neighborhood — correctness of the retrieval doesn't require correctness of every intermediate step.

## Key quotes (fair use — short)
> "HyDE zero-shot instructs an instruction-following language model to generate a hypothetical document... captures relevance patterns but is 'fake' and may contain factually incorrect details." — abstract/method summary

## Applicability
- **Fleet engineering** — apply HyDE-style query expansion in wiki-query when raw operator queries are short/informal but the wiki corpus is long-form technical content; cheap pre-retrieval upgrade within the "Advanced RAG" stage.
- **RestoreAssist / Synthex** — Margot's S500-grounded Q&A often receives terse operator questions ("what's the drying time for Cat 2") against long standards text; HyDE-style hypothetical-answer embedding could improve first-pass retrieval precision before reranking.

## Links & further reading
- [arXiv:2212.10496](https://arxiv.org/abs/2212.10496)
- [Official HyDE repo (texttron/hyde)](https://github.com/texttron/hyde)
