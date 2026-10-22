---
title: "Exporting for the Web (Godot stable documentation)"
slug: godot-exporting-for-the-web
domain: game-development
subtopic: platforms
source_type: guidance
institution: "Godot Engine"
authors: ["Godot Engine contributors"]
url: "https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html"
published: undated
retrieved: 2026-10-22
evidence_grade: B1
jurisdiction: [AU, NZ]
game: [equipment, business-rule, decision]
apprentice_year: 1
grounds: [restoration-world]
tags: [godot, web-export, webgl2, compatibility-renderer, lms-delivery, itch-io]
status: draft
---
# Exporting for the Web (Godot stable documentation)

> **Source:** Godot Engine · official engine documentation · [Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html) · retrieved 2026-10-22
> **Evidence grade:** B1 — the engine maintainers' own page, the page is the Godot stable documentation (its navigation shows the 4.6 to 4.7 upgrade guide, so stable was 4.7 on 2026-10-22). Not independently tested against the project in this session.

## Why this matters
Restoration World's client uses the Forward+ renderer. Putting it inside a browser or an LMS needs a different renderer, so the web edition is a separate build with its own art and scope limits.

## Key claims
- Web export needs a browser with WebAssembly and WebGL 2.0.
- Godot 4 can only target WebGL 2.0, using the Compatibility rendering method. Forward+ and Mobile are not supported on the web, and Godot does not support WebGPU, which those methods would need.
- Godot 4 projects written in C# currently cannot be exported to the web.
- Since Godot 4.3 a single-threaded web export exists and is now the default. It cannot use threads and is slower, but it needs less server setup and is more compatible with itch.io, Poki and CrazyGames.
- Multi-threaded export needs SharedArrayBuffer, specific server headers and cross-origin isolation, which the page says means no ads or third-party integrations on the hosting site.
- Safari has several WebGL 2.0 issues that other browsers do not, so the page recommends a Chromium-based browser or Firefox where possible.
- Saved data in `user://` persists only if the user allows cookies (IndexedDB); a game inside an iframe also needs third-party cookies, and private browsing blocks persistence.
- The browser pauses the project when its tab is inactive, which can disconnect networked games. Full screen, mouse capture and audio autoplay must be started by a user input event, and many features need an HTTPS page.
- Jurisdiction note: Godot is an international open-source project; the page makes no claims about Australian or New Zealand law.

## Durable principles
1. A web build is a different product class with a different renderer and a lower art budget.
2. Never rely on browser storage for evidence that matters; send progress to the server.
3. Plan the host page: ads and third-party widgets conflict with multi-threading.

## In the game
- **Two-tier client (our design):** the full 3D house-and-fault simulation stays on desktop (Forward+). A "lite" web scenario set uses the Compatibility renderer, simpler lighting and fewer assets, used for LMS delivery and itch.io demos. Build team, year 1 of the build.
- **Progress outside the browser (our design):** because iframe saves need third-party cookies, completion and scores are posted to the LMS using the standards in [[cmi5-project-overview]] and [[scorm-com-elearning-standards-timeline]], never kept only in browser storage.
- **Test matrix (our design):** each lite scenario is checked on Chrome, Firefox and Safari on a mid-range laptop and a phone before it is offered to a customer.

## Links
- Source: [Exporting for the Web](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html)
- Related: [[cmi5-project-overview]], [[scorm-com-elearning-standards-timeline]], [[itch-io-payments-and-revenue-share]], [[apple-app-review-guidelines-business-rules]]
