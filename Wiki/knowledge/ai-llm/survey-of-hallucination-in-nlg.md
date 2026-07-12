---
title: "Survey of Hallucination in Natural Language Generation"
slug: survey-of-hallucination-in-nlg
domain: ai-llm
subtopic: evaluation
source_type: paper
institution: "Hong Kong University of Science and Technology"
authors: ["Ziwei Ji", "Nayeon Lee", "Rita Frieske", "Tiezheng Yu", "Dan Su", "Yan Xu", "Etsuko Ishii", "Yejin Bang", "Andrea Madotto", "Pascale Fung"]
url: "https://arxiv.org/abs/2202.03629"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
tags: [hallucination, faithfulness, nlg-survey, factuality, evaluation-metrics]
status: verified
---

# Survey of Hallucination in Natural Language Generation

> **Source:** Hong Kong University of Science and Technology · paper (ACM Computing Surveys) · [link](https://arxiv.org/abs/2202.03629) · retrieved 2026-07-12
> **Evidence grade:** A1 — peer-reviewed in ACM Computing Surveys (a top-tier survey venue), 1000+ citations, systematically covers definitions, causes, task-specific manifestations, and metrics; predates but remains the definitional reference cited by nearly every subsequent LLM-hallucination paper.

## Why this matters
Establishes the vocabulary (intrinsic vs. extrinsic hallucination, faithfulness vs. factuality) that any grounded-answer system — Margot, CARSI content, Synthex generation — needs to classify its own failure modes precisely enough to fix them, rather than lumping every wrong answer under one label.

## Key claims
- Hallucination is formally split into **intrinsic hallucination** (output directly contradicts the source content) and **extrinsic hallucination** (output adds unverifiable information not present in, but not necessarily contradicting, the source) — *§2*.
- **Faithfulness** (consistency with a given source) and **factuality** (consistency with real-world facts) are distinct evaluation axes — a summary can be faithful to a source document yet the source itself can be factually wrong, and vice versa — *§2*.
- Hallucination causes are grouped into **data-related** (noisy/duplicated training data, source-reference divergence) and **model-related** (imperfect representation learning, exposure bias from teacher-forcing, decoding strategy, parametric-knowledge bias) — *§3*.
- Task-specific hallucination manifests differently across **abstractive summarization, dialogue generation, generative QA, data-to-text generation, and machine translation**, each with different typical rates and typical mitigation strategies — *§4*.
- Evaluation methods surveyed include statistical metrics (overlap-based, but weakly correlated with human judgment of faithfulness), model-based metrics (NLI-entailment classifiers, QA-based consistency checks), and human evaluation protocols — *§5*.
- Mitigation strategies surveyed include data cleaning, source-reference alignment during data curation, planning/sketch-based generation, post-hoc fact-verification, and reinforcement-learning-from-consistency-signals — *§6*.

## Durable principles (the teaching)
1. Separate "did the model contradict its source" (faithfulness) from "is the claim actually true in the world" (factuality) — a grounded system needs both checks, and they fail differently.
2. Overlap-based automatic metrics (ROUGE-style) correlate poorly with actual hallucination — entailment/QA-based or LLM-judge-based checks are necessary for a meaningful automated gate.
3. Hallucination rate and type is task-dependent — a mitigation that works for summarization faithfulness won't necessarily transfer to open-domain QA or dialogue.
4. Decoding strategy and exposure bias are model-side causes independent of retrieval quality — even a perfectly relevant retrieved context doesn't guarantee a faithful generation.

## Key quotes (fair use — short)
> "We provide a broad overview of the research progress and challenges in the hallucination problem in NLG." — Abstract

## Applicability
- **Fleet engineering** — Gives precise vocabulary for triage: when an agent output is wrong, classify it as intrinsic (contradicts retrieved evidence — a RAGAS-faithfulness-style bug) vs. extrinsic (unverifiable addition) vs. factuality failure (source itself wrong) before choosing a fix, rather than treating all wrongness as one bug class.
- **RestoreAssist / Synthex** — Margot's S500-grounded answers should be audited specifically for intrinsic hallucination (citing a section number that doesn't say what's claimed) separately from extrinsic additions (plausible-sounding but unsupported detail) — the two need different fixes (grounding/citation-check vs. output-length/confidence-calibration).

## Links & further reading
- [Survey of Hallucination in Natural Language Generation (arXiv:2202.03629)](https://arxiv.org/abs/2202.03629)
