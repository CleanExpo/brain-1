---
title: "NPTEL IIT Kharagpur, Refrigeration and Air Conditioning, Lesson 34: Heat Transfer Through Buildings"
slug: nptel-iitkgp-rac-lesson-34-heat-transfer-through-buildings
domain: engineering-physics
subtopic: heat-and-mass-transfer
source_type: lecture-series
institution: "NPTEL, Indian Institute of Technology Kharagpur, Department of Mechanical Engineering (course 112105129)"
authors: ["ME, IIT Kharagpur (lesson author not named in the PDF text read; Table 34.3 credits C.P. Arora)"]
url: "https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2034.pdf"
published: "no date in the fetched PDF (it prints 'Version 1')"
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [building-model, decision]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [lecture-notes, nptel, u-value, thermal-resistance, air-space, thermal-lag]
status: draft
---
# NPTEL IIT Kharagpur RAC Lesson 34: Heat Transfer Through Buildings

> **Source:** NPTEL web course "Refrigeration and Air Conditioning" (IIT Kharagpur), published lesson PDF · [lesson PDF](https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2034.pdf) · retrieved 2026-10-23
> **Evidence grade:** B2 — official university course text on standard heat transfer, graded B because the lesson was only partly read (rubric: a partial read is at most B). Read: the section list for the whole lesson (51,731 characters) and the text of 34.2 (intro to the resistance network), 34.2.3 (air spaces), 34.2.4 (multi-layer walls) and the opening of 34.3 (unsteady transfer). Sections 34.2.1-34.2.2 beyond their first lines, the rest of 34.3 and 34.4 onward were not read. The PDF's table text is garbled in extraction, so only the table's range is used. The video lecture was not watched.

## Why this matters
It gives the series-resistance method and a range for the conductance of wall air spaces, which a building-model needs to turn a wall description into a heat flow, and so into surface temperature and condensation risk (our reading).

## Key claims
- **Network method.** Steady one-dimensional heat flow through a wall is a resistance network: inside surface film (convective plus radiative), the wall layers (thickness over conductivity), then the outside film.
- **Multi-layer wall.** Overall U is the reciprocal of the sum of resistances: layer thickness over conductivity, conductances of non-homogeneous layers and air spaces, and the inside and outside film terms (Eq 34.16). The lesson says the equations hold for plane walls only.
- **Air spaces.** Air is a poor conductor; heat crosses an air space by conduction, convection and radiation together. Beyond a gap of about 2 cm conduction is negligible and the space is described by a single conductance (Eq 34.12) that combines convection and a linearised radiation term depending on the surface emissivities.
- **Typical air-space conductance (Table 34.3).** The extracted table text shows values between about 4.8 and 7.7 W/m2K across the positions, widths (2.1 to 11.6 cm) and mean temperature differences (10 C and 32 C) listed; individual cells were not matched to their row labels.
- **Thermal capacity.** In summer conditions heat transfer is unsteady and the wall's thermal capacity introduces a time lag, so the heat flow into the outer surface differs from the heat flow out of the inner surface.

## Durable principles
1. Add resistances in series, then invert for U; film resistances count.
2. An air gap beyond about 2 cm is described by one combined conductance (convection plus a linearised radiation term), so the emissivity of the gap surfaces matters (Eq 34.12, as described in the key claims).
3. Steady-state numbers are a first estimate; walls with mass lag the outdoor swing.

## Key quotes (fair use, short)
None kept; paraphrased.

## In the game
- **building-model: wall U and surface temperature (our design):** compute the inside surface temperature from the resistance network and compare it with the room dew point for the condensation check (see [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]]).
- **building-model: wall cavity air space (our design):** use the lesson's range of about 4.8 to 7.7 W/m2K as a plausibility band for cavity conductance; individual Table 34.3 cells were not matched to their rows in the extracted text, so a lookup needs the original table. A lined or insulated cavity changes the surface temperature and the drying behaviour.
- **Limit:** the lesson's numbers are for an Indian air conditioning context and a textbook reference; Australian construction values need a local source (AS/NZS or NCC tables), not read here.

## Links
- Source: [lesson PDF](https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2034.pdf)
- Related: [[nptel-iitkgp-rac-lesson-27-psychrometry]]
