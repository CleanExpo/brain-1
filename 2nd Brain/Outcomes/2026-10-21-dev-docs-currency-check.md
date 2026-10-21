---
type: outcome
component: dev-docs-currency
status: shipped
created: 2026-10-21
---

# Dev docs currency check for in-flight work — 21/10/2026

Founder ask: "start checking for latest develop docs and storing them in the 2nd brain and use /spm to make
sure we are implementing and using the latest documents, updates, agents, and skills for those tasks also".
Ran as an `/spm` micro lane (T1, judge 88 APPROVE EXPERIMENT, local only).

## Done

- Snapshots stored under `Research/dev-docs/2026-10-21/` (10 vendor llms.txt indexes via PDO
  `llm_docs_sync.py` unchanged; DeepSeek HTML-only, recorded `not_llms_txt`), plus task pages for OpenRouter,
  Telegram, Railway, GraphQL, Claude Code / Codex changelogs and Anthropic deprecations.
- Per-task verdicts on [[dev-docs-currency]]. Four DRIFTs found and routed, none patched into a reviewed head:
  1. Money fix: Telegram `/resume` has no sender check (any chat member could re-enable spend) → money agent.
  2. Safety branch: vendored graphql-core 3.2.6 has two high advisories (fixed 3.2.12); Railway project-token
     header and HTTP-200-with-errors shape → safety agent.
  3. Race fix: Codex round 3 found a flooded pipe skipped the deadline → fixed in PDO 91f86a77, control 7 proves it
     (old head still draining at 10 s, new head stops at 0.31 s), local gate 26/26, Codex round 4 running.
  4. Retired-models list stale by 8 IDs (incl. `claude-sonnet-4-5-20250929`, retires 30/11/2026). No tracked
     library file uses them (one comment). Refreshed list saved at
     `/private/tmp/claude-501/-Users-phillmcgurk/1aea2f86-c309-4d5d-aadc-fc9c6829bcf2/scratchpad/retired-models.after-20261021.txt`;
     library file restored to its original bytes.
- Recall control (`brain.js find`): "dev docs currency" now returns the page; three narrower queries
  (telegram resume, graphql-core advisory, retired sonnet 4.5) still return older notes.

## Still missing

- Library release of the refreshed `scripts/retired-models.txt` (push = merge → needs its own Codex review +
  receipt).
- Weekly recurrence (skill-freshness Step 6); OpenRouter account tier unproven.
- The four routed fixes land only when their branches pass review; merging is Phill's.

## Approval needed

None for this note. Merges of the money fix, safety branch and race fix are founder-gated.
