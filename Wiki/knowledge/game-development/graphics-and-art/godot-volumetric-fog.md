---
title: "Godot docs: Volumetric fog and FogVolumes"
slug: godot-volumetric-fog
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [hazard, building-model]
apprentice_year: 2
grounds: [restoration-world]
tags: [godot, fog, smoke, forward-plus]
status: draft
---
# Godot docs: Volumetric fog and FogVolumes

> **Source:** Godot Engine documentation · guidance · [Godot docs: Volumetric fog and FogVolumes](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Smoke haze, dust and humid air are what a player reads first in a fire or mould scene. This page sets what Godot can do and what it costs.

## Key claims
- Volumetric fog is Forward+ only.
- Environment settings include Density, Length, Detail Spread, Sky Affect and Temporal Reprojection, which can ghost behind moving fog volumes and lights.
- FogVolume shapes are Ellipsoid, Cone, Cylinder, Box and World (World acts as global fog); cones and cylinders must be scaled via the node, not Extents.
- FogMaterial has Density (negative values subtract fog), Height Falloff, Edge Fade and a Density Texture such as NoiseTexture3D.
- Thin FogVolumes may flicker; raising Volume Depth fixes it at a cost, lowering Length fixes it free but shortens range.
- Volumetric fog has finite range, high density can band, and emitted light does not cast light or shadows onto other surfaces.
- Quad-based fog sprites are cheaper and work in all renderers but fall off less realistically.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Local FogVolumes per room beat one global fog for cost and control.
2. Keep a cheap sprite-fog fallback for non-Forward+ builds.

## In the game
- **Smoke density as a hazard (our design), year 2:** soot haze in a FogVolume per room; the density value is the same number the sim uses for visibility, so the player sees why a respirator is needed.
- **Mould air (our design):** a very light grey-green FogVolume in a contained space signals spores without particle spam.

## Links
- Source: [Godot docs: Volumetric fog and FogVolumes](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html)
- Related: [[godot-gpu-particles-3d]], [[godot-renderers-overview]], [[wcag-use-of-colour]]
