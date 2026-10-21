---
title: "Fix Your Timestep!"
slug: fix-your-timestep-gaffer
domain: game-development
subtopic: simulation-time-steps
source_type: report
institution: "Gaffer On Games (Glenn Fiedler)"
authors: ["Gaffer On Games (Glenn Fiedler)"]
url: "https://gafferongames.com/post/fix_your_timestep/"
published: 2004-06-10
retrieved: 2026-10-22
evidence_grade: C3
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [time-step, accumulator, determinism]
status: draft
---
# Fix Your Timestep!

> **Source:** Gaffer On Games (Glenn Fiedler) · report · [Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/) · retrieved 2026-10-22
> **Evidence grade:** C3 — A well-known practitioner's article, a personal blog rather than peer review, graded low as the brief requires for blogs.

## Why this matters
The standard explanation of decoupling the simulation clock from the frame rate, with the failure mode to avoid.

## Key claims
- Time is passed to the simulation in fixed dt steps; leftover time is kept in an accumulator and not discarded.
- If the simulation takes longer to run than the time it simulates it falls behind and runs more steps to catch up, the spiral of death.
- The article suggests leaving performance headroom or capping steps per frame so the simulation slows down under load.
- Dividing the accumulator remainder by dt gives a blend factor to interpolate between the previous and current states for rendering.
- Fully fixed steps give exact reproducibility from one run to the next; the semi-fixed variant is only good enough because floating-point results are not identical.
- The article is dated 10 June 2004 and written by Glenn Fiedler.
- Jurisdiction note: a non-AU/NZ personal blog from 2004; no legal weight.

## Durable principles
1. Use a fixed step for anything that must repeat; interpolate only what the player sees.
2. Cap catch-up steps so a slow machine slows the game down instead of freezing it.

## In the game
- **Simulation loop (our design), build team year 2:** a fixed-step accumulator drives drying and cost clocks, capped at a few steps per frame.
- **Fast-forward (our design):** time-scale raises steps per frame up to the cap, never the step size.
- **Low-end laptops:** the cap keeps a slow device playable, at the cost of slower game time.

## Links
- Source: [Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/)
- Related: [[knowledge/game-development/engine-and-architecture/godot-idle-and-physics-processing]], [[knowledge/game-development/engine-and-architecture/age-of-empires-lockstep-determinism]]
