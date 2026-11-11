# Estate pieces that overlap the senior orchestrator

Sources: `~/.claude/skills/*/SKILL.md` frontmatter (MacBook checkout `285028ce`), Pi-Dev-Ops `origin/main` `285eeea0`,
`~/2nd Brain/2nd Brain/Wiki` (vault `6dc583d`), `launchctl list` on MacBook and Mini.
Date read: 23/10/2026.
What this is for: one line per existing piece, so the design reuses rather than duplicates.

"Live" means I saw it running or merged in this session. "Doc" means it exists as a skill file; I did not prove it runs.

## Orchestration and claiming

| Piece | Job in one line | Status |
|---|---|---|
| Nexus Mesh (`mesh/` in Pi-Dev-Ops) | Heartbeat, claim table, runner, reaper, quota hold | Live: heartbeat + runner LaunchAgents on MacBook and Mini |
| Mission Control mods (`mission-control`, `mc-lane`, `fleet-guard`) | Read the fleet; send per-turn usage events | Live on MacBook (plugin cache present) |
| `fleet-compute` skill | Probe every node for free capacity and working runtimes, then split heavy work | Doc |
| `crew` skill | Dispatch eight roles (scout, planner, builder, reviewer, verifier...) on one task | Doc; agents defined in `~/.claude/agents/crew-*` |
| `persistent-subagents` skill | Resume a warm sub-agent with SendMessage instead of re-spawning | Doc |
| `shipyard` skill | Overnight runner: worktree, build, gates, review, receipt, draft PR, stop at merge-ready | Doc |
| `spm` skill | Phill's front door: size, bench, Board, spec, Done contract, then build | Doc; Phill named it "the one pathway" 22/10 |
| `model-router` skill | Choose inline / delegate / fan out / escalate | Doc |
| `token-budgeter`, `claude-max-runtime` | Token budget per tier; Opus orchestrator + Sonnet specialist mapping | Doc (11 and 16 lines, thin) |
| `kill-switch-binding` | Telegram /panic + dashboard kill button to halt every role | Doc |
| `dispatcher-core` | Ordered multi-tool step runner with a journal file | Doc |
| `pr-release-gate` + `ci_mirror` | One gate at a time per machine (flock); PR #119 added a fair FIFO queue | Gate live; #119 merged, not in either local HEAD |
| `LANE-CLAIMS.md` | Manual branch-owner list on the MacBook | Live stopgap, hand-kept |
| Pi-CEO `session_lease.py` | Lease on resumable server builds | Live code, server-side only |

## Linear

| Piece | Job | Status |
|---|---|---|
| `pi-dev-linear-contract` skill | Repo -> project routing; autonomy pickup = status "Ready for Pi-Dev" + label `pi-dev:autonomous`; `run_id` idempotency | Doc; label checked in `app/server/autonomy_eligibility.py` |
| `linear-sync` skill | Turn findings into Linear issues; builders pull until backlog empty | Doc |
| Mesh lanes (`app/server/mesh_lanes.py`) | Labels `mesh:auto` (build) and `idea:plan` (plan) admit a ticket to the mesh | Live code |
| Linear inventory 23/10 (scratchpad) | 45 projects: 9 safe to archive, 8 idle backlog, 5 stale In Progress, 4 in the wrong team | Done, nothing archived |

## Vault notes worth linking (in `Wiki/`)

- `nexus-operating-model.md`, `nexus-team-composition.md`, `agency-hierarchy.md` — who does what in the agent estate.
- `hermes-ceo-control-layer-v0-build-plan.md` — an earlier "control layer" plan; check before building a second one.
- `claude-managed-agents-overview-2026-07-15-ingest.md` — prior read of Managed Agents.
- `persistent-goal-protocol.md` — long-running goal handling.
- `linear-evidence-audit-2026-07-02.md` — earlier Linear data-quality audit.
- `second-brain-standard.md` — ARMS map, OKF index, `brain.js` retrieval-first.
- Pi-Dev-Ops `mesh/WIKI.md` and `docs/superpowers/specs/2026-06-11-nexus-mesh-design.md` — mesh design of record.

## Overlaps to resolve

- Three "who picks work" paths (mesh self-claim, Pi-Dev autonomy label, `/spm` in a live session). The orchestrator
  should be the single ranker; the others become executors.
- Linear projects Mission Control (P-UNI-45) and Durable Agent Harness (P-UNI-50) both cover orchestration. Put the
  orchestrator under Mission Control.
- `fleet-compute` probes capacity live; Mission Control already has heartbeats. Make `fleet-compute` read Mission
  Control first.
