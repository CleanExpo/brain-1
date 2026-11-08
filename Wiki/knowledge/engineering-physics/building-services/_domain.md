---
title: "Engineering physics / building services: subfolder scope"
domain: engineering-physics
subtopic: building-services
status: draft
retrieved: 2026-10-23
---

# Engineering physics / building services: subfolder scope

## Scope
Ventilation, air change and indoor humidity targets (HVAC). Supports the game's ventilation and air-change model during drying and mould control. 5 notes, retrieved 2026-10-23, all drafts: ventilation (1), electrical safety after water damage (2) and plumbing basics (2). The CIBSE drainage webinar and an architecture-school drainage lecture were fetched but not read (see open gaps). Design ideas carry the label "our design".

## Notes
- Ventilation rates and dilution: [[bahnfleth-indoor-air-quality-how-much-ventilation]]
- Electrical equipment after flooding: [[iec-nema-replace-or-recondition-water-damaged-electrical-equipment]] (B2, partial read), [[electrical-code-academy-nema-evaluating-water-damaged-equipment]] (B3)
- Plumbing basics: [[black-spectacles-plumbing-diagrams-traps-and-vents]] (B3), [[mep-academy-how-your-house-plumbing-works]] (B3)
- See also: [[abcb-ncc-2022-webinar-condensation-management]] (Australian exhaust-fan rates)

## Canonical-source shortlist
1. [[bahnfleth-indoor-air-quality-how-much-ventilation]] — standards-literate summary of ASHRAE 62.1 and the dilution law.

## Findings that cross notes
- F1. The dilution rule in the Bahnfleth talk (each air change reduces concentration by 63 percent) matches 1 - e^-1 = 0.632, which we checked ourselves; it assumes a well-mixed space. The MIT room-air note supports well-mixed as a starting assumption only.
- F2. Bahnfleth's residential formula (0.03 CFM per square foot plus 7.5 CFM times bedrooms plus one) reproduces his roughly 75 CFM house example within our arithmetic (72 CFM). This is a US standard; the Australian figures are in the NCC webinar note.
- F3. Bahnfleth points to 30 to 60 percent RH as the ASHRAE range, with 40 better. This is a comfort and health range, not a drying target.

- F4. The two electrical notes agree on the rule: the default is replace, reconditioning needs the manufacturer's written advice and clean water, and the stricter of code and manufacturer governs. The cable case rests on one source: the consultant says that makers accept incidental drips on non-metallic sheathing if the cable ends stay dry, which is his statement, not the guide's; the IEC webinar was read only to about 34 minutes and does not reach the cable list. The NEMA guide itself was not read.
- F5. Both electrical notes tie the verdict to the water source (clean incidental, sprinkler, ground flood, salt, fire-fighting). That input is the one the game should carry; the item lists are US and secondhand.
- F6. The two plumbing notes are lay or exam-preparation sources. They agree on trap, vent and cleanout roles; the vent-condensation failure claim in the Black Spectacles note is unchecked and the MEP Academy figures (40 to 80 psi, 13 million wells) are unsourced.

## Open gaps
- Drainage design is not covered: the CIBSE SoPHE above-ground drainage webinar (uW-3tlzYcIc, 53,043 characters of captions) and the Vigor drainage lecture (sHFtucZID2E, 25,935 characters) were fetched by the Mac Mini but not read in this pass. No hot-water source was read.
- Electrical: the NEMA guide itself and the second half of the IEC webinar were not read; no Australian source (AS/NZS 3000, state regulator rules) on re-energising after flooding was found. The Ask the Lady Electrical Inspector podcast (hFCv0mmD7rM) was read and skipped: it retells the NEMA list secondhand and adds general home-safety tips.
- No lecture on air-mover or dehumidifier performance in restoration was retrieved.
- No Australian standard (AS 1668, AS/NZS 3000) video was found.
