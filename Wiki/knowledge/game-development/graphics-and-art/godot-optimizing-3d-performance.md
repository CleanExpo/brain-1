---
title: "Godot docs: Optimizing 3D performance"
slug: godot-optimizing-3d-performance
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, equipment]
apprentice_year: 3
grounds: [restoration-world]
tags: [godot, performance, multimesh, culling]
status: draft
---
# Godot docs: Optimizing 3D performance

> **Source:** Godot Engine documentation · guidance · [Godot docs: Optimizing 3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
This is the build team's checklist for keeping a house-and-street game inside a school laptop's budget.

## Key claims
- Large levels can render far more than is visible (the page's example is 10 times or 100 times); occluders enable occlusion culling.
- Depth prepass is on by default in Forward+ and Compatibility.
- Transparent objects cannot be sorted by material and are drawn back to front; use as few as possible and give a small transparent section its own surface and material.
- LOD routes are mesh LOD on import, visibility ranges (HLOD), and Distance Fade on decals and lights.
- Automatic instancing is Forward+ only for MeshInstance3D nodes sharing mesh and material; MultiMesh covers alpha-blended or prepass materials and can draw thousands of identical objects.
- Baked lighting is cheaper than real-time; the suggested balance is Dynamic for DirectionalLight3D and Static for most omni and spot lights.
- Skinning and morphing can be costly; limit animated models on screen or slow animation for distant meshes.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Count draws, transparent surfaces and lights first.
2. Tile big worlds and load on demand.

## In the game
- **Frame budget (our design), year 3:** each house type ships with a draw-call, light and transparent-surface count checked in CI; the number is a build-team setting, not taken from the page.
- **Crowd rule (our design):** trade shows with many avatars slow distant animation and use MultiMesh for static crowds.

## Links
- Source: [Godot docs: Optimizing 3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html)
- Related: [[godot-mesh-lod]], [[godot-visibility-ranges]], [[godot-occlusion-culling]], [[godot-lights-and-shadows]]
