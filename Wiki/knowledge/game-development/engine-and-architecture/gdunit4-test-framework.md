---
title: "gdUnit4: Godot unit testing for GDScript and C#"
slug: gdunit4-test-framework
domain: game-development
subtopic: automated-testing
source_type: report
institution: "MikeSchulze (gdUnit4 project, GitHub)"
authors: ["MikeSchulze (gdUnit4 project, GitHub)"]
url: "https://github.com/MikeSchulze/gdUnit4"
published: undated
retrieved: 2026-10-22
evidence_grade: C3
jurisdiction: [AU, NZ]
game: [decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, testing, gdunit4, ci]
status: draft
---
# gdUnit4: Godot unit testing for GDScript and C#

> **Source:** MikeSchulze (gdUnit4 project, GitHub) · report · [MikeSchulze/gdUnit4 on GitHub](https://github.com/MikeSchulze/gdUnit4) · retrieved 2026-10-22
> **Evidence grade:** C3 — Project README read on the live page; maintainer statements about its own tool, with no independent test run here.

## Why this matters
A second test framework that also covers C#, with a CI command-line tool and a ready-made GitHub action.

## Key claims
- Tests can be written in GDScript and C#, with a separate C# API package and VSTest adapter.
- The compatibility table lists master (v7.0.0) as targeting Godot 4.7, 4.7.1 and 4.8.dev7; v6.2.x covers 4.5 to 4.7.1, so 4.7 projects can use either; older lines cover down to Godot 4.0 (v6.1.x 4.5 to 4.6.3, v6.0.x 4.5 to 4.5.2, v5.x 4.3 to 4.4.1).
- A command-line tool runs tests outside the editor for CI/CD pipelines.
- A public GitHub Marketplace action integrates it into a CI workflow.
- It produces HTML reports and exports JUnit XML.
- The licence is MIT; the README says nothing about headless mode or its limits.
- Jurisdiction note: an open-source project with no stated jurisdiction; nothing here depends on AU or NZ law.

## Durable principles
1. Choose the test framework with the language: GUT for GDScript only, gdUnit4 if C# is in play.
2. Whatever the choice, run it in CI on every change.

## In the game
- **CI test job (our design), build team year 1:** the gdUnit4 GitHub action runs the suite on each pull request and uploads the HTML and JUnit reports.
- **Release line (our design):** for Godot 4.7, pin the v6.2.x release line, which the table lists as covering 4.7 and 4.7.1.
- **Scene tests (our design):** a scenario scene loads headlessly and a test asserts that the expected hazards spawn.
- **Check before adopting (our design):** run a deliberately failing test to confirm the pipeline goes red (positive control).

## Links
- Source: [MikeSchulze/gdUnit4 on GitHub](https://github.com/MikeSchulze/gdUnit4)
- Related: [[knowledge/game-development/engine-and-architecture/gut-unit-test-framework]], [[knowledge/game-development/engine-and-architecture/godot-csharp-basics-and-limits]], [[knowledge/game-development/engine-and-architecture/godot-command-line-and-headless]]
