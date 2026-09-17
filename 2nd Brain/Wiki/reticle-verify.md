---
type: wiki
name: reticle-verify
description: How agents prove a UI change works in the real browser with Reticle, and turn that into Done evidence
created: 2026-09-17
updated: 2026-09-17
---

# Reticle verification (the browser half of "Done")

## What it is, in one line

A robot drives the running app like a visitor would, and says **proved**, **failed** or
**couldn't check**. Only "proved" counts as Done.

## The parts

| Part | Where | What it does |
|---|---|---|
| Reticle | open source, github.com/reticlehq/reticle, v2.14.0 | a small piece in the dev app, plus a background service on port 4400 that clicks and reads |
| CARSI wiring | PR [#821](https://github.com/CleanExpo/CARSI/pull/821): `instrumentation-client.ts`, `next.config.ts` | connects only in development. The production build contains no Reticle code (checked with a scan and a positive control) |
| Saved flows | `.reticle/flows/carsi-0f3ff945/*.json` in the repo | one check per user story. First one: "pricing says yearly membership can't be bought yet" |
| The skill | `~/.claude/skills/reticle-verify/` | tells every agent when and how to use it |
| The gate | `reticle-gate.mjs` | exit 0 = PROVEN, 1 = FAILED / UNBOUND / GATE_BLIND, 2 = UNPROVEN |

## How an agent uses it

1. Say the user story in one sentence: page → action → result.
2. Start the dev app (with the Google Analytics ID blanked) and the Reticle service.
3. If no saved flow covers the story, drive it once and save a flow.
4. Run the gate with `--self-test`. That plants an impossible check first, which must fail.
5. Put the gate command in the donectl contract as the proof for that criterion.

## Proven on 17/09/2026

- Gate outcomes tested:
  - PROVEN on a clean tree;
  - UNBOUND with an uncommitted file;
  - UNPROVEN with the app down, and again with the service down;
  - self-test caught the planted false check.
- Independent Cursor review: round 1 failed (production leak risk), fixed; round 2 passed.

## Things that bite

- **Saved flows only keep checks named** `text`, `element`, `console`, `net`, `signal` or `state`.
  Page-change and "settled" checks are dropped without warning.
- **A client-side page change never "settles" on the Next 16 dev server.** Start flows on the
  target page instead.
- **CARSI's local `.env` holds the live Google Analytics ID.** Blank it, or dev visits pollute the
  real stats.
- **It is dev-only, so it never checks the live site.**

## Open

- #820: assert the yearly buy button itself, and add a CI scan for production leaks.
- [[2026-09-17-reticle-auto-trigger]]: a permission rule so it runs without being asked.
