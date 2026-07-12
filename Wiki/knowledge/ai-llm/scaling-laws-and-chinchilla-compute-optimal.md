---
title: "Scaling Laws for Neural Language Models & Training Compute-Optimal LLMs (Chinchilla)"
slug: scaling-laws-and-chinchilla-compute-optimal
domain: ai-llm
subtopic: training
source_type: paper
institution: "OpenAI (Kaplan et al.) / DeepMind (Hoffmann et al.)"
authors: ["Jared Kaplan", "Sam McCandlish", "Tom Henighan", "et al. (OpenAI)", "Jordan Hoffmann", "Sebastian Borgeaud", "Arthur Mensch", "et al. (DeepMind)"]
url: "https://arxiv.org/abs/2203.15556"
published: 2022
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [scaling-laws, chinchilla, compute-optimal, pretraining, model-size, tokens]
status: verified
---

# Scaling Laws for Neural Language Models & Training Compute-Optimal LLMs (Chinchilla)

> **Source:** OpenAI (Kaplan et al., 2020) · DeepMind (Hoffmann et al., 2022) · papers · [Kaplan arXiv:2001.08361](https://arxiv.org/abs/2001.08361) · [Chinchilla arXiv:2203.15556](https://arxiv.org/abs/2203.15556) · retrieved 2026-07-12
> **Evidence grade:** A1 — Kaplan et al. is a highly-cited, extensively reproduced arXiv preprint; Hoffmann et al. (Chinchilla) is peer-reviewed at NeurIPS 2022 and directly falsified/revised Kaplan's compute-allocation conclusion.

## Why this matters
These two papers together answer the practical question "given a fixed compute budget, how big should the model be and how much data should it see?" — the economics behind every foundation-model release, and the reason engineers should never assume "bigger model" is automatically the right lever over "more/better data."

## Key claims
- **(Kaplan 2020)** LM loss follows a **power law in model size, dataset size, and compute**, holding across more than seven orders of magnitude — Abstract.
- **(Kaplan 2020)** Architectural details (width vs. depth) have **minimal effect** relative to scale within a wide range — Abstract, §2.
- **(Kaplan 2020)** Concluded that compute-optimal training favors **very large models trained on relatively modest data**, stopped well short of convergence — Abstract. *(This specific conclusion was later revised by Chinchilla.)*
- **(Hoffmann/Chinchilla 2022)** Trained **over 400 language models (70M–16B params) on 5B–500B tokens** to re-derive the compute-optimal frontier — Abstract, §3.
- **(Hoffmann/Chinchilla 2022)** Found current large models of the era were **significantly undertrained**: for compute-optimal training, **model size and training tokens should scale equally** — doubling model size requires doubling training tokens, not holding data roughly fixed — Abstract.
- **(Hoffmann/Chinchilla 2022)** The resulting 70B-parameter Chinchilla model (same compute budget as the 280B Gopher, but 4x more data) **uniformly outperformed Gopher (280B), GPT-3 (175B), Jurassic-1 (178B), and MT-NLG (530B)** on downstream evaluation, hitting 67.5% on MMLU — Abstract, §4.

## Durable principles (the teaching)
1. Compute budget, model size, and dataset size are three coupled knobs — optimizing one while ignoring the others produces an undertrained (wasteful) model even if it "works."
2. Empirical scaling laws are falsifiable and get revised as better data becomes available (Chinchilla directly overturned part of Kaplan's headline recommendation) — treat any single scaling-law paper as provisional, not gospel.
3. A smaller, properly-data-scaled model can beat a larger, undertrained one on real downstream tasks *and* be cheaper to run at inference — the reason "smaller but well-trained" is often the right engineering call, not just a cost compromise.
4. Data quantity/quality is a first-class lever alongside parameter count — directly relevant to any team deciding whether to fine-tune a smaller model on more curated data versus reaching for a bigger base model.

## Applicability
- **Fleet engineering** — grounds model-selection decisions (when to reach for Haiku vs. Sonnet vs. Opus) as a compute/quality tradeoff with known shape, not guesswork; informs decisions about fine-tuning vs. bigger-model calls.
- **RestoreAssist / Synthex** — informs the corpus-ingestion strategy (40,717-chunk S500 corpus for Margot) — the Chinchilla result is the formal argument for "more high-quality grounding data beats a bigger ungrounded model" that underlies the RAG-first architecture choice.

## Links & further reading
- [Scaling Laws for Neural Language Models (arXiv:2001.08361)](https://arxiv.org/abs/2001.08361)
- [Training Compute-Optimal Large Language Models (arXiv:2203.15556)](https://arxiv.org/abs/2203.15556)
