---
type: source
source: https://techjacksolutions.com/ai-tools/hermes/best-hermes-skills/
title: "10 Best Hermes Agent Skills"
publisher: Tech Jacks Solutions
captured: 2026-08-17
source_last_verified: 2026-07-27
assessed_against: Hermes Agent v0.19.0 (2026.7.20)
freshness: DATED — v0.20.0 (2026.8.3) shipped 03/08/2026 and is not covered by this article
capture_method: exa web_fetch (WebFetch returned HTTP 403)
---

# 10 Best Hermes Agent Skills — capture notes

**Why this file exists rather than a transcript.** The order commissioning
[[hermes-agent-skills]] referenced a vault note titled "The Top 10 Hermes Agent
Skills You Can't Afford to Miss". That note is not in this vault — searched by
exact title, by distinctive content (`ClawHub`, `7/30/90`, `skill_manage`,
`techjacksolutions`, `Curator`), and by filename across `Sources/`,
`Sources/Completed/`, `Wiki/` and both vault checkouts. Zero hits.

So the wiki page cites ONE source, this article, fetched directly. Filing a
capture record rather than inventing a second citation keeps the provenance
chain honest: the wiki cites living raw, and this is the raw.

**Capture route.** `WebFetch` returned **HTTP 403 Forbidden**. The Exa MCP
fetch tool retrieved the page cleanly. Recorded because the next person to
re-verify this page will hit the same 403 and should skip straight to Exa.

## Figures extracted, exactly as stated

| Claim | Value |
|---|---|
| Bundled skills, clean v0.19.0 install | 69 |
| Curator cycle | 7 days |
| Stale / archive thresholds | 30 / 90 days unused |
| Install sources | 8 |
| ClawHub audit population | 2,857 skills |
| Malicious found | 341 |
| Additional suspicious | 800+ |
| Auditor / reporting | Koi Security, May 2026; MarkTechPost coverage |
| Curator introduced | v0.12.0, 30/04/2026 |
| Consolidation default | OFF — prune-only; LLM merging opt-in |

## Two things the commissioning order got slightly wrong

1. **The malicious-skill figures are OpenClaw's, not Hermes's.** The article is
   explicit: *"Those figures describe OpenClaw's marketplace, not Hermes's hub,
   but ClawHub is one of Hermes's install sources, which is why hub installs go
   through the scanner."* Quoting the ratio as a Hermes risk figure would
   overstate it.
2. **The order's estate mapping omits docker-orchestrator (#8).** Nine of ten
   skills had verdicts; the wiki page gives the tenth one (NOT APPLICABLE — we
   do not run the Docker terminal backend).

## Ranked list, verbatim

1. Anthropic-Cybersecurity-Skills — Community / Security — MITRE ATT&CK-mapped skill pack
2. mission-control — Self-Gen / DevOps — Multi-instance dashboard monitoring
3. kanban-orchestrator — Self-Gen / Productivity — Persistent kanban boards with auto-categorization
4. memory-hygiene — Self-Gen / Productivity — Automated memory file cleanup on schedule
5. hermes-skill-factory — Community / Development — Meta-skill: templates + quality scoring
6. git-workflow — Self-Gen / DevOps — Context-aware commits + auto PR creation
7. research-synthesizer — Self-Gen / Research — Multi-source research with citation chains
8. docker-orchestrator — Self-Gen / DevOps — Container lifecycle + resource limits
9. scheduled-reports — Self-Gen / Productivity — Daily/weekly/monthly activity summaries
10. platform-bridge — Community / Communication — Cross-platform message routing

## Install sources, all eight

Official packs · skills.sh registry · well-known URL auto-discovery · GitHub ·
ClawHub (OpenClaw marketplace) · LobeHub · browse.sh · direct URL.

Trust tiers: builtin, official, trusted, community. Community-tier warnings are
overridable with `--force`; dangerous verdicts are hard-blocked. Community
skills are sandboxed from the Curator so external code cannot modify the
agent's internal optimisation.

## No visuals captured

The article references two figures (`hermes skills list` output, `hermes curator
status` output). Their *contents* are stated in the prose — 69 bundled skills,
builtin trust tier, 7/30/90 prune-only, 68 bundled under management — so the
numbers are recorded above without needing the images. No screenshots were taken:
the figures add nothing the text does not already carry, and every figure this
page relies on is quoted rather than read off an image.

Ingested to: [[hermes-agent-skills]]
