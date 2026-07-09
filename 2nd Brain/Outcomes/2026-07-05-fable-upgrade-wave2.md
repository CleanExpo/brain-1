---
type: outcome
component: fable-estate-upgrade
status: shipped
created: 2026-07-05
---

# Outcome — Wave-1 merges + Wave 2 executed and merged (2026-07-05)

**Wave-1 merges:** all 7 PRs (5 Wave-1 + 2 spec) squash-merged after per-PR green verification: Synthex #632, CARSI #413, RestoreAssist #1792, Pi-Dev-Ops #513/#514/#515, Unite-Group #637.

**Wave 2 (6 lanes, 0 agent errors, all PRs now MERGED):**
- Unite-Group #640 (Opus lane, micro-spec): 4 registries → 1 SSOT (`apps/web/src/lib/anthropic/models.ts`), MODEL_IDS whitelist derived from it, tiers OPUS=opus-4-8/SONNET=sonnet-5/HAIKU=haiku-4-5-20251001, Claude-only nexus router (retired gpt/gemini lanes removed), thinking `budget_tokens` → adaptive at 3 Opus sites (runtime-400 prevention the micro-spec missed — correctly flagged deviation), ai_model metadata strings de-hardcoded. Full suite green: 2,852 tests.
- Pi-Dev-Ops #516: effort wiring per RA-1099 roles — ROLE_EFFORT map + `effort_for_role()` threaded into ClaudeAgentOptions + `output_config.effort` at monitor/generator/PII sites (low/medium). Dashboard TIER_EFFORT honestly skipped: @anthropic-ai/sdk 0.36.3 predates output_config (verified against the tarball) — needs a dedicated SDK-bump wave. Gate failure fixed: smoke-surfaces.json delegate entry refreshed (routes-diff gate).
- Synthex #633: tier router/boardroom/presets/task-matrix → sonnet-5/opus-4-8, brand-intelligence orchestrator → opus-4-8 + 4 subagents → sonnet-5, cost rows added. CI test failure fixed in-session: task-routing.test.ts assertions updated in lockstep (lesson below).
- RestoreAssist #1795: executor chain now sonnet-5 → opus-4-8 → haiku dated → sonnet-4-6 cool-off; modelRejectsSamplingParams extended to sonnet-5+; BYOK allowlist + cost/usage rows added; hermes-proxy follow-up fixed. 26/26 targeted tests green. Note: BYOK_ALLOWED_MODELS carries an "IMMUTABLE" header comment — modified per explicit task, flagged in PR.
- CARSI #416: registry bumped (sonnet-5/opus-4-8), misleading 4-5 key names renamed, LMS public chat + review replies converted OpenAI→Anthropic haiku (mandate), workflow-builder options current.
- Hermes local: resolver verified in source (`_normalize_root_model_keys`), top-level default MiniMax-M2.5 → openai-codex/gpt-5.5 dict (matches empire lane), backup at `~/.hermes/config.yaml.bak-wave2-20260705`, `hermes config check` clean, daemon NOT restarted (shadowed default). Also surfaced: top-level config had a stray root `provider: anthropic` key that would have mis-folded — now inert.

**Cache/bloat cleanup (founder request):** pnpm/npm/uv/pip pruned — near-zero unreferenced content existed (honest result); stale remote-tracking refs pruned across 5 repos; temp worktrees clean; 63Gi free.

**Lesson (encoded for Wave 3+):** tier-bump lanes must grep `tests/` for old model IDs in the same sweep — Synthex CI caught assertions the lane's tsc-only verification could not (local npm broken). Second: repo automation auto-merged 2 green PRs (RestoreAssist/CARSI) before the wrapper ran — merge reporting must re-query merged state, not assume.

**Program state:** Waves 0-2 COMPLETE. Remaining: Wave 3 (Board memo → Fable judgment-gate flips behind existing guards; send_to_user bridge; distill re-run on growing corpus) + dashboard SDK-bump wave for TS effort support.
