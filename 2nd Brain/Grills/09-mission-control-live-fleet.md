---
type: grill
component: mission-control-live-fleet
sketch: ../Sketches/09-mission-control-live-fleet.md
status: in-progress
created: 2026-07-08
---

# Grill transcript — Mission Control Live Fleet (Cap 3, RA-7012)

## Q1: Does the mesh design spec already define a T2 writer contract this must conform to?
**Explored (this session):** `docs/superpowers/specs/2026-06-11-nexus-mesh-design.md` P0/P1/P2 build
phases cover the **fleet coordination plane** — autogit work-plane, Supabase heartbeat nervous-plane,
dispatcher→claims→`mesh/runner.py` worker loop, Mission Control node-view. It does **not** define a
tmux send/open/close writer. The Terminal Orchestrator (`tmux_observer`/`validator`/`audit`) is a
separate system; the mesh runner drives *worktree agents*, not tmux panes.
**Resolution:** DECIDED — no existing T2 writer contract. Cap 3's T2 write tier is genuinely net-new;
`tmux_validator.validate_command()` (already built to gate state-changing calls that don't exist yet)
is the seam it wires onto. Sketch 09's delta framing holds.

## Q2: Autonomy leash on the write verbs — which are auto, which are human-gated?
**Context:** a gated writer that can drive any pane is powerful. `send` types into a pane;
`open` spawns a session/window; `close`/`kill_session` is **destructive**. The validator gates command
*content* (denylist/allowlist); the *autonomy* question — may a worker do this unattended? — is
separate and maps to `autonomy-ladder`.
**My recommendation:** map to autonomy-ladder tiers — **`send` and `open` run L1 (auto, gated by
`validate_command` + audited)**; **`close`/`kill_session` is L3 (human-gated — never autonomous)**
because it's destructive and irreversible mid-run. A worker may write and spawn to make progress, but
tearing down a session (potentially killing another agent's work) stops for a human. This mirrors the
Prove-It self-healer leash (auto to a bound, human-gate the irreversible step).
**Phill's answer:** _pending_
**Resolution:** _pending_

---

## Final state
_(accumulates as questions resolve)_
