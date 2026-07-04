<!-- wiki-growth MERGE draft 2026-07-04 — survivor Pitches/02; absorbs Sketches/02 + Grills/02. SANDBOX DRAFT: the pilot replaces the three originals with this; wiki-growth does not touch live pages. -->

---
type: pitch
component: tmux-agent-T1-observer
status: shaped
appetite: 3d
sketch: ../../../../Sketches/02-tmux-agent-T1.md
grill: ../../../../Grills/02-tmux-agent-T1.md
created: 2026-05-26
owner: pi-dev-ops-orchestrator
---

# Pitch — TMUX agent T1 (observer-only)

## Problem
Pi-CEO has no auditable way to read tmux state. Every swarm bot reaching for "what's running?" today shells out blind. This blocks every higher-tier TMUX work (T2 safe runner, T3 self-healing, T4 ledger integration).

## Appetite
**3 days.**

## Why this first (from Sketch)
PR #277 ratifies the policy. T1 is the FIRST consumer of that policy. It reads
tmux state, captures pane output, redacts secrets, writes audit rows. Zero
state-changing calls. Once T1 is solid, T2 (safe runner) inherits the same
audit/redaction infrastructure.

Strictly observer. No `send-keys`. No `kill-session`. No `tmuxp load`.

## Solution (shaped, low-fidelity)
- `swarm/tmux_observer.py` — `list()`, `status(session?)`, `tail(session, window?, pane?, lines?)`
- `swarm/tmux_audit.py` — `append(event)`, idempotent `_ensure_append_only()` startup
- libtmux is the only tmux interaction layer
- All output passes through `swarm.tmux_validator.redact_secrets` (PR #277 module)
- CLI entry point at `python3 -m swarm.tmux_observer`
- Tests use isolated `tmux -L t1-tests` socket

### API contract (detail carried up from Sketch)

All functions return `dict`. All state-changing calls (only `tmux_audit.append`
in T1) are fail-closed: if audit cannot be written → raise, do not return success.

```
swarm/tmux_observer.py

  list() -> dict
    Returns: {
      "sessions": [
        {
          "name": str,                     # e.g. "nexus-dev"
          "id": str,                       # tmux session id $N (stable)
          "windows": [
            {
              "index": int,                # display index, may drift
              "name": str,
              "panes": [
                {
                  "id": str,               # tmux pane id %N (STABLE — load-bearing)
                  "index": int,            # display index, may drift
                  "pid": int,              # process pid
                  "current_command": str,
                  "current_path": str,
                  "is_active": bool,
                  "is_dead": bool,
                  "history_size": int,
                }
              ]
            }
          ],
          "attached": bool,
          "created_at": str,                # ISO 8601
        }
      ],
      "captured_at": str,                  # ISO 8601
      "audit_id": str,
    }

  status(session: str | None = None) -> dict
    Adds per-pane health field: "healthy" | "stale" | "dead"
      stale = current_command != shell pid for >5min AND no recent output
      dead = pane_pid not in /proc (or `kill -0` fails)
    Adds last 20 lines of captured (redacted) output per pane.

  tail(session: str, window: str | None = None, pane: int | None = None,
       lines: int = 100) -> dict
    Returns: {
      "text": str,                          # redacted; never raw
      "lines_returned": int,
      "truncated": bool,                    # True if lines > 4096 cap
      "secret_redactions": dict[str, int],  # {pattern_name: count} per match
      "pane_id": str,                       # %N stable id of the captured pane
      "captured_at": str,
      "audit_id": str,
    }
    On any redaction, the audit row records secret_redactions counts but
    never the redacted content itself.
```

```
swarm/tmux_audit.py

  append(event: dict) -> str
    Writes a single line to .harness/audit/tmux-YYYY-MM-DD.jsonl.
    Returns audit_id (HMAC of ts+command+pid keyed by ~/.hermes/audit-key).
    Raises AuditUnwritableError if:
      - audit dir missing
      - file not chflags uappend protected
      - fsync() fails
    The caller MUST refuse the state-changing action if append raises.
```

### Words-not-pictures spec for the audit row (from Sketch)

```
{
  "audit_id": "tmx-<hmac8>",
  "ts_realtime": "2026-05-26T13:14:22.318Z",
  "ts_monotonic_ns": 12345678901234,
  "actor": "pi-ceo-claude-opus-4.7" | "operator-cli" | "hermes-strategy",
  "command": "tmux:list" | "tmux:status" | "tmux:tail",
  "args": {"session": "nexus-dev", "pane_id": "%4"},
  "policy_level": "L1",
  "allowlist_match": null,             # L1 = read-only, no validator pass needed
  "denylist_match": null,
  "result": "ok" | "error",
  "error_code": null,
  "duration_ms": 42,
  "secret_redactions": {"anthropic": 1},
  "pane_ids_observed": ["%0", "%1", "%4"],
  "hermes_protected_ids": ["%2"]       # snapshot of protected pane_ids at startup
}
```

## Resolved rabbit-hole rationale (from Grill — decisions behind the shaped solution)

The Sketch raised ten open questions (R1–R10). All ten resolved DECIDED in the
grill; the resolutions are the reasoning behind the Solution section above and
are preserved here so the "why" isn't lost once the Sketch/Grill are retired:

- **Q1 — libtmux as the only tmux interaction layer:** DECIDED yes. libtmux is a thin Python wrapper around the `tmux` CLI; gives stable `pane.id` (`%N`), structured session/window/pane access, and no shell-injection surface in our own code. Add `libtmux>=0.31` to `pyproject.toml`.
- **Q2 — when T1 sets chflags uappend:** DECIDED — at T1 startup, idempotent, via `swarm.tmux_audit._ensure_append_only()`. Missing dir → create mode 700. Flag already set → noop. Flag-set failure → WARN not fail-closed (macOS chflags fails non-fatally; fsync-before-action still gives most of the protection). Linux `chattr +a` needs root, so it's WARN-and-skip on Linux.
- **Q3 — HMAC audit-key generation/protection:** DECIDED — `secrets.token_bytes(32)` written to `~/.hermes/audit-key` with `chmod 0o600` on first run; read if present; refuse to start if present with wrong mode. Key rotation is a manual operator action (delete file, restart T1, redistribute).
- **Q4 — pane_id stability via libtmux:** DECIDED — confirmed `Pane.id` (`%N`) is unique-per-pane-for-lifetime and does not change under `pane_index` renumbering. T1 stores `pane_id` in every audit row; never addresses by `session:window.index`. Test simulates renumbering and asserts identical `pane_id` pre/post.
- **Q5 — Hermes protected pane_ids, snapshot cadence:** DECIDED — BOTH startup snapshot and periodic refresh. T1 startup resolves the Hermes daemon's pane via `pgrep -F ~/.hermes/gateway.pid` and writes `.harness/tmux-protected-panes.json`; a background task re-resolves every 5 minutes. Stale file (>10 min) → any T2+ write must refuse with `HERMES_PROTECTION_STALE`. T1 only writes the file; enforcement is T2's job.
- **Q6 — audit row truncation limit/order:** DECIDED — 512-byte hard cap (atomic POSIX write boundary on macOS). Truncation order: `args.captured_text` first, then `args.cmd`, then `pane_ids_observed` (compress to count). Mandatory-keep fields: `audit_id`, `ts_realtime`, `actor`, `command`, `result`, `error_code`. If still over cap after truncation → refuse the write (and therefore refuse the action — fail-closed).
- **Q7 — redaction pass count:** DECIDED — exactly one pass, applied to captured output before either the caller-facing return or the audit write. Single source of truth; no drift risk between the two paths. Property-based test: output is byte-identical whether observed via return value or via the audit row.
- **Q8 — CLI entry point:** DECIDED yes. `python3 -m swarm.tmux_observer {list|status|tail} [args]` via argparse, ~30 lines; pays for itself the first time an operator debugs the orchestrator from a terminal.
- **Q9 — Linux vs macOS append-only handling:** DECIDED — feature-detect at module init (`darwin` → chflags uappend; `linux`/other → WARN-and-skip). Follow-up sub-issue `tmux-T1-linux-append-only` filed for a `chattr +a` port once a Linux deploy target exists. CI on Linux does not depend on the flag — it verifies audit-row write logic, not filesystem protection.
- **Q10 — test isolation:** DECIDED yes — `libtmux.Server(socket_name="t1-tests")` gives an isolated tmux server that never touches the operator's real sessions; each test creates/destroys its own session on that socket. README documents `tmux -L t1-tests kill-server` as orphan cleanup.

## Rabbit holes
(Deferred, NOT blocking T1 — carried forward from the Grill's final rabbit-hole list, RH-1/2/3)
- **RH-1 — Linux append-only port** (`chattr +a`) → sub-issue, out of scope until a Linux deploy target lands
- **RH-2 — Hermes pane consumer enforcement** → T2 enforces; T1 only writes the protected-pane snapshot file (out of scope)
- **RH-3 — Key rotation UX** → operator-manual for now; tooling deferred (out of scope)

## No-gos
- No send-keys, no kill-session, no tmuxp load, no remote tmux
- No supabase mirror, no restart automation
- No `tmux:run` API surface even as stub

## Acceptance (must be true for ship)
- `pytest tests/swarm/test_tmux_validator.py` still 112/112
- `pytest tests/swarm/test_tmux_observer.py` ≥ 25 tests green, including (detail from Sketch):
  - `list()` against libtmux fixture returns valid schema
  - `status()` flags dead panes correctly
  - `tail()` truncates at 4096 lines
  - `tail()` redacts every pattern in `secret_patterns.txt`
  - Audit row written per call (positive) / Audit unwritable → raise (negative)
  - chflags uappend missing → startup refuses
  - `pane_id` remains stable across pane index renumbering (simulated)
  - `hermes_protected_ids` loaded from `.harness/tmux-protected-panes.json` at startup
- CLI smoke: `python3 -m swarm.tmux_observer list` returns valid JSON against running tmux
- Audit row per CLI call; no real secret ever appears in ledger (verified by a redaction test injecting `sk-ant-<fake>` into a pane and asserting the audit row shows `secret_redactions: {"anthropic": 1}` and NOT the redacted string)
- macOS chflags uappend best-effort + fsync hard-fail

## Linear epic
TBD — will be opened with this pitch attached.

## Implementation branch (from Grill's next-step note)
Implementation stacks on `feature/agent-tmux-T1-observer`, branched from
`feature/agent-tmux-policy-ratification`.

---

## Provenance

This is a merged wiki-growth draft (Lane A). It consolidates the following
lifecycle documents, both now superseded by this merged pitch:

- **Superseded — Sketch:** `Sketches/02-tmux-agent-T1.md` (fat-marker sketch, 2026-05-26; raised R1–R10 rabbit holes)
- **Superseded — Grill:** `Grills/02-tmux-agent-T1.md` (grill transcript, 2026-05-26; resolved R1–R10 to DECIDED, carried RH-1/2/3 forward as deferred)

Survivor of record: `Pitches/02-tmux-agent-T1.md`. No `/Users/phillmcgurk` paths
were found in any of the three source files, so no path correction was needed.
