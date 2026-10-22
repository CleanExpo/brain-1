---
title: "Godot docs: Exporting projects"
slug: godot-exporting-projects-presets
domain: game-development
subtopic: ci-and-headless
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, building-model]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, export, presets, pck]
status: draft
---
# Godot docs: Exporting projects

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Exporting projects](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
Repeatable builds need to know which files go in version control and which hold secrets.

## Key claims
- Export templates must be installed to export projects, managed under Editor > Manage Export Templates (section Export templates).
- Export modes include all resources, selected scenes, selected resources, all except those checked, and a dedicated-server export that replaces visual resources with placeholders.
- The first resource filter includes non-resource files such as .txt, .json and .csv, which matters for shipping JSON content (section Resource filters).
- Files and folders whose names begin with a period are never exported.
- export_presets.cfg holds most settings and is safe to commit; .godot/export_credentials.cfg holds passwords and encryption keys and should not be committed (section Configuration files).
- PCK is uncompressed, larger, faster to read and the recommended default; ZIP is compressed, smaller and slower, and a known bug means ZIP packs are not loaded automatically (section PCK vs ZIP).
- --path sets the project location for command-line export.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Commit presets, keep credentials out, and add JSON content patterns to the include filter or it will be missing from the build.
2. Pick PCK for the shipped game and ZIP only where inspectability helps.

## In the game
- **Missing-content defect (our design), build team year 1:** a CI test loads each JSON content file from the exported build, since unlisted .json files are not exported by default.
- **Secrets rule:** the export credentials file stays off the repository (the page says it should generally not be committed); (our design) the CI machine gets keys from its secret store.
- **Server variant (our design):** a dedicated-server export could run the CleanExpo247 hall logic without visual assets.

## Links
- Source: [Exporting projects](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-command-line-and-headless]], [[knowledge/game-development/engine-and-architecture/godot-exporting-packs-patches-mods]]
