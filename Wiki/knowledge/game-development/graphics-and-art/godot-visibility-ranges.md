---
title: "Godot docs: Visibility ranges (HLOD)"
slug: godot-visibility-ranges
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 3
grounds: [restoration-world]
tags: [godot, hlod, lod, performance]
status: draft
---
# Godot docs: Visibility ranges (HLOD)

> **Source:** Godot Engine documentation · guidance · [Godot docs: Visibility ranges (HLOD)](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Hand-set distance rules let a whole street swap detailed houses for merged blocks without surprises.

## Key claims
- Begin and End hide an instance when the camera is closer or farther than the distance to the centre of its AABB; Begin Margin and End Margin set the transition.
- Fade Mode Disabled switches instantly with margins acting as hysteresis and has the best performance; Self and Dependencies alpha-fade and force transparent rendering at a cost.
- Visibility Parent hides children while the parent is visible in range; the parent must inherit GeometryInstance3D; a cycle is an error.
- Use cases include manual LOD, HLOD (many meshes replaced by one merged mesh or a MultiMeshInstance3D), cheaper node types such as a Sprite3D impostor, and hiding Label3D nodes that are too far to read.
- Only alpha fading is supported; dithering needs margins of 0.0 and Object Dither on each material.
- LOD meshes cut vertex counts but not per-pixel shading cost, so measure.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Use instant switching with hysteresis unless the pop is unacceptable.
2. Merge distant clutter into one draw.

## In the game
- **Estate view (our design), year 3:** strata and commercial-block maps swap each unit's furnishings for a merged impostor beyond a set distance; Label3D room tags hide beyond reading range.
- **Pop control (our design):** margins on every swap so camera orbiting around a building never flickers.

## Links
- Source: [Godot docs: Visibility ranges (HLOD)](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html)
- Related: [[godot-mesh-lod]], [[godot-occlusion-culling]], [[godot-optimizing-3d-performance]]
