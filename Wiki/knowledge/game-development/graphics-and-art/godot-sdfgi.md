---
title: "Godot docs: Using SDFGI"
slug: godot-sdfgi
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_sdfgi.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, decision]
apprentice_year: 2
grounds: [restoration-world]
tags: [godot, sdfgi, forward-plus]
status: draft
---
# Godot docs: Using SDFGI

> **Source:** Godot Engine documentation · guidance · [Godot docs: Using SDFGI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_sdfgi.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
SDFGI gives bounced light with no baking, which suits player-built or modified houses, but it is the heaviest option.

## Key claims
- SDFGI works only with Forward+; meshes need Global Illumination Mode set to Static; it follows the camera so no extents are set.
- Use Occlusion adds rays to cut light leaks at a performance cost; setting Y Scale to 75% or 50% can reduce leaks without a performance cost.
- Read Sky Light should be enabled for outdoor scenes and disabled for fully indoor scenes.
- Bounce Feedback above 0.5 can cause runaway brightness in some scenes.
- It supports dynamic lights but not dynamic occluders or dynamic emissive surfaces; Dynamic mesh mode behaves like Disabled.
- Changes to static meshes or nearby objects such as doors may look wrong until the camera moves away and back, or SDFGI is toggled; GI takes about 25 frames to converge by default.
- The page calls it among the most demanding GI techniques; it runs best on recent dedicated GPUs, and Gi > Use Half Resolution saves GPU time at the cost of aliasing on thin details.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Static geometry only feeds SDFGI, so movable doors and furniture need separate handling.
2. Indoor-only scenes should turn off sky light to avoid wrong brightness.

## In the game
- **Indoor setting (our design), year 1:** every house scene sets Read Sky Light off and Use Occlusion on; the art checklist flags any room that glows at night.
- **Door and wall edits (our design):** after the player removes a wall, the scene toggles SDFGI to refresh, hidden behind a short fade.

## Links
- Source: [Godot docs: Using SDFGI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_sdfgi.html)
- Related: [[godot-global-illumination-overview]], [[godot-voxelgi]]
