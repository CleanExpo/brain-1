---
title: "GUT: Godot Unit Test"
slug: gut-unit-test-framework
domain: game-development
subtopic: automated-testing
source_type: report
institution: "bitwes (GUT project, GitHub)"
authors: ["bitwes (GUT project, GitHub)"]
url: "https://github.com/bitwes/Gut"
published: undated
retrieved: 2026-10-22
evidence_grade: C3
jurisdiction: [AU, NZ]
game: [decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, testing, gut, gdscript]
status: draft
---
# GUT: Godot Unit Test

> **Source:** bitwes (GUT project, GitHub) · report · [bitwes/Gut on GitHub](https://github.com/bitwes/Gut) · retrieved 2026-10-22
> **Evidence grade:** C3 — Project README read on the live page; maintainer statements about its own tool, with no independent test run here.

## Why this matters
Rules in the simulation (moisture, cost, grading) must be tested without a human clicking. GUT is the GDScript option.

## Key claims
- GUT (Godot Unit Test) is a unit testing tool for Godot with tests written in GDScript.
- GUT 9.x supports Godot 4.x, and the README version table maps 9.7.1 (godot_4_7 branch) to Godot 4.7.x and the Main Branch to 4.6.x; GUT 7.x supports Godot 3.x.
- The licence is MIT (addons/gut/LICENSE.md).
- The feature list includes a command line interface and export of results in standard JUnit XML.
- The README links CLI documentation but does not describe it; headless use and exit codes were not on the page.
- Jurisdiction note: an open-source project with no stated jurisdiction; nothing here depends on AU or NZ law.

## Durable principles
1. Pure rule functions are the easiest tests; keep scoring and simulation maths free of scene dependencies.
2. Read the JUnit report, not just the process exit code.

## In the game
- **Rule tests (our design), build team year 1:** every grading rule and every drying formula has a GUT test with a known right and wrong case, run in CI.
- **Version pin (our design):** the test addon version is pinned to the engine version (9.7.1 with 4.7.x per the README) and rechecked when the engine moves.
- **Evidence for RTO partners (our design):** JUnit output is archived per build as proof the assessment rules were tested.

## Links
- Source: [bitwes/Gut on GitHub](https://github.com/bitwes/Gut)
- Related: [[knowledge/game-development/engine-and-architecture/gdunit4-test-framework]], [[knowledge/game-development/engine-and-architecture/godot-command-line-and-headless]]
