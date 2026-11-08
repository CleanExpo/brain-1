---
title: TradeHall CI mirror concurrent cleanup hazard and vars condition mismatch — 11/10/2026
created: 2026-10-11
source: capture
---

Verified locally 11/10/2026 in /Users/phillmcgurk/.codex/worktrees/tradehall-next-design-pass/TradeHall, source b1a7832f79280ee92422bf959972893a9419a6c3. Shared ~/.claude/skills/pr-release-gate/scripts/ci_mirror.py lines995-999 computes current untracked paths minus start snapshot and unlinks them, assuming mirrored-step ownership. It deleted a concurrently authored .harness/pipeline/tradehall-verification-startup-classifier/spec.md; log explicitly 'cleaned ... (written by a mirrored step)'. Spec was recovered exactly from native Read tool output, SHA25613eb69d17988b28bbce5c636a3443f41297fea2ebae92360fed80e7ebd5d862a. Interrupted cold review retained; no admission accepted. Avoid concurrent edits while mirror runs; use dedicated disposable checkout and preserve unrelated work. Independent issue: Ctx.condition path regex excludes vars; unsupported expression exception returns True. Repo variable list was empty, so workflow if vars.TH_BROWSER_JOB == 'on' should skip browser job, but mirror ran it. Actual mirror exit0, 472 tests/164 syntax/disposable PostgreSQL integration and browser controls passed locally. This is not GitHub/hosted release proof. No shared validator patch, gate waiver or hosted activation performed.
