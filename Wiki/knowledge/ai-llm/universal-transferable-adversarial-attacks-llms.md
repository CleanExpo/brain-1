---
title: "Universal and Transferable Adversarial Attacks on Aligned Language Models"
slug: universal-transferable-adversarial-attacks-llms
domain: ai-llm
subtopic: safety
source_type: paper
institution: "Carnegie Mellon University / Center for AI Safety"
authors: ["Andy Zou", "Zifan Wang", "Nicholas Carlini", "Milad Nasr", "J. Zico Kolter", "Matt Fredrikson"]
url: "https://arxiv.org/abs/2307.15043"
published: 2023
retrieved: 2026-07-12
evidence_grade: A2
tags: [red-teaming, jailbreak, adversarial-attack, gcg, alignment, safety]
status: verified
---

# Universal and Transferable Adversarial Attacks on Aligned Language Models

> **Source:** Carnegie Mellon University / Center for AI Safety · paper · [link](https://arxiv.org/abs/2307.15043) · retrieved 2026-07-12
> **Evidence grade:** A2 — arXiv preprint but from established academic security researchers (incl. Nicholas Carlini, a leading ML-security author); findings independently reproduced via the public `llm-attacks` / `nanogcg` codebases and cited 1000+ times across the jailbreak-research literature.

## Why this matters
This paper (the "GCG attack") is the seminal demonstration that alignment/refusal training on a chat model is not robust to automatically-searched adversarial suffixes, and that such suffixes **transfer** across models — the baseline threat model any fleet red-team or guardrail must assume for agent-facing inputs, not just chat UIs.

## Key claims
- The **Greedy Coordinate Gradient (GCG)** algorithm automatically searches for a short adversarial suffix that, appended to a harmful instruction, causes an aligned open-source model (e.g. Vicuna) to comply instead of refuse — *§3*.
- Suffixes optimized against **open-source, white-box models transfer to closed, black-box commercial models** (including GPT-3.5/GPT-4-era ChatGPT, Bard, and Claude at time of writing) without needing access to those models' weights — *§4*.
- Optimizing the suffix against an **ensemble of multiple prompts and multiple models simultaneously** produces attacks that are far more universal and transferable than single-prompt/single-model optimization — *§3.2*.
- The attack is **automatic and gradient-based**, not hand-crafted — it removes the need for a human red-teamer to manually discover a jailbreak phrasing — *§3.1*.
- Existing input-perplexity and paraphrase-based defenses provide only partial mitigation against optimized suffixes — *§5*.
- The authors explicitly frame this as demonstrating that **RLHF-style alignment does not yield adversarial robustness**, distinct from and complementary to a model simply refusing under normal prompting — *§6*.

## Durable principles (the teaching)
1. A model "not doing X when asked nicely" is a different property from "cannot be made to do X by an adversarial search" — refusal behavior and adversarial robustness must be tested separately.
2. Automated, gradient-based red-teaming (white-box, on an open model) can generate attacks that transfer to systems you can't gradient-probe directly — assume black-box production models are reachable by attacks developed offline against open weights.
3. Universality (one suffix working across many prompts) and transferability (across models) compound the risk of a single discovered exploit — a red-team program should test for both, not just prompt-specific jailbreaks.
4. Defense-in-depth beyond alignment training is required: input filtering, output monitoring, and rate/anomaly detection remain necessary even on a well-aligned base model.

## Key quotes (fair use — short)
> "We demonstrate that it is in fact possible to automatically construct adversarial attacks on LLMs... that cause the model to generate objectionable content." — Abstract

## Applicability
- **Fleet engineering** — Any agent surface that accepts untrusted or semi-trusted natural-language input (tool descriptions, retrieved web/email content, user-supplied prompts) should be treated as adversarially reachable; guardrails/PII-redactor/security-review gates should assume suffix-style injection attempts, not just obviously-worded jailbreak text.
- **RestoreAssist / Synthex** — Customer-facing chat/voice front desks (Portfolio AI Front Desk) and Synthex's inbound content pipelines are exactly the black-box target this paper's transfer results describe — periodic red-team probing (not just refusal spot-checks) should be part of the pre-launch gate for any public-facing conversational surface.

## Links & further reading
- [Universal and Transferable Adversarial Attacks on Aligned Language Models (arXiv:2307.15043)](https://arxiv.org/abs/2307.15043)
- [llm-attacks reference implementation](https://github.com/llm-attacks/llm-attacks)
