---
type: reference
name: claude-reference
description: Vault rules read only when needed, moved word for word out of 2nd Brain/CLAUDE.md
updated: 2026-12-20
---

# Vault agent reference

Moved word for word out of `2nd Brain/CLAUDE.md` on 20/12/2026 so it does not load in every session.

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

## Bootstrap status

- 2026-05-26: vault initialized. Source folder seeded with Shape Up fidelity extract + grill-me pattern extract from session research.
