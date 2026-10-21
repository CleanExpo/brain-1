---
title: "AI for Dynamic Difficulty Adjustment in Games"
slug: hunicke-chapman-dynamic-difficulty-adjustment
domain: game-development
subtopic: strategy-sim-design
source_type: paper
institution: "Northwestern University, Computer Science Department"
authors: ["Robin Hunicke", "Vernell Chapman"]
url: "https://users.cs.northwestern.edu/~hunicke/pubs/Hamlet.pdf"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, curriculum, scenario]
apprentice_year: 1
grounds: [restoration-world]
tags: [difficulty-curve, dynamic-difficulty, flow, inventory-theory, hamlet]
status: draft
---
# AI for Dynamic Difficulty Adjustment in Games

> **Source:** Northwestern University · paper · [Hamlet PDF (author copy)](https://users.cs.northwestern.edu/~hunicke/pubs/Hamlet.pdf) · retrieved 2026-10-22
> **Evidence grade:** B2 — Researcher-authored paper read in full text; the PDF shows no date or venue on the pages read. Tested on a shooter, so transfer to a management sim is our judgement.

## Why this matters
A training game loses a keen player to boredom and a struggling one to frustration. This paper is an early, honest treatment of when a game should quietly help, and what that costs the designer.

## Key claims
- The abstract states the core problem: games are boring when too easy and frustrating when too hard, and a fixed easy/medium/hard setting does not follow the individual player.
- Hamlet is a dynamic difficulty adjustment (DDA) system built inside the Half-Life engine. It uses Inventory Theory from operations research to analyse and adjust the supply and demand of game items such as health and ammunition (Introduction).
- Footnote 2 gives the design logic: surplus ammunition invites experimentation, scarce health packs push cautious play.
- The paper admits DDA takes control from the designer and hands it to code, and that few commercial developers have shipped such systems (section "Commercial DDA").
- Two prior approaches are named: manual annotation of task difficulty before play, and data mining with offline analysis (section "Commercial DDA").
- Hamlet watches statistics, predicts the player's future state, and intervenes when it predicts the player is "flailing", meaning repeatedly drifting toward a state where current means cannot meet immediate needs (section "Architecture").
- The target is the flow channel of Csikszentmihalyi: challenge must ramp with skill so the player is neither bored nor overwhelmed (section "Flow").
- The stated goal is to intervene just enough, keep negative feedback alive, and avoid making everything easy and predictable (section "Goals").
- Balancing cannot be automated, but directed mathematical analysis can reveal structure in a game economy (Introduction).
- Jurisdiction note: US university paper; no AU or NZ rule applies.

## Durable principles
1. Difficulty is a relationship between skill and challenge, not a setting.
2. Detect struggle from behaviour (repeated failure loops), then change supply (resources, hints, time) rather than outcomes.
3. Hidden help has a trust cost; never let adaptation make a win feel unearned.
4. Keep negative feedback; a game with no friction teaches nothing.

## In the game
- **Adaptive coaching, years 1 to 2 (our design):** if a player floods the same water-category decision three times, the tutor character offers a hint and the next scenario seeds a clearer moisture reading. The job still fails if the decision is wrong; only information supply changes.
- **Visible versus hidden adjustment (our design):** because certificates may unlock advanced areas, any adjustment must be logged and disclosed to an assessor. Assessed runs switch adaptation off; practice runs keep it on.
- **Scarcity as lever, year 3 (our design):** tune cash, crew hours and equipment availability on commercial jobs, the way the paper tunes health and ammunition, rather than altering damage physics, which must stay true to building science.
- **CleanExpo247 hall (our design):** a visitor who keeps leaving booths within seconds could be offered a guided route; this is the same flailing signal applied to browsing.

## Links
- Source: [Hamlet PDF (author copy)](https://users.cs.northwestern.edu/~hunicke/pubs/Hamlet.pdf)
- Related: [[mda-framework-hunicke-leblanc-zubek]], [[frostpunk-solski-igc-2018-scenario-writing]], [[kerbal-space-program-gameinformer-2013]]
