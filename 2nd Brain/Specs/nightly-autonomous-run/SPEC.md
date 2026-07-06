---
type: spec
component: nightly-autonomous-run
status: shaped-awaiting-arm
created: 2026-07-06
---

# Nightly Autonomous Run — spec (v1, shaped)

Reshapes Phill's overnight brief into a spec that is safe to run **unattended**. The
ambition is right; the wording as given ("update/upgrade/clean the entire system + all
projects + Mac Mini + security + 1% enhancements") is unbounded and, run literally with
no human awake to gate it, dangerous. This spec keeps the ambition and makes it safe by
three hard rules, then a priority-ordered phase plan.

## The three cardinal rules (non-negotiable, overnight-specific)

1. **Reversible-only.** No human is awake to gate irreversible actions, so the run may
   ONLY do reversible things: create branches + draft PRs, write reports, propose Linear
   changes via labels. It may **never** merge, force-push, push to a default branch,
   delete a file/checkout/ticket, apply a dependency bump to main, or run a live
   remediation. Everything lands as something Phill reviews in the morning.
   *(Guard rooted in the real 2026 incident where a subagent deleted a canonical
   checkout — machine "cleanup" is proposal-only, never `rm`.)*
2. **Budgeted + checkpointed.** Bound the whole run to `TAO_HARD_STOP` (the
   `~/.claude/HARD_STOP` file) and `TAO_MAX_COST_USD`. Each phase has a wall-clock cap and
   writes a checkpoint to disk on completion, so a hang in phase 4 never wastes phases 1–3
   and the morning report is always produced.
3. **Machine boundaries honoured.** This Mac (Mac Mini) touches only its own projects:
   **RestoreAssist, CARSI, CCW-CRM, Synthex, Unite-Group**. It **never** touches
   DR/NRPG (Windows machine) or commits to those repos.

## Scope — the projects (local checkouts on this Mac)

Phill: RestoreAssist, Unite-Group (Nexus). Partner-linked: CCW-CRM (Toby lane / Rana),
Synthex, CARSI. DR/NRPG excluded (wrong machine).

## Phase plan — priority-ordered so value lands early

Ordered so that if the night runs short, the cheapest + highest-value work is already
done. Each phase = isolated subagents per project (token discipline), each returning a
distilled report; the orchestrator never carries raw exploration.

| # | Phase | Action type | Morning artifact | Time cap |
|---|---|---|---|---|
| 0 | Arm + safety | set kill-switch, cost ceiling, checkpoint dir | run-manifest.json | 5 min |
| 1 | **Health check** (all 5 projects) | READ-ONLY: build/typecheck/test status, CI red/green, dead routes, stale branches | health-report.md | 60 min |
| 2 | **Efficiency & token cleanup** (the explicit ask) | branch+PR: dead-code/dep prune, oversized context files, brain.js drift fixes, cache/build-artifact bloat *proposals* | per-project `chore/efficiency` PRs | 120 min |
| 3 | **Security scan** | READ-ONLY scan → PR for fixes; **CVE findings verified against the LIVE env before filing** (guards the known stale-snapshot false-positive trap) | security-report.md + `fix/security-*` PRs | 90 min |
| 4 | **Linear triage** | PROPOSE ONLY: label noise `nexus-archived-bloat`, real work `nexus-ready`; never delete/close | linear-triage-proposal.md | 45 min |
| 5 | **Dependency updates** | branch+PR behind CI, grouped minor/patch; majors flagged not applied | `chore/deps` PRs (CI must be green) | 60 min |
| 6 | **1% enhancement scouting** (if time) | subagents propose upgrades/next-level ideas per project | enhancements-backlog.md | remainder |
| 7 | Morning report | synthesise all artifacts into one Executive Read | NIGHTLY-REPORT.md | 10 min |

Machine ("system") efficiency lives inside Phase 1–2 as **proposals** only: stale
worktrees, dangling symlinks, duplicate checkouts (per the estate-checkout-map),
disk/cache bloat — all reported for Phill's one-click cleanup, never auto-deleted.

## Substrate & cost

- Runs via `curator-scheduled-tasks` (the estate's scheduled-task MCP) or the existing
  Night-Shift/Hermes cron, wrapped so each project is an isolated subagent.
- Anthropic Max is the workhorse (no API-credit loop work); Fable on non-PII only.
- Hard ceiling on `TAO_MAX_COST_USD`; the run aborts cleanly at the cap and still emits
  the report of whatever completed.

## Definition of done (what Phill wakes to)

One `NIGHTLY-REPORT.md` leading with an Executive Read, plus: a set of **draft** PRs
(nothing merged), a Linear triage **proposal** (nothing changed), and a scouting
backlog. Every change reviewable, every action reversible, an honest "did not reach"
line for any phase the budget cut off.

## What this spec deliberately refuses to do overnight
Merge PRs · push to main · delete anything (files, checkouts, tickets) · apply dep bumps
or security fixes live · touch DR/NRPG · run anything that needs a human judgement call
mid-flight. Those are the morning's 10-minute review, not the night's autonomous work.
