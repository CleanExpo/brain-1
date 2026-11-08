---
title: "The AI Systems of Left 4 Dead"
slug: booth-ai-systems-of-left-4-dead
domain: game-development
subtopic: ai-director
source_type: talk
institution: "Valve"
authors: ["Michael Booth"]
url: "https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, scenario, client-trait]
apprentice_year: 2
grounds: [restoration-world]
tags: [ai-director, left-4-dead, dynamic-pacing, intensity, valve]
status: draft
---
# The AI Systems of Left 4 Dead

> **Source:** Valve · talk (slides) · [The AI Systems of Left 4 Dead](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) · retrieved 2026-10-22
> **Evidence grade:** B2 — the developer's own slide deck from Valve's server; slides only, no speaker notes and no event name or date shown on the slides.

## Why this matters
The AI Director is the clearest published design for a game that watches the player and paces its own events. A training game can use the same loop to give a learner a quiet period after a hard job.

## Key claims
- Slide "Goals of Left 4 Dead AI": four goals are robust behaviour performances, competent human player proxies, promoting replayability and generating dramatic game pacing.
- Slide "Adaptive Dramatic Pacing": each Survivor has an intensity value that rises when injured (proportional to damage), incapacitated or pulled or pushed off a ledge, and when a nearby Infected dies (inversely proportional to distance).
- Intensity decays toward zero over time but does not decay while Infected are actively engaging the Survivor.
- The Director cycles Build Up (full threat until intensity crosses a peak threshold), Sustain Peak (full threat for 3-5 seconds after the peak), Peak Fade (minimal threat until intensity decays out of peak range) and Relax (minimal threat).
- Slide "Populating Mobs": mobs are created at randomised intervals of 90-180 seconds on Normal difficulty, and a Boomer vomit forces a mob spawn and resets the interval.
- The slides say pacing was inspired by observations of Counter-Strike, whose natural pacing is "spiky", with periods of quiet tension.
- Jurisdiction note: US game studio; no legal content.

## Durable principles
1. Model the player's strain as one number and let the pacing system read it.
2. Vary frequency of events (pacing), not only their amplitude.
3. Structured unpredictability: randomised inside designer-set bounds, so replays differ but stay fair.

## In the game
- **Learner load meter, build team year 2 (our design):** compute a stress value from mistakes, time pressure, open hazards and client anger; when it peaks, the director quiets new events (no new call-out) so the player can recover, matching Build Up, Peak Fade and Relax.
- **Not for assessments (our design):** switch the director off in assessed runs, where every candidate must face the same fixed events; use it only in practice and campaign modes.
- **Client emergencies (our design):** an after-hours call or a second leak is a "mob": timed with randomised gaps inside designer bounds, never during a Relax window.

## Links
- Source: [slides PDF](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)
- Related: [[colledanchise-behavior-trees]], [[park-generative-agents]]
