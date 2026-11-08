---
title: "Miles interviews game guru Paul C. (Football Manager match engine)"
slug: football-manager-match-engine-collyer-2009
domain: game-development
subtopic: strategy-sim-design
source_type: report
institution: "FM Scout (interview by Sports Interactive's Miles Jacobson)"
authors: ["Miles Jacobson", "Paul Collyer"]
url: "https://www.fmscout.com/i-631-Miles-interviews-game-guru-Paul-C.html"
published: 2009-09-13
retrieved: 2026-10-22
evidence_grade: C3
jurisdiction: [AU, NZ]
game: [decision, staff-skill, equipment]
apprentice_year: 2
grounds: [restoration-world]
tags: [football-manager, match-engine, player-preferred-moves, testing, beta]
status: draft
---
# Miles interviews game guru Paul C. (Football Manager match engine)

> **Source:** FM Scout · interview · [Miles interviews game guru Paul C.](https://www.fmscout.com/i-631-Miles-interviews-game-guru-Paul-C.html) · retrieved 2026-10-22
> **Evidence grade:** C3 — Developer-to-developer interview hosted on a fan site; the page shows an update date of 13 September 2009. Concerns an old engine version.

## Why this matters
It explains how Football Manager's engine turns individual player traits into visible match behaviour and how the team tests realism.

## Key claims
- Page updated 13 September 2009; Paul Collyer speaks on the match engine, interviewed by Miles Jacobson.
- Over the previous year the team identified weak areas such as passing and how players mark the ball carrier, and worked on them, using in-house and external beta testers.
- Collyer says the general AI is better but never "finished" in his eyes.
- Player preferred moves are actions a player tends to do in a match; many link to tactical instructions, so lowering an instruction reduces the matching move, while some, like taking long-range free kicks, shape the player regardless of tactics.
- Situational behaviour is modelled: a player on two goals may be given a penalty to chase a hat-trick; pitch conditions matter, so a player with weak first touch may struggle on a wet pitch.
- The aim of each release is a lifelike, believable match simulation that lets users express tactics as if in the dugout.
- The team uses match-analysis tools like those of real managers, and a consultant, ex-international Ray Houghton, watches matches and flags unrealistic behaviour; changes pass internal testers and beta testers.
- The page does not describe statistical calibration against real match data or how randomness works.
- Jurisdiction note: non-AU studio; no AU or NZ rule applies.

## Durable principles
1. Individual traits plus context (weather, pitch, score) create believable behaviour.
2. A domain expert watching the sim catches what testers miss.
3. The engine is never finished; keep a weak-spot list.

## In the game
- **Equipment and condition effects, years 1 to 3 (our design):** a crew member with low manual dexterity struggles with confined-space work; humid or cold sites change drying rates; both feed the job result.
- **Practitioner-in-the-loop QA (our design):** a working restorer reviews recorded runs and flags unrealistic outcomes before each scenario ships.
- **Preferred approaches (our design):** staff have working habits (over-cautious, fast and loose) that tactics orders can soften but not erase.
- **CleanExpo247 hall (our design):** beta-tested demo theatre flows with real suppliers before launch.

## Links
- Source: [Miles interviews game guru Paul C.](https://www.fmscout.com/i-631-Miles-interviews-game-guru-Paul-C.html)
- Related: [[football-manager-espn-researcher-network-2025]], [[hunicke-chapman-dynamic-difficulty-adjustment]]
