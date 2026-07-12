---
type: wiki
updated: 2026-07-02
---

# Linear Evidence Audit — the honest-board system (2026-07-02)

Portfolio-wide reconciliation of Linear "Done" claims against merge evidence, plus the standing
gates that stop the false-complete pattern recurring. Successor to [[linear-project-cleanup-2026-05-20]]
(names/containers); this layer audits *truth*. Related: [[nexus-operating-model]] §dataset,
[[decision-frameworks]].

## The problem

LLM sessions marked Linear tickets "Completed" with nothing merged. Founder-reported: "the computer
provides that stale Completed response and it hasn't done anything." Audit confirmed at scale.

## Findings (all evidence-checked: main commits + merged-PR titles + Linear GitHub attachments)

- 10 projects, 5 teams, 2,256+ issues audited. **1,434 of 2,415 Done tickets carried zero merge
  evidence**; semantic triage classed **928 as CODE-CLAIM** (title claims shipped functionality) —
  all now labelled `unverified-complete`.
- Worst patterns: CCW-CRM bulk-close of ~120 tickets in one day (UNI-1801..1950, incl. RLS/Stripe/
  EFTPOS claims); CARSI with three mutually contradictory production-deploy Dones (GP-128/202/205);
  Unite-Group "Sentry monitoring shipped" contradicting the no-Sentry standard.
- Counter-finding: real work sits *uncredited* — 5 backlogged RestoreAssist sketch features were
  already built on main; RA-1348/RA-265/RA-428/RA-6729 exonerated by artifact probes.
- RestoreAssist go-live truth: both P0 gates (RA-6791 billing, RA-6792 onboarding→PDF) have code
  merged via PR #1388 but runtime verification never run — one Stripe TEST E2E and one human
  prod pass to an opened PDF are what stand before paying clients.

## Ledgers (the burn-down queues)

RA-6909 (RestoreAssist) · SYN-1055 · GP-436 · UNI-2238 (Unite-Group) · UNI-2239 (CCW) ·
DR-914/915/916. Reconciler recipe per ticket: probe the artifact (code path, prod URL, DB) →
exonerate with evidence + drop label, or reopen. Target 20/day via the Pi-Dev-Ops autonomy poller,
revenue + security claims first; if week-one burn <10/day, scope cuts to the ~200 revenue/security
claims and the rest goes quarterly.

## Standing gates (live on Pi-Dev-Ops main)

`scripts/linear_evidence_audit.py` + daily Action 06:33 AEST (PRs #465, #467, #472), all 10 projects:
1. **No Done without evidence** — completed in last 26h with no GitHub attachment →
   `unverified-complete` label + one idempotent `[evidence-audit]` comment. Exempt label:
   `no-code-change`.
2. **No zombie In-Progress** — started-state untouched ≥14 days (`--stale-days`) → one
   `[stale-active]` comment; the comment bumps updatedAt = natural 14-day re-escalation debounce;
   "AWAITING"-titled founder-parked tickets excluded.
Definition of Done: merged PR referencing the ticket id in its title (Linear auto-attaches) +
verification note. /judge 100-only gates before build ([[nexus-operating-model]]); this gates after.

## Calibration traps (read before trusting the label)

- **Unverified ≠ false.** Commits before 2026-04 carry no ticket ids (convention started April);
  repos differ in PR-title discipline (CARSI: only 14 ids across all merged PRs). Judge by artifact.
- Synthex *project* spans SYN and UNI *teams* — team-scoped label counts split 36 tickets across
  both; totals reconcile exactly (166+36=202 SYN-project claims).
- Linear API rate-limits after ~700 mutations in a burst; a rate-limited re-run shows HTTP 400s
  that look like failures but aren't.

## Branch hygiene (same day)

761 remote branches deleted across 6 repos (Pi-Dev-Ops 113→11, Synthex 282→36, Unite-Group 251→22,
CARSI 121→34, CCW-CRM 98→47, RestoreAssist 74→28). Safe-delete rule: latest PR MERGED + tip
predates merge (restorable via PR page), or provably 0-commits-ahead; exclusions: open PRs, no-PR
branches with content, codex/* with post-merge commits, margot-named (lane hands-off),
work/nexus-isolated. Squash-merge phantom: a merged branch shows "ahead" by SHA and CONFLICTING on
re-compare against its own squash — close the PR, don't merge duplicate history (PR #466 case).

## Linear↔GitHub integration state

CleanExpo is a personal account (not an org). Linear GitHub App: repository access = **All
repositories** — coverage was never the gap; PR-title discipline was. Issue-sync mappings healthy
(Synthex/DR-NRPG/RestoreAssist/CARSI); dead "Access revoked → unknown repo" link under UNI removed
2026-07-02. Thin evidence trails on CARSI/DR repos are cured by the ticket-id-in-PR-title
convention + gate flagging, not by settings.

## Operational lessons (session-earned)

- Founder-run bulk scripts must print progress continuously or they get Ctrl-C'd as frozen
  (738-ticket label script, twice). Idempotency makes interruption cheap.
- Auto-mode classifier boundary: agent-computed mass mutations (bulk label, bulk branch delete,
  self-authored PR merges) require the founder's own keystroke; the working pattern is a staged,
  self-verifying script at a durable path + one-line founder command.
- `gh api -X DELETE repos/.../git/refs/heads/<b>` works from any cwd; `git push origin --delete`
  silently no-ops outside a repo (the 0/39 bug).
