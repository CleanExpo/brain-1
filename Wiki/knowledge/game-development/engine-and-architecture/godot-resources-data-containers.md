---
title: "Godot docs: Resources"
slug: godot-resources-data-containers
domain: game-development
subtopic: data-driven-design
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [building-model, equipment]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, resources, data-driven, tres]
status: draft
---
# Godot docs: Resources

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Resources](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
Every lesson, hazard, tool and client in the game is data. Godot Resources are the native way to hold that data, so this page decides how the content library becomes game data.

## Key claims
- Nodes provide functionality while resources are data containers that nodes use; resources do not act on their own (section Nodes and resources).
- Anything Godot saves or loads from disk is a resource, including scenes, images and scripts.
- Godot loads a resource once, and later loads return the same copy (section Nodes and resources).
- Resources can be external files or built into a scene file; an empty resource path makes it built-in (section External vs built-in).
- Custom resource scripts serialize to text (.tres) or binary (.res), and binary files are used on export (section Creating your own resources).
- A GDScript class_name or C# [GlobalClass] attribute makes a custom resource type appear in the Create Resource dialog, and the Inspector can edit its exported properties.
- Resources inherit reference-counted memory management from RefCounted and free themselves when no longer in use.
- preload() needs a constant path and is not available in C#; load() runs when the line executes.
- The page compares resource scripts to Unity ScriptableObjects and shows how to mimic Unreal DataTables and CurveTables.
- The page has no security warning about loading untrusted .tres files; check the pack and mod note for the signing advice.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Define content as typed resource classes (hazard, tool, scenario, client) and keep behaviour in nodes.
2. Because loads are cached and shared, a resource instance behaves as shared state; copy it before a run changes it (our reading of the load-once rule).
3. Ship binary .res in builds and keep text .tres in source control for readable diffs.

## In the game
- **Content classes (our design), build team year 1:** each knowledge-base item compiles to a typed Resource (Hazard, Equipment, ScenarioTemplate, ClientTrait) with exported fields, so designers edit them in the Inspector without code.
- **Run state is not content (our design):** a scenario run duplicates its template resources before changing moisture or cost values, so a second player run starts from the clean template.
- **Hall booth data (our design), CleanExpo247:** supplier booths and Sector Embassy listings can be Resources loaded per hall, with the same typed schema as game content.

## Links
- Source: [Resources](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-saving-games-persistence]], [[knowledge/game-development/engine-and-architecture/godot-exporting-packs-patches-mods]], [[knowledge/game-development/engine-and-architecture/godot-scene-organization-best-practices]]
