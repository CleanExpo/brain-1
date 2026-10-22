---
title: "Strategy and simulation design domain"
slug: _domain
domain: game-development
status: draft
---
# Strategy and simulation design: scope and map

## Scope
How deep strategy and management sims are designed, read for Restoration World (a Football-Manager-style trainer for Professional Restorers and Property Managers in AU and NZ) and the CleanExpo247 Virtual Trade World. Covers Football Manager, Paradox grand strategy, Civilization, RimWorld, Two Point, Frostpunk and Kerbal Space Program, plus the design theory underneath: MDA, emergence versus progression, dynamic difficulty. Retrieved 2026-10-22. Design ideas are labelled "our design".

Source quality: three papers (B2) and ten trade-press, interview or talk-report pages (C2 to C4), including one talk report regraded to C2. The GDC Vault talks asked for (Meier 2012, Sylvester 2017, Paradox 2016) redirected to a maintenance page this session, so those are known only through press pages.

## The 5 most useful findings
1. **Name the feeling before the rule.** MDA splits a game into mechanics, the run-time dynamics they create, and the feelings the player gets. Every system card should say which of eight named feelings it serves ([[mda-framework-hunicke-leblanc-zubek]]).
2. **Teach with a serial spine, test in an open sandbox.** Juul's split between progression and emergence matches the founder's mix of certified stages and a self-designed pathway ([[juul-open-and-closed-emergence-progression]]).
3. **Football Manager's depth is observer data plus visible effects.** About 1,300 researchers supply roughly 300 fields per player, and each attribute changes behaviour in the engine. Hidden potential is randomised per save. Restoration World can copy this with named staff attributes and a practitioner panel ([[football-manager-espn-researcher-network-2025]], [[football-manager-match-engine-collyer-2009]]).
4. **A director paces events; scarcity makes choices real.** RimWorld's storyteller eases off when the colony is weak and overlaps events; Frostpunk scenarios start from a two-sentence concept, a limit, and a cheap prototype ([[rimworld-storyteller-gamedeveloper-2016]], [[frostpunk-solski-igc-2018-scenario-writing]]).
5. **Adaptive help has a trust cost.** Dynamic difficulty keeps players out of boredom and frustration, but moves control from designer to code; for assessed or certificate runs it must be off or disclosed ([[hunicke-chapman-dynamic-difficulty-adjustment]]).

## Canonical-source shortlist
- Theory: [[mda-framework-hunicke-leblanc-zubek]], [[juul-open-and-closed-emergence-progression]], [[hunicke-chapman-dynamic-difficulty-adjustment]].
- Decisions and fun: [[sid-meier-gdc-2008-who-is-having-the-fun]], [[sid-meier-gdc-2012-interesting-decisions]].
- Management and grand strategy: [[football-manager-espn-researcher-network-2025]], [[football-manager-match-engine-collyer-2009]], [[paradox-andersson-design-philosophy-2013]], [[two-point-studios-ten-years-shacknews-2026]].
- Narrative and moral choice: [[rimworld-storyteller-gamedeveloper-2016]], [[frostpunk-solski-igc-2018-scenario-writing]], [[frostpunk-gamepressure-moral-choices-2021]].
- Learning by play: [[kerbal-space-program-gameinformer-2013]].

## Map to the game
Restoration World: system cards (MDA), job director (storyteller), staff attributes and hidden potential (Football Manager), scenario template (Frostpunk), adaptive tutor with assessed-run lockout (DDA), module packs (Paradox, Two Point). CleanExpo247: featured-slot rotation against snowball, scarce meeting slots as decisions, per-hall mechanics, researched supplier profiles with a sourced tier.

## Open gaps
- **GDC Vault talks:** Sid Meier 2012 (interesting decisions), Tynan Sylvester 2017 (RimWorld design methods), Paradox 2016 (business and design) were not readable; GDC Vault pages redirected to gdconf.com maintenance. Look next: retry the Vault later, the GDC YouTube channel, session slides.
- **Football Manager attribute masking and scouting error:** not described on any page opened; only forum posts surfaced in search, which are user experience and not used. Look next: Sports Interactive official FM guides, Miles Jacobson interviews, a FourFourTwo scouting feature (page body did not load).
- **FM data team primary source:** the researcher handbook and calibration method; only the ESPN interview was read.
- **Factorio:** only Friday Facts #365 (future plans, packaging) was read and has no design content. Look next: Wube design posts on pollution, enemies, and the rocket goal.
- **Kerbal Space Program as a teacher:** no developer source on learning outcomes was read; the PC Gamer interview on failure did not load. Look next: Squad or Intercept Games talks, peer-reviewed studies of KSP in teaching.
- **Civilization depth:** the 2017 Meier and Shelley postmortem was not readable.
- **Simulation depth versus readability, difficulty curves in management sims:** only the Hamlet paper (shooter) and two interviews. Look next: peer-reviewed management-sim studies, Two Point developer postmortem.
- **Serious-game evidence:** whether any strategy sim has produced recognised training credit was not examined here; see training-recognition.
- **Hamlet paper date and venue:** not shown on the PDF; confirm against the proceedings.
- **Paradox:** the seven-point aim is from one 2013 interview; later Paradox dev diaries were not read.
