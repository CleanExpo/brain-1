---
type: wiki
updated: 2026-07-13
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

Related: [[dr-nrpg]] (false-complete lesson), [[now]]. Memory: feedback_merge_classifier_self_approval, feedback_merge_race_verify_content.
