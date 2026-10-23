---
type: wiki
updated: 2026-10-23
status: draft
---

# Synthex Design Library: hub

**Purpose (founder brief, 23/10/2026):** a design library that Synthex's agents train on and build from, so the sites and creative they make for Unite-Group and its clients look current and distinctive instead of looking like default LLM output. It is researched from the AI site builders, award galleries, motion and 3D toolkits, and agent-ready component libraries that lead the field in late 2026.

Synthex is the internal AI marketing agency for Unite-Group Nexus ([[synthex]]). This library serves that work; it is not a product.

## Pages

| Page | Answers |
|---|---|
| [[sdl-01-ai-site-builders]] | What v0, Lovable, Framer, Webflow, Stitch, Claude Design and others generate, how, and which of their techniques we copy |
| [[sdl-02-trends-2026]] | What award-winning sites are doing now, which trends suit B2B service clients, and which now look dated |
| [[sdl-03-motion-3d-sound-tech]] | Which tool to use for each effect (transitions, scroll, 3D, exploded views, sound), with recipes and guardrails |
| [[sdl-04-agent-ready-components]] | Component registries and MCP servers agents can install from, licences, anti-slop rules, and the library's file architecture |
| [[sdl-05-style-directions]] | Type, colour and layout foundations, plus named style directions with ready Tailwind v4 tokens |
| [[sdl-06-system-and-client-loop]] | The system: how Synthex agents load the library (design harness, reference place cards, quality gates), and how clients approve from Slack or Telegram linked to their account |

## How an agent uses this library

1. **Read the brief, pick one direction.** Use the decision procedure in [[sdl-05-style-directions]]. One direction per site; never blend three.
2. **Pull real references.** Take 2–3 comparable production references from [[sdl-02-trends-2026]] and [[mobbin-ui-library]]. Take the pattern, never the assets.
3. **Load tokens before components.** Apply the direction's `@theme` block, then build on [[nexus-design-system]] and [[design-system-approach]].
4. **Choose components from approved sources.** Use the libraries and licences in [[sdl-04-agent-ready-components]]. Vendor only what the licence allows on client sites.
5. **Add motion last, natively first.** Use the decision table in [[sdl-03-motion-3d-sound-tech]]: CSS and the View Transitions API before GSAP or 3D. Respect `prefers-reduced-motion`. Sound is always muted by default behind a user toggle.
6. **Run the anti-slop check.** Check against [[sdl-04-agent-ready-components]] §4 and [[sdl-01-ai-site-builders]] §4 before handing the work over.
7. **Cite.** Name the direction, references and components in the PR or design note.

## Related pages

[[reference-image-to-design-md-impeccable-2026-07-14]] · [[fable-5-animated-website-skill-zapier-mesarich-2026-07-08b-ingest]] · [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]] · [[website-revamp-with-claude-tjin-2026-10-19-ingest]] · [[synthex-intelligence/synthex-intel-00-hub]]

## Status

Draft. Research pages are written by parallel research agents from sources fetched on 23/10/2026; each page lists its sources. Claims marked UNVERIFIED on a page were not confirmed from a fetched source. Next step after review: turn the style directions and approved components into a Synthex shadcn-compatible registry and DESIGN.md files that agents can install directly (see [[sdl-04-agent-ready-components]] §5).
