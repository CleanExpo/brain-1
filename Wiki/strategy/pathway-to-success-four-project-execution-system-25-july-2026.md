---
title: Pathway to Success — Four-Project Execution System — 25 July 2026
created: 2026-07-25
source: import
---

# Pathway to Success — Four-Project Execution System

Date: 25/07/2026
North Star: Unite Group acquired for AUD $2B by 30/06/2028.

Canonical detailed artefacts:
- `Wiki/pathway-to-success-2026-07-25.md`
- `Wiki/pathway-to-success-2026-07-25.json`

The structured plan validates successfully with 20 moves, 5 branch points and 9 win conditions.

## Current execution truth

- Local Claude CLI 2.1.219 and Codex CLI 0.145.0 both produced verified heartbeat responses.
- Tailscale reaches `unite-mac-mini` directly at 100.107.147.59 in 81 ms; SSH and Screen Sharing ports are open. SSH authentication is not established, so the Mac mini is reachable but not yet an execution worker.
- CARSI exact v4 specification is frozen at `4b9bbdd0…`; a mandatory standalone Codex review is running. Implementation remains blocked until review and Judge gates close.
- Unite-Group PR #914 is CI-green. PR #913 is blocked by the active-lockfile audit and must follow #914. M14A controller verification remains permission-blocked.
- RestoreAssist candidate `b0b4e3b0…` passed source review, but immutable manifest verification, Xcode/Swift, physical LiDAR/Keychain, live storage/Postgres and migration gates remain.
- Synthex PRs #815/#817/#818/#819 are CI-green; #816 is a blocked major Sharp upgrade. An independent decision pack is running for dependency compatibility and the OPEN-TRUE RLS/Redis integrity scope.

## Operating boundary

Work proceeds in clean isolated worktrees with immutable manifests and independent review. Dirty canonical repositories remain untouched. Merges, production deployments, migrations, credentials, spend and external commitments remain founder-approved only. Weekly completion must connect engineering output to sourced client, activation, retention, conversion or defensibility evidence.
