---
title: "Godot docs: Thread-safe APIs"
slug: godot-thread-safe-apis
domain: game-development
subtopic: threading
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, threads, performance]
status: draft
---
# Godot docs: Thread-safe APIs

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Thread-safe APIs](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
A simulation of drying rooms, many equipment items and a trade hall can stall the main thread. This page says what may run on worker threads.

## Key claims
- Most Global Scope singletons are thread-safe by default, and servers can be used from threads (section Global scope).
- Interacting with the active scene tree is not thread-safe; node.add_child.call_deferred(child) is safe where a direct add_child is not (section Scene tree).
- Scene chunks can be built outside the active tree on a thread and added on the main thread.
- Physics is not thread-safe by default; Run on Separate Thread under Physics > 2D or 3D makes the physics servers thread-safe (section Physics).
- Rendering nodes are not thread-safe by default; the Separate thread model is described as having known bugs, and GPU calls such as creating textures should be avoided on other threads (section Rendering).
- NavigationServer2D and 3D are thread-safe; AStar2D, AStar3D and AStarGrid2D are not, and two threads sharing one AStar object corrupt its data (section Navigation).
- GDScript arrays and dictionaries allow reads and writes from several threads, but operations that change container size need a mutex (section GDScript arrays and dictionaries).
- Modifying a single resource from multiple threads is not supported; loading on a thread and adding to the scene on the main thread is (section Resources).
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Run pure-data simulation maths on a worker and send results to the main thread with call_deferred.
2. Give each worker its own AStar or pathing object rather than sharing one.
3. Never mutate one shared Resource from two threads.

## In the game
- **Offline simulation tick (our design), build team year 3:** drying progress for all rooms is computed off the main thread from plain arrays, then applied to nodes in one deferred step.
- **Content loading (our design):** scenario packs load on a worker thread, and the finished scene is added by call_deferred to avoid frame hitches.
- **Bug class to test for (our design):** a worker touching the scene tree is a defect a test should try to catch (see [[knowledge/game-development/engine-and-architecture/gut-unit-test-framework]]).

## Links
- Source: [Thread-safe APIs](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-idle-and-physics-processing]], [[knowledge/game-development/engine-and-architecture/age-of-empires-lockstep-determinism]]
