# 2nd Brain — Unite-Group Nexus shaping vault

This is an Obsidian-compatible markdown vault AND a git repo. Agents and humans read/write the same files. Folders are flat by purpose — do not nest deeper without a reason.

## Folder purpose (SSOT)

| Folder | What goes here | When |
|---|---|---|
| `Sources/` | Raw imported source material (books, articles, transcripts, PDFs extracted to text). Read-only after import; once distilled into `Wiki/`, the raw file is archived to `Sources/Completed/` (see Source lifecycle below). | When Phill drops a source in, or an agent pulls one via WebFetch. |
| `Sketches/` | **Fat-marker sketches** of Nexus components (Shape Up §Ch4). One file per component. Low fidelity on purpose. | First artifact before any code. |
| `Grills/` | Transcripts of `/grill-me` sessions on sketches. Q+A format. Includes decided/deferred summary at end. | Immediately after a sketch is drafted. |
| `Pitches/` | Shape Up pitch documents — sketch + grill outcomes + rabbit holes + no-gos + appetite. Linear-epic-ready. | After grill resolves. |
| `Decisions/` | ADRs (Architecture Decision Records) for ratified decisions. One per major call. | Once a pitch ships its first slice. |
| `Personas/` | Per-product brand-essence charters (used by Pi-CEO `swarm/personas/*.py`). Authoritative source. | When a new product joins the Discovery loop. |
| `Outcomes/` | Outcome notes — what shipped, what worked, what broke, revenue/usage signal. Feeds the board's next cycle. | After each shipped PR's first 14 days. |
| `process/` | Machine-generated staging area for the self-improving loop. `process/sessions/` holds redacted OKF digests of Claude Code session history (written by `sync-claude-sessions`). `improve-system` reads these; not hand-edited. | Auto, via the data-ingestion routine. |

### Source lifecycle (archive after ingest)

`Sources/` is a staging area, not a permanent home. Once a raw source has been distilled into a
`Wiki/` page (its knowledge captured), archive the raw file so the ingest queue stays clear:

1. `git mv "Sources/<file>.md" "Sources/Completed/<file>.md"` — move, never delete (git history +
   the archived copy both preserve it; Obsidian `[[wikilinks]]` resolve by basename, so inbound
   links survive the move).
2. Move its line from `Sources/index.md` to `Sources/Completed/index.md` (OKF hygiene — a file's
   index line lives in its folder's index).
3. Never archive a raw source until its content exists in a committed `Wiki/` page. Authored primary
   material (founder directives, ratified notes) is archived only after confirming inbound references
   still resolve.

`Sources/Completed/` is an established archive subfolder (this is the "reason" the flat-folder rule
allows) — it already holds the prior ingests and has its own `index.md`.

## File naming

- `NN-short-slug.md` where `NN` is a 2-digit ordinal (`01-`, `02-`) so files sort by topic order in the Obsidian sidebar.
- Date-prefixed only for `Sources/` (which represent fixed-point snapshots) and `Outcomes/` (chronological): `YYYY-MM-DD-slug.md`.

## Frontmatter convention

Every Sketch / Grill / Pitch / Decision / Persona file uses YAML frontmatter:

```yaml
---
type: sketch | grill | pitch | decision | persona | source | outcome
component: per-product-persona-template
status: draft | shaped | ratified | shipped | retired
appetite: 1d | 3d | 1w | 2w | 6w   # Shape Up appetite (only on pitches)
rabbit_holes: []                    # known unknowns surfaced during grill
no_gos: []                          # explicit scope exclusions
linear_epic: SYN-XXX | DR-XXX | ... # when promoted to Linear
created: YYYY-MM-DD
---
```

## Workflow

```
Sources/<topic>   →  read by humans + agents (context input)
        ↓
Sketches/NN-X.md  ←  drafted by Claude (fat-marker, words-not-pictures)
        ↓
Grills/NN-X.md    ←  /grill-me run on the sketch — one Q at a time, Phill answers
        ↓
Pitches/NN-X.md   ←  shaped doc with rabbit holes + no-gos documented
        ↓
Linear epic        ←  /to-issues style — break pitch into atomic slices
        ↓
First slice PR     ←  thinnest end-to-end vertical slice ships first
        ↓
Outcomes/<date>-X.md ←  what happened in the first 14 days post-ship
        ↓
(feeds next cycle's Sources via the swarm's Discovery loop)
```

## Hard rules

1. **Never skip the grill.** No code writing without a grill transcript in the same component's folder. If you'd be writing code, you should be sketching.
2. **Fat marker means fat marker.** Sketches use words, lists, ASCII boxes. Never wireframes, never code blocks more than 5 lines. The constraint is the point.
3. **Rabbit holes are first-class.** If you don't know, write `RABBIT HOLE:` and the question. Don't fake-answer.
4. **No-gos are mandatory.** A sketch without an explicit `NO-GOS:` section is incomplete.
5. **Appetite is a number, not vibes.** Every pitch declares its time budget (1d, 3d, 1w, 2w, 6w). If you can't pick, the work isn't shaped.
6. **One pitch per Linear epic.** A pitch maps to exactly one epic. If a pitch is too big for one epic, the pitch is too big — re-shape.

## Agent write discipline

Obsidian is memory, not intelligence: write only when it improves future retrieval,
evidence, decisions, or execution. Targeted retrieval — never dump full vault context
into a run.

**Forbidden writes:**
- secrets or API keys
- invented evidence, fake metrics, or production-state claims without verification
- public-publish artifacts without explicit approval
- raw huge transcripts with no summary/evidence structure
- duplicate docs when an existing doc should be patched
- pitches that skip the grill (Hard rule 1 restated for writes)

**Write-back after every agent task:** write or update exactly one Outcome note
(`Outcomes/YYYY-MM-DD-slug.md`) covering: what was done, evidence paths, what is still
missing, next action, and any approval requirement.

**Hygiene:** patch the canonical doc instead of duplicating; searchable specific titles;
wiki-links for related docs; relative paths in evidence; raw material stays in `Sources/`,
conclusions go to `Outcomes/`.

## Self-improving loop

This vault is the substrate for the B.U.I.L.D. self-improving system — see
[[self-improving-system]]. `sync-claude-sessions` writes session digests to
`process/sessions/`; `improve-system` scans the corpus and drops a graded review
file in `Outcomes/reviews/` (auto-apply OFF — tick the checkboxes). Compress the
loop: after any fix-it conversation, say "improve this skill from this conversation".

## Deterministic retrieval — check the index first, open files second

Before Grep/Glob/Read for a known-fact lookup, run the deterministic path:

```bash
node "$HOME/2nd Brain/2nd Brain/_system/brain.js" find "<question>"   # 1 file, ~10ms
node "$HOME/2nd Brain/2nd Brain/_system/brain.js" check               # index drift lint
node "$HOME/2nd Brain/2nd Brain/_system/brain.js" bench               # prove-it gate (rerunnable)
```

It scores every index line (vault OKF indexes + MEMORY.md + skills/index.md) without
opening files, opens the single best file, and returns the answering section. On a miss:
fall back to Grep, then **add the missing index line** so next time is deterministic.
Standard + retrieval ladder: [[Wiki/second-brain-standard]].

## How agents should use this vault

- Read `Sources/` for primary material before shaping.
- Read `Pitches/` and `Decisions/` for ratified context.
- Write to `Sketches/` and `Grills/` freely (these are working drafts).
- Promote to `Pitches/` and `Decisions/` only after Phill ratifies.
- Refer to vault content by relative path in Linear tickets / PR descriptions so future-agents can re-load context.

## Writing to this vault — state or event

Every fact written here is one of two kinds, and the update rules are opposites.

- **State** (one current value that changes: a path, a price, a status, an owner, a
  version, a date): find the existing line and **REPLACE** it. Always date it. Never add
  a second line for the same subject — two answers with nothing marking which is current
  is how a vault rots, and the stale copy usually sits higher in the file, so it is read
  first.
- **Event** (a thing that happened: a decision, a release, an incident, a lesson):
  **APPEND** it with its date. Never edit or delete an existing event.

If unsure, append as an event and say so. A missing state update is recoverable; a
rewritten history is not. Audit with `second-brain-audit`.

## Where this vault lives

<!-- STATE. Replace on change; never append a second answer. -->

- **Local canonical (17/08/2026):** resolve it, never hardcode it. The checkout is
  `~/2nd Brain/2nd Brain` on some machines and `~/2nd-brain/2nd Brain` on others:

  ```bash
  VAULT=$(ls -d "$HOME"/2nd*/"2nd Brain" 2>/dev/null | head -1)
  ```

  This line previously read `/Users/phill-mac/2nd Brain/2nd Brain/` — the Mac Mini's
  username, hardcoded into the file every machine loads every session. On 17/08/2026
  that path did not exist on the laptop, so the always-loaded contract told every
  session here that the vault lived somewhere it does not. The glob is not a
  convenience; a machine-specific path in a shared always-loaded file is a fact that is
  false on every other machine the moment it is written.
- **Git remote:** `https://github.com/CleanExpo/brain-1.git` (origin, verified 04/07/2026)
- **Obsidian open-as-vault:** point Obsidian at the resolved local path above (the
  `.obsidian/` subdir holds settings)

## Bootstrap status

- 2026-05-26: vault initialized. Source folder seeded with Shape Up fidelity extract + grill-me pattern extract from session research.

## Protected entries (PIN list) — exempt from any librarian sweep

Adopted 17/08/2026 from the Hermes Curator's `memory-hygiene` failure mode, whose
own documentation concedes the skill is *"aggressive by default… it sometimes
removes entries you actually wanted to keep because it scored them as stale."*
See [[hermes-agent-skills]].

That is a real failure shape for any automated cleanup here: staleness is scored
by usage, and the entries that matter most are often the ones consulted least —
a licence-critical rule is read once a year and is catastrophic to lose.

**Anything on this list is exempt from consolidation, archival, and staleness
sweeps, regardless of how long it has gone untouched.** Removing a pinned entry
requires an explicit instruction naming it; no sweep may take one.

- `CLAUDE.md` (this file) — the always-loaded contract
- `index.md`, `Wiki/index.md` and every `*/index.md` — the retrieval chain; a
  swept index silently breaks tier-1 lookup for everything beneath it
- `Wiki/second-brain-standard.md` — the standard the sweep would be judged by
- Any entry whose text carries **LICENCE-CRITICAL**, **STANDING**, or
  **CONSTITUTIONAL**
- `Decisions/` — decisions are history; history does not go stale
- The most recent 3 entries in any directory, regardless of usage — a new note
  has no usage record and would score stale on arrival

**The rule this encodes:** an automated sweep may only remove what it can prove
is unwanted. Low usage is not that proof.
