---
title: "Godot docs: Exporting packs, patches and mods"
slug: godot-exporting-packs-patches-mods
domain: game-development
subtopic: content-updates-and-mods
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/export/exporting_pcks.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [business-rule, decision]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, mods, pck, dlc, signing]
status: draft
---
# Godot docs: Exporting packs, patches and mods

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Exporting packs, patches, and mods](https://docs.godotengine.org/en/stable/tutorials/export/exporting_pcks.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
Content packs are how new scenarios, hazards and hall booths can reach players after launch, and how outside bodies or modders could add training content.

## Key claims
- Godot uses resource packs, PCK or ZIP, for downloadable content, patches and mods (section Use Cases).
- ProjectSettings.load_resource_pack() loads a pack and returns a success value; by default a pack file sharing a path with an existing project file replaces it, and later packs can fix earlier ones (section Loading Packs at Runtime).
- Packs should be loaded early, in an autoload _init(), because scenes already preloaded will not reflect a late-loaded pack (section Troubleshooting).
- Loading packs automatically by location or name carries three named risks: a downloaded mod with malicious code, a malicious program replacing the PCK, and a compromised launcher distributing bad patches (section Security Warnings).
- The suggested mitigation is a public key stored in the main PCK with patch PCKs signed by the private key using the Crypto class.
- In C#, Assembly.LoadFile must be called before loading the pack (section Loading Packs at Runtime).
- Patch PCKs are exported with Export as Patch against Base Packs; delta patches require identical base packs loaded in the same order (sections Generating Patch PCKs and Delta Encoding).
- Godot has no built-in protection against copying a paid PCK; DRM is the developer's responsibility (section Copyright Concerns).
- For modders, the page suggests a documented API or a separate tools-enabled GUI exporter kept apart from the shipped game for security.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. Treat every outside pack as untrusted code: verify a signature before loading.
2. Version packs and base packs together, since patches depend on exact base files.
3. Load packs once at start-up before any scene is preloaded.

## In the game
- **Scenario pack channel (our design), build team year 2:** monthly scenario and standards-update packs signed by the studio, loaded in an autoload before the menu.
- **Industry-body content (our design):** a training body could publish a signed pack of scenarios, which the game labels with its publisher and version.
- **Safety rule (our design):** unsigned packs never load, because a pack can carry scripts.

## Links
- Source: [Exporting packs, patches, and mods](https://docs.godotengine.org/en/stable/tutorials/export/exporting_pcks.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-resources-data-containers]], [[knowledge/game-development/engine-and-architecture/semantic-versioning-spec]], [[knowledge/game-development/engine-and-architecture/godot-exporting-projects-presets]]
