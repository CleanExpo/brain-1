---
title: "Engineering physics / psychrometrics and drying: subfolder scope"
domain: engineering-physics
subtopic: psychrometrics-and-drying
status: draft
retrieved: 2026-10-23
---

# Engineering physics / psychrometrics and drying: subfolder scope

## Scope
University lectures on moist air (saturation vapour pressure, dew point, humidity ratio, sensible and latent processes) and on drying of solids. They are the closest video evidence for the game's psychrometric engine and its two-regime drying model. 9 notes, retrieved 2026-10-23, all drafts. Design ideas carry the label "our design".

## Notes
- Moist-air properties: [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]], [[nptel-iitkgp-rac-lesson-27-psychrometry]], [[tudelft-ecobuild-4x-dew-point-cooling-dehumidification]]
- Processes: [[nptel-iitkgp-rac-lesson-28-psychrometric-processes]]
- Drying of solids: [[nptel-iitm-downstream-processing-lec-36-drying]], [[iufost-mercer-sample-drying-calculations-mass-balance]] (B2), [[singh-dryer-design-heat-and-mass-energy-balance]] (B2), [[aalto-wood-drying-1-basic-principles]] (B2)
- Vendor explainer on humidity and dehumidifier types: [[cold-air-rentals-humidity-mold-lgr-vs-desiccant]] (B3)

## Canonical-source shortlist
1. [[nptel-iitkgp-rac-lesson-27-psychrometry]] — lesson text with the Hyland-Wexler regression coefficients (read as lesson PDF; the video was not watched).
2. [[tudelft-ecobuild-4x-dew-point-cooling-dehumidification]] — worked example with a numeric test vector.
3. [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]] — transcript of a thermodynamics lecture on why vapour pressure rises with temperature.

## Findings that cross notes
- F1. The NPTEL lesson 27 text gives the Hyland-Wexler saturation-pressure coefficients in kilopascal form; the c2 value of -5.516256 equals 1.3914993 - ln 1000, so it matches the research brief's coefficients once the unit change is applied (our arithmetic, not stated in the lesson). The same lesson prints worked examples (Q5 to Q7: for example 37 C and 50 percent RH gives W = 0.01989 and a dew point of 24.8 C) that agree with our recomputation within 0.05 C (Q5 enthalpy: lesson 88.31 kJ/kg from its W = 0.01989, our 88.34 from W = 0.01990); they are candidate test vectors with steam-table tolerance.
- F2. The TU Delft worked example (24 C and 9.5 g/kg dry air, dew point read as 13 C) agrees with our recomputation of the brief's equations (13.27 C at 101.325 kPa) within 0.3 C. The lecture is a dehumidification course, so the figure is a rounded teaching value.
- F3. The NPTEL lesson 28 text gives sensible, latent and sensible-heat-factor relations that the game's dehumidifier model can be checked against; it ties a lower SHF (0.6, humid climate) to a larger latent share, but SHF 0.6 is still 60 percent sensible. Only the sections on those processes were read, so the note is graded B2.
- F4. The NPTEL IIT Madras drying lecture (graded B2: partial read) is a chemical-engineering view (drying rate periods); it supports the idea that drying has an early constant-rate stage and a later falling-rate stage, but it is about bioprocess solids, not building materials.

- F5. The IUFoST and Singh lectures give the mass and energy balance for a dryer. The IUFoST worked examples recompute exactly (3.0722 kg water removed; 202.78 kg/h; 17.94 percent wet basis) and are candidate test vectors for a mass-balance helper; the Singh humid-heat value is captioned "1.5" and we correct it to 1.005 kJ/kg K (CAPTION-UNCERTAIN, DERIVED), which gives 76.20 kJ/kg at 50 C and W = 0.010, equal to the lesson 27 equation. Both are food-drying sources.
- F6. The Aalto wood-drying lecture says drying is controlled by relative humidity, temperature and airflow and is limited by moisture movement inside the wood, which is far faster along the grain. It gives no rates or schedule values.
- F7. The Cold Air Rentals video states relative humidity as grains over saturation grains; its 110 and 131 grain saturation values check against our Hyland-Wexler recomputation (110.3 and 131.2 grains per lb of dry air at 70 and 75 F), and its 100/131 example is 76.3 percent where the narrator says 75.3. Its 60 percent mould threshold and equipment limits are vendor statements.

## Open gaps
- No video was found that gives a measured drying curve for plasterboard, timber or brick (research brief question Q1). The drying lectures are generic (bioprocess, food) or give no values (Aalto wood drying).
- No lecture covering dehumidifier performance curves (desiccant or refrigerant) at restoration scale was read. The only restoration-equipment source read is the Cold Air Rentals explainer (vendor claims, no curves). The VetCor structural-drying course parts 1 and 6 (RQhJt1JMZiU, 2L7FH91pJUc) were read and skipped: intro and chart orientation, with no engineering content beyond Dalton's law and the four drying principles; the other VetCor parts were not retrieved.
- The NPTEL notes were read as lesson PDFs, not as video; timestamps are not available for them.
- Altitude correction of the psychrometric equations was not found in a video source.
