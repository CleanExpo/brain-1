---
title: "Game development: domain scope"
domain: game-development
status: draft
retrieved: 2026-10-22
---

# Game development: domain scope

## Scope
How to design, build, assess, release and sell Restoration World: a Godot 4.7 strategy and simulation game that trains Professional Restorers and Property Managers in Australia and New Zealand. The same research also serves the CleanExpo247 virtual trade hall where it shares an engine or a design problem. 141 notes in 8 subfolders, retrieved 2026-10-22. Every subfolder was written, fact-checked against its sources by a separate agent, and fixed. Design ideas carry the label "our design".

## Subfolders
- `strategy-sim-design/` (13 notes): Football Manager, Paradox, Civilization, RimWorld, Frostpunk; MDA, emergence versus progression, dynamic difficulty.
- `progression-and-rewards/` (14): motivation, reward schedules, gamification evidence, loot box rules, digital credentials.
- `serious-games-assessment/` (16): evidence-centred design, stealth assessment, what an RTO or certifier could accept as evidence from a game.
- `graphics-and-art/` (22): rendering, lighting, damage effects, performance budgets, asset licences, colour accessibility.
- `engine-and-architecture/` (22): Godot scenes and Resources, save and load, packs and mods, determinism, headless tests and CI, web export limits.
- `ux-accessibility/` (18): onboarding for complex games, accessibility guideline sets, WCAG 2.2, adult and trade learners.
- `production-and-business/` (19): funding and tax offsets, consumer law, refunds, privacy, distribution, pricing.
- `ai-and-procedural/` (17): procedural houses, generation evaluation, AI directors, language-model characters.

## Findings that cross subfolders
- The Forward+ renderer does not run in a browser, so any web build is a separate, smaller client (engine-and-architecture, virtual-trade-platforms, production-and-business).
- Adaptive help, AI directors and generated content suit practice runs; assessed or certificate runs need them off or disclosed (strategy-sim-design, ai-and-procedural, serious-games-assessment).
- Keep chance and money apart: no paid random rewards (progression-and-rewards, production-and-business).
- Evidence strength must match the stakes before a game result counts toward a qualification (serious-games-assessment, see also `training-recognition/`).

## Open gaps
Each subfolder's `_domain.md` lists its own gaps. The gaps that cut across the folder:
- GDC Vault talks (Meier 2012, Sylvester 2017, Paradox 2016) redirected to a maintenance page; known only through press reports.
- No primary Sports Interactive source on Football Manager attribute masking or the researcher calibration method.
- Whether any strategy sim has produced recognised training credit was not examined (strategy-sim-design).
- Headless test frameworks for CI (GUT CLI exit codes, gdUnit4 headless limits) were not on the pages read (engine-and-architecture).
- xAPI's communication part, profiles and cmi5 were not read (serious-games-assessment).
