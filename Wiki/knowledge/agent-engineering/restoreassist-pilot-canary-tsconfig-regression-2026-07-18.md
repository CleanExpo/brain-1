---
title: RestoreAssist Pilot Canary Tsconfig Regression 2026-07-18
created: 2026-07-18
updated: 2026-07-19
type: query
tags: [agent-engineering, nexus, ci, restoreassist]
sources:
  - ../../Outcomes/work-discovery/2026-07-18-0626.md
  - ../../Outcomes/shipit-control/2026-07-18-0634.md
  - ../../Outcomes/work-discovery/2026-07-19-0246.md
  - ../../Outcomes/work-discovery/2026-07-19-0333.md
confidence: medium
---

# RestoreAssist Pilot Canary Tsconfig Regression — 2026-07-18

## Evidence
- Work-discovery `nexus-work-discovery-2026-07-18-0626` records CleanExpo/RestoreAssist **Pilot tester canary** run `29596483839` with `secrets-gate` succeeded and `dry-run` failed.
- The same report says previous canary history had earlier successes, making this a fresh regression rather than a known permanent blocker.
- The candidate `nwd-20260718-0626-007` is classified L1/new with `approval_required=false`, rollback shape `report-only triage`, and explicit guardrails: no secret inspection, env mutation, workflow rerun, source edit, or deploy. In shorthand: no secret/env mutation from this gardener lane.
- The paired Shipit tick at `2026-07-18 06:34` reported no `DONE`, `BLOCKED`, or `NEED APPROVAL` items, so this page preserves the work-discovery signal without treating quiet Shipit output as closure.

## Playbook
1. Treat the failure as a **canary harness regression** until a failing log proves product-runtime impact.
2. Preserve the exact workflow/run ID (`29596483839`), job boundary (`secrets-gate` passed, `dry-run` failed), and discovery ID (`nwd-20260718-0626-007`) in any repair packet.
3. A safe next lane may inspect public CI logs and local configuration shape, but must not read secrets, mutate envs, rerun workflows, deploy, or edit production configuration without explicit approval.
4. If a later read-only scan shows the canary green again, mark this note superseded with pass evidence rather than deleting the regression context.
5. If the failure reproduces, split the packet into: `tsconfig/config-shape`, `canary script`, and `runtime dependency` hypotheses before changing code.

## 02:46 refresh

Work-discovery `nexus-work-discovery-2026-07-19-0246` keeps this lane in the current top 5 as `nwd-20260719-0246-002` with priority `116`: RestoreAssist **Pilot tester canary** run `29651836006` completed/failure after `secrets-gate` succeeded and `dry-run` failed because five Vitest suites could not load `tsconfig` (`Tsconfig not found`). The report keeps it L2/report-only: no secret inspection, pilot-account mutation, workflow rerun, source edit, branch, commit, push, deploy, DB/env mutation, or tester contact from gardener mode.

## 03:33 refresh

Work-discovery `nexus-work-discovery-2026-07-19-0333` keeps RestoreAssist run `29651836006` active as a top-two failed workflow packet: **Pilot tester canary/Pilot tester canary** completed with conclusion `failure`, failed job `dry-run#88099376104`, and URL `https://github.com/CleanExpo/RestoreAssist/actions/runs/29651836006`. The same discovery scan reports RestoreAssist local `main@9608e2cc` is behind `origin/main` by `242` with `1225` dirty entries, so canary repair must start with report-only evidence and workspace-preservation boundaries, not direct local mutation.

## 06:05 refresh
Work-discovery `nexus-work-discovery-2026-07-19-0605` ranks **RestoreAssist Pilot tester tsconfig failure** first in the daily execution plan (`nwd-20260719-0605-ra-pilot-tsconfig`, priority `94`, L2). It preserves the same evidence shape: run `29651836006`, dry-run failure, five pilot-tester packages unable to load `tsconfig`, and production smoke green. The top action is evidence/spec preparation, not source edit or env/secret/provider mutation. Safety marker: no new vendor/account/OAuth, no Nango, no secret/API-key inspection, no env/provider mutation, no deploy/public publishing from gardener mode; no deploys.

## 09:49 refresh
Work-discovery `nexus-work-discovery-2026-07-19-0949` keeps RestoreAssist **Pilot tester canary** run `29651836006` active as `nwd-20260719-0949-002`, priority `119`, level `L2`: the dry-run Vitest step remains failed while latest production smoke run `29665758451` and Vercel `restoreassist` / `restoreassist-sandbox` statuses are green. This reinforces the split between canary harness failure and production-health closure. Do not inspect secrets/env, rerun workflows, deploy, mutate provider/DB state, edit source, or contact testers from gardener mode.

## Missing knowledge element captured
The wiki had production-smoke observation and red-gate notes, but not a stable pattern for **pilot canary dry-run failures where the secrets gate passes**. This note keeps the gardener from either ignoring a quiet Shipit tick or escalating into secret/env mutation.

## Cross-links
[[knowledge/agent-engineering/production-smoke-observation-handoff-2026-07-18]] · [[knowledge/agent-engineering/restoreassist-pr-1974-dirty-gate-disposition-2026-07-18]] · [[knowledge/agent-engineering/shipit-work-discovery-reconciliation-2026-07-17]]
