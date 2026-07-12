---
title: "Reflexion: Language Agents with Verbal Reinforcement Learning"
slug: reflexion-verbal-reinforcement-learning-agents
domain: ai-llm
subtopic: agents
source_type: paper
institution: "Northeastern University / Princeton University / MIT (Reflexion project)"
authors: ["Noah Shinn", "Federico Cassano", "Edward Berman", "Ashwin Gopinath", "Karthik Narasimhan", "Shunyu Yao"]
url: "https://arxiv.org/abs/2303.11366"
published: 2023
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [agents, reflection, self-critique, reinforcement-learning, episodic-memory, agent-loop]
status: verified
---

# Reflexion: Language Agents with Verbal Reinforcement Learning

> **Source:** Reflexion project (Shinn et al.) · paper · [link](https://arxiv.org/abs/2303.11366) · retrieved 2026-07-12
> **Evidence grade:** A1 — seminal arXiv preprint, peer-reviewed and published at NeurIPS 2023; widely cited foundation for self-reflective agent loops.

## Why this matters
Reflexion establishes the pattern of improving an agent's next attempt by having it verbally critique its own failure and store that critique in memory — without any weight updates. This is the direct ancestor of "self-review before retry" loops used in fleet coding agents and multi-step task runners.

## Key claims
- **Verbal reinforcement, not gradient updates.** Reflexion agents reflect on task feedback in natural language and store that reflective text in an episodic memory buffer to inform the next trial, rather than fine-tuning model weights — *Abstract*.
- **Feedback can be scalar or free-form, external or self-generated.** The framework is flexible enough to incorporate heterogeneous signal types and sources — *Abstract, §3*.
- **State-of-the-art coding result.** Reflexion agents achieve 91% pass@1 on the HumanEval coding benchmark, surpassing the previously reported GPT-4 result at the time — *§4 (Programming experiments)*.
- **Applies across task families.** Evaluated on sequential decision-making (ALFWorld), reasoning (HotPotQA), and coding (HumanEval, MBPP, LeetCodeHard) — *§4*.
- **Faster iteration than traditional RL.** Because learning happens through language rather than parameter updates, Reflexion agents learn from trial-and-error far more sample-efficiently than classic RL fine-tuning — *§1 (Introduction)*.

## Durable principles (the teaching)
1. An agent that narrates its own failure in plain language, and carries that narration forward, often improves faster than one that only sees pass/fail signal.
2. Memory of *why* an attempt failed is more useful to a subsequent attempt than memory of *that* it failed.
3. Self-critique loops are cheap (no retraining) and composable with any base model or tool-using agent architecture.
4. Reflection is most effective when paired with an explicit retry budget — reflect, retry, reflect again, bounded by a trial cap.

## Key quotes (fair use — short)
> "Reflexion agents verbally reflect on task feedback signals, then maintain their own reflective text in an episodic memory buffer to induce better decision-making in subsequent trials." — Abstract

## Applicability
- **Fleet engineering** — Grounds the "self-review before retry" step in agent-loop and afk-agent style skills: on task failure, have the agent write a short natural-language postmortem into working memory/context before the next attempt, rather than silently re-trying identically.
- **RestoreAssist / Synthex** — Applicable to any multi-step generation pipeline (report drafting, scope generation, content drafting) where a failed validation pass should feed a written critique back into the next generation attempt instead of a blind retry.

## Links & further reading
- [arXiv abstract page](https://arxiv.org/abs/2303.11366)
- [Reference implementation (GitHub)](https://github.com/noahshinn/reflexion)
