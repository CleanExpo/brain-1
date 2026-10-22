---
title: "Godot docs: Introduction to global illumination"
slug: godot-global-illumination-overview
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, decision]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, gi, lighting, sdfgi, voxelgi, lightmap]
status: draft
---
# Godot docs: Introduction to global illumination

> **Source:** Godot Engine documentation · guidance · [Godot docs: Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's own manual comparing its GI options, read in full this session.

## Why this matters
Indoor houses live or die on bounced light. The GI choice sets both look and the minimum machine a student needs.

## Key claims
- SDFGI is semi-real-time: cascades update live, dynamic objects receive GI but do not contribute, and the page ranks it slowest of the techniques.
- VoxelGI is fully real-time with dynamic objects able to contribute through emissive surfaces; it needs baking (usually under 10 seconds for a medium scene) and leaks where walls or floors are thinner than one voxel.
- LightmapGI is baked and not real-time, ranked second-fastest after ReflectionProbe and suited to integrated graphics; it needs UV2 and baking usually under a minute on a dedicated GPU.
- Only LightmapGI supports more than 2 bounces (up to 16).
- VoxelGI, SDFGI and SSIL are unavailable in Mobile and Compatibility; LightmapGI works in all renderers, but baking needs RenderingDevice support.
- For mobile games the page says LightmapGI and ReflectionProbes are the only supported options. SSAO and SSR carry significant cost and should be disabled on low-end hardware.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Pick GI by what must change at runtime: if walls are demolished in play, baked light is wrong.
2. Thin walls break voxel GI; geometry thickness is a lighting concern.

## In the game
- **Demolition changes the light (our design), year 2:** removing a wall in a scenario triggers a cheap fake (probe or light swap) because baked light cannot update; a design note for the build team.
- **Quality tiers (our design):** Forward+ with SDFGI or VoxelGI on desktop; a baked LightmapGI preset for weak laptops used in classrooms.

## Links
- Source: [Godot docs: Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html)
- Related: [[godot-sdfgi]], [[godot-voxelgi]], [[godot-lightmapgi]], [[godot-renderers-overview]]
