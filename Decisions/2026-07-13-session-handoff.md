# Session Handoff — 2026-07-13

Handoff for the ecosystem-overhaul + Academy session (origin session `eca0d330`). Everything agent-actionable is **done**; what remains is **founder-only**. A fresh session can start from this page.

## TL;DR
- **Overhaul autonomous queue = DRAINED.** 12 hygiene PRs merged, ~16 GB reclaimed, cross-model validator built, weekly LLM-docs monitor scheduled, security reality-checks complete, Max-Plan efficiency diagnosed.
- **ATO secret exposure = REAL** → tracked as **Linear [UNI-2360](https://linear.app/unite-group/issue/UNI-2360)** (Urgent). Off CLI.
- **CCW-CRM = FALSE ALARM** (DO-hosted, Prisma/pg, no service-role key) → no rotation.

## Done this session (durable)
| Item | Where |
|---|---|
| Academy knowledge base — 383 sources / 12 domains | `~/2nd-brain/Wiki/knowledge/` (corpus-uploaded, 356/356 on Margot) |
| 13-repo hygiene sweep — 12 PRs merged | memory `ecosystem-overhaul-2026-07-12` |
| Worktree pruning ~16 GB | Synthex/CARSI/Unite-Group local disk |
| Cross-model validation gate | `~/2nd-brain/scripts/cross-model-validate.mjs` (Ollama gpt-oss:120b-cloud) |
| Weekly LLM-docs monitor | routine `trig_01K9XDic4HztsKtQ2J1hKoXQ` (Mon 07:00 Brisbane) |
| ATO/CCW security reality-checks | ATO→UNI-2360; CCW cleared |
| Max-Plan efficiency diagnosis | `Decisions/2026-07-13-max-plan-efficiency-finding.md` |
| Git-history purge runbook (prep) | `Decisions/2026-07-12-git-history-purge-runbook.md` |
| Portfolio hygiene queue | `Decisions/2026-07-12-portfolio-hygiene-queue.md` |
| WIP protection (4 dirty checkouts) | `~/portfolio-wip-backups/2026-07-12/` |

## Pending — ALL founder-only
1. **ATO key rotation** — Google AI + Xero + Supabase, update Vercel env, redeploy. → **UNI-2360** (needs provider consoles).
2. **Max-Plan capacity decision** — the fleet auths every Anthropic call through ONE Max OAuth cred (`Pi-Dev-Ops/app/server/session_sdk.py:266`); no account rotation, so one account's cap stalls the fleet while other Max plans idle. **Recommendation: add batch capacity via Anthropic API (ToS-clean), keep Max for interactive.** NOT autonomously buildable (auth + ToS-sensitive). Detail in the Max-Plan finding doc.
3. **Git-history purge** — coordinated maintenance window; runbook ready (Synthex first, then DR-NRPG+DR, CARSI, RA; CCW+ATO only AFTER rotation).
4. **CARSI catalog reconcile** — branch `wip/carsi-catalog-review` (21ca0adb) is 97 commits behind origin/main + catalog diverged → MANUAL merge, never auto.
5. **Commit UG / DR-NRPG feature WIP** — real work on their own branches; founder commits.

## Standing gotchas (carry forward)
- **Verify against fresh origin/<default>, never the stale local checkout** (CARSI 97 / CCW 181 / UG 137 commits behind → several "findings" are already fixed upstream).
- **Reference-check before deleting** any "safe" file (DR's config/mcp/complete.json + .claude files were referenced).
- **Agent CANNOT rotate keys / self-approve PRs** without explicit founder naming; RA also enforces "all conversations resolved".
- gitleaks CI added to CCW/ATO/DR/nexus is report-only/continue-on-error (fails on history until purge; harmless).

## Key memory files
`ecosystem-overhaul-2026-07-12`, `brain1-academy-knowledge-layer`, plus the CARSI/RA/Synthex cluster in MEMORY.md.
