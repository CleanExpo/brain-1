---
type: session-digest
name: session-agent-a6
description: "Research two things and return a decision-grade assessment. Use WebSearch and WebFetch heavily — this is mid-2026, the model is likely newe…"
project: isolated-task
branch: research/openshell-agentic-blueprint
session_id: agent-a6adfa3a9d012dc9e
date: 2026-06-29
turns: 16u/32a
---

# Session digest — isolated-task (2026-06-29)

## Intent
Research two things and return a decision-grade assessment. Use WebSearch and WebFetch heavily — this is mid-2026, the model is likely newer than your training cutoff, so DO NOT answer from memory; verify everything against live sources an…

## Tools used
WebSearch×8, WebFetch×5, ToolSearch×1

## Conclusions (last assistant output)

I have enough to compile the decision-grade report. No conflict resolution needed beyond flagging one base-architecture discrepancy. --- # Local Agentic-Harness Assessment — Mac mini M4 (10-core, 24 GB), coexisting with RestoreAssist **Usable RAM budget assumed: ~12–16 GB** (macOS + RestoreAssist consume the rest of the 24 GB; the local model + its KV cache must live inside this). ## 1. One-line …

Already covered in section 2, but here is the focused addendum with rigorous total-memory accounting. --- # Addendum — Ornith-1.0 31B-dense & 35B-MoE on a 24 GB M4 (coexisting with RestoreAssist) **Budget:** ~12–16 GB usable for **weights + KV cache + inference overhead** combined. Total memory math below — fit is NOT judged on weights alone. **Rule applied:** - KV cache at 16–32K context adds **…
