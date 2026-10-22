---
title: "Godot docs: Scene organization"
slug: godot-scene-organization-best-practices
domain: game-development
subtopic: architecture
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, scenes, autoload, architecture]
status: draft
---
# Godot docs: Scene organization

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Scene organization](https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
A game this size needs scenes that can be reused and tested alone, from a single scenario room to a trade-hall booth.

## Key claims
- Scenes should keep what they need within themselves, because hard references break when a branch becomes a sub-scene (section Loose coupling).
- The page lists five ways to hand data to a child: signal, method call, Callable property, Node or Object reference, and NodePath (section Dependency injection options).
- Dependencies are injected by a parent context, and a reliable third party, likely a parent node, can mediate assignments such as NodePath targets (section Choosing a node tree structure). Sibling nodes should only be aware of their own hierarchies, with an ancestor mediating their communications and references (section How to build relationships effectively).
- A dependent node can be a tool script that implements _get_configuration_warnings to show requirements in the editor.
- Autoloads are for systems that track all their data internally, should be globally accessible and should exist in isolation; systems that modify other systems' data should be scripts or scenes (section Autoloads).
- A suggested tree has a Main node with a World and a GUI as children, and levels change by swapping the World's children (section Node tree structure).
- The page says nodes form an aggregation relationship and are not components by default.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Scenes get their data from the parent and report with signals.
2. Keep global singletons few and self-contained.

## In the game
- **Scene layout (our design), build team year 1:** Main holds a World (the current house or hall) and a GUI; a scenario change swaps the World children.
- **Systems that edit others (our design):** the claims, billing and staffing logic are scripts called by scenario nodes, not autoloads.
- **Hall reuse (our design):** a booth scene takes its supplier data from the parent hall, so one booth scene serves every sector hall.

## Links
- Source: [Scene organization](https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-signals-observer-pattern]], [[knowledge/game-development/engine-and-architecture/godot-resources-data-containers]]
