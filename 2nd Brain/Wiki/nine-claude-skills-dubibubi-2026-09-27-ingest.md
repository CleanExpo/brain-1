---
type: wiki
source: "9 Claude Skills I Use Every Single Day — Dubibubi (YouTube LCwT00LrPZg, published 2026-09-26, HubSpot-sponsored)"
integrated: 2026-09-27
tags: [claude-skills, testing, security, autoresearch, anti-slop, youtube]
updated: 2026-09-27
---

# 9 Claude skills — what each does, and what the estate already has

A creator's daily-use shortlist. Repo facts below were checked with `gh api` on 2026-09-27; the creator's own performance numbers are **UNVERIFIED** unless an independent source is named.

| # | Skill (repo) | What it does | Estate already has | Verdict |
|---|---|---|---|---|
| 9 | Caveman (JuliusBrussee/caveman, 108k★) | Terse replies to cut tokens | Communication contract already bans preamble | **Skip.** Claims 65%; creator measured ~35%; JetBrains independent test (≈240 trials) found **8.5%** fewer output tokens and no significant cost change |
| 8 | pstack / "Poteto mode" (cursor/plugins) | Go deep with one rigorous agent before running many in parallel | [[pocock-afk-software-factory-2026-07-14-ingest]], proof-discipline | Principle already doctrine ("trust before parallelism"); read its 23 playbooks for ideas only |
| 7 | vibe-security (raroque/vibe-security-skill, 1k★, MIT) | Stack-aware security audit: secrets, Supabase RLS, Next.js auth, Stripe, rate limits, AI keys, headers | route-safety scan, audit-api-routes, security-audit skill | **Adopt its checklist as tests** — seeded most of [[test-catalogue-100-2026-09-27]] |
| 6 | No AI Slop (petergyang/no-ai-slop, 11k★) | Removes ~20 AI-writing tics, lists every change so you can argue | `humanizer`, `nexus-copywriter` | Covered. Worth borrowing: the *change list* output |
| 5 | Ponytail (DietrichGebert/ponytail, 147k★) | Makes agents write the least code that works | CLAUDE.md "Simplicity first" | Author's own benchmark: 54% fewer lines avg (12 tasks, Haiku); no independent test found |
| 4 | Matt Pocock skills (mattpocock/skills, 271k★) | Base layer: grill, triage, code review, handoff | Heavily adopted — see [[mattpocock-video-catalog-2026-07-14]] | Already in use |
| 3 | HyperFrames (heygen-com/hyperframes, 53k★) | HTML → rendered motion graphics for agents | `heygen-director`, `video-director` route to it | Already in use |
| 2 | Impeccable + Taste (pbakaus/impeccable, Leonxlnx/taste-skill) | Taste = one-shot first draft; Impeccable = grind out inconsistencies | `impeccable` installed; Mobbin-first rule | Pair them: Taste drafts, Impeccable grades |
| 1 | Autoresearch (karpathy/autoresearch, 97k★) | Endless keep-or-discard experiment loop | `gauntlet-loop`, `/deep-loop` partly | **Adopt the loop shape** (below) |

Honourable mentions: Unlazy (depth-tree anti-laziness), AI Job Search, Agent Reach (gated-web scraping — use with care), Open Design (open-source Claude Design alternative).

## The autoresearch loop (verified from program.md)

1. Branch. One file is editable; the scorer is read-only.
2. Make one change, commit, run for a fixed time budget, read **one number**.
3. Better → keep the commit. Equal or worse → `git reset`. Crash → log it and move on.
4. Tie-break toward simpler; a deletion that holds the score wins.
5. Never stop to ask. ~12 runs an hour, ~100 overnight.

**Why it matters here:** it is the scientific method with the patience problem removed — and it only works when the scorer is honest and fixed. For testing that means: a **mutation score** (planted defects the suite catches) is the one number; each "experiment" is a new test; keep it only if it kills a mutant nothing else killed. That is how the 100-test catalogue is meant to be grown, not by counting tests.

## Related

- [[test-catalogue-100-2026-09-27]]
- [[opus55-jev-routing-2026-09-27-ingest]]
- [[claude-skills-patterns-2026-06]]
- [[reference-image-to-design-md-impeccable-2026-07-14]]
