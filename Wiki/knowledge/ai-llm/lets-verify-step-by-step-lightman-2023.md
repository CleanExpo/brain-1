---
title: "Let's Verify Step by Step"
slug: lets-verify-step-by-step-lightman-2023
domain: ai-llm
subtopic: reasoning
source_type: paper
institution: "OpenAI"
authors: ["Hunter Lightman", "Vineet Kosaraju", "Yura Burda", "Harri Edwards", "Bowen Baker", "Teddy Lee", "Jan Leike", "John Schulman", "Ilya Sutskever", "Karl Cobbe"]
url: "https://arxiv.org/abs/2305.20050"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [process-reward-model, process-supervision, outcome-supervision, test-time-compute, reasoning, reward-model, o1]
status: verified
---

# Let's Verify Step by Step

> **Source:** OpenAI · paper · [link](https://arxiv.org/abs/2305.20050) · retrieved 2026-07-12
> **Evidence grade:** A2 — OpenAI primary research, large empirical study on MATH benchmark, foundational precursor to OpenAI o1's reasoning approach; arXiv preprint rather than peer-reviewed conference publication.

## Why this matters
This paper established that rewarding a model for each correct intermediate reasoning *step* (process supervision) beats rewarding only the final answer (outcome supervision) — the empirical basis for process reward models (PRMs) and the training approach underlying reasoning models like OpenAI's o1. It is the direct research lineage for "test-time compute" / deliberate multi-step reasoning models now shipping in production.

## Key claims
- **Process vs. outcome supervision.** Process supervision (rewarding each correct reasoning step) significantly outperforms outcome supervision (rewarding only the final answer) at training reliable reasoning models — *Abstract/§1.*
- **MATH benchmark result.** The process-supervised model solves 78% of problems from a representative subset of the challenging MATH test set — *§4.*
- **Active learning matters.** Process reward models (PRMs) trained with active learning are more sample-efficient at generating useful human-labeled training data — *§5.*
- **Reward-model use cases.** PRMs can be used both to steer reinforcement learning and to re-rank/search over candidate solutions via best-of-N or rejection sampling at inference time — *§3, §6.*
- **Released dataset.** OpenAI released PRM800K, a dataset of 800K step-level human feedback labels, to support further research — *§7.*
- **Generalization caution.** The paper notes open questions about whether process-supervision gains generalize outside math-heavy domains — *§8 (Discussion/Limitations).*

## Durable principles (the teaching)
1. Rewarding *how* a model reasons (per-step correctness), not just *what* it concludes, produces materially more reliable multi-step reasoning.
2. A trained verifier/reward model can be used at inference time (search/re-ranking) as well as at training time (RL) — decoupling "generate" from "judge."
3. Step-level human feedback is more sample-efficient to collect usefully via active learning than blanket final-answer labeling.
4. This is the direct methodological ancestor of "reasoning model" / test-time-compute systems (o1-class models) that trade extra inference compute for reliability.

## Key quotes (fair use — short)
> "We show that process supervision can train much more reliable reward models than outcome supervision." — Abstract

## Applicability
- **Fleet engineering** — When building any agent step that self-verifies (judge/verify gates, merge-gate scoring, safety checks), reward/verify intermediate steps rather than only the final output — mirrors the judge-skill and verify-before-completion patterns already in use.
- **RestoreAssist / Synthex** — For safety-critical multi-step outputs (RA equipment sizing, S500 report drafting) or long-form content generation (Synthex), a step-level verifier/critic pass catches errors earlier than a single final-answer check, reducing downstream rework before human approval.

## Links & further reading
- [Let's Verify Step by Step (arXiv:2305.20050)](https://arxiv.org/abs/2305.20050)
- [OpenAI o1 System Card (arXiv:2412.16720)](https://arxiv.org/abs/2412.16720) — later production application of test-time reasoning
