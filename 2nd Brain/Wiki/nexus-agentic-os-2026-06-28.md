---
type: wiki
updated: 2026-06-28
---

# Nexus Agentic OS — commissioned 2026-06-28

The Hermes Workspace operator console (the "internal CLI + multi-screen GUI") is live and the
web Command Centre is bridged to it. Built on Chase AI's 4-level Agentic-OS model. Full record:
memory `operator-console-commission`; specs in `~/pi-seo-workspace/unite-group/docs/specs/2026-06-28-*`.

## CANONICAL FOUNDER IDENTITY (read this first)

The founder's canonical auth identity is **`70608186-a487-4efb-ae8a-71bd0dbfa151`** = `contact@unite-group.in` (his login). The old id **`c3f32c79-…` is deprecated**. The web CC, all founder-scoped tables, the presence bridge, and (now) the Vercel `FOUNDER_USER_ID` (all targets) key on `70608186`. On 2026-06-28 all operational data (14 credentials, 20 cc_tasks, contact, advisory) was migrated `c3f32c79→70608186`; the 6 duplicate legacy businesses were deleted; the unique `ato` business was rehomed. Anything (Margot, crons) using `c3f32c79` is wrong — use `70608186`. The web CC reads founder data by `auth.uid()`, not `FOUNDER_USER_ID`.

## What's live

- **Operator console** — `apps/workspace` (Hermes Workspace, vendored zero-fork of `outsourc-e/hermes-workspace` fronting Nous `hermes-agent`). Runs via `apps/workspace/start-operator.sh` under LaunchAgent `ai.hermes.workspace` (:3000); gateway `ai.hermes.gateway` (:8642); dashboard `ai.hermes.dashboard` (:9119). Node 24 (nvm) required; build with `pnpm build`, run `node server-entry.js` (NOT `pnpm start`).
- **Execution on PLANS not keys (cost-critical)** — gateway primary `nous`/kimi, fallback `openai-codex`/gpt-5.3-codex. The OpenRouter/Perplexity metered fallbacks were removed from 4 config places (`fallback_providers` + legacy `fallback_model`, in both top-level and profile config.yaml). Margot realtime/research roles repointed off `openrouter:perplexity` to `nous`. Metered keys (anthropic/gemini/minimax/openrouter) stay registered but dormant. See [[hermes-agent]].
- **Web CC ↔ gateway bridge** — presence-heartbeat: `apps/autopilot-runner` writer (LaunchAgent `ai.hermes.presence`) dials OUT to prod Supabase `operator_agent_presence` every 15s, probing the live gateway (:8642/health) and folding state into `capabilities.gateway`. The deployed CC reads it by `auth.uid()`; the operator-gateway page shows AGENT **connected**. Outbound-only, no port exposed.
- **OKF knowledge layer** — the 2nd Brain is Open-Knowledge-Format compliant: `index.md` in every folder + CLAUDE.md nav. Generator `~/pi-seo-workspace/unite-group/apps/workspace/scripts/okf-index.py`; auto-refreshed after quick-run + (this skill) wiki-ingest. See [[okf-knowledge-layer]] if present.
- **Skills Browser** — 119 skills via a local-truth fallback (reads `~/.hermes/skills`); specialised skills symlinked into `~/.hermes/skills/nexus/` (judge, spm, session-handoff, resume-from-handoff, video-director, brand-video, faceless-video, readiness-architect — the last created this session).

## Gotchas worth keeping

- Vercel API `GET /env?decrypt=true` returned ENCRYPTED envelopes (`eyJ2Ijoi…`) for the zenithfresh token — use `vercel env pull` for real plaintext.
- Shipped to main via PRs #531/#532/#537 (CI-green); #533 closed as superseded (its redaction already in main via #527).

## Cross-refs

[[unite-group-nexus-architecture]] · [[hermes-agent]] · [[nexus-prod-migration-reconcile-2026-06-28]] · [[founder]] · [[operational-priorities-q2-2026]]
