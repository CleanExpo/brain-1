---
title: "Godot docs: StandardMaterial3D and ORMMaterial3D"
slug: godot-standard-material-3d
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, equipment]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, pbr, materials, triplanar]
status: draft
---
# Godot docs: StandardMaterial3D and ORMMaterial3D

> **Source:** Godot Engine documentation · guidance · [Godot docs: StandardMaterial3D and ORMMaterial3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's own manual, read in full this session; the page carries no date.

## Why this matters
Every wall, carpet, timber and damage stain in the game is a material. Knowing which channels and transparency modes cost what decides whether a wet-wall effect is cheap or crippling.

## Key claims
- Triplanar mapping is supported for UV1 and UV2; it samples along X, Y and Z and blends by surface normal, in object space by default or world space via World Triplanar.
- Texture channels: albedo (alpha drives transparency), an ORM texture packing occlusion, roughness and metallic, a normal map using only red and green and required to be OpenGL style, and a height map that fakes depth by ray-marching without adding geometry.
- A Detail slot adds a secondary albedo and normal map through a black-and-white mask, with blend modes Mix, Add, Sub and Mul.
- Transparency modes: Disabled (opaque, fastest), Alpha (slow, cannot cast shadows, absent from screen-space reflections), Alpha Scissor and Alpha Hash (both cast shadows), and Depth Pre-Pass.
- Minimum internal reflectivity is 0.04, so no material is fully non-reflective; roughness 0 is a mirror and 1 fully blurs reflections.
- Subsurface scattering is Forward+ only. Blender's default export can set Cull Mode to Disabled, which hurts performance until Backface Culling is enabled and the model re-exported.
- Shading models include Per-Pixel, Per-Vertex and Unshaded; diffuse modes include Burley (default), Lambert, Lambert Wrap and Toon.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Use opaque or scissor materials wherever possible; alpha blending is the costly exception.
2. Pack roughness, metallic and occlusion in one ORM texture to cut texture reads.
3. Triplanar suits surfaces with no clean UVs, such as procedurally sized walls and floors.

## In the game
- **Wet-surface look (our design), year 1:** a damage layer uses the Detail slot (mask plus darker, lower-roughness albedo) over base paint so moisture spreads without a new material per wall.
- **Tile-anywhere walls (our design):** triplanar on generated room surfaces so floor plans of any size need no hand UVs.
- **Water and glass cost rule (our design):** keep Alpha-blended surfaces for glass and standing water only; stained plasterboard stays opaque.

## Links
- Source: [Godot docs: StandardMaterial3D and ORMMaterial3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html)
- Related: [[godot-renderers-overview]], [[godot-decals]], [[godot-3d-formats-gltf-blender]]
