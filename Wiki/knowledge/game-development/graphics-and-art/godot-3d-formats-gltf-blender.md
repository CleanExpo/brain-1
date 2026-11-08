---
title: "Godot docs: Available 3D formats (glTF and Blender)"
slug: godot-3d-formats-gltf-blender
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, equipment]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, gltf, blender, pipeline]
status: draft
---
# Godot docs: Available 3D formats (glTF and Blender)

> **Source:** Godot Engine documentation · guidance · [Godot docs: Available 3D formats (glTF and Blender)](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
This sets the art pipeline: what artists export from Blender and what Godot does with it.

## Key claims
- glTF 2.0 (.gltf or .glb) is the recommended format; .glb is smaller and includes mesh and textures, while .gltf plus .bin keeps texture files separate and helps version control diffs.
- Direct .blend import makes Godot call Blender to export glTF; Blender 3.0 or later is required, 3.5 or later recommended, official blender.org builds preferred, and everyone on the project needs Blender installed.
- Blender before 3.2 does not export emissive textures. Blender disables backface culling by default, so Godot materials get cull mode Disabled, which can hurt performance.
- Blend shapes need Export Deformation Bones Only enabled or shading is wrong.
- OBJ lacks skinning, animation, UV2 and PBR materials. FBX uses the ufbx library from Godot 4.3.
- Blender's built-in COLLADA export is not recommended for complex or animated scenes.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Export glTF from Blender; keep one source scene per asset.
2. Fix Blender culling before export.

## In the game
- **Asset checklist (our design), year 1:** every house prop is exported as glTF with backface culling on, triangulated, transforms applied, and imports with LOD and lightmap UV2 settings recorded.
- **Open-source asset path (our design):** CC0 textures from ambientCG and Poly Haven are packed to ORM before import, see [[ambientcg-licence]] and [[polyhaven-licence]].

## Links
- Source: [Godot docs: Available 3D formats (glTF and Blender)](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html)
- Related: [[godot-model-export-considerations]], [[godot-standard-material-3d]], [[godot-mesh-lod]]
