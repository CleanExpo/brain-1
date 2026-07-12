---
title: "Toy Models of Superposition"
slug: toy-models-of-superposition
domain: ai-llm
subtopic: interpretability
source_type: article
institution: "Anthropic"
authors: ["Nelson Elhage", "Tristan Hume", "Catherine Olsson", "Nicholas Schiefer", "Tom Henighan", "Shauna Kravec", "Zac Hatfield-Dodds", "Robert Lasenby", "Dawn Drain", "Carol Chen", "Roger Grosse", "Sam McCandlish", "Jared Kaplan", "Dario Amodei", "Martin Wattenberg", "Christopher Olah"]
url: "https://arxiv.org/abs/2209.10652"
published: 2022
retrieved: 2026-07-12
evidence_grade: B2
tags: [mechanistic-interpretability, superposition, polysemanticity, sparse-features, transformer-circuits]
status: verified
---

# Toy Models of Superposition

> **Source:** Anthropic (Transformer Circuits Thread) · article / paper · [link](https://arxiv.org/abs/2209.10652) · retrieved 2026-07-12
> **Evidence grade:** B2 — industry-lab research (not peer-reviewed in the traditional venue sense) but from Anthropic's interpretability team, methodologically rigorous with open toy-model code, and its central claims (superposition, phase changes) have been independently replicated and extended by the broader interpretability community, including Anthropic's own follow-up "Towards Monosemanticity" (2023).

## Why this matters
Superposition is the mechanistic reason a single neuron or feature direction in a model can't be trusted as "the" explanation for a behavior — directly relevant to any fleet effort to explain, audit, or trust *why* an agent produced a given output rather than only checking *whether* the output is correct.

## Key claims
- Neural networks with more features than dimensions can still represent all of them by storing features **in superposition** — as near-orthogonal but overlapping directions — at the cost of interference between features, provided features are sufficiently **sparse** (rarely co-occurring) — *§2*.
- **Polysemanticity** (a single neuron responding to multiple unrelated concepts) is explained as a direct consequence of superposition rather than being an unstructured or random artifact — *§2*.
- The degree of superposition undergoes a **phase change** as feature sparsity and importance vary — models transition sharply between dedicating a full dimension to a feature versus packing it in superposition with others — *§3*.
- The geometry of superposed features connects to **uniform polytope structures** — features arrange themselves in configurations analogous to geometric packing problems as the model tries to minimize interference — *§4*.
- Superposition provides a mechanistic link to **adversarial examples**: the interference between superposed features is hypothesized as one contributor to why small input perturbations cause large, unrelated output changes — *§5*.
- The paper explicitly frames superposition as a fundamental **obstacle to mechanistic interpretability**: individual neuron activations cannot be reliably interpreted in isolation when superposition is present, motivating the sparse-dictionary-learning approach used in the team's later "Towards Monosemanticity" work — *§6*.

## Durable principles (the teaching)
1. "Interpretable unit = individual neuron" is a false assumption once superposition is present — interpretability tooling must look for directions/features in activation space, not just per-neuron activations.
2. Sparsity of the underlying features (not just model size) is the key variable that determines how much superposition — and therefore how much polysemanticity — a model will exhibit.
3. A model that looks like it has few unexplainable "black box" neurons may actually be running many more computations in superposition than its neuron count suggests — apparent simplicity is not evidence of true simplicity.
4. Mechanistic auditing of a model's internals is a different (and harder) problem than behavioral evaluation — behavioral tests (MT-Bench-style, RAGAS-style) tell you *what* a model does; interpretability work tries to tell you *how*, and the two should be treated as complementary, not substitutes.

## Key quotes (fair use — short)
> "We use toy models... to investigate how and when models represent more features than they have dimensions... a phenomenon we call superposition." — Abstract

## Applicability
- **Fleet engineering** — Reinforces that judge-gates and behavioral evals (LLM-as-judge, RAGAS-style checks) are necessary but not sufficient for trust — they audit outputs, not the internal mechanism producing them; treat "passed the eval" and "we understand why it did the right thing" as separate claims when scoping autonomy-ladder gates for higher-stakes agent actions.
- **RestoreAssist / Synthex** — Not directly actionable for a product built on closed frontier-model APIs (no weight access for circuit analysis), but the conceptual lesson applies: don't infer "the model reliably understands S500 §8" from one correct-looking answer — that single correct output may be produced by a superposed/overlapping representation that fails on a nearby, slightly different prompt, which is why broad, varied eval coverage (not spot checks) matters for grounded-answer systems.

## Links & further reading
- [Toy Models of Superposition (arXiv:2209.10652)](https://arxiv.org/abs/2209.10652)
- [Toy Models of Superposition — Transformer Circuits Thread](https://transformer-circuits.pub/2022/toy_model/index.html)
- [Towards Monosemanticity: Decomposing Language Models With Dictionary Learning (follow-up)](https://transformer-circuits.pub/2023/monosemantic-features)
