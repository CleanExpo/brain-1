---
title: "Godot: Why isn't Godot an ECS-based game engine?"
slug: godot-why-not-ecs
domain: game-development
subtopic: entity-systems
source_type: report
institution: "Godot Engine (Juan Linietsky)"
authors: ["Juan Linietsky"]
url: "https://godotengine.org/article/why-isnt-godot-ecs-based-game-engine/"
published: 2021-02-26
retrieved: 2026-10-22
evidence_grade: B3
jurisdiction: [AU, NZ]
game: [decision, building-model]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, ecs, architecture, scale]
status: draft
---
# Godot: Why isn't Godot an ECS-based game engine?

> **Source:** Godot Engine (Juan Linietsky) · report · [Why isn't Godot an ECS-based game engine?](https://godotengine.org/article/why-isnt-godot-ecs-based-game-engine/) · retrieved 2026-10-22
> **Evidence grade:** B3 — Written by the engine's lead developer and dated; the page itself notes some content may be outdated.

## Why this matters
A strategy simulation with thousands of entities raises the ECS question. This is the engine maintainers' own answer.

## Key claims
- Godot uses traditional object-oriented design: nodes hold data and logic, and composition happens at a higher level than in a traditional ECS.
- Scenes are trees of nodes saved to files, and Godot has no separate prefab concept.
- Subsystems such as physics, rendering and audio are isolated behind Servers.
- The author says ECS-style logic helps mainly for games handling tens of thousands of objects, such as city builders, sandboxes and some strategy games, and calls these cases rare.
- Suggested workarounds for such games include batch processing (the example is SimCity processing tiles in rotating batches), VisibilityEnabler, using Servers directly, compute support (described as planned for Godot 4.0, since shipped), and the Godex ECS plugin.
- The page warns the article is from 2021 and some of its contents might be outdated. It was published 26 February 2021 and says its data-oriented optimisations are not exclusive to ECS.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Do not adopt an ECS before a profile shows nodes are the limit.
2. Keep large simulations as plain data arrays, with nodes only for what the player sees.

## In the game
- **Staff and room data (our design), build team year 3:** the full career world (staff, jobs, claims, suppliers) is plain Resources and arrays; only the visible room spawns nodes.
- **Scale test:** a hall with thousands of visitors should be sampled as numbers with a few visible avatars, an assumption to profile early.
- **Decision record:** nodes first, servers or arrays if a measured hotspot appears.

## Links
- Source: [Why isn't Godot an ECS-based game engine?](https://godotengine.org/article/why-isnt-godot-ecs-based-game-engine/)
- Related: [[knowledge/game-development/engine-and-architecture/godot-resources-data-containers]], [[knowledge/game-development/engine-and-architecture/godot-thread-safe-apis]]
