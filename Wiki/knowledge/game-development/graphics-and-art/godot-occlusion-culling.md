---
title: "Godot docs: Occlusion culling"
slug: godot-occlusion-culling
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 3
grounds: [restoration-world]
tags: [godot, occlusion, performance, indoor]
status: draft
---
# Godot docs: Occlusion culling

> **Source:** Godot Engine documentation · guidance · [Godot docs: Occlusion culling](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Houses are rooms behind walls, which is the best case for occlusion culling and a real frame-rate win in multi-storey and commercial scenes.

## Key claims
- Occlusion culling removes hidden geometry; the page names indoor scenes with many small rooms as the best use.
- It rasterises occluder geometry into a low-resolution CPU buffer using Embree and culls an object only when its whole AABB is hidden.
- Forward+ already has a depth prepass so gains are smaller; the Mobile renderer has none and benefits most.
- Set Rendering > Occlusion Culling > Use Occlusion Culling, add an OccluderInstance3D and press Bake Occluders. Only MeshInstance3D nodes with opaque materials are baked; transparent materials, MultiMesh, particles and unconverted CSG are skipped.
- Moving an OccluderInstance3D or its parents forces a BVH rebuild; hiding is cheaper, and moving occluders should be primitive Occluder3D shapes.
- Dynamic objects should be kept out of the bake with the cull mask and a separate visual layer.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Opaque walls are the occluders; glass does not occlude.
2. Bake after layout changes.

## In the game
- **Rebake on edit (our design), year 3:** when a scenario demolishes or builds a wall, the scene hides the old occluder and spawns a primitive occluder instead of a full rebake.
- **Floor-by-floor test scene (our design):** a three-storey commercial fit-out used as the performance gate for the show-floor hall as well.

## Links
- Source: [Godot docs: Occlusion culling](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html)
- Related: [[godot-optimizing-3d-performance]], [[godot-visibility-ranges]], [[godot-renderers-overview]]
