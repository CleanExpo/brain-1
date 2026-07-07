---
type: outcome
component: mission-control-live-fleet
status: shipped
created: 2026-07-08
---

# Outcome — Cap 3 T2 write tier shipped (2026-07-08)

## What shipped
The Terminal Orchestrator's **T2 write tier** (`swarm/tmux_writer.py`) — the write half of Cap 3
(RA-7012), wired onto the pre-existing read-only stack (`tmux_observer` + `tmux_validator` +
`tmux_audit`). Three verbs, each `validate/gate → audit → act`, fail-closed:

- **`send`** (L2, auto) — PR #529. validate_command → audit(intent) → `pane.send_keys`. A denylisted
  command or unwritable audit aborts before any tmux effect.
- **`open_session`** (L2, auto) — PR #530. safe-identifier name gate; never clobbers an existing
  session; fail-closed audit before create.
- **`close_session`** (L3, human-gated) — PR #531. **Never autonomous** — blocks without
  `approved=True`, or routes to a human via `post_draft` (pending-approval); only an approved call
  kills. Mirrors the CFO/CS dual-key refund gate.

## Evidence (verified this session)
- 12 unit tests (fake server, CI-safe) — all pass in the blocking Python CI. ruff clean.
- **Real tmux 3.6a, end-to-end:** `send` reached a live pane (capture-pane confirmed); `$(rm -rf)`
  refused by the subst-paren denylist; `open` created a live session + refused unsafe name/clobber;
  **unapproved `close` left the session ALIVE**, approved `close` killed it (the load-bearing L3
  invariant).
- All 3 verbs verified on `origin/main`; Prove-It Evals green post-merge.

## Key correction caught in testing
Applying `validate_command` (the shell-command allowlist) to a session *name* wrongly refused legit
names like "build1" — a name is an identifier, not a command. Fixed to gate names by a safe-identifier
regex; `validate_command` stays scoped to `send`'s command strings.

## Guarding
The write tier's invariants are guarded by the 12 unit tests running in the blocking Python CI. A
separate Prove-It golden eval was considered and **skipped as duplicative** (the Cap 1 no-duplication
lesson) — the unit tests already gate the same invariants in the blocking suite.

## Pane UI — SHIPPED (2026-07-08, PRs #532 + #533)
- **Backend** (#532): `/api/terminal/sessions` + `/tail`, auth-gated, read-only, graceful-degrade,
  wrapping the observer's redacted output.
- **Frontend** (#533): `dashboard/components/control/TerminalPanel.tsx` — new sibling panel (kept the
  471-line LiveActivityFeed under the file-size rule) polling sessions (5s) + tail (3s), session
  picker, redacted pane view, live dot. Mounted as Panel 8 on `/control`.
- **Headless-verified:** tsc clean, eslint clean (fixed a react-hooks/purity flag), Next.js prod build
  compiled `/control`. All CI green on both PRs.
- **RA-1109 visual gate (founder):** `/control` is auth-gated so the panel renders only when authed —
  its live output is founder-visual-verified, not smoke-asserted. Click-test: log in → /control →
  Terminal fleet panel → confirm sessions list + redacted pane stream.

## Still open on Cap 3 (RA-7012)
- Any-model bridge + forked-Hermes memory — deferred (grill Q5).

## Grounding
[[../Sketches/09-mission-control-live-fleet]] → [[../Grills/09-mission-control-live-fleet]] →
[[../Pitches/09-mission-control-live-fleet]]. Epic RA-7009 → RA-7012.
