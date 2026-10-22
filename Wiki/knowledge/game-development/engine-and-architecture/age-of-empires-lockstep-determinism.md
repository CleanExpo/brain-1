---
title: "1500 Archers on a 28.8: Network Programming in Age of Empires"
slug: age-of-empires-lockstep-determinism
domain: game-development
subtopic: deterministic-simulation
source_type: talk
institution: "Ensemble Studios (Paul Bettner, republished by Game Developer)"
authors: ["Paul Bettner (Ensemble Studios)"]
url: "https://www.gamedeveloper.com/programming/1500-archers-on-a-28-8-network-programming-in-age-of-empires-and-beyond"
published: 2001-03-22
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, building-model]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [determinism, lockstep, rts, replay]
status: draft
---
# 1500 Archers on a 28.8: Network Programming in Age of Empires

> **Source:** Ensemble Studios (Paul Bettner, republished by Game Developer) · talk · [1500 Archers on a 28.8 (Game Developer)](https://www.gamedeveloper.com/programming/1500-archers-on-a-28-8-network-programming-in-age-of-empires-and-beyond) · retrieved 2026-10-22
> **Evidence grade:** B2 — A developer's own technical account of a shipped strategy game, republished by a trade publication; first-hand, but old and about a different engine.

## Why this matters
A strategy simulation with many units can be replayed, checked and synchronised if it is deterministic. This is the classic developer account.

## Key claims
- Instead of sending the state of every unit, each machine runs the same simulation and receives the same player commands at the same point in time.
- Commands are scheduled to run two communication turns in the future so messages can arrive and be acknowledged before they execute.
- The simulation had to be fully deterministic: random numbers were seeded and synchronised, and code could not depend on local factors such as free time, hardware or settings.
- Turns were typically about 200 ms with simulation frames inside each turn, and the team targeted a consistent 15 frames per second on minimum hardware.
- Checksums covered the world, objects, pathfinding, targeting and random number use, and a diverging client was flagged out of sync and the game stopped.
- Debugging desyncs relied on large message traces and world dumps and was difficult.
- Jurisdiction note: a US studio's engineering account from 2001; it carries no AU or NZ legal weight and the article is about networked play.

## Durable principles
1. Determinism is a property you design in: seed the randomness, avoid local-state inputs, and checksum the world.
2. A cheap checksum per step finds a divergence at the step where it happens.

## In the game
- **Seeded scenarios (our design), build team year 3:** each scenario run stores its seed and the player command list, so an assessor can replay the exact run.
- **Replay as evidence (our design):** replay plus a world checksum per step proves a recorded result was not edited.
- **Floating-point caution:** cross-machine bit-exact maths was not covered on this page and needs its own test (see Open gaps).

## Links
- Source: [1500 Archers on a 28.8 (Game Developer)](https://www.gamedeveloper.com/programming/1500-archers-on-a-28-8-network-programming-in-age-of-empires-and-beyond)
- Related: [[knowledge/game-development/engine-and-architecture/fix-your-timestep-gaffer]], [[knowledge/game-development/engine-and-architecture/godot-idle-and-physics-processing]], [[knowledge/game-development/engine-and-architecture/godot-thread-safe-apis]]
