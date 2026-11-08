---
type: sketch
component: supabase-mcp-write-gate
status: fat-marker
created: 2026-07-29
---

# Sketch — should Supabase MCP write access keep bypassing the review gates?

## The incident that forced this

2026-07-28 02:54 UTC. An agent created `ClientPasswordResetToken` in RestoreAssist
**production** through the Supabase MCP. No branch, no PR, no independent review, no
release receipt — and **no code artifact on any machine**. Searched the MacBook, the
Mac Mini, and both the Codex and Claude session corpora, each with a passing positive
control. Nothing. The only trace was the schema itself and a divergence between
`_prisma_migrations` and `main`.

The table stored reset tokens **verbatim** with no unique constraint. Dropped
2026-07-29 on founder instruction. The write path is unchanged.

## Blast radius (measured, not assumed)

`list_projects` returns **10 ACTIVE_HEALTHY projects**, all writable from any agent
session with no per-project distinction:

| Project | Ref | What it holds |
|---|---|---|
| restoreassist-prod-2026 | `udooysjajglluvuxkijp` | live claims, 107 users, 17 reports |
| Unite-Group | `lksfwktwtmyznckodsau` | the CRM / Mission Control prod DB |
| ATO | `xwqymjisxmtcmaebcehw` | tax-return intake |
| ITR-Dimitri | `vmkqrzpbeefaruhfhsow` | tax data, TFN-adjacent |
| Synthex | `znyjoyjsvjotlzjppzal` | internal platform |
| Pi CEO | `zbryrmxmgfmslqzizsto` | orchestration state |
| Phills CRM | `qwoggbbavikzhypzodcr` | customer data |
| + 3 others | | |

## The write surface

`apply_migration` · `execute_sql` (DDL and DML) · `deploy_edge_function` ·
`create_branch` / `merge_branch` / `reset_branch` / `delete_branch` ·
`create_project` · `pause_project` · `restore_project`

Every one bypasses: the PR release gate, independent review, the exact-SHA receipt,
`prisma migrate` provenance, and CI entirely. None leaves a git artifact.

## Why the existing gates cannot see this

The estate's controls are all **code-side**: `pr_release_gate.py` hooks `Bash`, the
merge law binds commits, `route-safety-scan` reads route files. An MCP tool call is
none of those. It is a network request from inside the agent, and no hook in
`settings.json` intercepts MCP tools other than the narrow egress matcher.

Precedent already recorded: the same shape as `estate-sync` pushing to `main` — but
worse, because a push at least leaves a commit.

## The shape of the answer (fat marker)

```
   agent wants to write to a prod DB
              |
       [ SOMETHING HERE ]   <-- TBD: what, exactly?
              |
        write proceeds / is refused
```

## TBDs — the leaves this grill must resolve

1. **Scope of restriction** — all writes? DDL only? all projects, or a named prod set?
2. **Mechanism** — read-only credential, a PreToolUse hook on `mcp__*Supabase*`, a
   deny rule in `settings.json`, or policy-only?
3. **Where legitimate schema change goes instead** — Prisma migrations through a PR?
   Supabase database branches? The `fable-engine` skill already mandates branch-first
   on `lksfwktwtmyznckodsau`.
4. **Break-glass** — is there an incident path where an agent SHOULD write to prod
   directly, and how is it authorised?
5. **Detection** — how would we know next time? Compare `_prisma_migrations` against
   the repo migration dir on a schedule?
6. **Blast-radius reduction** — does one MCP connection need to reach all 10 projects?
7. **Retro-scan** — are there other unaccounted-for migrations across the other 9
   projects, or was RestoreAssist the only one?

## RABBIT HOLES

_(to be filled by the grill)_

## NO-GOS

_(to be filled by the grill)_
