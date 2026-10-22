---
title: "Godot docs: Idle and physics processing"
slug: godot-idle-and-physics-processing
domain: game-development
subtopic: simulation-time-steps
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, time-step, physics-fps, simulation]
status: draft
---
# Godot docs: Idle and physics processing

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Idle and physics processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
The game clock decides whether a drying simulation behaves the same on a slow laptop and a fast desktop.

## Key claims
- _process runs every frame and _physics_process runs at a fixed rate; both are virtual methods on Node (section Two Processing Methods).
- The default physics rate is 60 times per second, independent of the game's framerate, and is set under Physics > Common > Physics Fps in Project Settings (section Physics Tick Rate).
- The delta passed to _process is the time in seconds since the previous call, and speeds are multiplied by delta to be framerate independent (section Timing and Delta).
- _process is not synchronized with physics; in single-threaded games it runs after the physics step.
- The page gives no fixed delta value and no limit on physics steps per frame.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Put anything that must repeat identically in the fixed-rate callback or in your own fixed-step loop, never in a frame-time callback.
2. Convert game time to real time with an explicit time-scale rather than relying on frame delta (our design).

## In the game
- **Drying clock (our design), build team year 2:** simulated hours advance by fixed ticks from a time-scale setting, so fast-forward changes the tick count and not the maths.
- **Pause and speed controls (our design):** player speed settings change how many fixed ticks run per second, not the size of each tick.
- **Replay check (our design):** the same inputs on two machines must produce the same moisture readings (see [[knowledge/game-development/engine-and-architecture/age-of-empires-lockstep-determinism]]).

## Links
- Source: [Idle and physics processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html)
- Related: [[knowledge/game-development/engine-and-architecture/fix-your-timestep-gaffer]], [[knowledge/game-development/engine-and-architecture/godot-thread-safe-apis]]
