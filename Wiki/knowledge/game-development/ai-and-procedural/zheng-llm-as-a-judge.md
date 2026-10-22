---
title: "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"
slug: zheng-llm-as-a-judge
domain: game-development
subtopic: evaluating-generated-content
source_type: paper
institution: "NeurIPS 2023 Datasets and Benchmarks Track (arXiv preprint)"
authors: ["Lianmin Zheng", "Wei-Lin Chiang", "Ying Sheng", "Siyuan Zhuang", "Zhanghao Wu", "Yonghao Zhuang", "Zi Lin", "Zhuohan Li", "Dacheng Li", "Eric P. Xing", "Hao Zhang", "Joseph E. Gonzalez", "Ion Stoica"]
url: "https://arxiv.org/abs/2306.05685"
published: 2023
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [decision, curriculum]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [llm-as-judge, evaluation, bias, mt-bench, human-agreement]
status: draft
---
# Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

> **Source:** NeurIPS 2023 Datasets and Benchmarks Track · paper · [arXiv:2306.05685](https://arxiv.org/abs/2306.05685) · retrieved 2026-10-22
> **Evidence grade:** B1 — peer-reviewed benchmark paper per the arXiv page; abstract page read, not the full text.

## Why this matters
Human review of every generated scenario and tutor answer does not scale. This paper shows how far an LLM judge can be trusted and which biases to correct.

## Key claims
- arXiv page: v1 submitted 9 June 2023, latest revision v4 on 24 December 2023, NeurIPS 2023 Datasets and Benchmarks Track.
- Abstract: strong LLMs can judge chat assistants on open-ended questions; the paper examines limitations including position bias, verbosity bias, self-enhancement bias and limited reasoning ability, and suggests mitigations.
- Two benchmarks test agreement with humans: MT-Bench (multi-turn questions) and Chatbot Arena (crowdsourced battles).
- Strong judges such as GPT-4 reach over 80% agreement with human preferences, which the authors describe as the level of agreement humans have with each other.
- The MT-Bench questions, 3K expert votes and 30K human-preference conversations are released publicly.
- Jurisdiction note: general chat-assistant evaluation; agreement on restoration questions is untested.

## Durable principles
1. An LLM judge is a screening tool; keep a human-labelled sample to measure it.
2. Randomise answer order and control length to cancel known biases.
3. Never let the same model both write and judge a given item.

## In the game
- **Scenario triage, build team year 4 (our design):** a judge model scores generated scenarios for plausibility and decision count; a human expert reviews a sample and all items near the pass line.
- **Calibration set (our design):** 100 scenarios labelled by a restoration practitioner; report judge-versus-human agreement before the judge is allowed to gate content.
- **Bias controls (our design):** shuffle option order in multiple-choice checks and use a different vendor's model as judge from the one that wrote the content.

## Links
- Source: [arXiv abstract](https://arxiv.org/abs/2306.05685)
- Related: [[smith-whitehead-expressive-range]], [[ji-hallucination-survey]], [[lewis-retrieval-augmented-generation]]
