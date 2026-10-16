---
type: wiki
title: Agent-engineering lessons from the REE build (Cloudroom cloud, 16/10/2026)
description: Reusable lessons — YouTube transcripts are bot-walled from cloud sandboxes (fetch read-only via room-cli mac run); the PR release gate cannot finish in a Cloudroom cloud sandbox (no container namespaces for CI-mirror services, codex bwrap fails); Cloudroom Codex threads work as independent reviewers; ugrep silently fails on long lines; resetMocks hollows collection-time mocks
updated: 2026-10-16
tags: [agent-engineering, cloudroom, release-gate, lessons]
---

# Agent-engineering lessons from the REE build (16/10/2026)

These are events: each was observed in this session.

1. **YouTube captions are bot-walled from cloud IPs.** The innertube API returns `LOGIN_REQUIRED`.
   - What worked: pipe a stdlib Python script into `room-cli mac run --stdin 'python3 - <ids>'`. It runs read-only on the Mac's home connection, using the ANDROID innertube client.
   - Batch 30 ids per call with a 2.5 s gap. Members-only videos come back `UNPLAYABLE`; don't bypass that.
   - Channel listing works from the cloud: `yt-dlp --flat-playlist`.

2. **The PR release gate can't finish in a Cloudroom cloud sandbox.**
   - Docker installs, but `docker run` fails: "Error creating mount namespace … operation not permitted".
   - Any CI job with `services:` (Synthex `integration-tests.yml`) therefore FAILs in `ci_mirror.py`, and `pr_release_gate.py issue` refuses a receipt.
   - The disk floor (20 GB) also exceeds the sandbox disk. `PR_RELEASE_GATE_MIN_FREE_GB` is the documented knob; it is not the forbidden human override.
   - **Do:** finish local proof + review in the cloud, bundle the branch (`git bundle` + `room-cli mac push`), and run the gate on a machine with Docker.

3. **`codex exec --sandbox workspace-write` dies** with "bwrap: No permissions to create a new namespace". A **Cloudroom-spawned Codex thread** runs commands fine and can author a schema-2 `reviewer-report.json` when given the gate brief + `independent_review._shell_run_facts(...)`.

4. **Independent review earned its keep.** Round 1 caught a P0 the builder missed: Jest `resetMocks: true` stripped implementations from mocks built in an `it.each` table, so the "unavailable" tests passed on a TypeError. Rule: build mocks inside the test, and assert the exact error.

5. **ugrep exceeds its complexity limit on long minified lines** and reports "not found". Use a Python matcher for page-text checks. A null result needs a positive control.

6. **Positive controls before trusting an empty result.**
   - The YouTube recency parser matched an old layout and silently found nothing.
   - The fallback-feed verifier was run against the old code first, where it correctly failed.

7. **The shared vault's Mac checkout carried 9,830 uncommitted changes** (16/10/2026). Ingest via new folders with their own OKF index instead of editing top-level `index.md` / `log.md`, so a later pull can't collide.

Related: [[ree-reverse-engineer-everything]] · [[second-brain-standard]]
