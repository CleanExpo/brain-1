---
title: "Engineering physics video library: domain overview"
domain: engineering-physics
status: draft
retrieved: 2026-10-23
---

# Engineering physics video library: domain overview

## What this is
A library of 45 notes on video lectures, courses and talks about engineering physics, engineering sciences and building engineering. The notes sit under `Wiki/knowledge/engineering-physics/<subfolder>/`, in ten subfolders; every subfolder has `_domain.md` (scope, findings, open gaps) and `index.md`. By how the source was read: 38 notes from YouTube caption tracks (some read in part, as each note states), 2 from MIT OpenCourseWare official transcripts, 3 from NPTEL lesson PDFs (lessons 27, 28 and 34), and 2 from transcript pages published by the Australian Building Codes Board. Each note says how the source was read, grades it once, and ends with an "## In the game" section.

## Folders and counts
| Subfolder | Notes | Grades |
|---|---|---|
| psychrometrics-and-drying | 9 | A2 x3, B2 x5, B3 |
| building-envelope | 7 | B3 x7 |
| heat-and-mass-transfer | 2 | A2, B2 |
| moisture-in-materials | 6 | B2 x4, B3, C3 |
| mould-growth | 1 | C2 |
| fire-dynamics | 3 | B2 x3 |
| structures-and-materials | 3 | B2 x2, C3 |
| building-services | 5 | B2 x2, B3 x3 |
| building-codes-ncc | 2 | A2, A3 |
| measurement-and-instrumentation | 7 | B2 x2, B3 x5 |
| total | 45 | A2 x5, A3 x1, B2 x19, B3 x17, C2 x1, C3 x2 |

## Reading the grades
Grades are Admiralty style (reliability letter, credibility number), set once per source and applied mechanically to how the source was read:
- A2: university or regulator, standard physics, a full official transcript, full lesson text or full uploaded subtitle track. A vendor source is never A. A3: the same for a regulator's plain-language piece whose figures are stated without a method.
- B2 or B3: a partial read, auto-generated captions, or a practitioner source. B3 adds garbled or opinion-led content with no data shown.
- C2 or C3: an individual or commercial source.
Auto-generated captions garble numbers; every note flags the ones it could not verify. A value labelled DERIVED is our own arithmetic, and CAPTION-UNCERTAIN marks a spoken or captioned value that does not agree with the physics or with itself.

## What the library is good for
1. Cross-checking the psychrometric engine (dew point, humidity ratio, Hyland-Wexler coefficients) against teaching sources, including worked examples in NPTEL lesson 27 and a TU Delft dew-point example.
2. Naming the model structure for wood moisture (path-dependent sorption curves) and drying (constant-rate then falling-rate stages, one lecture), and a mass-balance test vector for a dryer (IUFoST worked examples).
3. Setting the mould model's scale and criteria: mould index 0 to 6 (NCC target 3 or less, a separate route) and an 80 percent surface-RH rule of thumb shared by two informal sources; a vendor's unsourced 60 percent figure agrees with neither.
4. Test vectors for fire correlations (flame height, ceiling jet, standard fire 842 C at 30 minutes).
5. Qualitative rules for assemblies: drying direction, control layers, rain load, fail-safe design.
6. What a meter or camera reading means: wood-equivalent pin readings, surface condensation versus moisture within, humidity-sensor temperature error, thermography limits.
7. Decision tests: the manufacturers' keep-or-replace test for wet plasterboard, and the replace-or-recondition logic for flooded electrical equipment, both keyed to the water source.
8. Capillary rise: rate (sorptivity) and final height from surface tension, with recomputed values.

## What it does not cover (see each `_domain.md`)
Independent (non-vendor) accuracy or calibration data for moisture meters; the oven-dry method; drainage design (two fetched lectures were not read); Australian electrical rules for re-energising after a flood; measured drying curves for plasterboard, timber or brick; measured rising-damp heights and treatments; sorption data for brick, concrete and gypsum; combustion and smoke toxicity; MQH and t-squared specific lectures. These are collection gaps, not evidence that no source exists.

## Rules for using it
- A number from a B3 or lower note is a lead until a primary source is read.
- A DERIVED line is our arithmetic, not the source's claim.
- Design ideas are labelled "our design"; none is a source finding.

## How agents and the game use this library

All proposals below are our design. Source findings are in the linked notes.

## U1. Spec cross-check table
| Game model / spec value | Cross-check source | What it can confirm | Limit |
|---|---|---|---|
| Hyland-Wexler saturation pressure coefficients | [[nptel-iitkgp-rac-lesson-27-psychrometry]] | Same regression in kPa form (c2 = -5.516256 after unit change, our arithmetic) | Lesson PDF; video not watched |
| Humidity ratio, dew point, enthalpy test vectors | [[nptel-iitkgp-rac-lesson-27-psychrometry]] (Q5 to Q7) | 37 C, 50 percent RH: W = 0.01989, dew point 24.8 C, h = 88.31 kJ/kg; our recomputation W = 0.01990, 24.85 C, 88.34 kJ/kg (the lesson's 88.31 uses its steam-table W = 0.01989) | Steam-table readings; tolerance about 0.05 C |
| Dew point from humidity ratio | [[tudelft-ecobuild-4x-dew-point-cooling-dehumidification]] | 24 C and 9.5 g/kg gives 13 C; ours 13.27 C at 101.325 kPa | Rounded teaching value |
| Dew point / critical surface temperature | [[tudelft-pbfd1x-temperature-and-humidity-facade-moisture]] | 20 C, 50 percent: dew point 9.2 C, 12.6 C critical surface temperature; ours 9.27 C, and 12.6 C at 80 percent surface RH | Subtitle track has errors; DERIVED check in note |
| Dehumidifier energy split | [[nptel-iitkgp-rac-lesson-28-psychrometric-processes]] | Sensible heat factor and latent load relations (SHF 0.6 is 60 percent sensible) | Only sections 28.2 read; B2 |
| Two-regime drying | [[nptel-iitm-downstream-processing-lec-36-drying]] | Constant-rate then falling-rate; floor at equilibrium moisture content | Bioprocess solids, not building materials |
| Wood moisture state | [[aalto-what-is-wood-11-sorption-isotherms]] | Boundary and scanning curves; history dependence | No numbers |
| Mould index scale, target 3 or less | [[abcb-ncc-2022-webinar-condensation-management]], [[bac-talks-hygrothermal-modeling-building-enclosure-design]] | NCC target; example results 3.7, 0.0, 5.0 | Simulation inputs not shown |
| Kinematic viscosity of air about 1.5e-5 | [[mit-res-10-s95-video-5-2-natural-convection-indoor-air]] | Same magnitude as the brief's 1.55e-5 (brief marks it unverified) | Single value |
| Standard fire 842 C at 30 min | [[firesun-steel-in-fire-worked-example-column-heat-transfer]] | Ours 841.8 C | Auto-captions |
| Flame height, ceiling jet | [[firesciencetools-flame-height-of-a-pool-fire]], [[firesciencetools-ceiling-jet-temperature-velocity-alpert]] | Test vectors 1.99 m; 342.83 K and 1.194 or 1.206 m/s (coefficient 0.195 or 0.197) | Handbook not opened; pool fire, flat ceiling |
| Timber char rate | [[firesun-timber-structures-in-fire-charring-design]], [[istructe-fundamentals-of-structural-fire-engineering-walls]] | 0.5 to 0.9 mm/min (about 0.5 to 1 in the second) | Eurocode tables not opened |
| Air-change dilution | [[bahnfleth-indoor-air-quality-how-much-ventilation]] | 63 percent per air change; ours 1 - e^-1 | Well-mixed assumption |
| Dryer mass balance (wet and dry basis) | [[iufost-mercer-sample-drying-calculations-mass-balance]] | 3.5 kg carrots 89 to 10 percent: 3.0722 kg water removed; 250 kg/h apples: 202.78 kg/h removed, 17.94 percent wet basis at 84.5 percent feed (ours) | Food drying; auto-captions |
| Dryer energy balance, enthalpy of humid air | [[singh-dryer-design-heat-and-mass-energy-balance]] | 50 C, W = 0.010: 76.20 kJ/kg (ours, with humid heat 1.005 + 1.88 W) | Spoken humid heat "1.5" is CAPTION-UNCERTAIN |
| Grains per pound and RH | [[cold-air-rentals-humidity-mold-lgr-vs-desiccant]] | Saturation 110 and 131 grains at 70 and 75 F; ours 110.3 and 131.2 grains per lb of dry air; 100/131 = 76.3 percent | Vendor source; spoken 75.3 is a slip |
| Humidity sensor reading in a warm case | [[ti-precision-labs-physics-of-humidity-sensing]] | Sensor 45 percent at 26 C, room 25 C: ambient 47.6 percent (ours) | Vendor source; assumes equal absolute humidity |
| Capillary rise, 1 micrometre pore | [[ethz-rate-of-capillary-rise-and-building-material-durability]], [[hagentoft-surface-tension-and-capillarity]] | 0.36 m after 1 h (rate) and 14.8 m at equilibrium (ours) | Gamma 0.0725 N/m and eta 1.0e-3 Pa s assumed; different quantities |
| Pin meter reading outside wood | [[internachi-protimeter-moisture-meters-best-practices-wme]] | Reading is a wood moisture equivalent, not the material's moisture content | Vendor source; oven-test figure unverified |
| Wet plasterboard keep-or-replace | [[gypsum-association-ga-231-assessing-water-damage-to-gypsum-board]] | Four conditions including drying within 24 to 48 hours | Trade-association guideline, US |

## U2. Scenarios and decisions the notes could improve
- **Why is this wall wet again (diagnosis):** cold-surface condensation versus extra water source, using vapour pressure at a common temperature ([[coleman-atmospheric-moisture-condensation-mould-part-5-relative-humidity]]).
- **Which way can this assembly dry:** vapour barrier position and climate, one-way versus flow-through ([[lstiburek-cup-of-joe-flow-through-assemblies]], [[lstiburek-2nd-law-wufi-vapor-pressure]]).
- **Rain-driven wetting by orientation and overhang** ([[straube-rain-penetration-control-part-1-three-ds]], [[bcit-tariku-hygrothermal-wall-systems-marine-climates]]).
- **Post-fire structural triage:** char depth, concrete colour and spalling, steel exposure; replace-versus-test choice ([[firesun-timber-structures-in-fire-charring-design]], [[concrete-science-fire-damaged-concrete-save-or-demolish]]).
- **Detector activation timing** from ceiling-jet temperature rise.
- **Keep or replace wet plasterboard; replace or recondition flooded electrical gear:** two decision tests keyed to the water source ([[gypsum-association-ga-231-assessing-water-damage-to-gypsum-board]], [[iec-nema-replace-or-recondition-water-damaged-electrical-equipment]], [[electrical-code-academy-nema-evaluating-water-damaged-equipment]]).
- **Reading versus truth:** pin meter WME, surface condensation versus moisture within, sensor temperature error, thermography conditions ([[internachi-protimeter-moisture-meters-best-practices-wme]], [[internachi-flir-itc-infrared-thermography-home-inspection]], [[ti-precision-labs-physics-of-humidity-sensing]]).
- **Odour and trap-seal call:** siphoned or dry trap versus vent fault ([[black-spectacles-plumbing-diagrams-traps-and-vents]]).
- **Compliance quiz content** for Australian houses: fan rates, run-on timers, permeable sarking by climate zone ([[abcb-ncc-2022-webinar-condensation-management]]).

## U3. Retrieval rules for agents
1. Use the grade: A2 and A3 notes may ground a spec value; B notes ground a model structure; C notes ground a scenario only. Check the note for CAPTION-UNCERTAIN flags before taking any number.
2. Prefer the DERIVED lines for numbers; a source number from captions needs a primary check.
3. Never lift a threshold from a C-grade note into code (see the Concrete Science note).
4. Cite the note slug and timestamp, not the video title alone.
5. Check the `_domain.md` open gaps before claiming the library covers a topic.

## U4. Next collection steps (in priority order)
1. Read the fetched but unread captions: CIBSE above-ground drainage webinar (uW-3tlzYcIc) and the Vigor drainage lecture (sHFtucZID2E); finish the second halves of the Protimeter and IEC webinars.
2. Independent moisture-meter accuracy and the oven-dry method; the NEMA guide itself; Australian rules for re-energising after a flood.
3. Measured drying curves and sorption data for plasterboard, brick and concrete; measured rising-damp heights.
4. MQH, t-squared and smoke toxicity lectures.
5. Australian university and CSIRO building-science channels; the remaining VetCor structural-drying parts if captions are fetched.
