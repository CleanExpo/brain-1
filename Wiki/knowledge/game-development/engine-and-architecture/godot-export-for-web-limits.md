---
title: "Godot docs: Exporting for the Web"
slug: godot-export-for-web-limits
domain: game-development
subtopic: export-targets
source_type: guidance
institution: "Godot Engine documentation (godotengine.org)"
authors: ["Godot Engine documentation (godotengine.org)"]
url: "https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [decision, building-model]
apprentice_year: 1
grounds: [restoration-world, restoreassist, carsi]
tags: [godot, web-export, compatibility-renderer, wasm]
status: draft
---
# Godot docs: Exporting for the Web

> **Source:** Godot Engine documentation (godotengine.org) · guidance · [Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html) · retrieved 2026-10-22
> **Evidence grade:** B2 — Maintainer-written official documentation read on the live page; a vendor source for the engine's own behaviour, not independently tested here.

## Why this matters
A browser build would let a trainee start with no install, and it fits a trade-hall site. The limits here decide whether the current renderer and language allow it.

## Key claims
- Only the Compatibility renderer works on the web; Forward+ and Mobile are not supported and WebGPU is not supported yet; Godot 4 targets WebGL 2.0 only (section WebGL 2.0).
- C# projects in Godot 4 cannot be exported to the web (section C#).
- Single-threaded export is the default since Godot 4.3 and the docs call it the preferred way; threaded export uses SharedArrayBuffer and needs the headers Cross-Origin-Opener-Policy same-origin and Cross-Origin-Embedder-Policy require-corp (sections Threads and Cross-origin isolation).
- GDExtensions need Extension Support enabled, a web-specific build, and the same cross-origin headers.
- user:// persistence needs IndexedDB cookies allowed, and private browsing prevents persistence (section Other browser limits).
- Low-level networking is not available; HTTP client, HTTP requests, WebSocket (client) and WebRTC are supported.
- The .wasm and .pck files are large; the .wasm compresses to about a quarter of its size with gzip and should be served as application/wasm (section File size and delivery).
- When the tab is inactive the browser pauses the project, so _process and _physics_process stop.
- Audio default playback since 4.3 is Sample, which lacks effects, reverb and procedural audio; audio usually needs a user click first.
- Jurisdiction note: Godot is developed outside AU and NZ; the engine behaviour described here does not vary by jurisdiction.

## Durable principles
1. The project renders with Forward+ on desktop, so a web build needs a Compatibility-renderer variant and a visual check for lost effects.
2. A web build must be GDScript only; keep any C# out of the shared game logic if the web is a target.
3. Web saves are fragile (private mode, cookie settings), so the certificate record should live on a server.

## In the game
- **Web demo track (our design), build team year 1:** a Compatibility-renderer web build of one scenario for sharing, with desktop Forward+ as the full game.
- **Language decision:** staying with GDScript keeps the web path open; choosing C# closes it for Godot 4 as the page currently states.
- **CleanExpo247 hall (our design):** a hall viewer on the web needs only HTTP, WebSocket or WebRTC for live features, since raw sockets are not available.

## Links
- Source: [Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)
- Related: [[knowledge/game-development/engine-and-architecture/godot-csharp-basics-and-limits]], [[knowledge/game-development/engine-and-architecture/godot-command-line-and-headless]]
