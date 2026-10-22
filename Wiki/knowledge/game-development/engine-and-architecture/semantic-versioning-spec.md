---
title: "Semantic Versioning 2.0.0"
slug: semantic-versioning-spec
domain: game-development
subtopic: content-versioning
source_type: guidance
institution: "semver.org (Semantic Versioning specification)"
authors: ["semver.org (Semantic Versioning specification)"]
url: "https://semver.org/"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, business-rule]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [semver, versioning, content-pipeline]
status: draft
---
# Semantic Versioning 2.0.0

> **Source:** semver.org (Semantic Versioning specification) · guidance · [Semantic Versioning 2.0.0](https://semver.org/) · retrieved 2026-10-22
> **Evidence grade:** B2 — The specification text read on the live page; a widely used convention, not a legal or regulated standard.

## Why this matters
Content packs, save files and the knowledge base need a version rule that players, partners and tests can all read.

## Key claims
- MAJOR is raised for incompatible API changes, MINOR for backward-compatible functionality, and PATCH for backward-compatible bug fixes.
- A version has the form X.Y.Z of non-negative integers without leading zeroes (spec item 2).
- Once a version is released its contents must not be modified; changes need a new version (spec item 3).
- Major version zero is for initial development and anything may change at any time (spec item 4).
- Version 1.0.0 defines the public API (spec item 5).
- Pre-release versions have lower precedence than the normal version, and build metadata is ignored for precedence (spec items 9 and 10).
- Software using it must declare a public API (spec item 1).
- Jurisdiction note: an international convention with no legal force in AU or NZ on its own.

## Durable principles
1. Declare what counts as the public interface of a content pack before you version it.
2. Never edit a released pack; publish a new version.

## In the game
- **Content pack versions (our design), build team year 2:** a pack's schema is its public interface; a renamed field is a MAJOR change, a new scenario is MINOR, a typo fix is PATCH.
- **Save compatibility (our design):** the career save records the pack versions it was made with and the loader refuses a MAJOR it does not know.
- **Standards updates:** when a standard revision changes a rule, the pack version records which edition it follows (our design).

## Links
- Source: [Semantic Versioning 2.0.0](https://semver.org/)
- Related: [[knowledge/game-development/engine-and-architecture/godot-saving-games-persistence]], [[knowledge/game-development/engine-and-architecture/godot-exporting-packs-patches-mods]], [[knowledge/game-development/engine-and-architecture/godot-release-policy-versions]]
