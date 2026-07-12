---
type: wiki
updated: 2026-07-05
---

# Research: Fable-Level Estate Audit (2026-07-05)

7-perspective discovery workflow (`wf_35050e1a-800`, 1.106M tokens, all claims file:line or official-URL grounded; journal retained in session transcripts) commissioned to answer: *what upgrades does the estate need to run at Fable level across Fable 5 / Opus 4.8 / Sonnet 5 / Haiku 4.5?* Full build-ready spec: `Pi-Dev-Ops/.spm/fable-estate-upgrade.md` (PR #514). Judge: 97/100 honest ceiling.

## Headline
**The doctrine layer is complete; the capability layer is dark.** FABLE_PLAYBOOK, Nexus wrapper, refusal-fallback guards at all 6 dynamic call sites — all shipped, all no-ops, because Fable 5 runs only in Phill's interactive seat. Every server default is Sonnet 5/Opus 4.8 or older; the `effort` parameter (the documented #1 lever, GA) is set on zero Anthropic calls; the distill pipeline is starved by `cleanupPeriodDays: 14`.

## Per-system drift (worst first)
- **Synthex**: retired Claude 3.x IDs in LIVE routes (nlp-analyzer.ts:149 etc. — failing now); 5 disagreeing routing layers on 4-6/4-6; BYOK validation pings `claude-sonnet-4-20250514`.
- **Unite-Group Nexus**: FOUR disagreeing model registries (4.5-era whitelist gates the central AI layer); judgment gates on opus-4-5; gpt-4o-mini/gemini-1.5 lanes violate the Anthropic-first mandate; Max-OAuth Claude-Code impersonation from a server route (compliance flag).
- **CARSI**: dual registries a generation apart; workflow-builder UI offers users retired claude-3-* models; LMS chat on gpt-4o-mini.
- **RestoreAssist**: dispatch doctrine already names fable-5/opus-4.8/sonnet-5/haiku-4.5, but executor (lib/anthropic-models.ts) still serves 4-7→4-6 — one-file fix.
- **Pi-Dev-Ops**: the reference implementation, with residual drift: Supabase seed pins `claude-sonnet-4-6` (overrides env), `_deploy.py:99` regresses Opus on rerun, 4 skill frontmatters stale.
- **Always-on layer**: Hermes brain = Codex gpt-5.5; 48 paused crons pin superseded IDs; operator-jobs inherits `claude-fable-5[1m]` for 60-second queue sweeps (no explicit --model).
- **Fabel Prompt Engineer**: fully current — the portfolio's reference implementation.

## First-source model facts (official pages, fetched 2026-07-05)
Fable 5 $10/$50, 1M ctx, Covered Model (30-day retention mandatory — keep client-data/PII lanes off it). Opus 4.8 $5/$25, recommended agentic default. **Sonnet 5 intro $2/$10 ends 2026-08-31** (+50% after). Haiku 4.5 $1/$5, 200K, no adaptive thinking. **"Fable Max window closes Jul 7-9" is officially UNSUPPORTED** (Tier-3 creator claim) — but the 06-12→07-01 suspension precedent is official; treat the window as closable without notice. Blind ID swaps 400 on temperature/top_p/budget_tokens/prefill; new tokenizer ≈ +30% tokens (re-baseline budgets). Corrects the availability contradiction between [[model-stack-doctrine-indydevdan-2026-06-30]] ("rug-pulled") and [[claude-fable-5-launch-2026-06-10]].

## The program (spec §9)
Wave 0 (Fable window, no code): Board memo for judgment-gate flips + Unite registry micro-spec. Wave 1 (Haiku, hours): break-fixes above + retention fix. Wave 2 (Sonnet, days): registry consolidation → tier bumps + effort plumbing + cost re-baseline. Wave 3 (Board-gated per RA-1099): flip adversary/board-synthesis/board-review/spec-critic/RA-judge to claude-fable-5 behind the existing refusalFallback→opus-4-8 guards; send_to_user on the Hermes/Telegram bridge.

Compliance rails: no Max-OAuth in third-party harnesses (Hermes's Claude lane = `claude -p` only, per [[claude-max-third-party-harness-ban]]); no Fable on client-data pipelines.
