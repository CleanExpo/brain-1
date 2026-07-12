---
title: "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"
slug: llm-as-a-judge-mt-bench-chatbot-arena
domain: ai-llm
subtopic: evaluation
source_type: paper
institution: "UC Berkeley / LMSYS Org"
authors: ["Lianmin Zheng", "Wei-Lin Chiang", "Ying Sheng", "Siyuan Zhuang", "Zhanghao Wu", "Yonghao Zhuang", "Zi Lin", "Zhuohan Li", "Dacheng Li", "Eric P. Xing", "Hao Zhang", "Joseph E. Gonzalez", "Ion Stoica"]
url: "https://arxiv.org/abs/2306.05685"
published: 2023
retrieved: 2026-07-12
evidence_grade: A1
tags: [llm-as-judge, mt-bench, chatbot-arena, evaluation, benchmark, gpt-4-grading]
status: verified
---

# Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

> **Source:** UC Berkeley / LMSYS Org · paper (NeurIPS 2023 Datasets & Benchmarks) · [link](https://arxiv.org/abs/2306.05685) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed at NeurIPS 2023, 900+ independent citations, methodology (MT-Bench, Chatbot Arena) subsequently adopted as an industry-standard evaluation protocol by essentially every major lab.

## Why this matters
This is the foundational paper for using a strong LLM as an automated grader of another model's open-ended output — exactly the pattern the fleet leans on for judge gates (spec-development's `/judge`, merge-gate review, claim-verifier) before anything ships. It also documents the specific biases (position, verbosity, self-enhancement) a judge-gate design must correct for.

## Key claims
- **GPT-4-as-judge agrees with human preference ~85% of the time**, exceeding average human-human agreement (~81%) on the same open-ended questions — *§4*.
- **MT-Bench** is an 80-question, multi-turn benchmark spanning 8 categories (writing, roleplay, reasoning, math, coding, extraction, STEM, humanities) designed to probe multi-turn instruction-following and conversational ability — *§3*.
- **Chatbot Arena** is a crowdsourced, anonymous pairwise-battle platform that aggregates votes into an Elo-style leaderboard, providing a live human-preference signal at scale — *§3*.
- **Position bias**: judges systematically favor whichever answer is shown first/second depending on model; the paper proposes randomizing or swapping order and averaging to mitigate it — *§5*.
- **Verbosity bias**: judges tend to prefer longer answers even when not more correct — *§5*.
- **Self-enhancement bias**: an LLM judge tends to favor outputs from its own model family — *§5*.
- **Limited reasoning/math grading**: single-call LLM judges are weak graders for math and logic correctness without chain-of-thought or reference-answer scaffolding — *§5*.
- Combining few-shot examples, reference answers, and chain-of-thought grading prompts materially improves judge-human agreement — *§5*.

## Durable principles (the teaching)
1. An LLM judge is a scalable, cheap, explainable proxy for human preference — but it is a proxy, not ground truth; validate agreement against a human sample before trusting it at scale.
2. Every judge-based gate needs explicit bias controls: randomize answer order, control for length, and avoid same-family judge/candidate pairing where possible.
3. Reference answers and worked chain-of-thought grading rubrics measurably raise judge accuracy on objective tasks (math, code) — a bare "which is better?" prompt underperforms.
4. Multi-turn evaluation (MT-Bench) surfaces failure modes single-turn benchmarks miss — conversational coherence, instruction drift, context retention.
5. Crowdsourced pairwise battles (Arena-style) are a durable, hard-to-game complement to static benchmarks because the question distribution itself evolves with real usage.

## Key quotes (fair use — short)
> "We show that GPT-4 not only achieves an 80%+ agreement — on par with the level of agreement among humans — but also provides useful explanations." — Abstract

## Applicability
- **Fleet engineering** — Directly informs the design of judge-style gates (`judge` skill, `merge-gate`, `claim-verifier`, agentic-review): use randomized order + reference answers + explicit rubric, and periodically sample-check judge output against a human/founder call rather than assuming the gate is infallible.
- **RestoreAssist / Synthex** — RA's Margot grounded-answer verification and any Synthex content QA that uses an LLM to score another LLM's output should apply the same bias corrections (order randomization, length-normalization) before trusting a pass/fail verdict as a merge gate.

## Links & further reading
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv:2306.05685)](https://arxiv.org/abs/2306.05685)
