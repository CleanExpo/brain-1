---
title: "Graphics and art domain"
slug: _domain
domain: game-development
status: draft
---
# Graphics and art: scope and map

## Scope
Rendering, lighting, materials, damage effects, performance budgets, asset pipeline, asset licences and colour accessibility for a Godot 4.7 Forward+ strategy and simulation game showing Australian houses with water, mould, fire and smoke damage, plus the CleanExpo247 hall. Retrieved 2026-10-22. Godot pages are undated, but each showed the banner "Godot Engine 4.7 documentation" (stable branch) when retrieved on 2026-10-22; later stable updates may change them. Design ideas are labelled "our design".

## The 5 most useful findings
1. Pick the renderer first. Volumetric fog, VoxelGI, SDFGI and SSIL exist only in Forward+; Compatibility (the only web option) has none of them, and Mobile lacks SDFGI, VoxelGI and SSR ([[godot-renderers-overview]]).
2. Most damage art can be decals plus a Detail material layer, not new geometry. Decals do not run in Compatibility, and Mobile caps 8 per mesh ([[godot-decals]], [[godot-standard-material-3d]]).
3. Baked light cannot show a demolished wall. VoxelGI needs a re-bake (seconds) after a wall change and SDFGI regenerates once the camera moves away and back or SDFGI is toggled; thin walls leak in VoxelGI and SDFGI is the heaviest option; LightmapGI is the cheap classroom fallback ([[godot-global-illumination-overview]], [[godot-voxelgi]], [[godot-sdfgi]], [[godot-lightmapgi]]).
4. Houses are the best case for occlusion culling, and import-time mesh LOD plus visibility ranges cover streets and strata blocks ([[godot-occlusion-culling]], [[godot-mesh-lod]], [[godot-visibility-ranges]]).
5. ambientCG and Poly Haven are CC0 (commercial use, no credit); Fab's licence bars standalone redistribution of assets, so scan-based art needs a separate check ([[ambientcg-licence]], [[polyhaven-licence]], [[fab-standard-license]]). Colour must never be the only signal on maps and HUD ([[wcag-use-of-colour]]).

## Map to the game
Year-1 art rules (materials, decals, HUD colour) sit in the first build; year-2 notes drive hazard effects (fog, particles, GI); year-3 notes are scale and performance for streets, strata and the show floor.

## Open gaps
- **Stylised versus realistic art direction:** no primary source read on readability of stylised damage in management games. Look next: GDC Vault talks and postmortems of simulation games.
- **Photogrammetry:** no source read on scanning workflow or licensing of scanned Australian interiors. Look next: Epic RealityScan docs, Quixel/Fab pages.
- **UI and HUD art for management games:** no source read. Look next: GDC UI talks, Game UX papers.
- **Fab full EULA:** only the plain-language summary was read; the generative AI clause and Quixel-to-Fab transition were not. Look next: the full text on fab.com/eula.
- **Blender glTF exporter manual:** the page loaded but its body was not read in full. Look next: docs.blender.org manual 4.5 glTF page.
- **Godot 4.7 specifics:** 4.7 release notes and Forward+ performance on target school laptops were not checked.
- **Godot particle sub-pages:** sub-emitters, trails and turbulence not read.
- **Colour-blindness prevalence and tested palettes:** no source read; add a vision-science or Colour Blind Awareness source.
- **Australian reference imagery licences:** no source read for photographing real damage for textures (privacy, client consent).
- **Other asset sources:** Sketchfab, Kenney, OpenGameArt and Blender Studio licences not read.
