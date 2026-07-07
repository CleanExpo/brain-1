---
type: sketch
component: mission-control-live-fleet
status: shaped
created: 2026-07-08
---

# Sketch 09 — Mission Control Live Fleet (Cap 3, RA-7012)

## Why this first / the honest reframe

The Library spec (§3) proposed Cap 3 as a greenfield "libtmux four-verb runtime + fleet + pane UI".
**Grounding in Pi-Dev-Ops shows most of it already exists** — so this sketch shapes the *real delta*,
not a rebuild (the Cap 1 lesson). Verified 2026-07-08:

- **Read verbs — BUILT.** `swarm/tmux_observer.py` (375L) = "Terminal Orchestrator T1, observer
  (read-only)": `list_sessions()` / `status()` / `tail()`, secret-redacted, stable `Pane.id`
  addressing, Hermes-protected-pane snapshots. This is the four-verb "read".
- **Policy gate — BUILT (and unused-by-design).** `swarm/tmux_validator.py` (464L) `validate_command()`
  — every *state-changing* tmux call MUST pass it first (denylist, shlex tokenise, allowlist). It was
  built to gate write-verbs **that don't exist yet**.
- **Audit — BUILT.** `swarm/tmux_audit.py` (253L) append-only HMAC-signed ledger, fail-closed.
- **Fleet runtime — BUILT.** `mesh/runner.py` (200L) + `docs/superpowers/specs/2026-06-11-nexus-mesh-design.md`:
  per-machine work loop, isolated worktrees, runs claude/codex, HARD_STOP kill switch, 3-plane
  architecture (Git work / Supabase nervous / Mission Control eyes).
- **Mission Control surface — PARTIAL.** `dashboard/components/control/LiveActivityFeed.tsx` +
  `loop/page.tsx` exist; live `capture-pane` pane streaming not confirmed.
- **libtmux 0.60.0** already installed.

## The real delta (what Cap 3 actually is)

```
  EXISTS:  read (observer)  ·  validate_command (gate)  ·  audit ledger  ·  mesh fleet runner
  DELTA →  [ T2 WRITE TIER ]  send / open / close, each: validate → act (libtmux) → audit
           [ pane UI ]        dashboard streams redacted capture-pane live
           [ optional ]       any-model bridge (OpenRouter base URL) · forked-Hermes per-session memory
```

The keystone is the **T2 write tier**: `send_keys` / `new_session|new_window` / `kill_session`, each
routed `validate_command()` → libtmux act → `tmux_audit.append()`. The security + audit rails already
exist and are waiting for it — this is wiring a gated writer onto a built read/gate/audit stack, not a
new subsystem.

## Thinnest end-to-end slice (ship first)

One write verb — **`send`** — behind the existing validator + audit: `send(session, text)` →
`validate_command()` (refuse on fail) → `pane.send_keys()` → `audit.append()`. Prove: a validated
keystroke reaches a real pane and is logged; a denylisted command is refused before any tmux effect.

## Appetite (rough — firm in the pitch)

T2 write tier (send/open/close, gated+audited) ≈ **1w**. Pane UI ≈ 3d. Any-model bridge +
forked-Hermes memory = a separate later slice (defer — "keep current setup").

## RABBIT HOLES (grill — don't fake-answer)

- **RABBIT HOLE:** does the mesh design spec already define a T2 writer contract? If so this sketch
  conforms to it rather than inventing one — read `2026-06-11-nexus-mesh-design.md` build-phases first.
- **RABBIT HOLE:** autonomy leash on `send` — a gated writer that can drive any pane is powerful; where
  does `autonomy-ladder` gate it (which verbs are L1 auto vs L3 human-gated)? `kill_session` is
  destructive.
- **RABBIT HOLE:** pane UI — extend the existing `LiveActivityFeed.tsx`, or a new pane-stream component?
  websocket vs poll for `capture-pane`.
- **RABBIT HOLE:** does this belong in `swarm/` (beside observer/validator/audit) or `mesh/`? The read
  tier is in `swarm/`; the fleet is in `mesh/`.
- **RABBIT HOLE:** any-model bridge + forked-Hermes memory — in scope now, or explicitly deferred? (Lean
  defer per "keep current setup".)

## NO-GOS (explicit)

- NO write verb that bypasses `validate_command()` or skips `audit.append()` — fail-closed, always.
- NO rebuild of the observer/validator/audit/mesh that already exist — wire onto them.
- NO ungated `kill_session` — destructive verbs are human-gated via autonomy-ladder.
- NO `--dangerously-skip-permissions` worker default (the reference-build trap).
- Any-model bridge + Hermes memory NOT in the first appetite.

## Next gate

Grill this sketch → Pitch (T2 write tier as the 1w cycle) → RA-7012. Pi-Dev-Ops rule: /judge then
/spm before code. No code before the grill.
