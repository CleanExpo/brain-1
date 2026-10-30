---
title: "MIT RES.10-S95 Video 5-2: Beyond the Well-Mixed Room, Natural Convection (Rayleigh number in rooms)"
slug: mit-res-10-s95-video-5-2-natural-convection-indoor-air
domain: engineering-physics
subtopic: heat-and-mass-transfer
source_type: lecture-series
institution: "MIT OpenCourseWare, Physics of COVID-19 Transmission (RES.10-S95), Chemical Engineering"
authors: ["Martin Z. Bazant"]
url: "https://ocw.mit.edu/courses/res-10-s95-physics-of-covid-19-transmission-fall-2020/resources/video-5-2-beyond-the-well-mixed-room2014natural-convection/"
published: 2020
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [global]
game: [building-model, hazard]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [video, lecture, natural-convection, rayleigh-number, buoyancy, room-air-mixing, hvac]
status: draft
---
# MIT RES.10-S95 Video 5-2: Natural Convection in a Room

> **Source:** MIT OpenCourseWare · lecture video, about 15 min (YouTube X1or8Ish5OU) · [OCW page](https://ocw.mit.edu/courses/res-10-s95-physics-of-covid-19-transmission-fall-2020/resources/video-5-2-beyond-the-well-mixed-room2014natural-convection/) · "As Taught In Fall 2020" per the OCW course listing; no day-level date read · retrieved 2026-10-23
> **Evidence grade:** A2 — university lecture by the course's professor on standard fluid physics, official OCW transcript. Read: the official transcript PDF in full (12,575 characters, no timestamps). The video's subject is indoor air for disease transmission; only the buoyancy physics is used here. Not checked against the audio.

## Why this matters
It gives the order of magnitude of buoyancy-driven flow in an ordinary room, which tells the game whether room air should be treated as well mixed. That matters for where humid air sits, how a hot-gas layer forms in a fire, and whether air movers or dehumidifiers act on mixed or layered air.

## Key claims
- **Rayleigh number.** Buoyancy-driven flow is controlled by the Rayleigh number, which combines gravity, the thermal expansion coefficient (about 3.1e-3 per kelvin for air as stated), the temperature difference, the length scale cubed, and the kinematic viscosity and thermal diffusivity of the air.
- **Property values given for air.** Kinematic viscosity about 1.5e-5 m2/s; the ratio of kinematic viscosity to thermal diffusivity (the Prandtl number) about 0.7.
- **Threshold.** For two plates with a fluid layer between them, below a Rayleigh number of 1708 the situation is stable to small disturbances; at about 1708 spontaneous convection starts; unsteady flow appears around 1e4; above about 1e9 the flow is turbulent.
- **A room.** For a 10 C difference and a 2.7 m height he says the Rayleigh number is about 1e10 (DERIVED: with the lecture's own values, beta 3.1e-3 per K, nu 1.5e-5 m2/s, Prandtl 0.7, g 9.81 m/s2, Ra = 1.9e10, so his 1e10 is a round order of magnitude; 1/T for air at 20 C is 3.4e-3 per K, so his beta looks about 10 percent low; the 3.1e-3 is as stated in the transcript), so even a few degrees of difference across room height produces strong convection.
- **A person.** Scaling the length down to 0.3 m cuts the Rayleigh number by 1000 (DERIVED: (2.7/0.3)^3 = 729); with a 10 C difference he gets about 1e7 (DERIVED: 2.6e7 with the same values at L = 0.3 m), in the range of unsteady, complicated flow; air rises around a body like a chimney.
- **Window.** Cold outside and warm inside produces cold air sinking along the glass in a boundary-layer flow that can itself become unstable.
- **Conclusion drawn.** Inertia from ventilation plus thermal effects give good reason to treat a room as well mixed, as a starting assumption.

## Durable principles
1. Length enters the Rayleigh number cubed, so room-scale height makes buoyant flow strong even for small temperature differences.
2. Convection starts when the Rayleigh number across a layer passes a threshold (about 1708 for the two-plate case, as stated); the note does not cover the stable arrangement.
3. A well-mixed room is an assumption to justify, not a default truth.

## Key quotes (fair use, short)
> "Even relatively small variations in temperature can lead to significant flows." — Bazant, Video 5-2 transcript, opening

## In the game
- **physics/rooms: mixing assumption (our design):** treat room air as well mixed for the humidity model when the temperature difference across the room exceeds a few degrees and no strong stratification applies; the lecture justifies the assumption only for ordinary rooms, not for tall or hot spaces.
- **fire layering (our reading):** the hot upper layer in the spec's MQH fire model is a stratified case, the opposite of this well-mixed case. The lecture supplies the Rayleigh criterion for when each applies; it does not itself discuss fire.
- **equipment (our design):** air movers add inertial mixing to buoyant mixing; no source here quantifies their effect.
- **Spec cross-check:** air properties quoted (1.5e-5 m2/s, Prandtl 0.7) match the order used in the spec's heat-mass analogy section (nu 1.55e-5 m2/s) per the research brief's note of that value, which the brief marks UNVERIFIED; this lecture is a second source of the same magnitude.

## Links
- Source: [OCW page](https://ocw.mit.edu/courses/res-10-s95-physics-of-covid-19-transmission-fall-2020/resources/video-5-2-beyond-the-well-mixed-room2014natural-convection/)
- Related: [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]]
