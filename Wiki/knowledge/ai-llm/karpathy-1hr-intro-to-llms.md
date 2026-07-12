---
title: "[1hr Talk] Intro to Large Language Models"
slug: karpathy-1hr-intro-to-llms
domain: ai-llm
subtopic: course
source_type: talk
institution: "Andrej Karpathy (independent, ex-OpenAI/Tesla)"
authors: ["Andrej Karpathy"]
url: "https://www.youtube.com/watch?v=zjkBMFhNj_g"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
grounds: [fleet-eng, synthex, restoreassist]
tags: [llm, pretraining, finetuning, rlhf, scaling-laws, tool-use, llm-os, security, agents]
status: verified
---

# [1hr Talk] Intro to Large Language Models

> **Source:** Andrej Karpathy · talk (YouTube, ~1h) · [link](https://www.youtube.com/watch?v=zjkBMFhNj_g) · retrieved 2026-07-12
> **Evidence grade:** A2 — completely reliable source; general-audience but technically precise talk by a founding OpenAI member, mirrored on Internet Archive, widely cited as the standard non-specialist LLM primer.

## Why this matters
This is the single best "how do the pieces fit together" survey — pretraining, finetuning, RLHF, scaling laws, tool use, and security risks in one coherent mental model — useful as the onboarding grounding for anyone building agent/RAG systems on top of frontier LLMs.

## Key claims
- **Training an LLM is a two-stage pipeline**: pretraining (predict next token over a trillion-token internet-scale corpus, ~99% of compute cost) followed by finetuning (a much smaller, high-quality curated dataset that teaches the assistant *persona* and response format).
- **RLHF (Reinforcement Learning from Human Feedback) is a further refinement stage** on top of supervised finetuning — a reward model trained on human comparisons of outputs is used to further push the model's outputs toward preferred behavior, at the cost of some output diversity/entropy.
- **Scaling laws are empirically smooth and predictable**: model performance (loss) is a well-behaved function of parameter count N and training tokens D — enabling labs to forecast a large run's outcome before spending the compute — *"LLM Scaling Laws" chapter.*
- **Tool use is taught, not innate**: models learn when/how to call a calculator, browser, or code interpreter from finetuning examples that demonstrate the tool-call format in context, not from anything architecturally special.
- **Karpathy frames the LLM as the "kernel process" of a new kind of operating system** — the context window is RAM, the weights are a compressed lossy "internet," and tools/retrieval/other models are peripherals it can call out to.
- **Retrieval (RAG) is framed as an extension of the context window / working memory** — rather than relying purely on parametric (weights-encoded) knowledge, relevant external documents are fetched and loaded into context at inference time.
- **LLMs "hallucinate" because next-token prediction has no built-in notion of "I don't know"** — confident-sounding fabrication is the expected behavior of the training objective absent explicit calibration training.
- **Jailbreaks and prompt injection are treated as a fundamentally unsolved security surface**, not a bug that will be definitively patched — analogous to an early, immature OS security model.

## Durable principles (the teaching)
1. Separate "what the model knows" (parametric, baked into weights at pretraining, expensive/slow to update) from "what the model is told" (in-context, cheap, instantly updatable) — this distinction is the entire design rationale for RAG.
2. Any capability you want an LLM-based agent to have reliably (tool use, refusal, formatting) should be treated as something to *demonstrate in finetuning or few-shot examples*, not something to assume emerges from pretraining alone.
3. Because hallucination is a structural property of the objective, production systems need external grounding (retrieval, verification, citations) rather than trusting raw model confidence.
4. Treat the context window as a scarce, ordered resource (Karpathy's "RAM" analogy) — what you put in it and where you put it materially changes output quality.
5. Security for LLM systems is still an open research problem; design assuming adversarial inputs will eventually find a jailbreak, not that the model's guardrails are complete.

## Key quotes (fair use — short)
> "LLMs are the kernel process of a new Operating System." — [1hr Talk] Intro to Large Language Models

## Applicability
- **Fleet engineering** — directly grounds the design rationale behind grounding/RAG-first agent architecture, context-window budget discipline, and the assumption that raw model output must be verified rather than trusted.
- **RestoreAssist / Synthex** — the parametric-vs-context distinction is the core justification for RestoreAssist's RAG-grounded S500 answers (Margot) instead of relying on model memory; the hallucination framing justifies mandatory citation/evidence requirements in generated reports.

## Links & further reading
- [1hr Talk: Intro to LLMs (YouTube)](https://www.youtube.com/watch?v=zjkBMFhNj_g)
- [Internet Archive mirror](https://archive.org/details/youtube-zjkBMFhNj_g)
