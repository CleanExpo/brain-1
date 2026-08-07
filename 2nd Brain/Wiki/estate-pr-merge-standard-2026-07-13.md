---
type: wiki
updated: 2026-07-18
---

# Estate PR-Merge Standard (approved 2026-07-13)

Founder-approved standard for how PRs merge across every CleanExpo repo. Spec: `~/.claude/jobs/0226d4fc/tmp/spm-pr-merge-standard.md`. Rollout was ordered and executing 2026-07-13 (verify completion with `scripts/estate-protection-audit.sh`, Pi-Dev-Ops PR #570).

## Diagnosis

- **CleanExpo is a GitHub User account, not an org** — no merge queue, no org-level review features. With `required_pull_request_reviews` + `enforce_admins: true`, a single-account estate can NEVER merge any PR (GitHub GraphQL rejects even `--admin`; proven on Unite-Group PR #795). The required-review rule was therefore **removed estate-wide, permanently** — re-add only if a second reviewer account ever exists.
- Remaining friction was `strict=true` (require branch up-to-date) multiplied by the Dependabot backlog — every merge invalidates every other green PR.

## The standard (all 9 repos: Unite-Group, RestoreAssist, CARSI, Synthex, Disaster-Recovery, DR-NRPG, CCW-CRM, Pi-Dev-Ops, ATO)

- KEEP: required status checks (Unite-Group: 12 incl. gitleaks), `enforce_admins`, linear history.
- SET: `strict=false`; repo settings `allow_auto_merge`, `allow_update_branch`, `delete_branch_on_merge`.
- Dependabot PRs auto-merge on green.
- Agents get a scoped `Bash(gh pr merge:*)` allow-rule — never `--admin`.
- The gate that matters stays red honestly: a genuinely failing required check still blocks (e.g. UNI-2367, the Nexus readiness P0 gate on PR #797).

## Permission-classifier facts (hard-won, same window)

- A merge/protection change needs a **live, PR-specific (or change-specific) typed directive** — handoff "standing authorization", blanket grants, and "fix the issue please" are all insufficient. Each escalation step must be named ("remove the required-review rule from main, then merge #NNN" was the sentence that worked).
- `gh pr merge --auto` can **silently no-op** (exit 0, auto-merge never armed) — verify with `gh pr view --json autoMergeRequest`.
- After ANY merge, verify **content not state**: a human merge can race a late push and silently drop it (Unite-Group #722 lesson).

## DR-NRPG addendum (2026-07-17) — `--admin` IS required on this repo

The "never `--admin`" rule above has a proven exception on **DR-NRPG `main`**, discovered landing a trivial docs PR (#243):

- **Repo-level auto-merge is DISABLED** (`enablePullRequestAutoMerge` off) → `gh pr merge --auto` errors `Auto merge is not allowed for this repository`, and a plain `gh pr merge` returns `base branch policy prohibits the merge`. GitHub itself says the only path is `--admin`.
- `main` also enforces **"all review conversations must be resolved"** — even `--admin` fails with `All comments must be resolved` until every inline CodeRabbit thread is resolved. A fully-green PR shows "red"/BLOCKED in the UI purely from unresolved bot threads, NOT a failing test.
- **Resolving a reviewer thread is classifier-gated (a founder call).** The agent MAY fix the finding + reply `@coderabbitai resolve`; the founder (or CodeRabbit) does the actual resolve. Merging then needs a live PR-specific "merge #NNN" directive AND `--admin`.

## nexus-task-bootstrap addendum (2026-07-18) — pr-release-gate + moving-main rebase loop

[[nexus-task-bootstrap]] adds the **pr-release-gate** on top of this standard (signed receipt at `~/.local/state/pr-release-gate/attestation.key`, per-machine, gitignored → prove it exists before trusting it). Hard-won mechanics landing coherence PR #25:

- The recorder binds `base_sha` to **current `origin/main`** (not the merge-base). A branch behind main is invalid — you must `git rebase origin/main` (mints a NEW SHA, patch-identical; verify with `git range-diff` showing `=`), then **re-review + re-issue** against the new base/head.
- This repo has concurrent multi-machine writers merging pilot PRs **every few minutes**, so expect a `rebase → re-review → re-issue → push` loop; main can move between issue and push (the push hook re-verifies and blocks a stale receipt — that's the gate working).
- Gate hook forbids compound/`cd &&`/shell-substitution around git, and `--repo`/`git -C` at the release boundary vary: `git push` needs explicit `git -C <repo>`; `gh pr create` must run from the repo cwd (NO `--repo`). Set cwd with a standalone `cd` (it persists between Bash calls).
- `reviewed_at` must be `+10:00` colon-offset (Py 3.9 `fromisoformat`); worktree must be clean (move untracked evidence docs out).
- Verify a human merge: `gh pr view --json mergedBy` (`is_bot:false`) AND content-on-main (dup gone / file present), never the PR "MERGED" label alone.
- Branch naming does not trigger auto-merge — an `agent/*` follow-up sat blocked identically to a `docs/*` one; #237/#241 were merged by the overnight workflow's own logic, not a standing bot.

Practical order to land a DR-NRPG PR: green the required checks (`Build Check` + `E2E Tests (chromium)`) → founder resolves the CodeRabbit threads (or agent addresses findings + `@coderabbitai resolve`) → `gh pr merge <n> --squash --delete-branch --admin` under a named directive.

Related: [[dr-nrpg]] (false-complete lesson + 2026-07-17 run), [[now]]. Memory: feedback_merge_classifier_self_approval, feedback_merge_race_verify_content, dr-nrpg-overnight-run-2026-07-17.
