---
type: outcome
component: fable-estate-upgrade
status: shipped
created: 2026-07-05
---

# Outcome — Gap-closer 1 + Wave 1 executed (2026-07-05)

**Gap-closer 1 (CLOSED):** count_tokens-via-API was unavailable (no confirmed non-OAuth key; credential-prefix classification policy-blocked), so the baseline was computed empirically from 1,197 local session JSONL files. Finding: transcripts never persist thinking blocks but `output_tokens` bills them → the measurable number is **billed-output amplification**, which is what cost dashboards need: opus-4-8 ≈ 2,210 tok/1K visible chars (~5.5× old-gen, effort defaults high), sonnet-4-6 ≈ 634, sonnet-5 ≈ 599, fable-5 ≈ 512, opus-4-7 ≈ 386. Fable 5/Sonnet 5 are cheaper per visible char than Sonnet 4.6 on this workload despite the official +30% tokenizer. Baseline committed to spec addendum (PR #514, commit on `spm/fable-estate-upgrade`).

**Wave 1 (5/5 lanes, 0 errors, all verified by orchestrator spot-checks):**
- Synthex PR #632 — 17 files: all live claude-3.x sites → haiku-4-5/sonnet-4-6, BYOK probe → haiku-4-5-20251001. Verified 28+/28- diff.
- CARSI PR #413 — workflow-builder retired claude-3 options replaced (default sonnet-4-6); shared-package registry aligned to 4-6 family; full tsc clean on changed files.
- RestoreAssist PR #1792 — Margot chat + photo-classify 4-5→4-6, retired 3-5-sonnet/haiku refs → current; tests updated in lockstep. Flagged follow-ups: hermes-proxy route + usage pricing key still 4-5.
- Pi-Dev-Ops PR #515 — migration.sql seed → sonnet-5 (verified in diff), _deploy.py MODEL_MAP → opus-4-8 (verified), Haiku dated-form standardisation, frontmatter-schema example fixed.
- Unite-Group PR #637 — autopilot-runner src spawns pin `--model claude-sonnet-5`; 160/160 tests pass, tsc clean.

**Local machine (done directly):** `cleanupPeriodDays` 14→365 (validated JSON) — distill starvation fixed; live runner dist (`~/Unite-Group-runner/.../dist/`, git-ignored) patched with the same `--model claude-sonnet-5` pins, and `claude --model claude-sonnet-5 -p` smoke returned OK; 4 skill pins (pm-core/margot-align/production-gate/qa-lead) → claude-sonnet-5.

**Blocked/deferred:** JSONL archive cron denied by policy (persistence not user-authorized) — 365-day retention alone covers the need; escalate only if retention proves insufficient. Hermes top-level shadowed default deferred to the Wave-2 Hermes lane (live-daemon edit needs a restart test; currently a no-op behind the empire profile).

**Next action:** merge the 5 PRs after CI greens (none auto-merged), then Wave 2 per spec §9 (registry consolidation → tier bumps + effort plumbing) and the Wave-3 Board memo.
