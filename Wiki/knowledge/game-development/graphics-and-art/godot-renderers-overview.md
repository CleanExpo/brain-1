---
title: "Godot docs: Renderers (Forward+, Mobile, Compatibility)"
slug: godot-renderers-overview
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [decision, building-model]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, forward-plus, mobile, compatibility]
status: draft
---
# Godot docs: Renderers (Forward+, Mobile, Compatibility)

> **Source:** Godot Engine documentation · guidance · [Godot docs: Renderers (Forward+, Mobile, Compatibility)](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
The renderer decision is the biggest graphics choice: it fixes which lighting, fog and decal features exist and which devices can run the game.

## Key claims
- Forward+ targets desktop, is the default there, needs Vulkan, Direct3D 12 or Metal, and has the highest base cost with low scaling cost.
- Mobile targets mobile and desktop with a medium base cost; Compatibility uses OpenGL, targets low-end desktop, mobile and web, and is the only web option.
- Limits: OmniLights and SpotLights 512 per cluster (Forward+) versus 8 per mesh (Compatibility); ReflectionProbes unlimited in Forward+, 8 per mesh in Mobile and 2 in Compatibility; DirectionalLights 8 in all.
- Colour precision is RGBA16F in Forward+, RGB10A2 in Mobile and RGBA8 in Compatibility.
- Compatibility lacks VoxelGI, SDFGI, volumetric fog, SSR, TAA, FSR2 and compute shaders; Mobile lacks SSAO, SSIL, SDFGI, VoxelGI and SSR; Forward+ supports all listed features.
- Since Godot 4.4, if Vulkan is unsupported the engine tries Direct3D 12 and vice versa, then falls back to Compatibility unless disabled.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Choose the renderer by the weakest student device you will support.
2. Design art for one tier, then degrade, not the reverse.

## In the game
- **Tiered build (our design), year 1:** Forward+ is the target for the full desktop game; a documented Compatibility fallback drops volumetric fog, VoxelGI/SDFGI and decals for a browser demo on the CleanExpo247 hall; depth/height fog and pre-baked LightmapGI still render, so the browser demo should ship baked lightmaps.
- **Fallback visible to players (our design):** the settings screen names which effects the machine cannot run so a missing fog is not mistaken for a bug.

## Links
- Source: [Godot docs: Renderers (Forward+, Mobile, Compatibility)](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html)
- Related: [[godot-global-illumination-overview]], [[godot-volumetric-fog]], [[godot-decals]]
