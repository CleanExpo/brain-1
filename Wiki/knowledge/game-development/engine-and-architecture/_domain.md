---
title: "Engine and architecture domain"
slug: _domain
domain: game-development
status: draft
---
# Engine and architecture: scope and map

## Scope
Engine and architecture for a data-driven simulation game in Godot 4.7: scenes and nodes, Resources, GDScript versus C#, save and load, signals, threading, headless testing and CI export, web and desktop export limits, packs and mods, time steps and determinism, content versioning, telemetry privacy, and the engine's licence and foundation. Retrieved 2026-10-22. Engine pages are official Godot documentation (grade B2); test-framework pages are project READMEs (C3); privacy pages are regulators (A1/A2). Design ideas are labelled "our design". Apprentice year here means the year the build team meets the topic (our judgement).

## The 5 most useful findings
1. **Web build is a separate, smaller game.** Web export uses only the Compatibility renderer (no Forward+) and cannot export C# in Godot 4, so a browser demo means a GDScript-only, Compatibility-renderer variant ([[godot-export-for-web-limits]], [[godot-csharp-basics-and-limits]]).
2. **Resources are the content format, but the save format has no safety net.** Content as typed Resources (.tres in source, .res on export) is the native pattern, and loads are cached and shared. The save-game page gives no versioning, migration or tamper protection, so the game must add its own schema_version and signed or server-held certificates ([[godot-resources-data-containers]], [[godot-saving-games-persistence]]).
3. **Packs are the update and mod channel, and they are a security risk.** PCK/ZIP packs replace files by path, must load early, and Godot itself recommends signing patch packs with a key stored in the main pack. This is the route for monthly scenario and standards updates ([[godot-exporting-packs-patches-mods]], [[semantic-versioning-spec]]).
4. **Deterministic replay is a design choice, not a free feature.** Fixed 60 Hz physics steps exist, but the developers' account of lockstep (seeded RNG, no local-state inputs, per-step checksums) shows what to build for assessor-grade replays ([[godot-idle-and-physics-processing]], [[age-of-empires-lockstep-determinism]], [[fix-your-timestep-gaffer]]).
5. **CI is possible today with named hooks.** --headless, --export-release, --import and --check-only are documented; GUT 9.7.1 and gdUnit4 7.0.0 both list Godot 4.7 support. The docs give no general exit codes, so read test reports and add positive controls ([[godot-command-line-and-headless]], [[gut-unit-test-framework]], [[gdunit4-test-framework]]). Godot 4.7 (June 2026) is fully supported, and the MIT licence needs only the notice in credits ([[godot-release-policy-versions]], [[godot-mit-licence]]).

## Canonical-source shortlist
Resources, saving, threading, export, packs, processing: Godot docs notes above. Licence and governance: [[godot-mit-licence]], [[godot-foundation-governance]]. Architecture: [[godot-scene-organization-best-practices]], [[godot-signals-observer-pattern]], [[godot-why-not-ecs]]. Privacy: [[oaic-australian-privacy-principles]], [[nz-information-privacy-principles]].

## Map to the game
Content library becomes typed Resources in signed, versioned packs; the career save is a versioned JSON document; scenario runs use a fixed-step clock with seeded randomness and a stored command list for replay; signals write the assessment evidence log; CI exports and tests every change; telemetry is pseudonymous, opt-in and purged on a schedule. The CleanExpo247 hall reuses the same booth scenes, pack channel and privacy rules.

## Open gaps
- **Godot 4.7 specifics:** only the stable-branch docs were read; changes new in 4.7 (renderer, C#, web) were not checked. Look next: the 4.7 release notes on godotengine.org.
- **Cross-machine determinism:** no source read on bit-exact floating-point behaviour across Windows, macOS and Linux in Godot, or on RandomNumberGenerator seeding. Look next: Godot docs on RandomNumberGenerator, and the engine's physics determinism issue threads.
- **Test frameworks in CI:** GUT CLI, headless behaviour and exit codes, and gdUnit4 headless limits were not on the pages read. Look next: gut.readthedocs.io and the gdUnit4 docs site.
- **Content pipeline from knowledge base to game data:** no primary source found; the JSON-to-Resource conversion design is entirely ours. Look next: Godot docs on the JSON class and EditorImportPlugin, and published data-driven design postmortems.
- **Godot Foundation governance:** board, bylaws and decision process were not on the page read. Look next: the Godot Foundation's published statutes and the Godot governance page.
- **Privacy law scope:** which organisations the Privacy Act covers (small-business threshold), the NZ detail pages per principle (including overseas disclosure), the NZ page note about a principle 3A, and any children's online privacy code. Look next: oaic.gov.au Privacy Act pages and privacy.org.nz principle pages.
- **Multiplayer and server architecture for the hall:** WebSocket/WebRTC hosting, concurrency and cost for an always-on trade hall were not researched. Look next: Godot high-level multiplayer docs and a hosting provider's limits.
- **GDScript versus C# performance numbers:** only the docs' qualitative statements were read, and the static typing and scripting-languages pages were fetched but not kept as notes. Look next: Godot docs static typing page and published benchmarks.
- **Telemetry tooling:** no analytics product or self-hosted option was assessed. Look next: vendor docs and a data-processing agreement check.
- **CleanExpo247 market claims:** the note on show-organiser collapse (3/2025) is out of this folder's scope and was not verified here.
