---
title: "MIT 3.020 Lecture 12: Case Studies - Saturation Vapor Pressure (relative humidity and dew point)"
slug: mit-3-020-lecture-12-saturation-vapor-pressure-dew-point
domain: engineering-physics
subtopic: psychrometrics-and-drying
source_type: lecture-series
institution: "MIT OpenCourseWare, Thermodynamics of Materials (3.020), Materials Science and Engineering"
authors: ["Rafael Jaramillo"]
url: "https://ocw.mit.edu/courses/3-020-thermodynamics-of-materials-spring-2021/resources/mit3_020s21_lecture_12_1080p_v3_mp4/"
published: 2021
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [global]
game: [building-model, decision, hazard]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [video, lecture, dew-point, relative-humidity, saturation-vapor-pressure, clausius-clapeyron]
status: draft
---
# MIT 3.020 Lecture 12: Case Studies - Saturation Vapor Pressure

> **Source:** MIT OpenCourseWare · university lecture video (YouTube embed Csf5TGuEnPs) · [OCW lecture page](https://ocw.mit.edu/courses/3-020-thermodynamics-of-materials-spring-2021/resources/mit3_020s21_lecture_12_1080p_v3_mp4/) · course term Spring 2021 per the course URL; the page text read shows no day-level date · retrieved 2026-10-23
> **Evidence grade:** A2 — a university lecture on a physics definition that is standard, with an official MIT transcript. Read: the official OCW transcript PDF (26,086 characters, the whole lecture), which has no timestamps, so claims are located by their order in the lecture. Instructor name taken from the OCW page ("Prof. Rafael Jaramillo"). Not checked against the video audio.

## Why this matters
It defines relative humidity and dew point from vapour pressure and works a real day of weather data, which is the same arithmetic as the game's psychrometric check. The lecturer says the saturation-pressure model used is an empirical fit and breaks down from 0 to 100 C because the enthalpy of vaporisation is not constant.

## Key claims
- **Relative humidity.** Defined in the lecture as 100 times the water vapour pressure divided by the saturation vapour pressure.
- **Dew point.** The temperature at which water at its current vapour pressure would condense: take the current vapour pressure and find the temperature at which it equals the saturation vapour pressure.
- **Why dew forms.** Grass gets wet overnight without rain because the temperature falls below the dew point; as temperature drops the saturation vapour pressure drops and the two cross.
- **Relation of dew point to temperature.** When it is not raining the vapour pressure is below saturation, relative humidity is below 100 percent, and the dew point is lower than the air temperature. In rain the lecturer says humidity is 100 percent (DERIVED: air in rain is near saturation, not necessarily exactly at it).
- **Worked data.** He takes one day of Weather Underground data (time, temperature, dew point, humidity). Saturation vapour pressure comes from the temperature through the model derived earlier in the lecture; actual vapour pressure comes from plugging the dew point into the same model; relative humidity is the ratio of the two. In his example the dew point crept up through the day while the temperature rose, so the relative humidity fell by day and rose at night.
- **Model limits.** Asked about the fit, he says published water-vapour-pressure equations with extra terms are curve fits with little thermodynamics in them, and the first assumption to fail is a temperature-independent enthalpy of vaporisation, which is good in a narrow window but not from 0 to 100 C.
- **Units.** He plots in torr and notes 760 torr in an atmosphere.

## Durable principles
1. One number, the dew point, fixes the actual vapour pressure; relative humidity then follows from temperature alone.
2. Condensation on a surface starts when the surface temperature falls below the dew point of the air touching it.
3. A closed-form vapour-pressure curve is an approximation with a stated validity window.

## Key quotes (fair use, short)
> "It's the temperature at which water at its current vapor pressure would condense." — Jaramillo, 3.020 Lecture 12 transcript, defining dew point

## In the game
- **physics/psychrometrics: dew point check.** Grounds the definition used in the dew-point check (surface colder than dew point means condensation) and the RH-from-dew-point computation. It is a definition, not a table: it does not supply test vectors. The spec's SOURCE vectors still need ASHRAE or IAPWS tables.
- **Model limit (cross-check of M1):** the lecturer's simple fit is not the Hyland-Wexler form in the spec; the lecture only confirms that closed-form fits have limited ranges, which supports keeping the spec's tolerance statements.
- **hazard: cold surface (our design):** use the lesson in a tutorial: cold supply-air duct, window frame or slab edge shown with a dew-point margin the player reads off.

## Links
- Source: [OCW lecture page](https://ocw.mit.edu/courses/3-020-thermodynamics-of-materials-spring-2021/resources/mit3_020s21_lecture_12_1080p_v3_mp4/)
- Related: [[lstiburek-2nd-law-wufi-vapor-pressure]], [[mit-res-10-s95-video-5-2-natural-convection-indoor-air]]
