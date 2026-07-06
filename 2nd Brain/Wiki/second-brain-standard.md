---
type: wiki
updated: 2026-07-06
description: "The estate standard for every second brain — ours and each per-project brain Margot builds. ARMS map, OKF index, deterministic retrieval before the model, prove-it gate."
---

# Second-Brain Standard (estate + Margot per-project brains)

The doctrine every second brain in the estate follows — the main vault, and each
per-project brain Margot Intelligence builds (RestoreAssist, Synthex, CCW, CARSI,
Unite-Group Nexus, and future client brains). Derived from
[[../Sources/2026-07-06-second-brain-arms-principles|the ARMS source]] applied to our stack.
Related: [[agent-memory-patterns]].

## The four layers (ARMS) every brain must map

1. **Applications** — what's connected (MCP / API / CLI). Audit both ways: missing
   connection = untapped automation; unused connection = live risk, disconnect it.
   Owned by `context-cockpit` + `connections.md`.
2. **Routines** — scheduled background work (cron, LaunchAgents, Hermes, CCR routines).
   A routine nobody remembers is a retirement candidate. Owned by `curator-scheduled-tasks`.
3. **Memory** — files + notes + indexes. The test: can *code* locate the right file from
   the index alone, without a model call?
4. **Skills** — reusable capabilities, each visible and traceable to the files/routines
   it touches. Owned by `skills/index.md` + `skill-authoring-standard`.

The graph/visual of these four is ~30% of the value — use it to walk clients through
their brain (CCW-class deliverables). The other 70% is retrieval being measurably
faster and cheaper than default.

## The retrieval ladder (cheapest tier first)

| Tier | What | Cost |
|---|---|---|
| 0 | Always-loaded index (MEMORY.md, skills/index.md, OKF root index) | free — already in context |
| 1 | **Deterministic code**: `node "~/2nd Brain/2nd Brain/_system/brain.js" find "<question>"` — scores every index line without opening files, opens ONE file, returns the answering section | ~10ms, ~2–6KB |
| 2 | Semantic: Margot corpus (`deep_research` with `use_corpus: true` against the file-search store) | one Gemini call |
| 3 | Model-driven Grep/Glob/Read across the workspace | the expensive default |
| 4 | Outward research (margot deep research, Exa, WebSearch) | minutes |

Never start at a higher tier than the question needs. A tier-1 miss is a signal to ADD
THE MISSING INDEX LINE, not to silently fall through to tier 3 forever.

## The four non-negotiables for any new project brain

1. **OKF index layer** — `index.md` per folder, regenerated idempotently by
   `~/Unite-Group/apps/workspace/scripts/okf-index.py <root>` (hand-authored indexes
   without the `okf:generated` marker are preserved).
2. **The one habit** — every new fact gets a file AND an index line in the same step.
   The index can never drift from reality.
3. **Deterministic retrieval** — `brain.js find --root <project-root>` works against any
   OKF-indexed tree. `brain.js check --root <root>` is the drift lint; run it in the
   project's routine/CI. Drift found = fix now ("an index that lies is worse than no index").
4. **Prove-it gate** — a `brain-bench.json` of real project questions with expected
   files; `brain.js bench` must pass before the brain is called done, and stays
   rerunnable anytime. If the brain doesn't clearly win on speed/bytes, keep optimising.

## Margot Intelligence's role per project

- **Seeding**: `margot deep_research` fills the project's `Sources/` with credible,
  cited material (via `source-ingest` discipline).
- **Semantic tier**: today ONE corpus — `margotunitegroupcore` file-search store —
  synced from this vault by `margot-align` (sync_wiki_to_supabase.py). Per-project
  stores are cut only when a project needs isolation (e.g. client-facing CCW data
  must not share a store with internal estate context).
- **Sync cadence**: `margot-align` weekly or after major wiki updates, so the semantic
  tier never lags the deterministic tier by more than a week.
- **Client deliverable**: for client brains, the ARMS graph walkthrough is part of the
  handover — it communicates the system better than a folder tree.

## Honest limits (from the source's own testing + ours)

- For facts already sitting in an always-loaded index, default recall is instantly fast —
  tier 0 doing its job. The brain wins on deep stuff: facts buried inside files,
  multi-file questions, and keeping saves cheap.
- brain.js is lexical (keyword scoring), not semantic. Synonym-shaped questions belong
  to tier 2 (Margot corpus). That's why both tiers exist; don't try to make either do
  the other's job.

## Rollout map (2026-07-06)

| Surface | State | Note |
|---|---|---|
| Main vault + memory + skills indexes | ✅ live | `check` clean, `bench` 5/5 |
| Skills catalogue (2-place rule + quarantine) | ✅ live | `brain.js skills` — lints dirs ↔ README ↔ router, follows symlinks |
| Connections registry (ARMS applications layer) | ✅ trued up | Exa + Vercel connectors catalogued; aip-readonly/claude-in-chrome DEAD rows corrected; Linear two-lane note |
| Unite-Group docs (3 trees, 102 indexes) | PR [#670](https://github.com/CleanExpo/Unite-Group/pull/670) | direct main push gated → PR lane |
| RestoreAssist docs (28 indexes) | ✅ merged #1831; bench+routing PR [#1832](https://github.com/CleanExpo/RestoreAssist/pull/1832) | first full `second-brain-adopt` skill run (2026-07-06): bench 5/5, routing note added. Margot RAG tier (pgvector `IicrcChunk`) = adapter needed, out of md-kit scope; its ingest is operator-invoked by design (no vercel.json schedule) — pulls stop when operators stop |
| CCW-CRM | deferred | Margot's team owns in-flight work on `feat/margot-p0` (hands-off) — apply post-handback |
| Pi-Dev-Ops | deliberately skipped | big md trees are machine-generated harness logs; indexing them = permanent autogit churn, no retrieval value. Skills already catalogued via agentskills manifests |
| Synthex | no writes | carries others' uncommitted WIP (standing directive) |
| CARSI / RestoreAssist / CCW-ERP / MARGOT knowledge bots | adopt on completion | Being built on other machines (2026-07-06). Vector: the [[../_system/ADOPTION|adoption kit]] in brain-1 `_system/` — self-serve via the starter prompt, or applied from this Mac the moment each repo is pullable (same flow as RestoreAssist PR #1831). MARGOT stays hands-off until its owners hand back. |

Weekly drift cadence: `margot-align` Step 0 now runs `brain.js check` + `brain.js skills`
as hard gates before every corpus sync.

Execution skill: **`second-brain-adopt`** (`~/.claude/skills/second-brain-adopt/`) — the
nexus G4 routing menu dispatches it for any knowledge-base adoption; it preflights the
hands-off/autogit gates, applies the kit, and ships via the PR lane. Mechanics SSOT stays
in [[../_system/ADOPTION|the kit]]; the skill owns safety + shipping + write-back.

## Verified state (2026-07-06)

- Main vault + memory + skills indexes: `brain.js check` clean (116 drift issues found
  and fixed on standard adoption day — 78 archive-moved wiki links, 27 unindexed wiki
  pages, index parser gaps).
- `brain.js bench`: 5/5 real estate questions, 1 file opened each, 7–54ms, 2–6KB read
  vs a 39-candidate-file naive grep surface for the same question class.
