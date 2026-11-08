---
title: "NPTEL IIT Kharagpur, Refrigeration and Air Conditioning, Lesson 27: Psychrometry"
slug: nptel-iitkgp-rac-lesson-27-psychrometry
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: lecture-series
institution: "NPTEL, Indian Institute of Technology Kharagpur, Department of Mechanical Engineering (course 112105129)"
authors: ["ME, IIT Kharagpur (lesson author not named in the PDF text read)"]
url: "https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2027.pdf"
published: "no date in the fetched PDF (it prints 'Version 1')"
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [global]
game: [building-model, equipment, decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [lecture-notes, nptel, psychrometry, humidity-ratio, dew-point, wet-bulb, sling-psychrometer]
status: draft
---
# NPTEL IIT Kharagpur RAC Lesson 27: Psychrometry

> **Source:** NPTEL web course "Refrigeration and Air Conditioning" (IIT Kharagpur), published lesson PDF, 16 pages · [lesson PDF](https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2027.pdf) · retrieved 2026-10-23
> **Evidence grade:** A2 — an official university course text; the physics is standard and the equation coefficients agree with the research brief's. Read: the lesson's own text, the whole 30,035 characters. The matching video lecture was not watched or transcribed, so this note rests on the lesson notes only. The PDF text read prints no date.

## Why this matters
It is a free, citable second source for the psychrometric equations the game uses, including the same saturation-pressure regression and humidity-ratio formula, and it covers how to measure wet-bulb temperature correctly.

## Key claims
- **Moist air as a perfect-gas mixture.** The lesson says moist air up to 3 atm obeys the perfect gas law with accuracy sufficient for engineering calculations; Goff and Gratch tables are the more accurate option at 1 atm only.
- **Standard constants.** Dry air molecular weight 28.966 and R = 287.035 J/kg.K; water vapour molecular weight 18.015 and R = 461.52 J/kg.K (Table 27.1 composition by the 1949 International Joint Committee on Psychrometric Data).
- **Saturation pressure regression.** Eq 27.3 is an ASHRAE regression for 0 to 100 C, with ln(psat in kPa) = c1/T + c2 + c3 T + c4 T^2 + c5 T^3 + c6 ln T and c1 = -5.80022006E+03, c3 = -4.8640239E-02, c4 = 4.1764768E-05, c5 = -1.4452093E-08, c6 = 6.5459673E+00, c2 = -5.516256E+00. These match the Hyland-Wexler coefficients in the research brief (M1). Arithmetic check by us: the brief's 1.3914993 minus ln(1000) = 6.907755 gives -5.516256, the lesson's c2, which is what the change from pascals to kilopascals predicts.
- **Humidity ratio.** W = 0.622 pv / (pt - pv) (Eq 27.6). The lesson notes that W depends on both barometric pressure and vapour pressure.
- **Accuracy of the perfect-gas assumption.** Footnote: accuracy better than 0.7 percent for engineering calculations (cited to Threlkeld).
- **Dew point.** Defined as the temperature at which moisture begins to condense when unsaturated moist air is cooled at constant pressure; an approximate formula (Eq 27.7) is given in terms of dry-bulb temperature and relative humidity, and the exact value is the saturation temperature at the vapour pressure.
- **State needs three properties.** To fix the state of moist air you need three independent properties; usually barometric pressure and dry-bulb temperature plus one more (Q&A answer d).
- **Sling psychrometer use.** About 3 to 5 m/s of air over the bulbs, from whirling at about 300 RPM; read when both thermometers are steady; the wet-bulb wick needs a continuous water film, distilled water, frequent wick replacement, and wick extended 1 to 2 cm beyond the bulb; shade or shield the bulbs from radiation.

- **Worked examples (Questions 5 to 7 in the lesson's Q&A).** Q5: 37 C, 50 percent RH, 101.325 kPa; saturation pressure 6.2795 kPa from steam tables, pv = 3.13975 kPa, W = 0.01989 kg/kg dry air, h = 88.31 kJ/kg dry air. Q6: the dew point at that vapour pressure is 24.8 C, so moisture condenses on a 24 C surface. Q7: 32 C dry-bulb, 26 C wet-bulb, 1 atm; pv = 2.956 kPa (from the modified Apjohn equation, whose form is not printed in the extracted text), W = 0.0187, RH = 62.16 percent (using 4.7552 kPa at 32 C), dew point 23.8 C, dry-air density 1.1236 kg/m3, vapour density 0.021 kg/m3, h = 80.05 kJ/kg dry air.
- **Our recomputation of those examples (DERIVED, using the brief's Hyland-Wexler formula, 1 atm = 101.325 kPa).** Q5: saturation pressure 6.281 kPa, pv = 3.140 kPa, W = 0.01990, dew point 24.85 C, h = 88.34 kJ/kg (1.005 x 37 + 0.01990 x (2501 + 1.88 x 37) = 88.339). The lesson's 88.31 uses its steam-table W = 0.01989 (the same equation gives 88.313), so the 0.03 kJ/kg difference comes from the fifth decimal of W, not from a different equation. Q7: saturation pressure at 32 C 4.759 kPa, RH from the lesson's pv 62.12 percent, dew point 23.84 C, W = 0.01869. The differences from the lesson are within 0.05 C, 0.05 percentage points of RH, 0.00001 in W and 0.03 kJ/kg in Q5 enthalpy, consistent with the lesson reading steam tables.

## Durable principles
1. Fix pressure, dry-bulb and one humidity measure and every other psychrometric quantity follows.
2. A wet-bulb reading is valid only with enough airflow, a clean wet wick and radiation shielding.
3. Perfect-gas formulas are adequate for building conditions; accuracy limits should be stated.

## Key quotes (fair use, short)
None kept; the lesson is an equation text and is paraphrased above.

## In the game
- **physics/psychrometrics: saturation pressure and humidity ratio.** Independent confirmation of the spec's M1 coefficients and of W = 0.622 pv/(p - pv). The lesson prints worked numeric examples (Q5 to Q7, above), usable as candidate test vectors with a tolerance of about 0.05 C and 0.0001 in W because they were read from steam tables; they are a teaching source, so they do not replace the ASHRAE or IAPWS SOURCE vectors.
- **equipment/measurement (our design):** a sling-psychrometer mini-game with the correct airflow and wick rules; wrong technique gives a wet-bulb reading biased high or low, which changes the player's computed grains. The lesson gives the correct technique but no error size.
- **decision: record the three properties (our design):** a drying log entry should hold temperature, a humidity measure and site pressure (altitude), because the state needs three.

## Links
- Source: [lesson PDF](https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2027.pdf); course page https://nptel.ac.in/courses/112105129
- Related: [[nptel-iitkgp-rac-lesson-28-psychrometric-processes]], [[mit-3-020-lecture-12-saturation-vapor-pressure-dew-point]]
