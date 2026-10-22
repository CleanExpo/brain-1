---
title: "Godot docs: Release policy"
slug: godot-release-policy-versions
domain: game-development
subtopic: versioning-and-support
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/about/release_policy.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, versions, support, upgrade]
status: draft
---
# Godot docs: Release policy

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Release policy](https://docs.godotengine.org/en/stable/about/release_policy.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
A multi-year game must plan its engine upgrades; this page says which versions get fixes and what an upgrade may break.

## Key claims
- Godot loosely follows semantic versioning with major.minor.patch, and each stable branch is a major.minor combination.
- A stable branch is supported at least until the next stable branch is released and has received its first patch update.
- Patch updates are backwards compatible; minor updates can include breaking changes in specific areas, though the vast majority of projects should not need significant porting work.
- The support table lists 4.7 as released June 2026 and 4.6 (January 2026), both marked "Receives fixes for bugs and security issues", and 4.5 (September 2025) marked "security and platform support issues only". The labels full, partial and end of life come from the page legend (Full / Partial / No support).
- Godot 4.4 and older 4.x versions are listed as "No longer supported" (end of life in the legend).
- Godot 4.8 (master) is the development version with an estimated Q4 2026 release, and pre-release versions are not intended for production.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Pin the engine to a stable minor and move on a schedule, not on release day.
2. Read the minor-version notes before each upgrade because breaking changes are allowed there.

## In the game
- **Engine pin (our design), build team year 1:** the project stays on 4.7.x, which this page lists as fully supported, and reviews 4.8 after its stable release.
- **Upgrade drill (our design):** each minor upgrade is a branch, with the test suite and a replay of saved scenarios proving nothing changed.
- **Add-on matrix (our design):** GUT and gdUnit4 versions are checked against the engine version at each move.

## Links
- Source: [Release policy](https://docs.godotengine.org/en/stable/about/release_policy.html)
- Related: [[knowledge/game-development/engine-and-architecture/gut-unit-test-framework]], [[knowledge/game-development/engine-and-architecture/gdunit4-test-framework]], [[knowledge/game-development/engine-and-architecture/semantic-versioning-spec]]
