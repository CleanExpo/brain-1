---
title: "Godot docs: Using Decals"
slug: godot-decals
domain: game-development
subtopic: graphics-and-art
source_type: guidance
institution: "Godot Engine documentation"
authors: ["Godot Engine documentation"]
url: "https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [hazard, building-model]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, decals, damage, stains]
status: draft
---
# Godot docs: Using Decals

> **Source:** Godot Engine documentation · guidance · [Godot docs: Using Decals](https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Engine maker's manual page, read in full this session.

## Why this matters
Decals are the cheapest way to paint water stains, mould patches and scorch marks onto any wall, so most damage art will be decals.

## Key claims
- Decal texture slots are Albedo, Normal, ORM and Emission; Normal and ORM need an Albedo set because its alpha masks their effect.
- Decals work in Forward+ and Mobile but not Compatibility; the page suggests Sprite3D on flat surfaces there.
- Normal Fade above 0.0 limits projection to surfaces facing the decal and adds a small cost; Cull Mask picks which layers receive the decal.
- Forward+ clustered elements (omni, spot, decals, reflection probes) default to 512 in the camera view, raised via Max Clustered Elements.
- Mobile allows only 8 decals per individual mesh resource.
- Cost depends mainly on screen coverage and count; a few large decals usually cost more than many small ones; Distance Fade reduces cost.
- Jurisdiction note: Godot docs are published by the Godot Engine project (international, undated page); applies unchanged to an AU/NZ build team.

## Durable principles
1. Damage is layered paint, not new geometry.
2. Mask decals by layer so furniture and people stay clean.

## In the game
- **Stain growth (our design), year 1:** the water-damage sim scales and fades a tide-line decal as moisture content rises, so students watch wicking height change.
- **Mould and soot sets (our design):** one decal library per damage type, tagged to the same material IDs used in the sim.

## Links
- Source: [Godot docs: Using Decals](https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html)
- Related: [[godot-standard-material-3d]], [[godot-optimizing-3d-performance]]
