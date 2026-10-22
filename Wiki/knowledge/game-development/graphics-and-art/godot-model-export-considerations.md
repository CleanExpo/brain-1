---
title: "Godot docs: Model export considerations"
slug: godot-model-export-considerations
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, export, triangulation, axes]
status: draft
---
# Godot docs: Model export considerations

> **Source:** Godot Engine documentation · guidance · [Godot docs: Model export considerations](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Wrong axes, N-gons and unapplied transforms are the usual first-week import bugs for new artists.

## Key claims
- Godot is right-handed and Y-up with -Z as camera forward; oriented assets face +Z, which in Blender is -Y as front.
- GPUs render triangles only; Godot can triangulate on import but the page warns results may be unpredictable, especially with N-gons, so triangulate in the modelling tool.
- Apply object transforms before export; reset skeleton bones to a T-pose or rest pose.
- Godot uses PBR materials, so textures from Substance, ArmorPaint or Material Maker work.
- Lights can be imported but the page recommends designing lighting in the Godot editor after import.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Fix geometry at the source, not in the engine.
2. Light in-engine, not in the DCC tool.

## In the game
- **Template validator (our design), year 1:** an import script rejects assets with N-gons or unapplied scale and writes the reason into the asset log.
- **Facing convention (our design):** house floor plans use the same north and front rules so generated rooms line up.

## Links
- Source: [Godot docs: Model export considerations](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/model_export_considerations.html)
- Related: [[godot-3d-formats-gltf-blender]], [[godot-standard-material-3d]]
