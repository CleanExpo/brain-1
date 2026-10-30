---
title: "Engineering physics / heat and mass transfer: subfolder scope"
domain: engineering-physics
subtopic: heat-and-mass-transfer
status: draft
retrieved: 2026-10-23
---

# Engineering physics / heat and mass transfer: subfolder scope

## Scope
University material on conduction through walls, air-space heat flow and buoyancy-driven air movement in rooms. These support the game's wall U-value and room air-mixing assumptions. 2 notes, retrieved 2026-10-23, both drafts. Design ideas carry the label "our design".

## Notes
- Room air: [[mit-res-10-s95-video-5-2-natural-convection-indoor-air]]
- Walls: [[nptel-iitkgp-rac-lesson-34-heat-transfer-through-buildings]]

## Canonical-source shortlist
1. [[nptel-iitkgp-rac-lesson-34-heat-transfer-through-buildings]] — series-resistance wall method with air-space conductance.
2. [[mit-res-10-s95-video-5-2-natural-convection-indoor-air]] — Rayleigh-number thresholds and the room-scale estimate.

## Findings that cross notes
- F1. The MIT lecture gives a kinematic viscosity for air of about 1.5e-5 m2/s and a Prandtl number of about 0.7; the first is the same magnitude as the research brief's 1.55e-5 (the brief marks that value unverified). The lecture's purpose is disease transmission, so only the physics is used.
- F2. The MIT lecture estimates a Rayleigh number of about 1e10 for a 2.7 m room with a 10 C difference, above the turbulent threshold (about 1e9 as stated); our recomputation with the lecture's own values gives 1.9e10. It treats a room as well mixed as a starting assumption, not a proven fact.
- F3. The NPTEL lesson says conduction across an air gap is negligible beyond about 2 cm and the gap is described by one conductance. Its table was extracted in garbled form, so the individual conductance values are not used.

## Open gaps
- No video was found on transient (thermal-mass) heat flow with numbers; the NPTEL lesson names the lag but the unsteady section was read only at its opening.
- No video on mass transfer coefficients for evaporation from wet building surfaces (the Lewis relation, the mass-transfer analogue of the heat-transfer correlations) was found.
- No video on radiation exchange between room surfaces or on thermal bridging was read.
