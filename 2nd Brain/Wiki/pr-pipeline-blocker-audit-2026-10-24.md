---
type: wiki
updated: 2026-11-26
title: PR pipeline blocker audit
---

# PR pipeline blocker audit, 24 Oct 2026

Read-only audit. Data pulled with `gh` on 24 Oct 2026 for the 10 CleanExpo repos. Nothing was pushed, commented on, re-run or merged. Synthex #1060, #1070 and #1075 were observed only.

## Headline

1. Most PRs are NOT stuck. Of 577 PRs merged in the last 30 days, the median took 27 minutes from open to merge, 90% took under 14 hours. 38 took over a day and 15 took over 3 days.
2. Only 10 PRs are open right now. 8 are stuck. 4 are in Synthex.
3. The real waste is a small group of big, long-lived PRs (Synthex #1060, #1070, #1081) that collect bot comments, conflicts and review rounds. The waste is also hidden before the PR opens, in the local release gate, which GitHub cannot see.
4. Several "red" checks are not in the required list at all. People and agents spend loops on checks that would not stop the merge.

## 1. Current stuck PRs

"Required" = in branch protection for main. Age counts from PR creation.

| PR | Age | State | What blocks it | Evidence |
|---|---|---|---|---|
| Synthex #1060 front-door | 1d | CONFLICTING / DIRTY, 12 commits | Merge conflict. 10 unresolved bot threads (CodeRabbit) and conversation resolution is required. npm Audit red (NOT required). | gh statusCheckRollup, GraphQL threads |
| Synthex #1070 GA4 authority | 1d | BLOCKED, 20 commits | 7 unresolved threads (CodeRabbit, Cursor). All checks green. | same |
| Synthex #1081 showpiece card | 0d, draft | BLOCKED, 59 commits | 4 unresolved threads, 3 checks pending. Draft. | same |
| Synthex #1075 LinkedIn search | 1d | BLOCKED, external author | Vercel check failed; many workflow runs sit at "action_required" (18 Protected Paths runs), meaning a human has to approve workflows from an outside contributor. | run list |
| Unite-Group #1210 Synthex calendar | 4d | mergeable UNKNOWN | 3 unresolved CodeRabbit threads. Not required in this repo. State UNKNOWN is UNVERIFIED (may need a refresh or a rebase). | |
| Unite-Group #1220 see-pick tweak | 0d | CLEAN | Nothing blocks it. 13 unresolved bot threads, not required here. Waiting for a human to merge. | |
| Unite-Group #1221 Cloudroom docs | 0d, draft | BLOCKED | Draft, 4 checks pending. Normal. | |
| CCW-CRM #325 patch MCP sdk and sharp | 5d | UNKNOWN | "ERP smoke pack (UNI-2108)" failed. No branch protection on this repo. | |
| CCW-CRM #321 staging manual only | 17d | UNKNOWN | "Trivy Container Scan" failed. Oldest open PR. | |
| skills-library #116 ci-mirror Playwright | 1d | BLOCKED, 8 commits | No failing check and no pending check. 2 unresolved Cursor threads (not required). Strict up-to-date IS on, so being behind main blocks it. Receipt status is the other candidate. Exact reason UNVERIFIED. | protection API |

Open and stuck per repo: Unite-Group 3 open (1 stuck, 1 waiting for merge, 1 normal draft); Synthex 4 open (4 stuck); CCW-CRM 2 open (2 stuck); skills-library 1 open (1 stuck); RestoreAssist, Disaster-Recovery, DR-NRPG, ATO, Pi-Dev-Ops, CARSI 0 open.

## 2. How merged PRs behaved (last 30 days)

| Repo | Merged | Closed unmerged | Median open to merge | Slowest 10% | PRs with 8+ commits |
|---|---|---|---|---|---|
| Unite-Group | 83 | 13 | 3.7 h | 45.6 h | 7 |
| Synthex | 76 | 21 | 1.4 h | 16.4 h | 12 |
| RestoreAssist | 114 | 7 | 0.5 h | 7.7 h | 14 |
| Disaster-Recovery | 6 | 0 | 1.2 h | 9.6 h | 0 |
| DR-NRPG | 19 | 0 | 0.9 h | 14.1 h | 7 |
| ATO | 14 | 1 | 18.4 h | 353 h | 2 |
| Pi-Dev-Ops | 143 | 9 | 0.2 h | 3.5 h | 20 |
| CARSI | 54 | 7 | 0.2 h | 2.2 h | 15 |
| CCW-CRM | 5 | 1 | 0.5 h | 0.8 h | 2 |
| skills-library | 63 | 1 | 0.3 h | 6.5 h | 8 |
| Total | 577 | 60 | 0.45 h | 14 h | 87 (15%) |

- 2,881 commits went into the 577 merged PRs. 1,939 of them are beyond each PR's first two commits. That is an upper bound on "fix loop" commits; many are real work, so do not read it as waste. ESTIMATE.
- Synthex is the heaviest on review chatter: 267 inline review comments across its 76 merged PRs (about 3.5 per PR). Others are 0 to 2 per PR.
- 60 PRs were closed without merging (9% of closed). 21 were in Synthex. These are usually superseded branches. The cost is the work already spent. Cause UNVERIFIED.
- Caveat: "open to merge" starts when the PR opens. All the time spent in the local release gate before the PR opens is invisible here.

## 3. Root causes

Counts are PRs affected out of the 10 open PRs unless noted. Time and token figures are ESTIMATE, not measured. I did not have per-PR token metering.

### A. Unresolved bot review threads (6 of 10 open PRs; 3 are blocked by the rule)
- Where it blocks: Synthex, ATO, DR-NRPG and CARSI have `required_conversation_resolution` on. Unite-Group, skills-library, Pi-Dev-Ops, RestoreAssist and CCW-CRM do not.
- Blocked now by the rule: Synthex #1060 (10), #1070 (7), #1081 (4).
- Present but not blocking: Unite-Group #1220 (13), #1210 (3), skills-library #116 (2).
- Evidence: GraphQL reviewThreads; protection API.
- The memory note "review blockers growing" records Synthex #1060 going 4, 5, 9, 8, 13 blockers across rounds. Each new commit invites new bot comments, so a big PR never converges.
- ESTIMATE: 2 to 4 agent rounds per large Synthex PR, each round a full re-read of the diff plus a re-review. This is the single largest token sink I can point to.

### B. Big, long-lived branches: conflicts, 59-commit PRs (4 of 10)
- #1060 CONFLICTING/DIRTY, #1081 59 commits, #1070 20 commits, #1210 4 days UNKNOWN, CCW-CRM #321 17 days.
- Merged data agrees: ATO PRs took 196 to 496 hours; Unite-Group #1112 took 259 hours; CCW-CRM #319 took 261 hours.
- Cause: PRs that stay open for days while main moves. skills-library also has strict up-to-date on, so every main change forces a new merge, which voids the review and receipt.

### C. Dependency audit and scanner failures not caused by the PR (2 of 10 open; large share of CI failures)
- Unite-Group: of 30 failed "Monorepo CI" runs sampled (since 24 Sep), 11 failed "Active lockfiles dependency audit" and 11 failed the "pi-ceo-operator-mcp package dependency audit". 12 of the 30 were Dependabot branches. The audit job IS required in Unite-Group.
- Synthex #1060: npm Audit failed on critical advisories (Next.js, DOMPurify, ip-address, hono). Synthex main's Security runs were green in the last 4 pushes, so the red appears on the branch only. Why main is green and the branch is red is UNVERIFIED (could be the branch's own lockfile). The Synthex "Security" workflow is NOT a required check, so it does not block merging.
- CCW-CRM #321: Trivy Container Scan red. CARSI Security Scanning: 3 npm audit failures, 2 Trivy failures in the window.
- New advisories appear on their own over time, so an audit that was green yesterday can be red today with no code change. That is a time-triggered failure, not a PR defect.
- Unite-Group had 6 closed-unmerged and 20 merged bot PRs in the window, so about 1 in 4 bot PRs is abandoned.

### D. Protected-paths and approval gates (Synthex; 1 open PR affected)
- 25 failed "Protected Paths" runs in Synthex since 24 Sep, almost all on fleet-unit and fix branches. The check is designed to fail unless a person adds the label `human-required` (workflow comment says so). That is intended behaviour, but it turns into a loop when an agent re-runs or re-edits instead of asking for the label.
- #1075 (outside contributor) has 18 runs in "action_required": GitHub is waiting for a person to approve workflows from a non-collaborator. Nothing an agent can fix.

### E. The local release gate, before the PR exists (cannot be counted from GitHub; from memory notes, UNVERIFIED as to frequency)
The memory notes record these repeat failures. I confirmed that the shepherd and gate scripts exist; I did not rerun any of them.
- Machine-wide `ci_mirror` lock: one session holds it for 80+ minutes while others look "hung" (gate-hang note, 03/10).
- Two gate runs at once collide: smoke-server login 429 and timeout rc=142 (22/10).
- Review evidence expires after 24 hours; a PASS carried across a handoff is refused (22/10, UNI-2987).
- The reviewer's lane goes down: Cursor monthly cap (05/10), Cursor unpaid invoice (23/10), Codex out then back. Codex "out of credits" is really an expired token.
- Any new commit voids the review and receipt (head moves). GitHub's "Update branch" button also voids it. skills-library has strict on, which makes this unavoidable there.
- Stale `~/.claude` checkout deadlocks the nested mirror for 900 s (27/09).
- Playwright browser build missing from the host cache, so the mirror goes red while code is fine (22/10, twice).
- The mirror leaked Docker volumes, about 50 GB (02/10), fixed in PR #70.
- The release hook rejects any command that mixes git or gh with a heredoc, `$()` or multiline text (29/09), and the cd ban plus the "no --repo" rule made `gh pr` impossible without routing through `gh api`.
- A diff over 400k characters cannot get a receipt from the free lanes.
- ESTIMATE: each of these costs 20 to 90 minutes of waiting or one wasted review round. The 24-hour expiry and head-moves are the ones that force a repeat review, which costs tokens.

### F. Work never pushed (0 confirmed)
I could only see GitHub. I did not scan the local worktrees, so unpushed commits are UNVERIFIED either way. The Unite-Group and Synthex branches look current. A local-only scan is listed under "What I could not check".

### G. Flaky tests and infrastructure (several repos; mostly deterministic, not flaky)
- RestoreAssist "PR Quality Gates": 16 failed and 24 cancelled of 75 runs. Of 30 failed runs sampled: 13 Unit tests, 13 "Release bootstrap guard", 5 dependency audit. RA tests the branch merged with current main, so a green local run can still be red on GitHub (memory note). Cancelled runs are mostly superseded pushes, not errors.
- Pi-Dev-Ops CI: 9 failed of 58; of 19 sampled, 12 pytest and 6 Vitest.
- Unite-Group: 13 of 30 sampled failures were "Nexus project-readiness P0 gate: Test readiness kernel", and 8 were the docs-watcher test. Those are repeatable failures in a few specific suites, not random flake.
- CARSI CI: 6 of 69 failed, mostly E2E.
- The memory note "runner shutdown at the same test is not flake" applies: repeat red at the same test needs fixing, not re-running.

### Summary of groups

| Group | Open PRs hit | Blocks merge by rule? |
|---|---|---|
| A. Unresolved bot threads | 6 (3 blocked) | Only in Synthex, ATO, DR-NRPG, CARSI |
| B. Long-lived or oversized branch | 4 | Conflict yes; size no |
| C. Audit or scanner red not caused by PR | 2 | Required in Unite-Group; not in Synthex |
| D. Human-only gates (label, approve workflow) | 1 | Yes by design |
| E. Local release gate | not countable | Yes, before PR opens |
| F. Unpushed work | 0 confirmed | UNVERIFIED |
| G. Repeatable test or infra reds | 2 (CCW-CRM #325, #1075 Vercel) | Depends on repo |

## 4. Branch protection on main (as read from the API)

| Repo | Required checks | Strict up-to-date | Conversation resolution | Admins enforced |
|---|---|---|---|---|
| Unite-Group | 10 (web build, workspace, runner, lockfile audit, MCP build, spine, spec-board, Playwright, gitleaks, release-receipt) | off | off | yes |
| Synthex | Build, Lint, Unit Tests, Protected paths | off | ON | yes |
| RestoreAssist | none | n/a | off | no |
| Disaster-Recovery | none | n/a | off | no |
| DR-NRPG | Build Check, E2E Tests (chromium) | off | ON | yes |
| ATO | Typecheck and Lint, Unit and Integration Tests, Trivy Filesystem Scan | off | ON | yes |
| Pi-Dev-Ops | 7 (ruff, size gates, pytest, frontend, vitest, secrets, smoke) | off | off | no |
| CARSI | Build Check, Frontend Tests, Unit Tests, E2E Tests | off | ON | yes |
| CCW-CRM | none | n/a | off | no |
| skills-library | checks, nexus/release-receipt | ON | off | yes |

Notes:
- The pr-release-gate skill says "strict status checks are off on these repos". That is wrong for skills-library (confirmed again today: strict is true). Memory note already records this.
- RestoreAssist, Disaster-Recovery and CCW-CRM have no protection at all. They merge fast but a red merge can land. The memory note "auto-merge while red poisons main" is the risk there.
- ATO requires a Trivy filesystem scan, the same kind of scanner that goes red from new advisories.

## 5. Ranked fixes

Ranked by time saved per unit of effort. "Phill" = a repo setting or spending decision that is his call. "Safe" = a change I can make in the workflow files, scripts or my own rules without touching protection or spend.

1. **Standing rule: one fix loop, hard cap, then escalate. Safe.**
   - What: any builder agent gets at most 2 review-and-fix rounds per PR (the founder rule on Codex rounds already says 2) and at most 3 CI-fix pushes. After that it stops, writes the open findings to PAIR-STATUS.md, and tells Phill in one line. If blocker counts rise round on round, stop and write a spec (memory note on Synthex #1060).
   - Where: `~/.claude/CLAUDE.md` plus the builder brief template; enforcement via `pr_shepherd.py` counting head changes per PR.
   - Proof: after two weeks, count merged PRs with 8+ commits (87 now, 15%) and closed-unmerged PRs (60 now). Both should fall.

2. **Bot threads: batch and resolve them once, at the end, not per push. Safe for the process, Phill for the setting.**
   - What: (a) agents answer all open bot threads in one pass and resolve them with a reply naming the commit, before asking for re-review; (b) CodeRabbit and Cursor Bugbot set to review once on "ready for review" rather than on every push. Then consider turning conversation resolution off on ATO, DR-NRPG and CARSI, as Unite-Group has it off (Phill).
   - Where: `.coderabbit.yaml` in each repo (safe, via PR); protection setting (Phill); a thread-resolver step added to `pr_shepherd.py`.
   - Proof: unresolved-thread count at merge time, and number of bot comments per merged PR (Synthex 3.5 now).
   - Do not auto-resolve threads without a reply; a resolved thread is a claim that it was addressed.

3. **Daily stuck-PR sweeper with a plain-English report. Safe, mostly built.**
   - What: `com.unite.pr-shepherd` is loaded as a launchd job on this MacBook and state files exist for CARSI, Pi-Dev-Ops, RestoreAssist. Extend it to cover all 10 repos, list per PR: blocker group (A to G), age, last head change, and a one-line next action; post it as one morning line to Phill. It already refuses to merge or push.
   - Whether it runs on a schedule today and which repos it covers: UNVERIFIED (I saw the job registered and state files, not its run history).
   - Proof: no open PR older than 3 days without a named reason.

4. **Make the "required" list match what really protects main, and stop agents chasing the rest. Phill for protection; safe for the rule.**
   - What: write down per repo which red checks are advisory (Synthex Security/npm Audit, CCW-CRM Trivy). Rule: an advisory red never triggers a fix loop on a feature PR; file one dependency-bump PR instead. Add protection to RestoreAssist, Disaster-Recovery and CCW-CRM only if Phill wants it (Phill).
   - Where: a table in each repo's CLAUDE.md; protection under Settings, Branches.
   - Proof: count of PRs that spend a commit on a non-required check, target zero.

5. **Separate "pre-existing / time-triggered" audit failures from PR failures. Safe.**
   - What: one scheduled workflow per repo runs the audit on main daily and opens or updates a single "dependency advisory" issue or fix PR. PR workflows run the audit only when `package*.json` or lockfiles change, and compare against main (fail only on advisories new in the PR). Dependabot grouped updates cut the 26 bot PRs per month in Unite-Group.
   - Where: `.github/workflows/*audit*.yml` and `.github/dependabot.yml` in Unite-Group, Synthex, CARSI.
   - Proof: audit-caused failures on PR runs (11 + 11 of 30 sampled Unite-Group failures now) fall to near zero.

6. **Rebase or merge main before review, and cap PR age. Safe.**
   - What: rule: sync with main immediately before asking for review, and again if main moved while review ran longer than a day. PRs open more than 3 days or over about 15 commits get split or get a spec. (skills-library: merge main in, never rebase and force.)
   - Where: builder rules; shepherd flags age over 3 days and `mergeable != MERGEABLE`.
   - Proof: median PR age and count of CONFLICTING PRs.

7. **Make the local gate stop wasting reviews. Safe (scripts in skills-library), review needs the normal gate.**
   - What: (a) one machine-wide queue for gate runs, since collisions are documented; (b) print review expiry time in every handoff and re-review automatically if under 6 hours remain; (c) run `lane_registry.py` first and pick a live lane instead of retrying a dead one; (d) pre-push check that mirrors CI: `ci_mirror.py` already does this; make it also run the RestoreAssist merge-with-main test and the Playwright browser install (the PR #116 fix).
   - Where: `skills/pr-release-gate/scripts/`.
   - Proof: gate wall time per PR and number of receipts reissued per PR, logged by the shepherd.

8. **Merge queue where strict is already on. Phill.**
   - Source: GitHub docs, "Managing a merge queue", fetched 24 Oct 2026, https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue . The queue tests each PR against latest main and merges first-in-first-out. Needs `merge_group` added to the workflow triggers. It cannot be used with wildcard branch rules.
   - Fit: skills-library (strict on) is the one repo where "behind main" blocks a merge and voids the receipt. But the release receipt is machine-local, so a queue that rebuilds the head may also void it. Treat as UNVERIFIED until tried on one repo. Do not do this before items 1 to 7.

9. **Claude Code on GitHub: use for review and auto-fix, with care. Phill (cost, app install).**
   - Sources fetched 24 Oct 2026:
     - https://code.claude.com/docs/en/github-actions : `anthropics/claude-code-action@v1`, `@claude` comments, automatic review workflow, `--max-turns` and timeouts to cap cost, bots rejected unless listed in `allowed_bots` (prevents bot loops). Can use a subscription token (`CLAUDE_CODE_OAUTH_TOKEN`) or an API key. Using an API key would be metered, so the Max-token route is the only one consistent with the "no API billing" rule.
     - https://code.claude.com/docs/en/code-review : managed Code Review is Team and Enterprise only. It never approves or blocks. Not available on a personal Max plan. Whether Phill's account qualifies: UNVERIFIED.
     - https://code.claude.com/docs/en/claude-code-on-the-web#auto-fix-pull-requests : `/autofix-pr` watches a PR, answers review comments and CI failures, but cannot react to merge conflicts and counts against plan usage limits. Replies are posted under the user's GitHub account. Risky on repos with comment-triggered automation.
   - Why it may not help: this is the same loop that costs tokens now, moved to the cloud. It saves human attention only. Use only on small PRs, with the retry cap from item 1.
   - Proof: A/B on five small PRs: rounds and tokens versus the current process.

10. **Smaller PRs. Safe (rule), the biggest long-term gain.**
    - What: one behaviour per PR, no PR over about 400 changed lines or 15 commits without a spec. The 59-commit Synthex #1081 and 20-commit #1070 are the pattern behind groups A and B.
    - Proof: share of merged PRs with 8+ commits (15% now).

## 6. Standing rules for every builder agent (the "trained process")

1. Branch from current origin/main. Merge main in before asking for review. Never keep a PR open past 3 days without writing down why.
2. One coherent change per PR. If it passes about 15 commits or 400 lines, stop and split or write a spec.
3. Run the repo's exact CI list locally before the first push (use the ci-quality-parity skill for RestoreAssist; `ci_mirror.py` for the rest). RestoreAssist: test the branch merged with main.
4. Know which checks are required for this repo (table in Section 4). A red advisory check gets one note, not a fix loop.
5. A red check that was green yesterday with no code change is probably a new advisory or a main-branch change. Check main first. Do not edit the PR to chase it; raise one dependency PR.
6. Maximum 2 independent-review rounds, 3 CI-fix pushes, per PR. On the cap: stop, park the findings in PAIR-STATUS.md, tell Phill one line, move to other work.
7. If blocker counts rise across rounds, stop patching and write a spec (Synthex #1060 went 4, 5, 9, 8, 13).
8. Answer every bot thread once, in one pass, with the commit that fixes it. Do not push partial fixes that re-trigger the bots.
9. Do not move the head while a review is running. Do not click "Update branch" after a receipt exists.
10. Check the review lane with `lane_registry.py` before relying on it. Write the review expiry time into any handoff. Never run two gate runs at once on one machine.
11. A protected-paths failure means "ask Phill for the `human-required` label", not "edit again". An `action_required` run means "waiting for a person", not "failing".
12. Never say "green" for anything but GitHub's checks on the exact pushed SHA. Always say: draft or ready, the pushed SHA, and GitHub's result.
13. Only say "stuck" with a named blocker from groups A to G and what unblocks it.

## 7. What I could not check

- Tokens and Claude usage per PR. No per-session metering was available to me, so every token figure above is ESTIMATE or absent. The memory note (23/09) says 8 of 1,271 sessions used 36% of cache reads, which points to marathon sessions, not PR count. UNVERIFIED for PRs.
- Time lost inside the local release gate (pre-PR). Section 3E is from past notes; I did not measure how often each trap fires today.
- Unpushed local commits and stale worktrees. I did not scan the local checkouts.
- Why skills-library #116 is BLOCKED with no failing check (likely behind main with strict on, or the receipt status; unconfirmed).
- Why Unite-Group #1210 and CCW-CRM #325/#321 show mergeable UNKNOWN (GitHub may not have computed it).
- Why Synthex #1060's npm Audit is red while main's Security runs are green.
- Workflow run counts are capped: the GitHub API returned at most 500 PR runs per repo, so Synthex, Unite-Group, RestoreAssist and Pi-Dev-Ops cover only the most recent part of the 30 days. Failure percentages for those are approximate. Job-level failure counts used the failed-run listing separately.
- Closed-unmerged reasons (60 PRs) were not read.
- Whether managed Code Review is available on Phill's plan.
- Whether `pr_shepherd` runs on a schedule and what it covered. I saw the launchd job and state files only.
- The Mini and PC machines: only this MacBook was inspected.

## 8. Update 26 Nov 2026: green PRs missing only the release receipt

Eleven CleanExpo PRs had every check green and lacked only `nexus/release-receipt`. A side session ran the gate on each.

### Why receipts stopped appearing ([UNI-3575](https://linear.app/unite-group/issue/UNI-3575))
- The installed `~/.claude` checkout on this MacBook has been half-merged since 22 Nov. `bot_receipt.py` carries conflict markers, so `pr_shepherd` crashes on every run and its wrapper hides the crash.
- The mesh runner has no receipt step, so mesh PRs never get one.
- CARSI and cloud-session PRs have no receipt autopublish on this Mac.
- Proposed permanent fix is in UNI-3575; not built as of 26 Nov.

### Run release checks one at a time per repository
- Two `pr_release_gate.py issue` runs in the same repo at once (sharing one `.git`) failed with a bare "git command failed" (Unite-Group 1430). The same run passed alone. Run gate issues serially per repo; this extends rule 10 in Section 6.

### Result ([UNI-3576](https://linear.app/unite-group/issue/UNI-3576))
- PR_MERGE_READY (Codex review PASS, clean-env tests, receipt published, GitHub green on the exact head): Unite-Group 1427, 1428, 1429, 1430, 1432; skills-library 290 (P2 in UNI-3574); CARSI 1358 (merge is founder-only).
- Skipped as Tier 1, need Phill: RestoreAssist 2715 (NIR insurance claim panel), skills-library 259 (secrets and Supabase write gates), CARSI 1359 (learner XP eligibility), CARSI 1360 (learner personal data in retention report).
- Nothing merged. Full table: `~/session-handoffs/2026-11-25-ccw-optix-pickup.md`, "Overnight 25-26 Nov".
