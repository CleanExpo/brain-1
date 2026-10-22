---
title: "Godot docs: Saving games"
slug: godot-saving-games-persistence
domain: game-development
subtopic: save-and-load
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [building-model, business-rule]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, save-load, json, persistence]
status: draft
---
# Godot docs: Saving games

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Saving games](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
A four-year career game lives or dies on its save file. The official pattern is simple, and its gaps (versioning, tamper protection) are ours to fill.

## Key claims
- Objects to keep are added to the group "Persist", and saving collects them with get_tree().get_nodes_in_group (section Identify persistent objects).
- Each saved node provides a save function that returns a dictionary; Vector2 is split into pos_x and pos_y because JSON does not support it (section Serializing).
- The example writes one JSON string per line to user://savegame.save using store_line, so each line is one object (section Saving and reading data).
- Loading frees existing Persist nodes first, then recreates each object from its stored scene file path and parent (section Saving and reading data).
- Nested Persist objects are not handled by the basic approach; the page suggests loading parents first because a stored NodePath will likely be invalid (section Some notes).
- JSON is human-readable and easy to debug but larger, with limited types (Vector2, Vector3, Color, Rect2 and Quaternion listed as unsupported); binary store_var/get_var is smaller and handles most types (section JSON vs binary serialization).
- Only properties with the PROPERTY_USAGE_STORAGE flag are serialized in the binary route.
- For user configuration rather than game state, the page points to the ConfigFile class.
- The page does not discuss save-format versioning, migration, encryption or tamper protection.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Treat the save as a versioned document: add a schema_version field and a migration step per version, because the engine gives none (our design, built on the page's silence).
2. Prefer JSON for the career record so support staff and the founder can read it; use binary for large caches.
3. Save plain data (IDs and numbers), not scene paths, so content updates do not break old saves (our design).

## In the game
- **Career save (our design), build team year 1:** a JSON career file holds player pathway, certificates earned, scenario results and content pack versions; loading refuses a newer schema_version than the client knows.
- **Certificate integrity (our design):** unlock records are signed or server-verified, since the page offers no tamper protection and certificates unlock advanced areas.
- **Mid-scenario save (our design):** a Persist group holds live scenario nodes (wet rooms, equipment placed); nested objects load parent first, per the page's note.

## Links
- Source: [Saving games](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-resources-data-containers]], [[knowledge/game-development/engine-and-architecture/semantic-versioning-spec]], [[knowledge/game-development/engine-and-architecture/godot-export-for-web-limits]]
