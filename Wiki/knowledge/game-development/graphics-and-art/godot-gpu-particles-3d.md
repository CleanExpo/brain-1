---
title: "Godot docs: 3D particle systems"
slug: godot-gpu-particles-3d
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/particles/index.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [hazard, building-model]
apprentice_year: 2
grounds: [restoration-world]
tags: [godot, particles, gpu, smoke, water]
status: draft
---
# Godot docs: 3D particle systems

> **Source:** Godot Engine documentation · guidance · [Godot docs: 3D particle systems](https://docs.godotengine.org/en/stable/tutorials/3d/particles/index.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session. It is an overview and index; sub-pages were not read.

## Why this matters
Spray from a burst pipe, dust and smoke are particles; this page says what the GPU version can do that the CPU version cannot.

## Key claims
- GPUParticles3D runs on the GPU, can render hundreds of thousands of particles on modern hardware and supports custom particle shaders.
- CPUParticles3D runs on the CPU, works on a wider range of hardware including older devices and phones, but renders fewer particles and has fewer controls.
- Attractors (GPU only) are Box3D, Sphere3D and VectorField3D.
- Collision (GPU only) offers Box3D and Sphere3D for simple shapes, SDF3D for indoor scenes without hand-made colliders, and HeightField3D for large outdoor scenes.
- The page links to sub-emitters, trails, turbulence, attractors, collisions and complex emission shapes but does not explain them.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Use GPU particles for volume, CPU particles for the low tier.
2. Let SDF collision handle rooms.

## In the game
- **Burst-pipe spray (our design), year 1:** GPU particles with SDF collision splash off walls and floors indoors; the same effect uses CPU particles on the low tier.
- **Fallback (our design):** a low tier drops to CPU particles with a lower count, listed in the settings screen.

## Links
- Source: [Godot docs: 3D particle systems](https://docs.godotengine.org/en/stable/tutorials/3d/particles/index.html)
- Related: [[godot-volumetric-fog]], [[godot-renderers-overview]]. Open gap: sub-emitters, trails and turbulence pages were not read.
