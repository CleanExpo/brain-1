---
title: "LLM Evaluation: MMLU and HELM"
slug: llm-evaluation-mmlu-and-helm
domain: ai-llm
subtopic: evaluation
source_type: paper
institution: "UC Berkeley et al. (MMLU) · Stanford CRFM (HELM)"
authors: ["Dan Hendrycks", "Collin Burns", "Steven Basart", "Andy Zou", "et al. (MMLU)", "Percy Liang", "Rishi Bommasani", "Tony Lee", "et al. (HELM)"]
url: "https://arxiv.org/abs/2009.03300"
published: 2020
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [evaluation, benchmark, mmlu, helm, model-comparison, capability-testing]
status: verified
---

# LLM Evaluation: MMLU and HELM

> **Source:** UC Berkeley / multiple institutions (MMLU, ICLR 2021) · Stanford CRFM (HELM) · papers · [MMLU arXiv:2009.03300](https://arxiv.org/abs/2009.03300) · [HELM arXiv:2211.09110](https://arxiv.org/abs/2211.09110) · retrieved 2026-07-12
> **Evidence grade:** A1 (MMLU, peer-reviewed ICLR 2021) / A2 (HELM, Stanford CRFM arXiv publication, extensively adopted as an industry-standard leaderboard) — the two most-cited general-purpose LLM evaluation frameworks.

## Why this matters
Model-selection claims ("Model X is better than Model Y") are only as good as the benchmark behind them. MMLU is the single most commonly quoted capability number in model release announcements; HELM is the closest thing the field has to a standardized, multi-metric evaluation harness. Knowing what each does and doesn't measure prevents over-trusting a leaderboard number when choosing a model tier.

## Key claims
- **(MMLU)** A multitask benchmark spanning **57 tasks** — elementary mathematics, US history, computer science, law, and more — designed to require broad world knowledge and problem-solving ability, not narrow pattern matching — Abstract.
- **(MMLU)** At publication, most existing models scored near random chance, while the largest GPT-3 model **improved over random chance by ~20 percentage points** on average — Abstract.
- **(MMLU)** Even the best models at the time needed substantial improvement to reach expert-level accuracy on every one of the 57 tasks — Abstract, §4.
- **(HELM)** Introduces a top-down **taxonomy over scenarios and metrics** so that evaluation coverage — and evaluation *gaps* — become explicit and auditable rather than implicit in whichever benchmark a lab happens to report — Abstract, §2.
- **(HELM)** Measures **7 metrics** (accuracy, calibration, robustness, fairness, bias, toxicity, efficiency) across **16 core scenarios**, totaling 42 benchmarks, 30 models from 12 organizations — Abstract.
- **(HELM)** Is explicitly designed as a **living, continuously-updated benchmark**, acknowledging that any fixed snapshot of "best model" evaluation goes stale as new models and failure modes emerge — Abstract, §6.

## Durable principles (the teaching)
1. A single capability number (e.g. "MMLU score") measures broad knowledge recall/reasoning under multiple-choice format — it does not measure calibration, robustness, bias, toxicity, or efficiency, all of which matter for production deployment.
2. Multi-metric, multi-scenario evaluation (HELM's approach) surfaces tradeoffs a single leaderboard number hides — a model can be strong on accuracy and weak on calibration or robustness simultaneously.
3. Benchmarks decay: contamination (test data leaking into training corpora) and rapid model improvement mean any static benchmark eventually stops discriminating between top models — evaluation infrastructure has to be treated as an ongoing practice, not a one-time gate.

## Applicability
- **Fleet engineering** — informs how to read vendor-published benchmark claims when choosing a model tier for a task, and argues for building task-specific evals (not just trusting MMLU/HELM leaderboards) before routing production traffic to a given model.
- **RestoreAssist / Synthex** — grounds the discipline behind RestoreAssist's overnight-soak property testing and CARSI's claim-verification gate: a single pass/fail benchmark is not sufficient evidence of production readiness, multi-dimensional, scenario-specific evaluation is required before trusting a model's output in a safety-relevant flow.

## Links & further reading
- [Measuring Massive Multitask Language Understanding (arXiv:2009.03300)](https://arxiv.org/abs/2009.03300)
- [Holistic Evaluation of Language Models — HELM (arXiv:2211.09110)](https://arxiv.org/abs/2211.09110)
