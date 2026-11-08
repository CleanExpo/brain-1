---
title: "Behavioral game design"
slug: hopson-2001-behavioral-game-design
domain: game-development
subtopic: progression-and-rewards
source_type: report
institution: "Game Developer (formerly Gamasutra)"
authors: ["John Hopson"]
url: "https://www.gamedeveloper.com/design/behavioral-game-design"
published: 2001-04-27
retrieved: 2026-10-22
evidence_grade: C3
jurisdiction: [AU, NZ]
game: [decision, curriculum, business-rule]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [reward-schedules, fixed-ratio, variable-ratio, reinforcement, extinction, progression]
status: draft
---
# Behavioral game design

> **Source:** Game Developer (formerly Gamasutra) · report · [Behavioral Game Design, Game Developer](https://www.gamedeveloper.com/design/behavioral-game-design) · retrieved 2026-10-22
> **Evidence grade:** C3 — Developer-trade article by a game psychologist, read in full. Argued from animal-learning principles and game examples, not tested on players; the article does not discuss ethics.

## Why this matters
Reward schedules decide whether players work in bursts, steadily, or quit. This is the plain-language catalogue of schedules a progression designer needs, to be used with the ethics notes in this folder.

## Key claims
- A contingency, also called a schedule of reinforcement, is a rule that decides when a reward is given; the actions that meet the rule are responses.
- Fixed ratio: reward after a set number of actions (the article's example is an extra life after 20 kills). Players pause after a reward and then act quickly; larger ratios lengthen the pause, as with growing experience needed per level in Dungeons and Dragons.
- Variable ratio: the number of actions needed varies around an average. The article says it produces a steady, high rate of activity, the highest of the four schedules.
- Fixed interval: a reward becomes available after a set time; players pause, then check more often as the time nears. Variable interval: the wait changes after each reward, giving steady but slower activity.
- Removing rewards ('extinction') causes frustration; the article advises reducing rewards gradually and avoiding sharp difficulty spikes.
- Long pauses and waits can make players walk away; the article suggests offering several activities at once so a drop in one does not end play.
- The article presents avoidance schedules, such as house decay in Ultima Online, as a cheap tool for developers because they need no new rewards, and does not judge whether that is exploitative.
- Jurisdiction note: US developer-trade article from 2001, based on animal-learning research and games for a general market; no Australian or New Zealand evidence, so apply as a design principle only.

## Durable principles
1. Pick the schedule on purpose: ratio schedules drive bursts, variable schedules drive steady play.
2. Taper, never cut, a reward the player has come to expect.
3. Offer parallel activities so a lull in one does not become quitting.

## In the game
- **Fixed-ratio levelling for skills (our design):** a staff skill rises after a stated number of completed jobs of that type, shown on screen. Predictable and honest, in line with the time-honesty rule in [[zagal-bjork-lewis-dark-patterns-in-game-design]]. Year 1 to 2.
- **Variable events in the world, not the shop (our design):** surprise hazards, a late client call or a hidden second leak arrive on a variable schedule, which keeps scenarios fresh without any link to rewards for sale.
- **Parallel jobs (our design):** the Football-Manager-style layer keeps several jobs and staff decisions open at once, so waiting on a drying job never stalls play.
- **No avoidance decay on the career path (our design):** a rank never decays because the player was away; only optional cosmetic streaks may.

## Links
- Source: [Behavioral Game Design, Game Developer](https://www.gamedeveloper.com/design/behavioral-game-design)
- Related: [[zagal-bjork-lewis-dark-patterns-in-game-design]], [[sweetser-wyeth-2005-gameflow]], [[sailer-homner-2020-gamification-of-learning-meta-analysis]]
