<!-- wiki-growth APPLY draft 2026-07-04 — Strengthen/fix for Personas/restoreassist.md.
     SANDBOX DRAFT: the pilot applies these edits to the live persona file; wiki-growth does not touch it. -->

# Personas/restoreassist.md — frontmatter corrections

The persona charter is sound (BRA thresholds, gap taxonomy, ticket template), but three
frontmatter defects would break its autonomous Discovery→Linear routing today. Apply these
to the live file, then run its own ratification checklist.

## Edits (exact)

| Field | Current (broken) | Corrected | Evidence |
|---|---|---|---|
| `linear_project_id` | `TBD (Phill to populate)` | `3c78358a` | RestoreAssist's real Linear project id — Pi-Dev-Ops `.harness/projects.json` routing: `restoreassist → team a8a52f07 project 3c78358a`. `linear_team_id: a8a52f07` already correct. |
| `canonical_local_path` | `/Users/phillmcgurk/RestoreAssist` | `/Users/phill-mac/RestoreAssist` | `/Users/phillmcgurk` does not exist on this machine (verified during the triage); the home dir is `/Users/phill-mac`. Same stale-path class as the NEXUS notes. |
| `evidence_paths` | (absent) | add the field | `OBSIDIAN_MEMORY_WRITE_RULES.md` mandates evidence_paths; the pilot populates with the source paths backing the scan-query set (do NOT invent — leave `[]` until real sources are cited). |

## Why not auto-applied
Per the wiki-growth hard write-gate, live vault pages are never edited by the skill — the pilot
makes the three edits above and clears the persona's `status: draft (awaiting Phill ratification)`
checklist. `linear_project_id` and `canonical_local_path` are verified facts; `evidence_paths` needs
Phill to attach real sources, so it is left as an open item, not fabricated.
