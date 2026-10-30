---
title: "Physics of humidity (TI Precision Labs, humidity sensors)"
slug: ti-precision-labs-physics-of-humidity-sensing
domain: engineering-physics
subtopic: measurement-and-instrumentation
source_type: lecture-series
institution: "Texas Instruments (manufacturer's training series, TI Precision Labs)"
authors: ["Brandon Fisher (applications engineer, named by himself)"]
url: "https://www.youtube.com/watch?v=OtMv6CB-ngI"
published: "no date available in the fetched metadata"
retrieved: 2026-10-23
evidence_grade: B3
jurisdiction: [global]
game: [equipment, staff-skill]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [video, vendor-source, psychrometry, humidity-sensor, psychrometer, resistive, capacitive, rh-correction]
status: draft
---
# Physics of humidity (TI Precision Labs)

> **Source:** Texas Instruments YouTube channel (title "Physics of humidity" and channel from an oEmbed lookup at noembed.com; no upload date or description available) · lecture video of about 15 minutes by caption span · [YouTube OtMv6CB-ngI](https://www.youtube.com/watch?v=OtMv6CB-ngI) · retrieved 2026-10-23
> **Evidence grade:** B3 — a manufacturer's own training video, so a vendor source (never A); the physics definitions agree with the other psychrometric sources in this library, but the comparisons between sensor types come from a company that sells only capacitive sensors (he says so at about 9:50). Read: the whole auto-generated caption track (16,701 characters). The upload date is not available.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It collects the humidity quantities and the three common sensor types in one engineering talk, and ends with a worked correction of an RH reading for sensor self-heating, a case that matters for any logger sitting near warm electronics.

## Key claims
- **Definitions.** [0:26-3:00] Relative humidity is the ratio of water vapour pressure to saturation vapour pressure at the current temperature; absolute humidity is mass of vapour per volume (usually g/m3); mixing ratio is mass of vapour per mass of dry air; dew point is the temperature at which condensation would begin if the moisture content stayed constant; dry-bulb and wet-bulb temperatures are defined. He separates "vapour pressure" from "saturation vapour pressure" and notes some fields use them as equivalent [1:10-1:32].
- **Statements to correct.** [about 1:15 and 2:18] He says saturation vapour pressure "represents the maximum amount of water that air can hold" and that the dew point "is always lower" than ambient air temperature. DERIVED: saturation vapour pressure is the equilibrium vapour pressure over liquid water, not a capacity of air, and the dew point equals the air temperature at 100 percent RH, so "lower or equal" is exact.
- **Psychrometric chart.** [3:22-4:24] Any two parameters locate all others on the chart; the water vapour the air can hold rises exponentially with temperature, so RH lines are compressed at low temperature, which is hard for many sensors.
- **Dry-bulb and wet-bulb psychrometer.** [4:24-7:18] Two thermometers, one wet-wicked, give a temperature difference; pressure and thermometer accuracy errors affect the result; empirical relations (Ferrel, Apjohn, Carrier) give vapour pressure as saturation pressure at wet-bulb temperature minus a correction that is zero at saturation; advantages are no power, wide range, little drift and little hysteresis; drawbacks are complexity, cost and maintenance.
- **Resistive sensors.** [7:18-9:50] A thin film changes resistivity with moisture; the reading depends on temperature and excitation frequency; low cost and field-swappable; weaker at low RH, sensitive to chemicals, and poor stability partly from self-heating.
- **Capacitive sensors.** [9:50-12:58] A polymer between electrodes changes capacitance with RH (his remark that these are all that TI makes is at about 9:50); hysteresis typically 1 percent or below [12:40]; poor accuracy below 5 percent RH [12:49]; sensitive to chemicals through the open package.
- **Worked correction.** [13:19-14:41] A thermostat in a warm case reads 26 C when the room is 25 C. Assuming the absolute humidity is the same inside and out, the ambient RH is the sensor RH times the ratio of saturation vapour pressures and the ratio of temperatures. DERIVED numeric example (ours, not in the video): for a sensor RH of 45 percent at 26 C in a 25 C room, absolute humidity proportional to pv/T gives 45 x (3363.1 / 3169.2) x (298.15 / 299.15) = 47.6 percent RH ambient (saturation pressures from the Hyland-Wexler formula).

## Durable principles
1. Humidity has several equivalent descriptions; any two (with pressure) fix the rest.
2. A sensor warmer than the room under-reads RH; correct using constant absolute humidity.
3. Each sensor type trades range, drift, hysteresis and contamination sensitivity differently.

## Key quotes (fair use, short)
None kept; auto-caption text.

## In the game
- **equipment: logger placement (our design):** a logger on a warm surface or inside a warm case reads low RH; the 47.6 percent result for a 1 C offset is a test vector for the correction function (tolerance 0.1 percent RH), if the game models self-heating.
- **equipment: sensor type (our design):** psychrometer, resistive and capacitive types each have a range and drift profile; cheap resistive loggers drift and misread at low RH, per the vendor's own account.
- **limit:** the sensor-type comparison is one vendor's; accuracy numbers beyond hysteresis of 1 percent and the 5 percent RH lower limit are not given.

## Links
- Source: [YouTube OtMv6CB-ngI](https://www.youtube.com/watch?v=OtMv6CB-ngI)
- Related: [[remer-atsc240-capacitance-electrical-hygrometers]], [[nptel-iitkgp-rac-lesson-27-psychrometry]]
