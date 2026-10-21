---
title: "Godot docs: C# basics"
slug: godot-csharp-basics-and-limits
domain: game-development
subtopic: language-choice
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/scripting/c_sharp/c_sharp_basics.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, csharp, gdscript, dotnet]
status: draft
---
# Godot docs: C# basics

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [C# basics](https://docs.godotengine.org/en/stable/tutorials/scripting/c_sharp/c_sharp_basics.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
GDScript or C# is a one-way door for staffing, tooling and export targets. This page lists what C# costs in Godot 4.

## Key claims
- Using C# needs both the .NET SDK and the .NET-enabled Godot build; Godot 4.5 requires .NET 8 or later, and Android export needs .NET 9 or later (section Prerequisites). The page names Godot 4.5; the .NET minimum for 4.7 was not read.
- Web export is not possible for C# projects in Godot 4; Android and iOS are supported since 4.2 but experimental; Windows, Linux and macOS desktop export is supported (section Platform export limits).
- The built-in script editor has minimal C# support, so an external IDE is recommended (Visual Studio 2022, VS Code, Rider and others listed).
- The class name must match the .cs file name, and assemblies must be rebuilt to see new exported variables or signals in the editor (section Differences from GDScript).
- Hot-reloading does not preserve state except for exported variables (section Known gotchas).
- Modifying a struct property such as Position.X directly fails with error CS1612; copy, change and reassign (section Common pitfalls).
- Properties of Godot object types cross a native interop boundary, so cache values in locals when reading them repeatedly (section Performance).
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Choose one logic language per layer and write the reason down; the web limit is the deciding fact for browser delivery.
2. Keep simulation rules in plain data-and-functions code so they could move languages later (our design).

## In the game
- **Language decision record (our design), build team year 1:** GDScript for gameplay and content tools; C# only if a library justifies losing the web build.
- **Test tooling (from the gdUnit4 and GUT notes):** gdUnit4 supports C# tests and GUT is GDScript only, so the language choice also chooses the test framework (see the two framework notes).
- **Contributor onboarding (our reading):** a C# toolchain adds an SDK install to every contributor machine.

## Links
- Source: [C# basics](https://docs.godotengine.org/en/stable/tutorials/scripting/c_sharp/c_sharp_basics.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-export-for-web-limits]], [[knowledge/game-development/engine-and-architecture/gdunit4-test-framework]], [[knowledge/game-development/engine-and-architecture/gut-unit-test-framework]]
