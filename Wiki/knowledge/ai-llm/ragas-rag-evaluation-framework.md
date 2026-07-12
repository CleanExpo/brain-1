---
title: "Ragas: Automated Evaluation of Retrieval Augmented Generation"
slug: ragas-rag-evaluation-framework
domain: ai-llm
subtopic: rag
source_type: paper
institution: "Cardiff University / Explosion AI (arXiv)"
authors: ["Shahul Es", "Jithin James", "Luis Espinosa-Anke", "Steven Schockaert"]
url: "https://arxiv.org/abs/2309.15217"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [rag, ragas, evaluation, faithfulness, answer-relevance, context-relevance, reference-free]
status: verified
---

# Ragas: Automated Evaluation of Retrieval Augmented Generation

> **Source:** arXiv (EACL 2024) · paper · [link](https://arxiv.org/abs/2309.15217) · retrieved 2026-07-12
> **Evidence grade:** A2 — arXiv preprint, later published at EACL 2024 (peer-reviewed venue); framework has a maintained open-source library (ragas) with wide production adoption, corroborating the method beyond the paper.

## Why this matters
RAGAS is the standard reference-free metric suite for evaluating whether a RAG system's answers are actually grounded in retrieved context — directly applicable to validating Margot's S500-grounded answers and wiki-query responses without needing hand-labeled ground truth for every query.

## Key claims
- **RAGAS is a framework for reference-free evaluation of RAG pipelines**, meaning it does not require ground-truth human-annotated answers to score a system — § Introduction.
- **RAGAS evaluates three key dimensions**: Faithfulness (is the generated answer factually grounded in the retrieved context), Answer Relevance (does the answer actually address the question), and Context Relevance (is the retrieved context relevant to the question, not noisy/excessive).
- **Each metric is computed using LLM-based judgment techniques** rather than requiring a labeled reference answer, making the framework scalable to continuous/automated evaluation.
- **RAGAS integrates with LlamaIndex and LangChain**, the two most widely used RAG orchestration frameworks, enabling drop-in evaluation in standard pipelines.
- **Faithfulness specifically detects hallucination**: an answer can be relevant to the question but unfaithful to the retrieved context, and RAGAS scores these as separate failure modes.
- **Because it's reference-free, RAGAS can be run continuously on production traffic** rather than only on a static, pre-labeled evaluation set — useful for regression-testing RAG changes over time.

## Durable principles (the teaching)
1. RAG evaluation must separate "is the retrieval good" from "is the generation grounded in what was retrieved" from "does the answer address the question" — one blended score hides which stage is broken.
2. Reference-free (no ground-truth-answer-required) evaluation is what makes continuous, automated regression testing of a RAG system practical in production.
3. Faithfulness (groundedness) is a distinct, measurable failure mode from relevance — a system can be highly relevant and still hallucinate.

## Key quotes (fair use — short)
> "The framework puts forward a suite of metrics which can be used to evaluate different dimensions... without having to rely on ground truth human annotations." — abstract summary

## Applicability
- **Fleet engineering** — adopt RAGAS's three-axis (faithfulness/answer-relevance/context-relevance) scoring as the standard regression gate for any fleet RAG change (wiki-query tuning, chunking changes) instead of ad hoc spot-checks.
- **RestoreAssist / Synthex** — Margot's grounded S500 answers should be scored for faithfulness specifically, since an ungrounded-but-plausible answer on safety-critical content (PPE, drying sequence, hazard class) is the highest-risk failure mode RAGAS is built to catch.

## Links & further reading
- [arXiv:2309.15217](https://arxiv.org/abs/2309.15217)
- [Official Ragas library docs](https://docs.ragas.io/)
