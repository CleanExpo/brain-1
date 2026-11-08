---
title: "Engineering physics / moisture in materials: subfolder scope"
domain: engineering-physics
subtopic: moisture-in-materials
status: draft
retrieved: 2026-10-23
---

# Engineering physics / moisture in materials: subfolder scope

## Scope
How building materials take up, hold and release water: sorption behaviour, absorption differences between materials and vapour resistance. These support the game's material-moisture state for timber, plasterboard, brick and concrete. 6 notes, retrieved 2026-10-23, all drafts. Design ideas carry the label "our design".

## Notes
- Sorption of wood: [[aalto-what-is-wood-11-sorption-isotherms]]
- Façade moisture and mould criterion: [[tudelft-pbfd1x-temperature-and-humidity-facade-moisture]]
- Capillary rise and rising damp: [[ethz-rate-of-capillary-rise-and-building-material-durability]] (B2), [[hagentoft-surface-tension-and-capillarity]] (B2), [[christ-church-1735-rising-damp-historic-brick-church-case]] (C3, partial read)
- Plasterboard replace-or-dry test: [[gypsum-association-ga-231-assessing-water-damage-to-gypsum-board]] (B2)

## Canonical-source shortlist
1. [[aalto-what-is-wood-11-sorption-isotherms]] — vocabulary for path-dependent moisture content.
2. [[tudelft-pbfd1x-temperature-and-humidity-facade-moisture]] — sd values and the dew-point example, with our recomputation.

## Findings that cross notes
- F1. Both notes describe moisture as depending on conditions around the material, not as a fixed property: Aalto says equilibrium moisture content follows boundary and scanning curves that depend on history, and the TU Delft talk says absorption differs by material (solid brick absorbs far more than sand-lime brick, as stated).
- F2. The TU Delft worked room (20 C, 50 percent RH, dew point 9.2 C, critical surface temperature 12.6 C at 80 percent surface RH) matches our recomputation with the research brief's Hyland-Wexler formula (9.27 C and 12.6 C). The recomputation is ours and is labelled DERIVED in the note.
- F3. The NPTEL IIT Madras drying lecture (psychrometrics-and-drying subfolder) gives the idea of a floor at equilibrium moisture content, which the Aalto note complicates by showing the floor is two curves, not one.

- F4. The ETHZ and Hagentoft lectures describe the same capillary physics from two sides and do not conflict. ETHZ gives the rate (sorptivity, with height growing as the square root of time) and Hagentoft the final height from surface tension; for a 1 micrometre pore our recomputations are 0.36 m after 1 hour (ETHZ note) and 14.8 m at equilibrium (Hagentoft note), which are different quantities. The Hagentoft 10 m and 3 m figures imply radii of about 1.5 and 4.9 micrometres, and are flagged in that note.
- F5. The GA-231 narration gives the manufacturers' 24 to 48 hour window to dry plasterboard before mould begins. It is an association guideline, not a measured threshold, and it is not checked against the 80 percent surface-RH criterion in the TU Delft and Coleman notes.
- F6. The Christ Church talk is a single building described by a volunteer (C3); it agrees in direction with the ETHZ sealing warning (less porous finishes can move the damp line) but gives no measurements.

## Open gaps
- No numeric sorption isotherm values were found in video form for plasterboard, brick or concrete (research brief question Q2). The Aalto lecture has curves on screen but no numbers in the captions.
- Only one Aalto lecture was written up. The same series has an equilibrium-moisture-content lecture whose fetched captions stop at about two minutes, so it was not used; metadata for it was not retrieved.
- Capillary rise is now covered by two lectures and one case, but no video gives measured rising-damp heights, a damp-proof course or injection treatment, or salt analysis.
- Plasterboard: GA-231 gives a decision test only; no video gives measured plasterboard moisture uptake, wet strength loss or drying times.
