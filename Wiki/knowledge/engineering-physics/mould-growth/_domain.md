---
title: "Engineering physics / mould growth: subfolder scope"
domain: engineering-physics
subtopic: mould-growth
status: draft
retrieved: 2026-10-23
---

# Engineering physics / mould growth: subfolder scope

## Scope
Humidity, surface temperature and the conditions for mould growth in occupied buildings. Supports the game's mould-risk state and the diagnosis choices a player makes between "too cold", "too humid" and "water entry". 1 note, retrieved 2026-10-23, draft. Design ideas carry the label "our design".

## Notes
- Surface RH and condensation: [[coleman-atmospheric-moisture-condensation-mould-part-5-relative-humidity]]
- See also (other subfolders): [[bac-talks-hygrothermal-modeling-building-enclosure-design]] (simulated mould index), [[abcb-ncc-2022-webinar-condensation-management]] (NCC mould-index target), [[tudelft-pbfd1x-temperature-and-humidity-facade-moisture]] (80 percent surface RH criterion)

## Canonical-source shortlist
1. [[coleman-atmospheric-moisture-condensation-mould-part-5-relative-humidity]] — the only video read here that walks a diagnosis from measurements.

## Findings that cross notes
- F1. Two sources share the roughly 80 percent surface-humidity criterion: Coleman says mould can grow on moisture-sensitive materials above 80 percent RH, and TU Delft says that at a constant humidity of 80 mould growth happens (the subtitle track reads "80 degree"; percent is our reading, CAPTION-UNCERTAIN). The match is between a practitioner and a university course, not a standard. The NCC route is a separate criterion: the ABCB webinar does not use a single RH threshold but a mould index of 3 or less (AIRAH DA07). A third, vendor statement, in [[cold-air-rentals-humidity-mold-lgr-vs-desiccant]], says mould grows at 60 percent RH without a source; it agrees with neither route.
- F2. Coleman's cupboard case separates cause: after converting to a common 20 C, cupboard and kitchen vapour pressures were similar, so the cause was a cold surface, not an extra water source. This is a single case from one practitioner (grade C2).
- F3. The BCIT talk says the key parameter is how long and how much the wet period lasts (see the envelope subfolder); Coleman advises monitoring for a minimum of two weeks, preferably four or longer. Both point to time-integrated data, but neither gives a growth-time model.

## Open gaps
- No video was found on the VTT mould model itself or on the mould-index scale definition (0 to 6) from its authors. The index is only seen through the BAC simulation and the NCC webinar.
- No mycology source (spore germination time, species by water activity) was read.
- No video on remediation outcomes or clearance testing was read.
- The country of the Coleman video is not stated in the page; applicability to Australian houses is untested.
