---
title: "GameFlow: a model for evaluating player enjoyment in games"
slug: sweetser-wyeth-2005-gameflow
domain: game-development
subtopic: progression-and-rewards
source_type: paper
institution: "ACM Computers in Entertainment, University of Queensland"
authors: ["Penelope Sweetser", "Peta Wyeth"]
url: "https://ntnu.no/wiki/download/attachments/112986425/GameFlow.pdf?api=v2"
published: 2005-07
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, curriculum, scenario]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [flow, csikszentmihalyi, gameflow, difficulty, feedback, strategy-games]
status: draft
---
# GameFlow: a model for evaluating player enjoyment in games

> **Source:** ACM Computers in Entertainment, University of Queensland · paper · [Computers in Entertainment 3(3), Article 3A (third-party hosted copy)](https://ntnu.no/wiki/download/attachments/112986425/GameFlow.pdf?api=v2) · retrieved 2026-10-22
> **Evidence grade:** B2 — Peer-reviewed ACM article by Australian authors, read in full. The copy read is hosted on a university wiki, not the ACM site; validated on two real-time strategy games by expert review only.

## Why this matters
Flow is the standard theory for balancing challenge and skill, and this model turns it into criteria a team can check. It was tested on strategy games, the same family as Restoration World.

## Key claims
- GameFlow has eight elements: concentration, challenge, skills, control, clear goals, feedback, immersion and social interaction, each with criteria (Abstract and section 3, Table II).
- The model is built on Csikszentmihalyi's 1990 elements of flow and was drawn from game-design heuristics in the literature (sections 2 and 3, Table I).
- Challenge is called the most important aspect of good game design; games should match the player's skill level, vary difficulty and keep an appropriate pace (section 3.2).
- If challenges are greater than skills the result is anxiety; if challenges are less than skills the result is apathy (section 3.2, citing Johnson and Wiles 2003).
- Difficulty should rise gradually as the player gains mastery, and games should not start out too difficult (section 3.2).
- Criteria include: overriding goals clear and shown early; intermediate goals clear at appropriate times; feedback on progress towards goals; immediate feedback on actions; the player always knowing status or score (Table II).
- Tutorials should teach through play, with players able to start without reading a manual (Table II, challenge criteria).
- Validation: expert reviews of two real-time strategy games, one high-rated and one low-rated; the criteria distinguished the two and identified why one failed (Abstract).

## Durable principles
1. Match challenge to skill and raise it as skill grows; too hard gives anxiety, too easy gives boredom.
2. State the goal early, show progress, and give immediate feedback on each action.
3. Teach inside the game, not in a manual.

## In the game
- **Difficulty ladder per scenario (our design):** each scenario has a skill tier (hint-heavy, standard, expert) and the game suggests the next tier from the player's last result, aiming at the flow channel between anxiety and apathy. Years 1 to 4.
- **Goal and status panel (our design):** the top bar always shows the job goal (for example dry the structure to the target), what is done and what remains, meeting the clear-goals and feedback criteria.
- **GameFlow review before release (our design):** each stage gets an eight-element expert check, recorded in the build log, as a cheap pre-test; this is not a substitute for player testing.

## Links
- Source: [Computers in Entertainment 3(3), Article 3A (third-party hosted copy)](https://ntnu.no/wiki/download/attachments/112986425/GameFlow.pdf?api=v2)
- Related: [[ryan-rigby-przybylski-2006-motivational-pull-of-video-games]], [[hopson-2001-behavioral-game-design]], [[gameanalytics-2026-mobile-pc-retention-benchmarks]]
