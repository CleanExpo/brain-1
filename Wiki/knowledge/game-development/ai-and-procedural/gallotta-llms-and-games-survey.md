---
title: "Large Language Models and Games: A Survey and Roadmap"
slug: gallotta-llms-and-games-survey
domain: game-development
subtopic: llm-npcs
source_type: paper
institution: "IEEE Transactions on Games (arXiv preprint)"
authors: ["Roberto Gallotta", "Graham Todd", "Marvin Zammit", "Sam Earle", "Antonios Liapis", "Julian Togelius", "Georgios N. Yannakakis"]
url: "https://arxiv.org/pdf/2402.18659"
published: 2024
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [client-trait, scenario, decision]
apprentice_year: 4
grounds: [restoration-world]
tags: [llm, games, survey, npc, hallucination, rag, player-assistant]
status: draft
---
# Large Language Models and Games: A Survey and Roadmap

> **Source:** IEEE Transactions on Games (early access 2024) · paper · [arXiv:2402.18659](https://arxiv.org/pdf/2402.18659) · retrieved 2026-10-22
> **Evidence grade:** B1 — survey by leading games-AI researchers, journal reference listed on the arXiv page, full text read.

## Why this matters
It maps every role an LLM can play in a game and names the limits. It is the checklist for deciding where an LLM is allowed in Restoration World and where it is not.

## Key claims
- arXiv page: v1 28 February 2024, latest revision v5 9 December 2024, journal reference IEEE Transactions on Games 2024 (early access); the authors call it the first comprehensive survey and roadmap on LLMs and games.
- Section 3.2: LLMs can control NPCs through dialogue and through behaviour; background NPCs (small talk) can be loosely constrained, foreground NPCs (quest-givers, merchants) need tighter grounding because hallucinations matter more.
- Section 3.2: giving the LLM the current environment state, not only the conversation history, reduces volatility; the survey describes Ubisoft's Neo NPC demo as using hand-crafted personas and prompt-level care to limit toxicity and social bias.
- Section 5: LLMs hallucinate plausible but false statements, act confidently when wrong, and an NPC may hallucinate quests that do not exist in the game.
- Section 5: context-length limits are a problem for long-term tracking of game state; the survey proposes retrieval-augmented generation (RAG) over a database of game events as a hypothetical mitigation.
- Section 5: LLMs are trained to comply with user requests, which the survey flags as a concern when the LLM acts as a Game Master, which should curb player requests.
- Jurisdiction note: international academic survey; no AU or NZ regulation covered.

## Durable principles
1. Ground foreground characters in game state; leave decorative ones loose.
2. Every generated fact that affects play must be checkable against the game's data.
3. Treat the LLM as an improviser, not a rules engine.

## In the game
- **Role map, build team year 4 (our design):** allowed LLM roles are background chatter, client personality text and trainer-side scenario drafting; forbidden roles are anything stating a standard, a legal rule or an assessment answer.
- **State-grounded prompts (our design):** every live line receives the scenario state (moisture readings, category, cost so far) so the client cannot invent a different leak.
- **Refusal tests (our design):** red-team clients that must refuse unreasonable requests and must not invent standards.

## Links
- Source: [arXiv PDF](https://arxiv.org/pdf/2402.18659)
- Related: [[park-generative-agents]], [[ji-hallucination-survey]], [[lewis-retrieval-augmented-generation]], [[owasp-llm-top-10-2025]], [[steam-content-survey-ai-disclosure]]
