---
title: "NPTEL IIT Madras, Downstream Processing, Mod-01 Lec-36: Drying (constant rate and falling rate)"
slug: nptel-iitm-downstream-processing-lec-36-drying
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: lecture-series
institution: "NPTEL, Indian Institute of Technology Madras, Department of Biotechnology"
authors: ["Mukesh Doble"]
url: "https://www.youtube.com/watch?v=wQcBtS2KsmQ"
published: 2013-09-06
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [building-model, decision]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [video, nptel, drying, constant-rate-period, falling-rate-period, equilibrium-moisture-content, bound-moisture]
status: draft
---
# NPTEL IIT Madras Downstream Processing Lec-36: Drying

> **Source:** NPTEL course "Downstream Processing" by Prof. Mukesh Doble (IIT Madras), channel nptelhrd · lecture video, 53 min · [YouTube wQcBtS2KsmQ](https://www.youtube.com/watch?v=wQcBtS2KsmQ) · upload date 2013-09-06 per YouTube metadata (yt-dlp) · retrieved 2026-10-23
> **Evidence grade:** B2 — a university lecture on a standard process-engineering topic, speaker named in the description; graded B because only parts of the transcript were read (rubric: a partial read is at most B). Read: the uploaded English subtitle track listed as "English - NPTEL Official" in the video metadata, selectively. YouTube's auto-generated track for the same video also exists and garbles the leather passage (it has no word "soap"); the claims below use the official track. Passages read in full: [21:10-24:14], [27:42-28:34] and [30:10-36:56]. The remaining parts of the 42,684-character transcript (dryer types, calculations) were not read. The setting is industrial drying of process materials, not buildings; the two-regime physics transfers (our reading).

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It gives the textbook account of the drying curve the spec's M2 relies on: a constant-rate period limited by heat and surface vapour pressure difference, then a falling-rate period limited by internal moisture movement, ending at the equilibrium moisture content.

## Key claims
- **Bound and unbound water.** [21:32] The lecturer describes unbound water as held by surface tension and bound water as held inside capillaries of the solid; unbound is removed easily, bound is hard (his wording).
- **Equilibrium moisture content.** [21:56-22:42] A solid in air of a given relative humidity gains or loses water until equilibrium, called the equilibrium moisture content; a hygroscopic material cannot be dried below it [23:28]. Higher air RH gives higher EMC [24:14].
- **Materials differ.** [about 28:22-28:42] On the chart he describes, leather takes up more moisture than wool, wood, cotton and soap, and at the same relative humidity its equilibrium moisture content is several times that of soap; the chart is at 293 K (20 C). The chart itself is not in the transcript, so no values are read from it. CAPTION-UNCERTAIN: the auto-generated track does not contain the word soap.
- **Constant-rate period.** [31:18-31:46] Initially a settling period, then a long period of constant rate; surface moisture is not limiting, and the rate is set by the heat supplied for the latent heat of vaporisation.
- **Driving force and airflow.** [30:10, 35:02-35:22] The evaporation rate scales with the mass-transfer coefficient, area and the difference between the vapour pressure at the surface (Ps) and the partial pressure of water in the air (Pw); air velocity and turbulence raise the mass-transfer coefficient.
- **Falling-rate period.** [32:10-32:30] Once the surface moisture is gone, moisture from inside has to diffuse through capillaries to the surface; internal diffusion controls, the rate drops and tails off.
- **Two times to add.** [32:50] Drying time is the sum of a constant-rate time and a falling-rate time.
- **Stagnant film.** [34:16] In the constant-rate period vapour moves from the saturated surface through a stagnant air film into the bulk air.

## Durable principles
1. Early drying is fast and independent of the material's insides; late drying is slow and set by internal transport.
2. The floor of drying is the equilibrium moisture content set by air RH and the material.
3. More airflow helps the constant-rate stage; it cannot rescue the falling-rate stage the same way (our reading of the stages described).

## Key quotes (fair use, short)
None kept; paraphrased above with timestamps from the uploaded subtitle track.

## In the game
- **physics/drying: two-regime model (spec M2).** The lecture is a direct teaching source for the constant-rate then falling-rate structure and the Ps minus Pw driving force. It supplies no numbers for building materials, so the spec's open question Q1 (measured drying curves for plasterboard, timber, carpet) stays open.
- **decision: do not stop early (our design):** a surface that feels dry can still hold bound water; the player must read depth moisture, not just the surface, before ending drying.
- **equipment: air movers help early (our design):** show diminishing returns once the material enters the falling-rate stage.

## Links
- Source: [YouTube wQcBtS2KsmQ](https://www.youtube.com/watch?v=wQcBtS2KsmQ)
- Related: [[nptel-iitkgp-rac-lesson-27-psychrometry]], [[tudelft-ecobuild-4x-dew-point-cooling-dehumidification]]
