---
title: "IRT and GPR Techniques for Moisture Detection and Characterisation in Buildings"
slug: garrido-2020-irt-gpr-moisture-buildings
domain: remediation-restoration
subtopic: water-damage
source_type: paper
institution: "Sensors (MDPI); Universidade de Vigo"
authors: ["Ivan Garrido", "Mercedes Solla", "Susana Laguela", "Norberto Fernandez"]
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7696806/"
published: 2020
retrieved: 2026-07-12
evidence_grade: A2
grounds: [restoreassist, carsi]
tags: [infrared-thermography, GPR, moisture-mapping, water-intrusion, evaporative-cooling, dielectric-properties]
status: verified
---

# IRT and GPR Techniques for Moisture Detection and Characterisation in Buildings

> **Source:** Sensors (Basel), MDPI, vol. 20(22), DOI 10.3390/s20226421 · peer-reviewed paper · [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7696806/) · retrieved 2026-07-12
> **Evidence grade:** A2 - peer-reviewed academic journal article combining laboratory and in-situ testing; methodology and instrumentation fully documented, findings probably true and consistent with established thermographic/GPR physics.

## Why this matters
Moisture mapping is central to scoping a water-damage job correctly; this paper explains the physical basis and depth limits of infrared thermography (already a familiar field tool) and pairs it with ground-penetrating radar to show where thermal imaging alone under- or over-calls moisture - directly relevant to RestoreAssist's and CARSI's moisture-mapping guidance.

## Key claims
- Infrared thermography (IRT), used passively, detects superficial moisture to approximately 1.5 cm depth in plaster, while ground-penetrating radar (GPR) with a 2300 MHz antenna measures internal moisture from roughly 10 mm to 30 cm depth - the two methods are complementary in depth coverage, not redundant.
- The paper establishes a quantitative severity framework: an Evaporative Thermal Index (ETI) parameter for IRT analysis and normalised amplitude outlier values for GPR, combined into a four-level "traffic light" moisture-severity classification.
- "Moisture content causes a severe change in the dielectric properties of materials, which leads to a decrease in the propagation velocity and signal attenuation" - this dielectric shift is the physical basis for GPR moisture detection, distinct from IRT's thermal basis.
- The IRT processing pipeline applies automated Savitzky-Golay filtering plus erosion/dilation and Gaussian-distribution analysis specifically to identify and remove false moisture candidates (e.g., thermal bridges, reflections) from raw thermal imagery.
- Combined IRT-GPR interpretation can distinguish the water-movement mechanism itself - gravity-driven downward flow (consistent with a roof or plumbing leak) versus capillary rise (consistent with rising damp) - from the spatial pattern of detected moisture within the wall.
- Testing both Transverse Magnetic (TM) and Transverse Electric (TE) GPR antenna polarisations improves near-surface horizontal resolution, complementing IRT's surface-only field of view.

## Durable principles (the teaching)
1. IRT and GPR are complementary, not redundant: IRT sees only the surface (roughly 1.5 cm) via evaporative-cooling signatures, GPR sees to depth (up to 30 cm) via dielectric change - a full moisture map of a masonry/plaster wall needs both.
2. Thermal imaging detects moisture indirectly through evaporative cooling, making it inherently a surface/near-surface method that can miss moisture trapped deeper in a wall assembly even when the surface reads thermally dry.
3. The spatial pattern of detected moisture (top-down banding vs. rising from the base) is itself diagnostic evidence for the intrusion mechanism, not merely confirmation that moisture is present.
4. Automated signal/image processing is necessary because raw thermal imagery produces false moisture positives from unrelated thermal anomalies - a documented filtering step, not a simple warm/cool color read, is what separates real moisture from noise.

## Applicability
- **RestoreAssist** - supports moisture-mapping guidance that treats an IR camera as a screening tool requiring confirmation (pin/pinless meters or deeper probing) rather than a standalone reading, and explains why deep masonry moisture can be invisible to thermography alone.
- **CARSI** - source for a moisture-mapping/thermography lesson that goes past "the IR camera shows a cool patch" into the physical basis (evaporative cooling vs. dielectric change) and each method's depth limitation.

## Links & further reading
- [IRT and GPR Techniques for Moisture Detection and Characterisation in Buildings (Sensors, PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7696806/)
- DOI: 10.3390/s20226421
