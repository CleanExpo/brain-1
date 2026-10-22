---
title: "Survey of Hallucination in Natural Language Generation"
slug: ji-hallucination-survey
domain: game-development
subtopic: llm-safety
source_type: paper
institution: "ACM Computing Surveys (arXiv preprint)"
authors: ["Ziwei Ji", "Nayeon Lee", "Rita Frieske", "Tiezheng Yu", "Dan Su", "Yan Xu", "Etsuko Ishii", "Yejin Bang", "Delong Chen", "Wenliang Dai", "Ho Shu Chan", "Andrea Madotto", "Pascale Fung"]
url: "https://arxiv.org/abs/2202.03629"
published: 2022
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [decision, client-trait]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [hallucination, nlg, llm, survey, evaluation]
status: draft
---
# Survey of Hallucination in Natural Language Generation

> **Source:** ACM Computing Surveys (arXiv preprint) · paper · [arXiv:2202.03629](https://arxiv.org/abs/2202.03629) · retrieved 2026-10-22
> **Evidence grade:** B1 — published in ACM Computing Surveys per the arXiv page; only the abstract page was read.

## Why this matters
Training content must not teach a wrong rule. This survey defines hallucination and lists the task types where it appears, including dialogue and question answering, which are the two uses planned for LLM clients and tutors.

## Key claims
- arXiv page: v1 submitted 8 February 2022, latest revision v7 on 14 July 2024; published in ACM Computing Surveys 2022.
- Abstract: neural text generators can produce fluent output that contains unintended or unsupported content, called hallucination, which undermines reliability in real-world use.
- The survey covers metrics and mitigation methods and open directions in a general first part.
- The second part covers task-specific hallucination: abstractive summarisation, dialogue generation, generative question answering, data-to-text generation, machine translation and vision-language generation.
- It also addresses hallucination in large language models.
- Jurisdiction note: international academic survey; no AU or NZ specifics.

## Durable principles
1. Fluent is not true; a confident tone is no evidence.
2. Check generated claims against a source of record.
3. Measure hallucination on your own domain, not on general benchmarks.

## In the game
- **No ungrounded standards, build team year 4 (our design):** an LLM never states an S500 value, a legal threshold or a Safe Work rule; those come from the vault notes only, and the game shows the note it used.
- **Hallucination test set (our design):** a set of 200 restoration questions with vault answers, run against each model change; block release if unsupported answers rise.
- **Teach-back (our design):** when a tutor LLM explains a mistake, the game verifies the cited rule exists in the knowledge base before showing the text.

## Links
- Source: [arXiv abstract](https://arxiv.org/abs/2202.03629)
- Related: [[lewis-retrieval-augmented-generation]], [[zheng-llm-as-a-judge]], [[gallotta-llms-and-games-survey]], [[owasp-llm-top-10-2025]]
