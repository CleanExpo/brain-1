---
type: wiki
title: REE — Reverse Engineer Everything (Synthex search-intelligence method)
description: The REE loop Synthex uses for SEO/AEO/GEO — observe, capture, decompose, diff, hypothesise, gate, intervene, measure, codify — with six evidence states, three roles plus an Executor, phase plan and current build/release status (16/10/2026)
updated: 2026-10-16
tags: [synthex, ree, seo, aeo, geo, search-intelligence]
---

# REE — Reverse Engineer Everything

REE is how [[synthex|Synthex]] works out why a business wins or loses in Google, Maps and AI answers (AI Overviews, AI Mode, Copilot, ChatGPT, Perplexity), then turns the answer into safe, measured changes. It feeds the [[pathway-to-2b-2026-2028|$2B pathway]] Pillar 2: in-house marketing, with no ad spend.

- **Spec of record:** `docs/ree/REE-SPEC.md` v1.1 on CleanExpo/Synthex branch `feature/synthex-ree-search-agents`. Board-reviewed; see [[ree-board-decisions-2026-10]].
- **Built with:** the `fable-engine` vision planner.

## The loop

| # | Stage | What happens |
|---|---|---|
| 1 | Observe | Official change feeds + first-party telemetry (GSC incl. AI/multimodal reports, Bing AI citations, GBP Performance, GA4 AI Assistant channel); every item tagged O/A/I/L |
| 2 | Capture | For a query × location × surface, record who wins and what is cited — via official reports, exports or a licensed provider (never scraping Google against its terms) |
| 3 | Decompose | Signals across nine layers: entity, reputation, content, structure, technical, media, mentions/links, freshness, conversion path |
| 4 | Diff | Winners **and matched non-winners** plus their history; differences are hypotheses only |
| 5 | Hypothesise | Policy check: SAFE / CAUTION / PROHIBITED. PROHIBITED is dropped. Pre-register metric, window, control and stop rule |
| 6 | Gate | A human approves the exact payload (tenant, actor, target, payload hash, assets, budget, expiry) |
| 7 | Intervene | A deterministic Executor runs only approved payloads; receipt + read-back |
| 8 | Measure | Against control and baseline; a Google update in the window flags a confound but never clears one |
| 9 | Codify | Promote a playbook atom only after replication; keep failures and inconclusive results |

## Six evidence states

Every reading is one of:

| State | Meaning |
|---|---|
| `OBSERVED` | A value was read, including a genuine zero |
| `UNAVAILABLE` | The read failed |
| `UNAUTHORISED` | No grant or consent |
| `UNSUPPORTED` | The account or API lacks the report |
| `STALE` | Older than the freshness limit |
| `PARTIAL` | Some data is missing |

Only `OBSERVED` is ever drawn as a number. Heuristic GEO and E-E-A-T scores and model probes are labelled `DIAGNOSTIC`. This applies the estate rule: a failed read must never look like an empty success.

## Roles (Board-revised: three roles, not a fleet)

| Role | Kind | What it does |
|---|---|---|
| Collector | Deterministic, no LLM | Sentinel feed, telemetry pulls, crawl-access checks, entity consistency diff |
| Analyst / Experiment Steward | — | Weekly decision packet, pre-registration, outcome review, atom promotion |
| Evidence Editor | — | Drafts only, from real job evidence and the owned photo library (real-images-only) |
| Executor | Deterministic | The only thing that touches the outside world; idempotent; reconciles uncertain writes |

## Operating rules

- **Never copy one winner.** Zanet's "he copied his competitor and lost everything". See [[zanet-design-doctrine]].
- **Truth before tactics.** Entity consistency across GBP, Bing Places, Apple and the website.
- **Honest numbers.** Publish wins, losses and inconclusive results (an [[seo-jesus-doctrine]] habit).
- **Decay watch.** Every atom names the platform changes that would invalidate it.

## Phases and status, 16/10/2026

| Phase | Scope | Status |
|---|---|---|
| 1 — Honest Observe | Sentinel reads Google's Search Status Dashboard live; 18 verified updates since March 2024 replace an invented list (5 of 7 entries since mid-2025 were wrong) | **Built.** Done contract 9/9; independent Codex review PASS (round 2, after a round-1 P0 on test mocks was fixed); head `d929f0ff`. **Not pushed:** the CI mirror can't run Docker service containers in a Cloudroom cloud sandbox. Branch bundle on the Mac: `~/synthex-ree-d929f0ff.bundle` |
| 2 — Honesty, access, baselines | Evidence states in reports; remove fake zeros and random demo trends; FAQ "rich results" copy; connector fixes | In progress (scoped 16/10/2026) |
| 3 — Read-only pilot | DR + CCW weekly decision packets | Founder-gated |
| 4 — Durability spike | Vercel Workflow vs Inngest (new dependency and cost) | Founder-gated |
| 5 — Gated interventions | — | Founder-gated |
| 6 — Expansion | — | Founder-gated |

**Weekly automation:** Cloudroom "Synthex REE Search Sentinel (weekly)", id `702c3db0-703c-46d8-8b14-7b0274b1db50`. Runs Mondays 06:00 Brisbane. A pre-check skips the run unless Google, Bing, OpenAI, SER or the two creators published something new; a read-only digest is posted to its thread.

## Related

- [[ree-platform-facts-2025-2026]]
- [[ree-commercial-plan-2026-10]]
- [[ree-top-50-initiatives-2026-10]]
- [[ree-contradictions-and-open-decisions-2026-10]]
- Raw sources: `Sources/Completed/2026-10-16-synthex-ree/`
