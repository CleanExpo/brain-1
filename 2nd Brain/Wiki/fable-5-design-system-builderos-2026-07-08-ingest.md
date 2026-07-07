---
type: wiki
source: "I Built My Entire Design System in Minutes With Claude Fable 5. Full Tutorial (Claude Code) — Build Great Products / Chris Ashby (YouTube: https://www.youtube.com/watch?v=SrI1XTC7CNc, pub 2026-07-03)"
integrated: 2026-07-08
tags: [fable-5, design-system, builder-os, design-md, claude-md, ui-consistency]
updated: 2026-07-08
---

# Fable 5 — Design System in Minutes via BuilderOS (design.md + design.html)

**Tier 3** — creator tutorial (Chris Ashby, 15 yrs product/design). Solves the core AI-build problem:
everyone can build, but not everyone ships consistent, professional UI that doesn't look like AI slop.

## Thesis

Generate a full design system from **one reference** (image, website URL, or Figma) in minutes, then
**enforce it in code** so agents (Claude Code / Codex / Cursor) never drift. Do this **before you
build the app** — fixing direction later means restyling the whole product; get it right up front and
later changes are small tweaks.

## The BuilderOS `design-system` skill → two paired files

Install BuilderOS (open-source, free): `npx skills add …` from builder-os.dev / GitHub. Run the
**design-system skill** with a reference; it extracts the visual language and outputs two files:

- **`design.md`** — the **canonical** spec, in **Google's open-source DESIGN.md format** (tokens:
  typography, color palette, spacing scale, radius, elevation/depth, components + hover states,
  inputs, and enforceable **do/don't** anti-pattern rules).
- **`design.html`** — a **visual mirror** of `design.md` (see every component/state; edit visually,
  reflect back into `design.md`). Rule: if the two disagree, **`design.md` is correct**; bring HTML
  back in line.

## The workflow (worked example: "iDropper" editorial mono UI)

1. `"Use the design-system skill in this project with this image reference"` + paste a reference
   image (he used a monochrome, hard-edged, strongly-typographic editorial layout).
2. Fable asks clarifying questions — answer them; they *become* the system:
   - Light / dark / both → light only.
   - Color emphasis → pure monochrome (black as accent) vs mono+1 signal color vs mono+restrained
     accent → chose pure monochrome so the *user's* design shines.
   - Typeface direction → Archivo + JetBrains Mono, plus **Panchang** (from Fontshare) very sparingly
     for large all-caps headings + logo (checked fonts live before choosing; rejected Inter as
     "design sloppy").
   - Anti-patterns it must **never** drift into → become enforceable `don't` rules (e.g. no generic
     SaaS softness, no color-as-decoration).
3. Fable produces `design.md` + `design.html` "spot-on" in minutes.

## Enforcement: the CLAUDE.md rule (the part that prevents drift)

Base CLAUDE.md = **Karpathy's 4-rule CLAUDE.md** (~170k GitHub stars; reduces agent errors/bugs).
Add a **design-system section** stating design.md is canonical / design.html mirrors it, plus rules:
follow design.md for any front-end work; **read it before writing/changing any UI**; reuse documented
tokens/components instead of inventing or hard-coding new values; review front-end changes against
design.md and propose new patterns explicitly; **keep design.md and design.html in sync in the same
commit** so they never drift; verify they still match after editing.

## Fable 5 effort note

Author recommends **high effort** for Fable 5 design work — "people get better results from high than
extra," and max burns insane tokens. High + detailed spec docs/plans = the best balance. (Aligns with
the low/medium-for-simpler, high-for-complex dial in
[[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]].)

## Why it matters to the estate

A clean, adoptable pattern for **anti-slop UI consistency** across every product build. The
**design.md (canonical) ⇄ design.html (visual mirror), synced in one commit** discipline is exactly
the estate's `.design.md ↔ BrandConfig` boundary concern (visual tokens live in `.design.md`; never
duplicate) — and the CLAUDE.md "read design.md before any UI work / reuse tokens / no drift" rule is
a ready-to-paste enforcement clause for our repos. Composes with the DESIGN.md tooling already
catalogued in [[design-system-approach]] and the Higgsfield 3D-site method in
[[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]].

## Related

- [[design-system-approach]]
- [[nexus-design-system]]
- [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]
- [[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]]
