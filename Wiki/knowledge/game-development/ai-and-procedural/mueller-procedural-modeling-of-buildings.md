---
title: "Procedural Modeling of Buildings (CGA shape)"
slug: mueller-procedural-modeling-of-buildings
domain: game-development
subtopic: procedural-houses
source_type: paper
institution: "ETH Zurich and Arizona State University"
authors: ["Pascal Mueller", "Peter Wonka", "Simon Haegler", "Andreas Ulmer", "Luc Van Gool"]
url: "https://www.peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf"
published: undated
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [building-model]
apprentice_year: 2
grounds: [restoration-world]
tags: [shape-grammar, cga-shape, facade, mass-model, procedural-buildings]
status: draft
---
# Procedural Modeling of Buildings (CGA shape)

> **Source:** ETH Zurich and Arizona State University · paper · [Procedural Modeling of Buildings](https://www.peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf) · retrieved 2026-10-22
> **Evidence grade:** B1 — computer graphics paper read in full text from an author site; the venue line was not visible in the extracted text.

## Why this matters
Grammars give a designer direct control over a building's shape and its parts (walls, windows, roof), which is what a restorer talks about: this wall, that ceiling void. This is a standard reference for grammar-built buildings in games and film.

## Key claims
- Abstract: CGA shape is a shape grammar producing building shells with high visual quality and geometric detail for games and movies at low cost; context-sensitive rules let entities of a hierarchical description interact.
- Introduction: rules first create a crude volumetric mass model, then structure the facade, then add windows, doors and ornaments; the hierarchy and annotation (semantic information) are kept so design rules can be reused for variations.
- Rule form (Section 2): `id : predecessor : cond ; successor : prob`, so a rule has a guard condition and a selection probability; split, repeat and component-split operations divide a volume or its faces.
- Context sensitivity (Sections 3.2 and 3.3): two mechanisms, spatial overlap testing (occlusion) and testing nearby lines and planes (snap lines), stop windows and doors intersecting other walls.
- The paper states the method can build large cities with up to a billion polygons and uses the reconstruction of Pompeii as its showcase.
- Jurisdiction note: European research; styles shown are not Australian or New Zealand building types, so the grammar rules need our own AU/NZ vocabulary.

## Durable principles
1. Build coarse to fine: volume, then faces, then parts.
2. Keep the semantic label on every generated part so later systems can query it.
3. Context rules prevent impossible geometry without hand fixing.

## In the game
- **Labelled building parts, build team year 2 (our design):** generate walls, ceilings, floors and cavities with labels (plasterboard, timber stud, slab) so moisture, fire and mould spread through real materials the player can inspect.
- **House styles as grammars (our design):** one rule set per AU/NZ house type and era (fibro, brick veneer, weatherboard) so ten styles are ten rule files, not ten art sets.
- **Randomised but valid variation (our design):** use rule probabilities for window counts and roof forms, with the occlusion and snap-line idea as an automated validity check.

## Links
- Source: [paper PDF](https://www.peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf)
- Related: [[merrell-computer-generated-residential-layouts]], [[karth-smith-wfc-constraint-solving]]
