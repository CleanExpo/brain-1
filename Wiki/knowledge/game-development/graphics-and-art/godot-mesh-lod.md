---
title: "Godot docs: Mesh level of detail (LOD)"
slug: godot-mesh-lod
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, equipment]
apprentice_year: 3
grounds: [restoration-world]
tags: [godot, lod, performance, meshoptimizer]
status: draft
---
# Godot docs: Mesh level of detail (LOD)

> **Source:** Godot Engine documentation · guidance · [Godot docs: Mesh level of detail (LOD)](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Streets of houses and full furniture sets only run on school laptops if distant meshes drop detail automatically.

## Key claims
- Godot generates lower-detail meshes on import with the meshoptimizer library and switches by a screen-space metric, so FOV and resolution are already accounted for.
- Generation is on by default for glTF, .blend, Collada and FBX; OBJ needs Import As set to Scene and an editor restart.
- Default LOD Change Threshold Pixels is 1; the viewport mesh_lod_threshold and per-node LOD Bias adjust it, and bias above 1.0 delays transitions.
- It works with MeshInstance3D, MultiMeshInstance3D and GPU/CPU particles.
- Generation can cause rendering problems, especially on skinned meshes, and can be slow on complex meshes.
- All instances in a MultiMesh share one LOD level at a time; distant instances should sit in separate nodes. For manual LOD use visibility ranges (HLOD).
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Let import tooling decimate; hand-made LOD only where it fails.
2. Group repeated props by distance.

## In the game
- **Street view tier (our design), year 3:** neighbourhood and strata-block maps use automatic LOD for every house except the one under inspection.
- **Skinned characters (our design):** staff and client models skip automatic LOD until tested, given the documented skinned-mesh risk.

## Links
- Source: [Godot docs: Mesh level of detail (LOD)](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html)
- Related: [[godot-visibility-ranges]], [[godot-optimizing-3d-performance]], [[godot-3d-formats-gltf-blender]]
