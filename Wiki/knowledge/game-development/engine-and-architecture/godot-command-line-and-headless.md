---
title: "Godot docs: Command line tutorial"
slug: godot-command-line-and-headless
domain: game-development
subtopic: ci-and-headless
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, headless, ci, export]
status: draft
---
# Godot docs: Command line tutorial

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Command line tutorial](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
Automated builds and tests run without a window. These flags are the hooks for a CI job that exports the game and runs checks on every change.

## Key claims
- --headless enables headless mode, useful for servers and with --script (section Run options).
- --quit exits after the first iteration and --quit-after n exits after n iterations.
- --fixed-fps forces a fixed frame rate and disables real-time synchronization; --write-movie writes the run to a movie file (section Run options).
- --script runs a .gd script and --check-only with it only parses for errors and quits (section Standalone tools).
- --export-release and --export-debug take a preset name and output path; --export-pack exports only the game pack, as PCK or ZIP by extension.
- --import opens the editor, waits for resources to import, then quits.
- Unknown command-line arguments have no effect, and relative export paths resolve against the folder holding project.godot, not the working directory (section Gotchas).
- The page documents no general exit codes; a non-zero code is stated only for --validate-extension-api.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. A CI job should import first, then export, then run tests, and should read test reports rather than trust the engine exit code (our reading of the undocumented exit codes).
2. A typo in a flag is silently ignored, so a pipeline needs a positive control that proves each step ran.

## In the game
- **CI export job (our design), build team year 1:** import, export the release preset to an artifact, and fail the build if the output file is missing.
- **Deterministic replay (our design):** --fixed-fps with --write-movie records a scenario run for the showcase page and for reviewing frames.
- **Content lint (our design):** a --script --check-only step catches GDScript parse errors in content scripts before merge.

## Links
- Source: [Command line tutorial](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-exporting-projects-presets]], [[knowledge/game-development/engine-and-architecture/gut-unit-test-framework]], [[knowledge/game-development/engine-and-architecture/gdunit4-test-framework]]
