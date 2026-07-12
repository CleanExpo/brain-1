---
type: session-digest
name: session-agent-a0
description: "You are the INTEGRATIONS & PRODUCT-FINALISATION specialist auditing RestoreAssist (Stripe, Xero, ABR, Google/Apple OAuth, Ascora, iOS Capac…"
project: competent-perlman-8fe7e3
branch: rls-coverage-guard-1326
session_id: agent-a0e172398cd37fe34
date: 2026-06-15
turns: 23u/35a
---

# Session digest — competent-perlman-8fe7e3 (2026-06-15)

## Intent
You are the INTEGRATIONS & PRODUCT-FINALISATION specialist auditing RestoreAssist (Stripe, Xero, ABR, Google/Apple OAuth, Ascora, iOS Capacitor). Working dir: /Users/phill-mac/RestoreAssist/.claude/worktrees/competent-perlman-8fe7e3 (repo …

## Tools used
Bash×22

## Conclusions (last assistant output)

Found a compliance inconsistency: S520 is referenced as both `S520:2015` (older edition) and `S520:2024` in the codebase. Let me pin down exactly where each appears.

I have everything I need. The codebase overwhelmingly cites `S520:2015` (50+ refs across scope/checklist/assessment generators) but a handful cite `S520:2024` — and a test asserts MOULD must match `/S520:2024/`. The actual IICRC S520 current edition is the 4th edition (S520:2024 / "S520-2024"), so the 50+ `:2015` references are the stale ones. This is a real compliance-output inconsistency. I hav…
