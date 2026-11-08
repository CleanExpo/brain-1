---
title: "Godot docs: 3D lights and shadows"
slug: godot-lights-and-shadows
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, equipment]
apprentice_year: 2
grounds: [restoration-world]
tags: [godot, lights, shadows, limits]
status: draft
---
# Godot docs: 3D lights and shadows

> **Source:** Godot Engine documentation · guidance · [Godot docs: 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Lamps, windows and torches drive the mood of every room, and shadow settings are the most common hidden frame-rate cost.

## Key claims
- Light types are DirectionalLight3D, OmniLight3D, SpotLight3D and AreaLight3D (the most expensive to render in real time).
- Directional shadows use PSSM with 2 or 4 splits (4 default); an object in all four splits is drawn five times.
- Omni shadows use Cube (default, accurate, slower) or Dual Paraboloid (faster, can deform); spot shadows use one texture and are faster, and stop working above 89 degrees.
- Default shadow atlas is 4096, can be lowered to 2048 for low-end GPUs; the default allocation gives 88 shadowed omni or spot lights in view.
- Bake Mode Static fully bakes a light and renders much faster.
- Forward+ allows 512 clustered elements by default; Mobile allows 8 omni and 8 spot per mesh and 256 each per view; up to 8 directional lights are visible in all renderers.
- Distance fade (Begin plus Length) culls lights beyond a set distance.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Static lights for fixed fittings, dynamic for the sun and the player's torch.
2. Fewer shadowed lights per room.

## In the game
- **Torch tool (our design), year 1:** the player's torch is the only shadowed dynamic spot light; room fittings are Static baked lights.
- **Power-off scenarios (our design):** a blackout scenario swaps baked lighting for a torch-only mode so students practise safe entry in the dark.

## Links
- Source: [Godot docs: 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)
- Related: [[godot-lightmapgi]], [[godot-optimizing-3d-performance]]
