---
title: "How RimWorld fleshes out the Dwarf Fortress formula"
slug: rimworld-storyteller-gamedeveloper-2016
domain: game-development
subtopic: strategy-sim-design
source_type: report
institution: "Game Developer (formerly Gamasutra)"
authors: ["Game Developer Staff"]
url: "https://gamedeveloper.com/design/how-i-rimworld-i-fleshes-out-the-i-dwarf-fortress-i-formula"
published: 2016-08-11
retrieved: 2026-10-22
evidence_grade: C3
jurisdiction: [AU, NZ]
game: [scenario, decision, client-trait]
apprentice_year: 3
grounds: [restoration-world]
tags: [rimworld, storyteller, event-generation, pacing, emergent-narrative]
status: draft
---
# How RimWorld fleshes out the Dwarf Fortress formula

> **Source:** Game Developer · report · [How RimWorld fleshes out the Dwarf Fortress formula](https://gamedeveloper.com/design/how-i-rimworld-i-fleshes-out-the-i-dwarf-fortress-i-formula) · retrieved 2026-10-22
> **Evidence grade:** C3 — Trade-press write-up of designer Tynan Sylvester's own account; reliable outlet but secondary to his GDC talk, which could not be opened (GDC Vault redirected to a maintenance page).

## Why this matters
RimWorld's storyteller is the clearest published model of a director that paces random events. A restoration sim needs the same thing for call-outs, claims and complications.

## Key claims
- The AI Storyteller is described as an algorithm that generates events from a categorised database, adding randomness and letting stories develop beside the player's actions.
- Incidents are designed to overlap: toxic fallout lasts days, fires burn slowly, raids can besiege a colony for days, so events combine (for example traders arriving during a siege).
- The Storyteller eases off when the colony's population drops.
- Sylvester wants losing to be a long dramatic arc rather than an abrupt end, and says "drama is good".
- His "Simulation Dream" idea is that a simulation should be simple enough for players to observe and understand.
- Characters are kept few enough to know individually; each has strengths, weaknesses, family bonds and personality traits that affect tasks.
- The game is meant to hurt but not destroy the colony: raiders steal or kidnap and leave rather than kill everyone.
- Presentation is abstract but shows enough to guide the player's imagination, in contrast to Dwarf Fortress.
- Jurisdiction note: non-AU trade press; no AU or NZ rule applies.

## Durable principles
1. Pace randomness: a director reads state and picks the next event, not a dice table.
2. Let events overlap; stories come from collisions.
3. Few, named characters produce attachment.
4. Failure should be a slope the player can see, not a cliff.

## In the game
- **Job director, years 2 to 4 (our design):** a storyteller picks the next complication (second leak found behind a wall, tenant dispute, insurer scope change) from a categorised list, easing off when cash or crew is low and ramping when the player is flush.
- **Overlap rule (our design):** two live jobs share a crew, so a storm event that creates five new call-outs while a commercial dry-out is mid-way forces real prioritisation, which is the Football-Manager-style squad decision.
- **Named staff (our design):** a small crew where each member has trade skills, traits and a life event (injury, family leave) that changes rostering.
- **Soft failure (our design):** a lost insurer panel place or failed audit dents reputation and cash but offers a recovery arc, with the debrief teaching what went wrong.
- **CleanExpo247 hall (our design):** a monthly meeting or awards night chosen by an event director from supplier and buyer activity, rather than a fixed calendar.

## Links
- Source: [How RimWorld fleshes out the Dwarf Fortress formula](https://gamedeveloper.com/design/how-i-rimworld-i-fleshes-out-the-i-dwarf-fortress-i-formula)
- Related: [[juul-open-and-closed-emergence-progression]], [[hunicke-chapman-dynamic-difficulty-adjustment]], [[frostpunk-gamepressure-moral-choices-2021]]
