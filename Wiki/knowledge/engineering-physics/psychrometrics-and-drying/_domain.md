---
title: "Engineering physics / psychrometrics and drying: subfolder scope"
domain: engineering-physics
subtopic: psychrometrics-and-drying
status: draft
retrieved: 2026-10-23
---

# Engineering physics / psychrometrics and drying: subfolder scope

## Scope
University lectures on moist air (saturation vapour pressure, dew point, humidity ratio, sensible and latent processes) and on drying of solids. They are the closest video evidence for the game's psychrometric engine and its two-regime drying model. 5 notes, retrieved 2026-10-23, all drafts. Design ideas carry the label "our design".

## Notes
- Moist-air properties: [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]], [[nptel-iitkgp-rac-lesson-27-psychrometry]], [[tudelft-ecobuild-4x-dew-point-cooling-dehumidification]]
- Processes: [[nptel-iitkgp-rac-lesson-28-psychrometric-processes]]
- Drying of solids: [[nptel-iitm-downstream-processing-lec-36-drying]]

## Canonical-source shortlist
1. [[nptel-iitkgp-rac-lesson-27-psychrometry]] — lesson text with the Hyland-Wexler regression coefficients (read as lesson PDF; the video was not watched).
2. [[tudelft-ecobuild-4x-dew-point-cooling-dehumidification]] — worked example with a numeric test vector.
3. [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]] — transcript of a thermodynamics lecture on why vapour pressure rises with temperature.

## Findings that cross notes
- F1. The NPTEL lesson 27 text gives the Hyland-Wexler saturation-pressure coefficients in kilopascal form; the c2 value of -5.516256 equals 1.3914993 - ln 1000, so it matches the research brief's coefficients once the unit change is applied (our arithmetic, not stated in the lesson). The same lesson prints worked examples (Q5 to Q7: for example 37 C and 50 percent RH gives W = 0.01989 and a dew point of 24.8 C) that agree with our recomputation within 0.05 C; they are candidate test vectors with steam-table tolerance.
- F2. The TU Delft worked example (24 C and 9.5 g/kg dry air, dew point read as 13 C) agrees with our recomputation of the brief's equations (13.27 C at 101.325 kPa) within 0.3 C. The lecture is a dehumidification course, so the figure is a rounded teaching value.
- F3. The NPTEL lesson 28 text gives sensible, latent and sensible-heat-factor relations that the game's dehumidifier model can be checked against; it ties a lower SHF (0.6, humid climate) to a larger latent share, but SHF 0.6 is still 60 percent sensible. Only the sections on those processes were read, so the note is graded B2.
- F4. The NPTEL IIT Madras drying lecture (graded B2: partial read) is a chemical-engineering view (drying rate periods); it supports the idea that drying has an early constant-rate stage and a later falling-rate stage, but it is about bioprocess solids, not building materials.

## Open gaps
- No video was found that gives a measured drying curve for plasterboard, timber or brick (research brief question Q1). The drying lecture is generic.
- No lecture covering dehumidifier performance curves (desiccant or refrigerant) at restoration scale was read. YouTube retrieval was rate-limited for part of the session, so this is an unsearched gap, not an absence.
- The NPTEL notes were read as lesson PDFs, not as video; timestamps are not available for them.
- Altitude correction of the psychrometric equations was not found in a video source.
