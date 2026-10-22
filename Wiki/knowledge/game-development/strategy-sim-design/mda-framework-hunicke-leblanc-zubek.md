---
title: "MDA: A Formal Approach to Game Design and Game Research"
slug: mda-framework-hunicke-leblanc-zubek
domain: game-development
subtopic: strategy-sim-design
source_type: paper
institution: "AAAI Workshop on Challenges in Game AI (author copy hosted by Northwestern University)"
authors: ["Robin Hunicke", "Marc LeBlanc", "Robert Zubek"]
url: "https://users.cs.northwestern.edu/~hunicke/MDA.pdf"
published: 2004
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, curriculum]
apprentice_year: 1
grounds: [restoration-world]
tags: [mda, mechanics, dynamics, aesthetics, feedback-loops, tuning, game-design]
status: draft
---
# MDA: A Formal Approach to Game Design and Game Research

> **Source:** Hunicke, LeBlanc and Zubek · paper · [MDA PDF (author copy)](https://users.cs.northwestern.edu/~hunicke/MDA.pdf) · retrieved 2026-10-22
> **Evidence grade:** B2 — Workshop paper by named researchers, opened in full; the 2004 year is from the AAAI listing seen in search, the PDF itself shows no date. Examples are board and shooter games, so transfer to a trade-training sim is our judgement.

## Why this matters
Restoration World is a system that produces behaviour, not a pile of content. MDA gives the build team one vocabulary to say what a rule change does to the player's feeling, so tuning arguments stop being "it feels off".

## Key claims
- The framework was developed and taught in the Game Design and Tuning Workshop at the Game Developers Conference, San Jose, 2001 to 2004 (Abstract).
- Mechanics are the components of the game at the level of data and algorithms. Dynamics are the run-time behaviour of mechanics acting on player inputs and on each other's outputs. Aesthetics are the emotional responses the designer wants to evoke (section "MDA").
- The designer sees mechanics give rise to dynamics, then aesthetics. The player meets it in reverse: aesthetics set the tone, then dynamics, then mechanics. Small changes in one layer cascade into the others (section "MDA as Lens").
- The paper replaces the word "fun" with eight named aesthetics: Sensation, Fantasy, Narrative, Challenge, Fellowship, Discovery, Expression, Submission (section "Aesthetics"). It lists The Sims as Discovery, Fantasy, Expression and Narrative.
- Monopoly is the worked feedback-loop example: as leaders grow wealthier they penalise others more effectively, poorer players get poorer, and once the gap widens dramatic tension and agency are lost (section "Dynamic Models").
- Proposed fixes act on mechanics: subsidies for lagging players, taxes on rich ones, or time-pressure rules such as a constant-rate tax (section "Mechanics").
- Tuning is iterative playtesting of values such as rates and thresholds. Complex calculation rules can defeat the player's sense of investment because cash and standing become hard to track (section "Tuning").
- The paper uses a thermostat as the picture of a feedback system: a measured state changes a controller that pushes the state back.
- Jurisdiction note: US research paper; no AU or NZ rule applies. The framework is method, not regulation.

## Durable principles
1. Name the feeling you want (an aesthetic) before you add a rule.
2. A positive feedback loop that rewards the leader kills the game for everyone else; decide on purpose where you want snowball and where you want a brake.
3. Every extra calculation the player must track costs engagement; keep numbers readable.
4. Design from the player's side (experience first), tune from the designer's side (mechanics).

## In the game
- **Design review vocabulary, build team, year 1 (our design):** every Restoration World system gets a one-line MDA card (mechanic, dynamic it should produce, aesthetic it serves). Water-damage drying, for example: mechanic = equipment and moisture readings; dynamic = tension between speed and cost; aesthetic = Challenge and Discovery.
- **Snowball control in the business layer, year 4 (our design):** a player who wins early jobs gets better reputation, staff and equipment. Apply the Monopoly lesson with a brake: bigger firms carry overheads, insurer panel audits and compliance load so a strong player stays stretched.
- **CleanExpo247 hall (our design):** booth visibility could snowball to the biggest sponsors. Rotating featured slots and buyer-need matching give small suppliers a path, which keeps the hall worth visiting for Fellowship and Discovery.
- **Aesthetic mix by track (our design):** Property Manager track leans Narrative and Fellowship (tenants, owners); Restorer track leans Challenge and Discovery (diagnosis, drying).

## Links
- Source: [MDA PDF (author copy)](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Related: [[hunicke-chapman-dynamic-difficulty-adjustment]], [[juul-open-and-closed-emergence-progression]], [[sid-meier-gdc-2012-interesting-decisions]]
