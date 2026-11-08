---
title: "Godot Engine documentation: Exporting for the Web"
slug: godot-web-export-docs
domain: trade-events
subtopic: browser-3d
source_type: guidance
institution: "Godot Engine (official documentation, stable branch, 4.7)"
authors: ["Godot Engine contributors"]
url: "https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [equipment, building-model, decision]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, web-export, webgl2, compatibility-renderer, forward-plus, cleanexpo247]
status: draft
---
# Godot Engine documentation: Exporting for the Web

> **Source:** Godot Engine · guidance (official docs) · [Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html) · retrieved 2026-10-22
> **Evidence grade:** A2 — Official engine documentation for the version in use; it is current for the stable branch on the retrieval date and has no page date.

## Why this matters
Restoration World uses the Forward+ renderer. This page says that renderer cannot run in a browser, which decides how the CleanExpo247 hall can share code and art with the game.

## Key claims
- Browsers need WebAssembly and WebGL 2.0. The page says Godot 4 can only target WebGL 2.0, using the Compatibility rendering method.
- Forward+ and Mobile renderers are not supported on the web, and WebGPU is not yet supported (stable docs, retrieval date).
- Since Godot 4.3, single-threaded export is the default; threaded export needs SharedArrayBuffer and the headers Cross-Origin-Opener-Policy same-origin and Cross-Origin-Embedder-Policy require-corp, or a service worker workaround.
- C# projects using Godot 4 cannot currently be exported to the web.
- Audio: from 4.3 the default is Web Audio sample playback; audio effects, reverb, doppler and procedural audio are not supported in that mode, and autoplay needs a user click first.
- Microphone access, the clipboard API and gamepad detection need HTTPS.
- Networking is limited to HTTP requests, WebSocket client and WebRTC; browsers pause background tabs, which can disconnect networked games.
- Safari has WebGL 2.0 issues that other browsers do not, so Chromium browsers or Firefox are recommended; serve .wasm with compression (gzip about a quarter of size).
- Jurisdiction note: engine documentation, not tied to a country.

## Durable principles
1. The browser build is a second target with a lower graphics tier, not a copy of the desktop build.
2. Plan for a cold start: file size, compression and a click to start audio.
3. Voice in a booth needs HTTPS and permission prompts.

## In the game
- **Two-renderer pipeline (our design):** the hall keeps assets to Compatibility-safe materials and lights, while the main Restoration World client stays on Forward+. A shared asset library with a "web safe" tag. Build team, year 1 of the build.
- **Booth rules (our design):** no C# in hall code, GDScript only; voice chat needs WebRTC and an explicit permission step.
- **Fallback decision (our design):** if a visitor's browser fails WebGL 2.0, the hall shows a 2D floor plan and booth pages instead of a blank screen.

## Links
- Source: [Godot docs, Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)
- Related: [[mdn-webgpu-api]], [[w3c-wcag-22]], [[mozilla-hubs-shutdown-2024]]
