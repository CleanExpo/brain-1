---
title: "Godot docs: Using signals"
slug: godot-signals-observer-pattern
domain: game-development
subtopic: architecture
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [building-model, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, signals, observer]
status: draft
---
# Godot docs: Using signals

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Using signals](https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
Signals are how a flooded-room node tells the score panel, the log and the tutor that something happened, without those parts knowing about each other.

## Key claims
- Signals are messages a node emits when something happens, and other nodes connect to them without referencing each other, which reduces coupling.
- The page describes Godot's signals as its version of the observer pattern.
- Since Godot 4.0 signals are a first-class type that can be passed as arguments instead of strings.
- GDScript connects with signal.connect(callable); C# uses the += operator, for example timer.Timeout += OnTimerTimeout (section Connecting via code).
- Custom signals are declared with signal in GDScript or the [Signal] attribute in C#, and should be named in past tense because they describe events that have happened (section Custom signals).
- Signal arguments are declared, but the emitter is responsible for passing correct values.
- External editors may not generate the callback, so connect via code instead.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Emit facts ("water_category_set"), let listeners decide what to do.
2. Logging and scoring listen; they are never called by the thing they observe.

## In the game
- **Assessment evidence log (our design), build team year 2:** every decision node emits a past-tense signal with typed arguments, and one listener writes the timestamped log row for the criterion.
- **Hall analytics (our design):** booth visit and demo-start signals feed analytics without the booth code importing the analytics code.
- **Testing (our design):** a test connects to a signal and asserts it fired with the expected arguments.

## Links
- Source: [Using signals](https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-scene-organization-best-practices]], [[knowledge/game-development/engine-and-architecture/godot-csharp-basics-and-limits]]
