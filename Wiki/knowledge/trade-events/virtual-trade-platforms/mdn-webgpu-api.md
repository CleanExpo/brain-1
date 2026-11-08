---
title: "MDN Web Docs: WebGPU API"
slug: mdn-webgpu-api
domain: trade-events
subtopic: browser-3d
source_type: guidance
institution: "MDN Web Docs (Mozilla and contributors)"
authors: ["MDN contributors"]
url: "https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API"
published: undated
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [equipment, building-model]
apprentice_year: 1
grounds: [restoration-world]
tags: [webgpu, webgl, browser-3d, secure-context, feature-detection]
status: draft
---
# MDN Web Docs: WebGPU API

> **Source:** MDN Web Docs · guidance · [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API) · retrieved 2026-10-22
> **Evidence grade:** B2 — Widely used reference maintained against browser specs; availability labels change, so the status is true only for the retrieval date.

## Why this matters
It states where browser-native modern graphics stands. For a trade hall that must run on visitors' office laptops, it explains why WebGL 2.0 is still the safe base.

## Key claims
- The page defines WebGPU as an API that lets web developers use the system GPU for high-performance computation and drawing complex images in the browser, and calls it the successor to WebGL.
- It is available only in secure contexts (HTTPS).
- The page labels the feature "Limited availability" and says it is not Baseline because it does not work in some of the most widely used browsers (retrieval date 2026-10-22).
- A compatibility mode exists: requesting an adapter with featureLevel "compatibility" gives a restricted subset that can run on older graphics APIs such as OpenGL ES 3.1 and Direct3D 11.
- Core support can be detected by checking the "core-features-and-limits" feature on the device, and the basic check is whether navigator.gpu exists.
- Jurisdiction note: a web standard, not tied to a country; AU and NZ browser share was not sourced.

## Durable principles
1. Detect features at run time and keep a fallback path.
2. Do not make a public hall depend on a feature that some mainstream browsers lack.

## In the game
- **Hall capability check (our design):** on entry the hall tests WebGPU, then WebGL 2.0, then falls back to a light 2D page, and tells the exhibitor which tier each visitor got in analytics.
- **Roadmap decision (our design):** the build team revisits WebGPU only when the page's availability label reaches Baseline and Godot's web export docs add support (see [[godot-web-export-docs]]). Year 1 of the build, judgement.

## Links
- Source: [MDN WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API)
- Related: [[godot-web-export-docs]], [[w3c-wcag-22]]
