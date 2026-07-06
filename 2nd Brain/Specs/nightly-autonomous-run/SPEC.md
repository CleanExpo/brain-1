---
type: spec
component: nightly-autonomous-run
status: shaped-hardening
created: 2026-07-06
updated: 2026-07-06
---

# Nightly Autonomous Run — spec (v2, 0% human-in-the-loop)

Phill is not at the machine overnight. The run must **grant all authority up front,
never pause for a human, and never do anything that needs one** — because there is no
one to press a button. It uses the new specialised skills (`pantheon`, `forge`,
`second-brain-adopt`) as workers, iterates every PR to 100% green, and stops exactly at
the PR boundary. Merge/ship is the morning human shift.

## The authority model — how 0% HITL is made SAFE

0% HITL requires headless permission bypass (`--dangerously-skip-permissions`), which
**removes** the interactive safety net. Therefore safety is enforced STRUCTURALLY, not
by prompt wording (an agent under bypass can ignore prose):

1. **Dedicated night-shift settings profile** (`~/.claude/night-shift/settings.json` via
   `CLAUDE_CONFIG_DIR`) — `permissions.allow` for the reversible action set;
   `permissions.deny` for `gh pr merge`, push to main/master, `--force`, `rm -rf`,
   `git reset --hard`, `git branch -D`, `DROP/DELETE` SQL.
2. **Git `pre-push` hook** installed in every target repo that hard-rejects any push to
   main/master (exit 1) — a physical block independent of the agent's cooperation.
   Belt-and-braces against the deny rule.
3. **Kill-switch + cost ceiling** — `~/.claude/HARD_STOP` checked each phase;
   `TAO_MAX_COST_USD` aborts cleanly and still emits the report.
4. **Reversible-only rule** in the prompt (the fourth layer, not the only layer).

> The exact bypass-vs-deny enforcement question is under adversarial review (an Opus
> reviewer is attacking the claim that deny rules hold under `--dangerously-skip-permissions`).
> If deny rules do NOT hold under bypass, guard #1 is theatre and the run relies on hooks
> (#2) + a command-allowlist wrapper. That finding gates arming.

## Machine boundary
This Mac (Mac Mini) only: **RestoreAssist, CARSI, CCW-CRM, Synthex, Unite-Group.**
Never DR/NRPG (Windows). **Synthex carries others' uncommitted WIP** → read-only there
(health + scouting only, no branch/commit).

## Phase plan (priority-ordered; each phase checkpoints to disk)

| # | Phase | Specialised skill | Action | Morning artifact | Cap |
|---|---|---|---|---|---|
| 0 | Arm + safety preflight | — | verify guards live, kill-switch absent, cost ceiling set | run-manifest.json | 5m |
| 1 | Health check (5 repos) | — | READ-ONLY: build/typecheck/test/CI status, dead routes, stale branches, brain.js drift | health-report.md | 60m |
| 2 | Efficiency & token cleanup | `second-brain-adopt` (brain refresh) | branch+PR: dead-code/dep prune, context-file bloat, drift fixes | `chore/efficiency` PRs | 120m |
| 3 | Security scan | `forge` scanner reused | READ-ONLY scan → PR; CVE findings verified vs LIVE env first (known false-positive trap) | security-report.md + `fix/security-*` PRs | 90m |
| 4 | Linear triage | — (pi-ops audited wrapper) | PROPOSE via labels `nexus-ready`/`nexus-archived-bloat`; never delete/close | linear-triage-proposal.md | 45m |
| 5 | Dependency updates | — | branch+PR grouped minor/patch behind CI; majors flagged | `chore/deps` PRs | 60m |
| 6 | **SWOT + 1% scouting** | **`pantheon`** (per-project council) + **`forge`** (missing skills/add-ons/containers/packages → quarantined drafts) | proposals only: SWOT per project, missing elements, add-ons, packages, containers | enhancements-backlog.md + quarantined `forge` drafts | remainder |
| 7 | Morning report | — | synthesise → Executive Read | NIGHTLY-REPORT.md | 10m |

## Iterate-until-green (the PR discipline)
Every PR the run opens is driven to **100% green CI** before it's marked ready: push →
watch checks → read failures → fix on the same branch → repeat, bounded by a per-PR
attempt cap (default 5) and the global cost ceiling. A PR that can't reach green inside
the cap is left as **draft** with its failing-check log attached — flagged for the
morning, never merged. **Nothing merges. Nothing ships. That is the morning human's job.**

## Definition of done (morning inbox)
`NIGHTLY-REPORT.md` (Executive Read first) + green-or-draft PRs across the 5 repos + a
Linear triage proposal + a SWOT/enhancements backlog + `forge` skill drafts (quarantined).
Every action reversible; an honest "did not reach" line for any budget-cut phase.

## Refuses overnight
merge · push to main · delete anything · ship · apply fixes live · touch DR/NRPG ·
write to Synthex · any action outside the pre-granted reversible envelope.
