---
type: wiki
name: Canonical brain tree — which wiki, which docs fetcher, how all machines read it
description: Which wiki tree is canonical for the second brain, the one vendor docs fetcher to keep, Mini clone sync plan, 15 GB photo tree, how MacBook Mini and PC reach the same brain
updated: 2026-10-22
---

# Canonical brain tree

Decision basis: [[nexus-mission-control/05-knowledge-second-brain]] (D5) plus recon on 22/10/2026.
Status: **recommended, not yet executed** — moving files and syncing the Mini are separate, reversible steps below.

## The calls

| Question | Call | Why |
|---|---|---|
| Canonical knowledge tree | `~/2nd-brain/2nd Brain/` (this vault: `Wiki/`, `Sources/`, `_system/brain.js`) | Only tree with a deterministic index (OKF), a one-section retriever (brain.js), write/lint skills and a bench |
| `~/2nd-brain/Wiki/` (repo root, 15 GB) | Retire as a knowledge store | ~15 GB is `Wiki/knowledge/remediation-restoration` job photos (HEIC/JPG), not text; ~659 markdown files to diff and fold in |
| Docs fetcher | Keep **vault `Wiki/vendor-docs/`** (official sources, dated) | Retire Mission Control `llm_docs_sync` copy; fold the Mini weekly scout (`feat/vendor-docs-weekly`) into writing here |
| Retrieval | `nexus-recall` → `brain.js find` (one section, then drop) | Extend, don't add: freshness warning, source path + fetched date on every answer |
| MCP server `second-brain-mcp` | Point at the canonical tree or freeze | Today it serves `./Wiki` (the tree being retired) — two engines over two trees |

## Machine reach

All three machines read the same git repo `CleanExpo/brain-1`, pulled at session start and on a schedule; `brain.js` runs locally; a stale index is refused, not served.

Observed 22/10/2026:
- MacBook vault HEAD `7839192`, 9,851 uncommitted files (the photo tree).
- Mac Mini clone at `/Users/phill-mac/2nd Brain` (internal drive — breaks the SSD-only rule): 553 uncommitted, 1 commit not pushed, 35 behind `origin/main`. **Not auto-synced** — a pull would collide with that work.
- Windows PC: not checked.

## Steps (each reversible, in order)

1. Mini: bundle the clone's unpushed commit + uncommitted diff to `/Volumes/Mini Mini 2T Storage/Archive/`, then re-clone brain-1 onto the SSD and point the Mini's skills at it. Needs Phill's OK only if the 553 changes turn out to be someone's live work.
2. Photos: move `Wiki/knowledge/remediation-restoration` media to the Mini SSD, leave pointer stubs; diff the 659 md files into the vault.
3. Docs fetcher: land the scout's output path as `Wiki/vendor-docs/`; retire `llm_docs_sync`.
4. MCP: repoint `second-brain-mcp` to the canonical tree.
5. Schedule `git pull --ff-only` + `brain.js check` on each machine.
