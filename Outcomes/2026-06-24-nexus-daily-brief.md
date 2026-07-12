# Nexus Daily Operating Brief — 2026-06-24

Generated read-only by Hermes cron for the Unite-Group Nexus operator brief.

## Top 5 actions ranked by ROI × urgency

1. **Operator review/merge the green Unite-Group status shell PR #485** — highest leverage because it is already mergeable, non-draft, CI green, and directly improves the Nexus command/status surface. Evidence: `CleanExpo/Unite-Group#485`, `mergeable=MERGEABLE`, `mergeStateStatus=CLEAN`, checks shown successful, no review decision recorded.
2. **Operator decide the green RestoreAssist main PR #1447** — high ROI because it removes fabricated SEO `aggregateRating` risk on the main branch and is already mergeable/green. Evidence: `CleanExpo/RestoreAssist#1447`, base `main`, `MERGEABLE/CLEAN`, Quality/Route Safety/Design checks successful, no review decision recorded.
3. **Operator triage RestoreAssist security PR stack conflicts and sandbox queue policy** — multiple RA-6800 TOCTOU/security PRs are built and green, but several are `CONFLICTING/DIRTY` or target `sandbox`, so the bottleneck is sequencing/base-branch disposition rather than new code. Evidence: PRs #1442, #1439, #1438, #1437, #1436, #1435.
4. **Operator decide Synthex green PRs #578 and #577** — both have green checks; #578 is clean/mergeable, while #577 is mergeable but branch-policy blocked. This unblocks Hermes SEO/entity-chat planning and draft-author-question generator work. Evidence: `CleanExpo/Synthex#578` `MERGEABLE/CLEAN`; `#577` `MERGEABLE/BLOCKED`; no review decision recorded.
5. **Resolve repository identity/decommission ambiguity for Unite-Hub** — local `/Users/phillmcgurk/Unite-Hub` remote points at `CleanExpo/Unite-Group`, while `gh pr list -R CleanExpo/Unite-Hub` failed because the repository could not be resolved. This affects daily reporting and any CRM/operator routing. Evidence: local AGENTS claims GitHub `CleanExpo/Unite-Hub`; Unite-Group docs state Unite-Hub has been wound down/deleted; GitHub query failed.

## Blockers requiring operator action

- **Human review/branch-policy gates:** Unite-Group #485, Synthex #578/#577, RestoreAssist #1447 and multiple RestoreAssist security PRs have no review decision recorded. The agent did not merge or override branch policy.
- **RestoreAssist conflict/sequencing gate:** RestoreAssist PRs #1439, #1438, #1437, and #1362 report `mergeable=CONFLICTING` / `mergeStateStatus=DIRTY`; several other RA-6800 PRs target `sandbox`, requiring operator sequencing/base strategy.
- **RestoreAssist PR #1362 remains red/conflicted:** Quality Checks failed and the PR is `CONFLICTING/DIRTY`, despite Route Safety and Sketch E2E passing.
- **Unite-Hub source-of-truth conflict:** requested GitHub repo `CleanExpo/Unite-Hub` is not resolvable via gh, and local checkout points to `CleanExpo/Unite-Group`; operator needs to confirm decommissioned vs live-route handling.
- **Local dirty/drift containment:** Pi-Dev-Ops has one modified voice memo note; Synthex is ahead/behind with modified/untracked files; RestoreAssist has extensive dirty state. This brief did not inspect, clean, stage, or repair those changes.
- **Telegram delivery unavailable in this cron runtime:** no `send_message` tool is exposed, and the cron wrapper instructed that final response is auto-delivered. No manual Telegram fallback/configuration was attempted.

## What to ignore today

- Do not spend operator time on new implementation until the already-green/mergeable PR decisions above are handled.
- Ignore manual deployment work from this brief: no deployment was requested or safe under read-only constraints.
- Ignore broad cleanup of local dirty checkouts in Synthex/RestoreAssist from this lane; treat it as a separate containment/reconciliation task.
- Ignore new-vendor/connector options; operator policy forbids new external services and Nango without explicit approval.
- Ignore stale Unite-Hub implementation ideas until the repository identity/decommission question is resolved.

## One “if done today, biggest leverage” action

**Review and merge/decline the already-green operator-surface PRs in order: Unite-Group #485, RestoreAssist #1447, then Synthex #578/#577.** This converts built, CI-green work into shipped/closed state without asking the agent to mutate PRs, deploy, or bypass policy.

## Evidence by project

### Pi-Dev-Ops

- Path: `/Users/phillmcgurk/Pi-CEO`
- Expected remote: `CleanExpo/Pi-Dev-Ops`
- Observed remote: `https://github.com/CleanExpo/Pi-Dev-Ops.git`
- Branch/head: `main` at `9eb876d6`
- Dirty status count/sample: 1 dirty entry; sample `M brain/plaud/2026-06-20-06-20-the-itr-button-a-referral-based-financial-ecosystem.md`.
- Last 24h `origin/main` commits: none returned by `git log --since='24 hours ago' origin/main`.
- Open PR summary: `gh pr list -R CleanExpo/Pi-Dev-Ops` returned no open PR rows.
- Risk/blocker/approval signals: `triage-rules.md` says all agent PRs require human approval before merge; dashboard README notes Vercel deployment/env ownership.

### Unite-Hub

- Path: `/Users/phillmcgurk/Unite-Hub`
- Expected remote: `CleanExpo/Unite-Hub`
- Observed remote: `https://github.com/CleanExpo/Unite-Group.git`
- Branch/head: `codex/boardroom-source-honesty` at `8a1f651a0`; tracking branch `origin/codex/boardroom-source-honesty` is gone.
- Dirty status count/sample: no dirty worktree entries shown beyond the branch header.
- Last 24h `origin/main` commits: many recent commits were returned, but from observed remote `CleanExpo/Unite-Group`, not a resolvable `CleanExpo/Unite-Hub` repo; latest included `46d137d75 test(api): regression coverage for the public /api/openapi spec route (#484)` and related Command Centre/API coverage commits.
- Open PR summary: `gh pr list -R CleanExpo/Unite-Hub` failed: repository could not be resolved.
- Risk/blocker/approval signals: local AGENTS identifies Unite-Hub as a live CRM and GitHub `CleanExpo/Unite-Hub`; Unite-Group CLAUDE says Unite-Hub has been wound down/deleted and requires typed approval for deletion. Treat this as an operator-routing blocker.

### Unite-Group

- Path: `/Users/phillmcgurk/Unite-Group`
- Expected/observed remote: `https://github.com/CleanExpo/Unite-Group.git`
- Branch/head: `feat/nexus-status-shell-20260623` at `3cdec1df3`
- Dirty status count/sample: no dirty worktree entries shown beyond the branch header.
- Last 24h `origin/main` commits: active main movement on 2026-06-23, latest `46d137d75 test(api): regression coverage for the public /api/openapi spec route (#484)` plus Command Centre/provider-pool/content-lane commits.
- Open PR summary: #485 `feat(nexus): add status shell`, base `main`, non-draft, `MERGEABLE/CLEAN`, checks shown successful, review decision empty.
- Risk/blocker/approval signals: docs require PR base `main`, no writes to sibling repos, Supabase/prod/deletion actions gated by explicit approval.

### Synthex

- Path: `/Users/phillmcgurk/Synthex`
- Expected/observed remote: `https://github.com/CleanExpo/Synthex.git`
- Branch/head: `main` at `03b9def1`; local status `ahead 1, behind 168`.
- Dirty status count/sample: 12 dirty entries observed; samples include `.claude/README.md`, `.claude/task-runner.sh`, multiple `app/api/...` routes, and untracked tests under `tests/unit/api/`.
- Last 24h `origin/main` commits: none returned by `git log --since='24 hours ago' origin/main`.
- Open PR summary: #578 `feat(hermes): draft-then-ask-author-questions generator` non-draft, `MERGEABLE/CLEAN`, checks successful; #577 `docs(planning): HERMES SEO gap-closing + entity-scoped-chat specs` non-draft, `MERGEABLE/BLOCKED`, checks successful, review decision empty.
- Risk/blocker/approval signals: CLAUDE requires human gate before risky feature/spec work; marketing-intelligence docs require human approval before live publishing.

### RestoreAssist

- Path: `/Users/phillmcgurk/RestoreAssist`
- Expected/observed remote: `https://github.com/CleanExpo/RestoreAssist.git`
- Branch/head: `fix/abr-config-error-vs-malformed` at `aa83fd8a`
- Dirty status count/sample: extensive dirty state across docs, workflows, app routes, tests, components, remotion, scripts, vendor files, and one untracked campaign doc; sample entries include `.github/workflows/deepsec-weekly.yml`, `app/api/...`, `docs/production-grade-implementation/...`, `pnpm-lock.yaml`, and `docs/marketing/restoreassist-facebook-linkedin-campaign-2026-06-23.md`.
- Last 24h `origin/main` commits: none returned by `git log --since='24 hours ago' origin/main`.
- Open PR summary: #1447 base `main`, non-draft, `MERGEABLE/CLEAN`, checks successful; #1442 base `sandbox`, `MERGEABLE/CLEAN`; #1439/#1438/#1437 base `sandbox`, `CONFLICTING/DIRTY`; #1436/#1435 base `sandbox`, `MERGEABLE/CLEAN`; #1362 base `main`, `CONFLICTING/DIRTY`, Quality Checks failed.
- Risk/blocker/approval signals: DOD report records production DB/Supabase/migration/deployment/payment/public publishing gates as prohibited without separate approval; PHASE_1 progress notes Vercel/env verification blockers; AGENTS requires auth and safety discipline on every route.

## Safety record

Forbidden actions not taken: no branch changes, no branch creation, no staging, no commits, no pushes, no PR edits/reviews/comments/merges, no deployments, no database writes, no external service mutation, no cleanup/deletion, no credential reads, no new vendors, no cron scheduling/modification.

Allowed actions taken: read-only `git status`, `git rev-parse`, `git remote`, `git fetch origin main --prune`, `git log`; read-only `gh pr list`; local text searches; wrote only this report path.

Telegram summary: **BLOCKED/SKIPPED** — `send_message` is not available in this cron runtime and wrapper delivery is automatic. No fallback delivery/configuration attempted.

## Report verification

- Required sections present after write: `Top 5 actions ranked by ROI × urgency`, `Blockers requiring operator action`, `What to ignore today`, `One “if done today, biggest leverage” action`, `Evidence by project`, and `Safety record`.
- Scoped diff hygiene: `git -C /Users/phillmcgurk/2nd-brain diff --check -- Outcomes/2026-06-24-nexus-daily-brief.md` returned exit code 0 after the report write and verification read-back.
