<!-- wiki-growth MERGE draft 2026-07-04 — manifest for OBSIDIAN_MEMORY_WRITE_RULES.MERGED.md. SANDBOX DRAFT; pilot promotes manually. -->

# Manifest — obsidian-memory-rules merge (Lane A)

## Survivor
`OBSIDIAN_MEMORY_WRITE_RULES.md` (275 lines, fuller doc) — used as the spine of the merged draft.

## Absorbed
`OBSIDIAN_MEMORY_LAYER_SPEC.md` (71 lines, thinner duplicate) — folded in. Its only unique
content was the "command-center digests" allowed-write class, now added to the merged
doc's Allowed writes table. Everything else in LAYER_SPEC (principle, read rules, forbidden
writes, evidence-linking) was already a subset of WRITE_RULES and is annotated in the merged
draft as provenance comments only, adding no new normative content.

Note: both source docs already carry a live `> MERGED INTO CLAUDE.md 2026-07-04` banner and
`status: retired`, from a prior wiki-growth pass (`_system/wiki-growth/drafts/obsidian-memory-governance-merge/`)
that patched a short "Agent write discipline" section directly into the root vault
`CLAUDE.md`. That prior patch deliberately did NOT import the five extra templates or the
13-value type enum, on the grounds they conflict with CLAUDE.md's ratified 7-value enum.
This merge draft takes the opposite stance per Lane A instruction (add, never delete
signal): it preserves the full templates and enum and flags the conflict explicitly rather
than resolving it by omission. The two artifacts are not contradictory — they're different
grain sizes of the same underlying fork.

## Open reconcile items (2)

1. **Type enum conflict.** `OBSIDIAN_MEMORY_WRITE_RULES.md`'s required-frontmatter enum
   (`source | sketch | grill | pitch | decision | outcome | gap | research-brief |
   implementation-plan | qa-report | operating-model | schema | governance`, 13 values)
   diverges from the root vault `CLAUDE.md` "Frontmatter convention" enum (`sketch | grill |
   pitch | decision | persona | source | outcome`, 7 values). Root CLAUDE.md is missing:
   `gap`, `research-brief`, `implementation-plan`, `qa-report`, `operating-model`, `schema`,
   `governance`. This doc is missing: `persona`. Flagged with a `<!-- RECONCILE -->` comment
   in the merged draft; not silently picked either way — needs a ratifying decision on
   which enum is canonical (or whether CLAUDE.md's enum should simply be extended).

2. **Missing folder paths for 4 of 5 templates.** Of the five structured templates in
   `OBSIDIAN_MEMORY_WRITE_RULES.md` (research-brief, decision, gap, implementation-plan,
   qa-report), only the decision record has a real vault destination (`Decisions/` exists).
   No `Research/`, `Gaps/`, `Implementation-plans/`, or `QA/` directories exist anywhere at
   vault top level as of 2026-07-04 (verified by directory listing). Agents attempting to
   write a research brief, gap report, implementation plan, or QA report currently have no
   defined destination folder. Marked as an open item in the merged draft; no folder was
   created or invented to paper over the gap.

## Promotion instruction

This is a sandbox draft only. To promote:
1. A human (Phill) resolves reconcile item 1 — pick the canonical `type:` enum (extend
   CLAUDE.md's 7-value enum, or ratify the 13-value one) — and item 2 — ratify folder names
   for the four orphaned template classes, or drop those templates if the workflows they
   support aren't in use.
2. Only then patch the resolution into the root vault `CLAUDE.md` (or a successor
   governance doc) directly — this sandbox file is never auto-applied.
3. Until promoted, this draft has no effect on live agent behavior; the live source docs'
   existing retired-banners and the prior CLAUDE.md patch remain the operative state.

## Confirmation

Zero writes were made outside this sandbox directory
(`_system/wiki-growth/drafts/obsidian-memory-rules/`). No live vault page was edited or
moved.
