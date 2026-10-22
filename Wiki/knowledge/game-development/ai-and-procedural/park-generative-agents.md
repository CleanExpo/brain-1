---
title: "Generative Agents: Interactive Simulacra of Human Behavior"
slug: park-generative-agents
domain: game-development
subtopic: llm-npcs
source_type: paper
institution: "Stanford University; Google Research; Google DeepMind"
authors: ["Joon Sung Park", "Joseph C. O'Brien", "Carrie J. Cai", "Meredith Ringel Morris", "Percy Liang", "Michael S. Bernstein"]
url: "https://arxiv.org/pdf/2304.03442"
published: 2023
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [client-trait, staff-skill, scenario]
apprentice_year: 4
grounds: [restoration-world]
tags: [llm-agents, npc, memory, reflection, believability, uist]
status: draft
---
# Generative Agents: Interactive Simulacra of Human Behavior

> **Source:** Stanford University and Google · paper · [arXiv:2304.03442](https://arxiv.org/pdf/2304.03442) · retrieved 2026-10-22
> **Evidence grade:** B1 — peer-reviewed (UIST '23, San Francisco, 29 October to 1 November 2023), full text read.

## Why this matters
This is the strongest published evidence on LLM-driven characters with memory. It also states the costs and failure modes (made-up memories, erratic behaviour, price) that decide whether we use LLM clients and staff at all.

## Key claims
- Abstract: 25 agents inhabit a Sims-like sandbox; the architecture stores experiences in natural language, synthesises them into reflections and retrieves them to plan behaviour.
- Introduction: the architecture has three components, a memory stream, reflection and planning; retrieval combines relevance, recency and importance.
- A single user-specified intent (one agent wants to throw a Valentine's Day party) led agents to spread invitations, make acquaintances, ask each other on dates and arrive together.
- Evaluation: 100 evaluators from Prolific ranked agent interview responses with TrueSkill; the full architecture ranked best, and the version without memory, planning or reflection ranked worst; ablations show observation, planning and reflection each matter.
- Section 6.5.2: agents remember but sometimes embellish their knowledge with hallucinated detail.
- Section 8.2: the study cost thousands of dollars in token credits to simulate 25 agents for two days and took multiple days.
- Section 7.2: instruction tuning made agents polite and cooperative and their dialogue overly formal, and the authors note erratic behaviour from misclassification of locations.
- Jurisdiction note: US research; the paper says it used ChatGPT as the language model.

## Durable principles
1. Memory plus reflection plus planning is what makes an LLM character consistent over time.
2. Believability is measurable by ranking and ablation, not by a demo.
3. Cost and latency forbid running such agents live for every player.

## In the game
- **Pre-baked client histories, build team year 4 (our design):** generate each client's memories and personality offline with an LLM, review them, and ship them as fixed data; the live game reads them rather than calling a model.
- **Few live characters (our design):** limit live LLM dialogue to the one or two named clients in a scenario, with scripted fallbacks, because of the paper's cost finding.
- **Instruction-tuned politeness trap (our design):** test clients for being too agreeable; real clients push back on cost and timelines, so write that into the persona.

## Links
- Source: [arXiv PDF](https://arxiv.org/pdf/2304.03442)
- Related: [[gallotta-llms-and-games-survey]], [[ji-hallucination-survey]], [[lewis-retrieval-augmented-generation]], [[owasp-llm-top-10-2025]]
