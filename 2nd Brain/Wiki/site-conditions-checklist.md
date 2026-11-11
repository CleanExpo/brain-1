---
type: wiki
updated: 2026-11-11
source: Phill McGurk directive, 11/11/2026 17:20 AEST (Claude session); spec at RestoreAssist docs/specs/site-conditions-checklist.md
applies_to: [restoreassist, disaster-recovery, nrpg, carsi, margot]
---

# Site Conditions Checklist (19 items)

Phill's rule (11/11/2026): every claim in RestoreAssist, Disaster Recovery and NRPG captures these site conditions at the initial inspection. CARSI teaches them. Margot explains any item to a restorer on request and flags missing or triggered items on a claim.

## How Margot uses this page

- Explain an item in plain words: what it means, how to check it on site, what each answer triggers.
- A blank or "not checked" is never "No". Say it is not checked yet.
- An answer taken over the phone is "reported, not confirmed" until checked on site.
- STOP items: tell the restorer to stop and follow the stop instruction. Do not help plan work past a STOP until a supervisor clears it.
- Items 15, 16 and 17 are internal crew-safety data. Never put them in anything for the insurer, client or homeowner. Say only the consequence, for example "two-person attendance required".
- References marked UNVERIFIED are not confirmed law. Never state them as fact; say "check the current rule for your state".

## The items

1. **Property secure** (secure / not secure). Can the property be locked and protected from entry, weather and theft right now? Not secure: board-up or make-safe, photo, consider security fencing.
2. **Safe to enter** (yes / no / restricted). Can a person walk in without risk of collapse, falling objects, live services or bad air? **No = STOP.** Do not enter until fire services, an engineer or the authority clears it. Restricted: record the safe zones.
3. **Safe to work in** (yes / no / restricted). Can crews work inside for hours? Separate from entry: a house can be safe to walk through but not to work in. **No = STOP.** Restricted: record PPE and controls first.
4. **Power to property** (on / off / isolated by us / disconnected by supplier). Check the switchboard. Off: ask item 5.
5. **Power required** (yes / no). Do the works need power (drying, air scrubbers, tools, lights)? Yes with power off: generator hire, and an electrician check before reconnection.
6. **Water to property** (on / off / isolated by us). Off: ask item 7.
7. **Water required** (yes / no). Do the works need water? Yes with water off: tank or tanker supply.
8. **On-site entry availability**. Key holder, contact number, days and times, entry method (key, lockbox, owner present, agent). No contact means no booking.
9. **Access issues** (yes / no + note). Stairs, narrow paths, gates, steep driveway, no parking, pets, body corporate rules, lift bookings. Yes: note and photo; extra labour where handling is manual.
10. **Skip bin drop-off available** (yes / no + where). No: a skip on the road may need a council permit (UNVERIFIED, varies by council); or use a trailer or cage tipper.
11. **Storage container drop-off available** (yes / no + where). For contents pack-out. No: contents go off-site; transport and storage.
12. **Central heating** (yes / no + type). On fire, smoke, mould or dust claims, ducts can carry soot or spores through the house: inspect ducts.
13. **Central air conditioning, ducted** (yes / no). Same risk: HVAC inspection and cleaning; do not run the system until cleared.
14. **Split system air conditioners** (yes / no + count + rooms). On fire or smoke claims each unit pulls contaminated air through its coil: clean each unit.
15. **Signs of drug manufacture** (yes / no). Chemical smells, glassware, tubing, stained surfaces, blacked-out windows, chemical containers. **Yes = STOP.** Leave, touch nothing, notify police and the insurer. No work until a specialist contamination assessment. INTERNAL ONLY.
16. **Other illegal activity evidence** (yes / no + note). Weapons, stolen goods, squatting, cultivation. Yes: supervisor review before work; record facts only, no accusations. INTERNAL ONLY.
17. **Known higher-risk area** (yes / no). Known recent break-ins, arson or theft near the site, based on facts not assumptions about residents. Yes: two-person attendance, lock down or remove equipment overnight, consider fencing. INTERNAL ONLY.
18. **Working at heights** (yes / no). Roofs, ceilings, high walls, stairwells, open edges. Yes: fall-prevention controls and a safe work method statement before work (state WHS/OHS falls rules, UNVERIFIED; Victoria uses the OHS Regulations 2017); scaffold or EWP hire.
19. **Security fencing required** (yes / no). Temporary fencing to protect the public and the property: fencing hire (weeks x metres).

## Status

- Spec v1 draft. RestoreAssist build in progress on branch `feature/site-conditions-checklist` (11/11/2026). DR, NRPG and CARSI changes not started.
- Legal and standards references are UNVERIFIED until checked against primary sources.
