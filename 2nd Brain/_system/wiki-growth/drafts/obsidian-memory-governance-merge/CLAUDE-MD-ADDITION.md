# Merge draft — governance fork → vault CLAUDE.md (rows 14–15, APPROVED 2026-07-04)

Collapses `OBSIDIAN_MEMORY_WRITE_RULES.md` + `OBSIDIAN_MEMORY_LAYER_SPEC.md` into the
ratified CLAUDE.md. Survivor = CLAUDE.md. The competing 13-value type enum and the five new
templates (research-brief / gap / implementation-plan / qa-report / schema etc.) are
deliberately NOT imported — they conflict with the ratified 7-type enum
(`sketch | grill | pitch | decision | persona | source | outcome`) that agents and the
Shape Up workflow already enforce. The layer spec contributes nothing unique (verified:
its evidence-linking and targeted-retrieval rules are subsets of the write-rules doc).

## Patch 1 — new section, insert after "Hard rules"

```markdown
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
```

## Patch 2 — fix the stale "Where this vault lives" block (evidence-verified 2026-07-04)

```markdown
## Where this vault lives

- **Local canonical:** `/Users/phill-mac/2nd Brain/2nd Brain/`
- **Git remote:** `https://github.com/CleanExpo/brain-1.git` (origin, verified)
- **Obsidian open-as-vault:** point Obsidian at the local canonical path above
```

## Patch 3 — retire the two source docs (pilot applies after Patches 1–2)

Prepend to both `OBSIDIAN_MEMORY_WRITE_RULES.md` and `OBSIDIAN_MEMORY_LAYER_SPEC.md`:

```markdown
> **MERGED INTO CLAUDE.md 2026-07-04 — do not follow.** The type enum and templates in
> this doc conflict with the ratified CLAUDE.md taxonomy. See CLAUDE.md § Agent write
> discipline for the surviving rules.
```
and set `status: retired` in both frontmatter blocks.
