---
type: pitch
component: mission-control-live-fleet
status: shaped
appetite: 1w
sketch: ../Sketches/09-mission-control-live-fleet.md
grill: ../Grills/09-mission-control-live-fleet.md
linear_epic: RA-7012
created: 2026-07-08
owner: terminal-orchestrator
---

# Pitch — Mission Control Live Fleet: the T2 write tier

## Problem
The estate has a mature **read-only** Terminal Orchestrator — `tmux_observer` (list/status/tail,
secret-redacted) + `tmux_validator.validate_command()` (policy gate) + `tmux_audit` (HMAC ledger) —
and a live mesh fleet runner. What's missing is the **write half**: agents can *see* panes but can't
*drive* them. The validator was built to gate state-changing calls **that don't exist yet**. Cap 3 is
wiring that gated writer on.

## Appetite
**1 week** for the T2 write tier. Pane UI is a separate 3-day slice; any-model bridge + forked-Hermes
memory are explicitly deferred.

## Solution (shaped from the grill)
New `swarm/tmux_writer.py` — the T2 write tier, three verbs, each `validate_command()` → act (libtmux)
→ `audit.append()`, fail-closed:

1. **Slice 1 — `send`** (thin, ships first): `send(session, text)` → validate (refuse denylisted) →
   `pane.send_keys()` → audit. Verify: a validated keystroke reaches a real pane and is logged; a
   denylisted command is refused before any tmux effect.
2. **Slice 2 — `open`** (L1 auto): spawn session/window, validated + audited.
3. **Slice 3 — `close`/`kill_session` (L3 human-gated)**: destructive verb routes through
   `autonomy-ladder` to a human approval, never autonomous. Verify: an autonomous `kill_session`
   attempt is blocked and escalated.

Autonomy leash (grill Q2): `send`/`open` run L1 (auto, gated+audited); `close`/`kill_session` is L3
(human-gated). Pane UI (separate slice) extends `dashboard/components/control/LiveActivityFeed.tsx`
with a redacted `capture-pane` stream, poll-first.

## Rabbit holes
- websocket-vs-poll for the pane stream — decide at the UI slice.

## No-gos
- No write verb bypasses `validate_command()` or `audit.append()` — fail-closed always.
- No ungated `kill_session`; no `--dangerously-skip-permissions` worker default.
- No rebuild of observer/validator/audit/mesh — wire onto them.
- Any-model bridge + forked-Hermes memory NOT in this appetite.

## Guarded by
The Prove-It gate now on main — a golden eval for `tmux_writer` (verb → validate → audit path) joins
the blocking suite so the write tier can't regress its gate/audit invariants.

## Linear
Epic [[RA-7009]] → RA-7012. Pi-Dev-Ops gate: `/judge` then `/spm` before code.
