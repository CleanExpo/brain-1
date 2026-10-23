---
title: "Engineering physics / measurement and instrumentation: subfolder scope"
domain: engineering-physics
subtopic: measurement-and-instrumentation
status: draft
retrieved: 2026-10-23
---

# Engineering physics / measurement and instrumentation: subfolder scope

## Scope
What a moisture meter, hygrometer or thermal camera actually measures, what it cannot tell you, and how readings are combined to separate moisture within a material from condensation on its surface. Supports the game's equipment tools and the "reading versus truth" decisions. 7 notes, retrieved 2026-10-23, draft. Design ideas carry the label "our design".

## Notes
- Moisture meters: [[internachi-protimeter-moisture-meters-best-practices-wme]] (B3, vendor, partial read)
- Hygrometer physics: [[ti-precision-labs-physics-of-humidity-sensing]] (B3, vendor), [[remer-atsc240-capacitance-electrical-hygrometers]] (B2), [[remer-atsc240-mechanical-hygrometers-hair]] (B2)
- Thermal imaging: [[internachi-flir-itc-infrared-thermography-home-inspection]] (B3, vendor, partial read), [[iaqa-infrared-cameras-moisture-and-mold-inspections]] (B3), [[homeperformance-how-to-use-infrared-thermal-cameras-basics]] (B3)

## Canonical-source shortlist
1. [[ti-precision-labs-physics-of-humidity-sensing]] — the only note here with a worked calculation (a temperature error in a relative-humidity reading), though it is a vendor source and carries two statements we correct.
2. [[remer-atsc240-capacitance-electrical-hygrometers]] — university course on how a capacitive humidity sensor works.
3. [[internachi-protimeter-moisture-meters-best-practices-wme]] — the clearest statement that a pin reading outside wood is a wood-equivalent number.

## Findings that cross notes
- F1. A pin meter does not read moisture content in non-wood materials. The Protimeter webinar says it measures electrical resistance and reports a wood moisture equivalent (WME) for drywall and concrete, and that readings need a baseline for the building. The oven-test comparison in that talk is unverified and is not used.
- F2. Two vendor sources give the same surface-versus-within logic, by different methods: Protimeter says a full-scale pin reading with a low non-invasive reading points to surface condensation, and the FLIR ITC talk says evaporation cools a surface while condensation warms it. Neither was tested against measurements; both are vendors.
- F3. Humidity sensors have a temperature dependence that readings must be corrected for. The TI talk shows a thermostat in a 26 C case reading the same absolute humidity as a 25 C room, and our recomputation gives 47.6 percent room RH from a 45 percent sensor reading (see the note); the Remer lectures describe capacitive and hair elements as relative-humidity sensors, whose responses are not the same as dew point.
- F4. Thermography needs a temperature difference and the right conditions. The FLIR ITC talk gives a minimum difference of 10 C (18 F, our conversion agrees) and says roof moisture appears warm after the solar load is off; the IAQA talk and the HomePerformance talk give general camera use. Our caveat on the IAQA talk: sunlight is mostly visible and near-infrared light, while thermal cameras read long-wave infrared emitted by surfaces.
- F5. Five of the seven notes are vendor or practitioner sources (B3); the two Remer lectures (B2) are the only university sources. No independent accuracy or calibration data for any meter is in this folder.

## Open gaps
- No independent (non-vendor) source on moisture-meter accuracy, calibration or species correction; the Protimeter claims on calibration and bands are sales statements.
- No video on the oven-dry (gravimetric) method or on the calcium chloride or in-situ RH probe tests for concrete.
- No thermography standard walked through by a standards author (the standards named in the FLIR ITC talk were not opened).
- No source on data loggers, psychrometer or wet-bulb practice in the field.
- Not read: two vendor videos were skipped as pure promotion (Wagner NYU9nfK5C7A, Tramex v15lonebkXA) and one has no caption file (BuildingThermalGroup 194Oh9xAxxs).
- The second half of the Protimeter webinar (after about 26 minutes of 50:53) and the unread passages of the FLIR ITC webinar were not read.
