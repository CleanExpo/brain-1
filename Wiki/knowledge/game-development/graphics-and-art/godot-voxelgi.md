---
title: "Godot docs: Using VoxelGI"
slug: godot-voxelgi
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_voxel_gi.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, decision]
apprentice_year: 2
grounds: [restoration-world]
tags: [godot, voxelgi, forward-plus]
status: draft
---
# Godot docs: Using VoxelGI

> **Source:** Godot Engine documentation · guidance · [Godot docs: Using VoxelGI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_voxel_gi.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
VoxelGI is the mid-cost real-time GI for one house at a time, but thin walls leak light.

## Key claims
- VoxelGI works only with Forward+ and is GPU-intensive.
- Set extents to fit the area: oversized extents reduce quality. Save VoxelGIData as a binary .res file, not .tres.
- Interior ignores sky lighting and prevents leaks in indoor scenes; Use Two Bounces adds a second bounce at little performance cost.
- Mesh GI modes: Disabled (receives only), Static (default, needs rebake after change), Dynamic (real time but slower). Static meshes ignore custom ShaderMaterial and appear black to VoxelGI.
- Godot renders up to 8 VoxelGI nodes at once and each pixel blends at most 2; more can flicker.
- Leak fixes: seal level geometry, thicken thin geometry, add hidden static primitives, or nudge Bias and Normal Bias moderately.
- Project setting Voxel Gi > Quality Low uses 4 cone-tracing taps instead of 6, faster with weaker ambient occlusion.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Close the room: gaps in geometry become light leaks.
2. Budget one VoxelGI volume per house, not per room.

## In the game
- **One volume per house (our design), year 2:** the house builder fits a VoxelGI box to each generated house and re-bakes when a scenario changes the structure. The re-bake runs at scenario load or in a loading step, not mid-play, per the GI overview page (generation must happen in advance); mid-play wall removal uses the fake in [[godot-global-illumination-overview]]. This is a design constraint, not a source claim.
- **Wall thickness rule (our design):** generated Australian brick-veneer and stud walls are never thinner than the voxel size, or the art lead rejects the template.

## Links
- Source: [Godot docs: Using VoxelGI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_voxel_gi.html)
- Related: [[godot-global-illumination-overview]], [[godot-sdfgi]], [[godot-lightmapgi]]
