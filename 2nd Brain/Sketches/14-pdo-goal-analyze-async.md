---
type: sketch
component: pdo-goal-analyze-async
card: M-PDO-GOAL-ANALYZE-ASYNC
branch: feat/mission-goal-context-20261108 @ 5c3ad89 (unpushed)
created: 2026-11-08
---

# Sketch: Pi-Dev-Ops goal analysis, submit then poll

## Problem (observed 08/11/2026)
A real goal ("Finalise RestoreAssist for Stage 1") takes 57-107 s to analyse on
claude-sonnet-5 via claude --print (47k-char prompt, ~16.5k chars of clean JSON out).
The dashboard proxy waits 100 s (Vercel maxDuration 120 s). Every real goal therefore
falls back to placeholder drafts. No timeout fits honestly.

## Fat-marker shape

    [Goal form] --POST analyze--> [API: create job, return job id fast]
         |                                  |
         |                          [background task: gather evidence -> model -> drafts]
         |                                  |
         +--GET job/<id> every few s--> [job state: queued | running | done | failed | lost]
         |
    [Waiting state: elapsed time only] -> [Draft review] -> existing "File to Linear" (unchanged)

## Known pieces to reuse
- Existing analyze_goal() does the work unchanged; only the transport changes.
- Evidence packets already persist to .harness/goal-context/ (create-only, hashed).
- Dashboard already has a truthful elapsed-time waiting state.
- Proxy already streams SSE paths without timeout (sessions logs) - alternative transport.

## TBD (to grill)
- Where job state lives (memory / disk / Supabase) and what restart does.
- Poll vs SSE.
- Duplicate submit / idempotency key.
- Model deadline once the proxy no longer binds; cancellation.
- Who may read a job (auth, tenancy).
- How the connected Done check C1 proves it.
- Effort/thinking wiring (provider_execution.py is frozen).

## RABBIT HOLES
- Effort/thinking wiring for claude --print (decide with runner unfreeze).
- Which live scheduler runs the daily clean-up.

## NO-GOS
- Goal-only model runner. Result files on disk. Pre-merge live migration. Raising proxy/Vercel limits.

Resolved by grill: ../Grills/14-pdo-goal-analyze-async.md
