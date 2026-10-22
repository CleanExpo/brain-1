---
title: "Procedural Content Generation via Machine Learning (PCGML)"
slug: summerville-pcgml-survey
domain: game-development
subtopic: procedural-generation
source_type: paper
institution: "arXiv (cs.AI); authors from several universities and industry"
authors: ["Adam Summerville", "Sam Snodgrass", "Matthew Guzdial", "Christoffer Holmgard", "Amy K. Hoover", "Aaron Isaksen", "Andy Nealen", "Julian Togelius"]
url: "https://arxiv.org/abs/1702.00539"
published: 2017
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [scenario, building-model]
apprentice_year: 3
grounds: [restoration-world]
tags: [pcgml, machine-learning, survey, content-generation]
status: draft
---
# Procedural Content Generation via Machine Learning (PCGML)

> **Source:** arXiv:1702.00539 · paper · [PCGML survey](https://arxiv.org/abs/1702.00539) · retrieved 2026-10-22
> **Evidence grade:** B2 — widely cited survey by recognised authors; the arXiv page (abstract level only) lists no journal, so it is treated as a preprint. Only the abstract page was read.

## Why this matters
It states what machine-learned content generation can and cannot do from small data. Our scenario library will start with few real examples, which is the survey's main open problem.

## Key claims
- Version history on the page (v3 is 7 May 2018, used for the retrieved text): v1 2 February 2017, v2 16 August 2017, v3 7 May 2018.
- PCGML uses machine learning models trained on existing game content to generate new game content.
- Scope: functional content such as platformer levels, game maps, interactive fiction stories and collectible card game cards, not cosmetic assets like sprites or sound.
- Applications named: autonomous generation, co-creation, mixed-initiative design, compression, repair, critique and content analysis.
- Methods reviewed include neural networks, LSTMs, autoencoders, convolutional networks, Markov models, n-grams, clustering and matrix factorisation.
- Open problems named: learning from small datasets, scarce training data, multi-layered learning, style transfer, parameter tuning and using PCG as a game mechanic.
- Jurisdiction note: international survey; no AU or NZ data content.

## Durable principles
1. Learned generators need a corpus; with a small corpus, hand-authored rules and grammars are safer.
2. Machine learning is also useful for repair and critique of content, not only creation.
3. Match the method to data volume.

## In the game
- **Start rule-based, build team year 3 (our design):** do not train a generator until the scenario library has enough authored examples; until then use grammars and WFC.
- **Critique pass (our design):** use a learned or LLM critic to flag generated scenarios with no decision points or impossible damage, the survey's "critique" application.
- **Mixed-initiative scenario editor (our design):** trainers adjust a generated scenario by hand and the tool repairs inconsistencies, matching the survey's mixed-initiative idea.

## Links
- Source: [arXiv abstract](https://arxiv.org/abs/1702.00539)
- Related: [[togelius-search-based-pcg-survey]], [[merrell-computer-generated-residential-layouts]], [[gallotta-llms-and-games-survey]]
