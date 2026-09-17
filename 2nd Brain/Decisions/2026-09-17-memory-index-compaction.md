---
type: decision
component: memory-index-compaction
status: pending-founder
created: 2026-09-17
queue: AQ-013
---

# Shrink the agents' memory index (MEMORY.md)

**Recommendation: yes. Merge closed-incident lines into one line per topic. Nothing gets deleted.**

## Why

- **What the file is:** `~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md`, the list every
  agent session loads at start. It is **20.7KB** against a **17.1KB** target, and sessions can
  only read 24.4KB. Past that, the last entries are silently cut off.
- **Who keeps flagging it:** the daily skill-watch report ([[skill-watch]]) and a harness
  warning after every memory write.

## What an agent would do

1. Back up the file to `MEMORY.md.bak-2026-09-17`.
2. Merge lines about the same closed incident into one line with several links. Candidates:
   - the phone-gate "wrong cause" chain;
   - overnight DPBVRS;
   - automation recovery (11/06);
   - ecosystem overhaul (12/07);
   - old Unite-Hub purge and dated overnight runs.
3. Shorten long bolded hooks to one clause each.
4. Keep **every link**. The topic files themselves are not touched.
5. Check the result: size under 17.1KB, and a count showing the number of `](` links unchanged.

## Your choice

| Choice | Result |
|---|---|
| **Yes (recommended)** | The agent compacts it, checks it and reports the link count before and after |
| No | The index keeps growing, and new memories near the end stop loading once it passes 24.4KB |

**To answer:** reply `AQ-013: yes` or `no`.
