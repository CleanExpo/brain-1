---
title: "Godot docs: Using LightmapGI"
slug: godot-lightmapgi
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [building-model, equipment]
apprentice_year: 2
grounds: [restoration-world]
tags: [godot, lightmap, baking, oidn]
status: draft
---
# Godot docs: Using LightmapGI

> **Source:** Godot Engine documentation · guidance · [Godot docs: Using LightmapGI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Baked light is the cheap, good-looking option for fixed show houses and the fallback for weak classroom machines.

## Key claims
- Baked meshes need UV2; the easiest route is unwrap on import with Meshes > Light Baking set to static lightmaps, and unwrap_cache files should be committed to version control.
- Lightmap Texel Size defaults to 0.2; raise it to about 0.5 or more for large scenes or indirect-only baking.
- Quality presets are Low, Medium, High and Ultra; Bounces default to 3; Max Texture Size defaults to 16384.
- Denoisers: JNLM is built in and GPU-based; OIDN is an external machine-learning denoiser that keeps more shadow detail.
- Interior mode stops environment light leaking into indoor scenes. The Directional option improves normal-mapped surfaces at the cost of slower rendering and larger files.
- Lightmaps are static, give no reflections, and dynamic objects light from a probe grid (Gen Probes Subdiv default 8) or LightmapProbe nodes.
- Godot renders at most 8 LightmapGI nodes at once; baking is not supported in the web editor, uses the GPU and can need a lot of VRAM.
- The GI overview page says LightmapGI is not viable for procedurally generated levels, because baking lightmaps is only possible from the editor.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Iterate with coarse texels and low quality, bake high only at the end.
2. Static light cannot show damage progression, so pair it with probes and decals.

## In the game
- **Classroom preset (our design), year 1:** a baked lighting profile per house type for low-spec school laptops, with decals and fog carrying the damage story.
- **Bake in the build pipeline (our design):** lightmaps are baked per house template and stored as external .lmbake files, not inside scenes. The classroom preset only works for a fixed set of hand-authored house templates, not generated layouts.

## Links
- Source: [Godot docs: Using LightmapGI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html)
- Related: [[godot-global-illumination-overview]], [[godot-decals]], [[godot-renderers-overview]]
