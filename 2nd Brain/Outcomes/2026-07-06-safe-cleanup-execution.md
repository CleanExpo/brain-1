---
type: outcome
created: 2026-07-06
---

# Outcome — safe-tier cleanup execution (2026-07-06)

Founder authorized "run the cleanup on the safe items" (audit wf_5f85e5da's cleared-safe tier). Everything executed archive-first into `~/Backups/cleanup-20260706/` — nothing destroyed; every delete became a move.

**Executed (evidence = this session's tool outputs):**
- 12 backup/disabled LaunchAgent plists → archive (incl. `.disabled-fable-cull-2026-06-15/`); live plists remaining: ai.hermes.gateway, mesh-heartbeat, voicebox, operator-jobs + 3 Google.
- Hermes plane ~1.6G archived: `profiles/empire/home/.npm` (1.3G) + `.cache` (171M), rotated agent/errors/plaud logs, 6 dead dirs (audio_cache, checkpoints, lsp, sync-drain-logs, pastes, cache).
- Home-root litter: 12 tiny May test files, 4 point-in-time docs, 3 runbook scripts (EMPIRE-LAUNCH.sh, fix-ra-db.zsh, start-pi-ceo.sh), `scim-examples/`, `.claude.json.bak-20260511` → archive.
- Local-only repos backed up: Marketing-Team.bundle, Mac-Mini-Desktop-Cleanup.bundle, margot-agency-run tar (previously zero off-machine redundancy).
- Git hygiene: `~/Pi-Dev-Ops` main upstream tracking restored + fast-forwarded 5 commits (uv.lock/untracked stash-preserved); `~/CARSI` returned to main, squash-merged `fix/floor-care-cec-exclusion` deleted after re-verifying `git cherry` = `-`.
- Docs/memory corrections: supabase-master-registry refreshed via **PR #663** (CARSI added, restoreassist-prod-2026 LIVE, sandbox DELETED 15/06, Synthex ref flagged); `nexus-prod-migration-drift` memory description corrected to one-way drift.
- Audit correction: the audit's "update env-var count 107→111" was WRONG — first-hand `grep -c` = 107; memory left unchanged.

**Blocked by the permission classifier (awaiting founder):**
1. Move `~/docs/session-handoffs/handoff-20260701-154708.md` → `~/Pi-Dev-Ops/docs/session-handoffs/` + remove empty `~/docs`; archive `~/ITR-Button/node_modules` (733M, regenerable). Classifier wants these user-named.
2. ALL `~/.claude/skills/` changes (self-modification protection): 2 broken deprecated symlinks, 5 byte-identical dup dirs → symlinks, README catalog regen (104 uncataloged skills), empty bucket dirs + in-progress triage.

**Untouched tiers (next decision batches):** careful (hermes pre-update zips ~8.8G, state-snapshots, 120 May wiki one-offs, 78 agent worktrees ~27G, 2 orphaned dead worktrees) and founder-gated (duplicate clones holding unpushed commits incl. the old nexus-isolated work, RestoreAssist ra-6969 + setup-wizard branches, Unite-Group brain-tree copy removal, Synthex PENDING migration).
