---
title: "Retrieval-Augmented Generation for Large Language Models: A Survey"
slug: rag-survey-gao-2023
domain: ai-llm
subtopic: rag
source_type: paper
institution: "arXiv (Fudan University / Shanghai Research Institute for Intelligent Autonomous Systems)"
authors: ["Yunfan Gao", "Yun Xiong", "Xinyu Gao", "Kangxiang Jia", "Jinliu Pan", "Yuxi Bi", "Yi Dai", "Jiawei Sun", "Meng Wang", "Haofen Wang"]
url: "https://arxiv.org/abs/2312.10997"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [rag, survey, naive-rag, advanced-rag, modular-rag, architecture]
status: verified
---

# Retrieval-Augmented Generation for Large Language Models: A Survey

> **Source:** arXiv · paper · [link](https://arxiv.org/abs/2312.10997) · retrieved 2026-07-12
> **Evidence grade:** A2 — arXiv preprint (not peer-reviewed venue) but the most-cited systematic survey of the RAG field, multiply revised (v1 Dec 2023 through v3 Mar 2024), consistent with independently corroborated sub-techniques (HyDE, RAPTOR, GraphRAG, RAGAS all appear as cited components).

## Why this matters
This is the map of the whole RAG design space — it gives the fleet a shared vocabulary (Naive/Advanced/Modular RAG) for classifying every technique used in Margot's S500 corpus retrieval and the wiki-query pipeline, and for deciding where a given engineering change (reranking, query rewriting, routing) actually sits in the pipeline.

## Key claims
- **RAG has three maturing paradigms**: Naive RAG (index-retrieve-generate), Advanced RAG (pre/post-retrieval optimization), and Modular RAG (flexible, composable modules with routing/scheduling/fusion) — § Introduction / Taxonomy.
- **The RAG framework decomposes into three pillars**: retrieval, generation, and augmentation techniques, each independently improvable.
- **Naive RAG suffers from well-known failure modes**: low precision (misaligned retrieved chunks), low recall (missing relevant chunks), and generation hallucination when retrieval is poor.
- **Advanced RAG introduces pre-retrieval** (query rewriting/expansion, indexing optimization) **and post-retrieval** (reranking, context compression) **stages** to fix Naive RAG's precision/recall gaps.
- **Modular RAG generalizes the pipeline into interchangeable modules** (search, memory, routing, predict, task adapter) that can be reconfigured per task rather than following a fixed linear flow.
- **Evaluation of RAG systems requires assessing both the retrieval quality and the generation quality** separately, since a system can retrieve well but generate poorly (or vice versa).
- **Domain-specific and continuously-updated knowledge is RAG's core value proposition** over pure parametric (fine-tuned) approaches, since it avoids costly retraining for knowledge updates.

## Durable principles (the teaching)
1. RAG is not one technique but a spectrum of architectures — always name which paradigm (naive/advanced/modular) a given implementation actually is before critiquing it.
2. Retrieval quality bounds generation quality — no amount of prompt engineering compensates for a broken retriever.
3. Pre-retrieval and post-retrieval optimization are cheaper, higher-leverage fixes than re-architecting the base retriever.
4. Evaluate retrieval and generation as separate axes, not one blended "RAG score."

## Key quotes (fair use — short)
> "RAG has emerged as a promising solution by incorporating knowledge from external databases, thereby enhancing the accuracy and credibility of the generation." — abstract

## Applicability
- **Fleet engineering** — use the Naive/Advanced/Modular taxonomy to classify and prioritize upgrades to any fleet RAG pipeline (wiki-query, hermes retrieval); a Modular-RAG framing motivates the fleet's existing pattern of swappable retrieval sub-skills.
- **RestoreAssist / Synthex** — Margot's S500 grounding is currently closer to Naive/Advanced RAG; this survey's failure-mode catalogue (low precision/recall, hallucination under poor retrieval) directly maps onto known RA corpus-grounding risks and motivates adding post-retrieval reranking.

## Links & further reading
- [arXiv:2312.10997](https://arxiv.org/abs/2312.10997)
- [GitHub survey companion repo (Tongji-KGLLM/RAG-Survey)](https://github.com/Tongji-KGLLM/RAG-Survey)
