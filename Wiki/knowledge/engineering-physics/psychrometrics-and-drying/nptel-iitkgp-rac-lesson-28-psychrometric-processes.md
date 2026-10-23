---
title: "NPTEL IIT Kharagpur, Refrigeration and Air Conditioning, Lesson 28: Psychrometric Processes"
slug: nptel-iitkgp-rac-lesson-28-psychrometric-processes
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: lecture-series
institution: "NPTEL, Indian Institute of Technology Kharagpur, Department of Mechanical Engineering (course 112105129)"
authors: ["ME, IIT Kharagpur (lesson author not named in the PDF text read)"]
url: "https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2028.pdf"
published: "no date in the fetched PDF (it prints 'Version 1')"
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [equipment, building-model, decision]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [lecture-notes, nptel, psychrometric-processes, dehumidification, sensible-heat-factor, latent-load]
status: draft
---
# NPTEL IIT Kharagpur RAC Lesson 28: Psychrometric Processes

> **Source:** NPTEL web course "Refrigeration and Air Conditioning" (IIT Kharagpur), published lesson PDF · [lesson PDF](https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2028.pdf) · retrieved 2026-10-23
> **Evidence grade:** B2 — official university course text on standard thermodynamics, graded B because the lesson was only partly read (rubric: a partial read is at most B). Read: the lesson text, 29,327 characters in all; sections 28.2 (sensible heating and cooling, cooling and dehumidification) were read closely, the sections on air washers (28.3) and enthalpy potential (28.4) were not read beyond their headings. The matching video was not watched. No date in the PDF text.

## Why this matters
Cooling air below its dew point so that water leaves as liquid is the process the lesson describes for cooling and dehumidification, and in our reading a refrigerant dehumidifier does the same. This lesson gives the energy balance, the latent versus sensible split and the sensible heat factor, which sets how much of a unit's work is moisture removal.

## Key claims
- **Sensible cooling and heating.** Moisture content stays constant; for cooling the coil surface must be dry and above the air's dew point. The heat rate is mass flow of dry air times the enthalpy change, with a humid specific heat of about 1.0216 kJ/kg dry air stated.
- **Cooling and dehumidification.** When air is cooled below its dew point on a cold surface, vapour condenses and leaves as liquid, so both temperature and humidity ratio fall. The lesson says this is the process in a typical air conditioning system, and draws it as a straight line for simplicity.
- **Balances.** Water mass balance and energy balance give the coil load Q = mass flow times the enthalpy change, with the condensate-enthalpy term normally small enough to neglect.
- **Latent and sensible loads.** Total load splits into sensible (temperature change) and latent (moisture removed times the latent heat) parts.
- **Sensible heat factor.** SHF = sensible / (sensible + latent). SHF 1.0 means no latent transfer and 0 means none sensible; 0.75 to 0.80 is quite common in normal dry-climate air conditioning; a value near 0.6 implies a high latent load as in a humid climate.
- **Process line slope.** The slope of the cooling-dehumidification line on the chart depends only on the SHF (Eq 28.11), so the line can be drawn from the start state and the SHF.

## Durable principles
1. Moisture removal needs the coil colder than the dew point; above it, cooling only lowers temperature.
2. A lower sensible heat factor means a larger latent share of the load: the lesson gives 0.75 to 0.80 for a normal dry climate and about 0.6 for a humid one. At SHF 0.6 the load is still 60 percent sensible and 40 percent latent (DERIVED from the definition).
3. Energy is the currency: moisture removed times latent heat plus cooling of the air.

## Key quotes (fair use, short)
None kept; paraphrased from equations and definitions.

## In the game
- **equipment: refrigerant dehumidifier model (our design):** coil outlet at a dew-point-limited state; removal rate follows from the humidity-ratio drop and the airflow. The lesson gives the balance, not the unit's measured performance; manufacturer pint ratings stay a separate data source.
- **decision: SHF as a diagnostic (our design):** a room whose load has a high latent share (low SHF) should show the player that cooling alone leaves much of the moisture load; the lesson's SHF values (0.6 humid, 0.75 to 0.80 dry) give example thresholds.
- **Spec cross-check:** none of the spec's SOURCE numbers appears here; the balance is the physics under the spec's dehumidifier component.

## Links
- Source: [lesson PDF](https://archive.nptel.ac.in/content/storage2/courses/112105129/pdf/R&AC%20Lecture%2028.pdf)
- Related: [[nptel-iitkgp-rac-lesson-27-psychrometry]]
