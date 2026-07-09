<!-- wiki-growth MERGE draft 2026-07-04 — manifest for nexus-gap-matrix consolidation. SANDBOX DRAFT; pilot promotes manually. -->

# Manifest — Nexus Gap Matrix merge (Lane A)

Date: 2026-07-04
Output: `NEXUS_GAP_AND_PRIORITY_MATRIX.MERGED.md` (this directory)

## Inputs

- **Survivor (spine):** `/Users/phill-mac/2nd Brain/2nd Brain/NEXUS_GAP_AND_PRIORITY_MATRIX.md`
  — 20-row severity/effort/priority/owner scored gap matrix, most structured of the three.
- **Absorbed #1:** `/Users/phill-mac/2nd Brain/2nd Brain/NEXUS_ECOSYSTEM_DISCOVERY_REPORT.md`
  — narrative asset/system inventory (30 rows) + executive finding + interpretation.
  Folded in as **Appendix: Asset inventory**, not merged into the scoring table (it's
  inventory, not gap/priority data).
- **Absorbed #2:** `/Users/phill-mac/2nd Brain/2nd Brain/NEXT_10_ACTIONS_FOR_AGENTIC_NEXUS.md`
  — 10 numbered actions with owner/expected-output/evidence/approval/first-command
  fields. Note: this source file already carries a 2026-07-04 wiki-growth archive
  banner from a prior lane pass (references `_system/wiki-growth/REPORT-2026-07-04.md`)
  — that prior pass and this merge are consistent (both flag Action #1 as
  Margot-hands-off-violating). Folded in as **execution-detail columns** (Exec. Owner
  (N10A) / First command-file (N10A) / Approval required (N10A)) added to the matching
  Gap Matrix rows: 9 of 10 numbered actions matched cleanly to an existing gap row
  (#2→CRM ownership, #3→CRM ownership... see mapping below); 1 action (#1, Margot
  routing) was struck per instruction, not mapped.

## Struck item

**Next-10-Actions Action #1 — "Fix Margot/Hermes model routing failure"** (Technical
Reality Agent, P0) was removed from the merged draft and replaced with a struck-item
note. Reason: violates the 2026-07-02 MARGOT hands-off directive — Margot is owned by
Codex + another LLM in-flight; Claude must not touch anything Margot-related. The
underlying gap (Margot cron/model routing failure) is retained in the Gap Matrix
spine for diagnostic-record purposes only, with its execution-detail columns marked
STRUCK and an inline HTML comment matching the required text.

## Action → Gap Matrix row mapping (Next-10-Actions absorption)

| N10A # | Action | Mapped Gap Matrix row | Outcome |
|---|---|---|---|
| 1 | Fix Margot/Hermes model routing failure | Margot cron/model routing failure | **STRUCK** — not carried forward |
| 2 | Create canonical dashboard status feed schema | No single dashboard status feed | Merged as exec-detail |
| 3 | Produce CRM ownership and migration map | CRM ownership split between Unite-Group repos | Merged as exec-detail |
| 4 | Standardise approval object across queues | Approval mechanisms fragmented/stale | Merged as exec-detail |
| 5 | Bridge work-discovery candidates into task drafts | Work-discovery not bridged to task execution | Merged as exec-detail |
| 6 | Build canonical agent registry | Agent registries fragmented | Merged as exec-detail |
| 7 | Extract portfolio ShipIt template from RestoreAssist | RestoreAssist readiness not generalised | Merged as exec-detail |
| 8 | Create revenue opportunity register | Revenue opportunity register missing | Merged as exec-detail |
| 9 | Audit Synthex/DR SEO data readiness | Synthex marketing intelligence lacks live inputs | Merged as exec-detail |
| 10 | Locate or classify missing portfolio spokes | Missing local context for CARSI/CCW/NRPG | Merged as exec-detail |

## Path/name fixes applied throughout the merged draft

- `/Users/phillmcgurk` → `/Users/phill-mac`: **60 occurrences** corrected (counted across
  the three source docs via `grep -o "phillmcgurk" <files> | wc -l`).
- `Unite-Hub` → `Unite-Group`: **27 occurrences** corrected (counted via
  `grep -o "Unite-Hub" <files> | wc -l`). Noted in the merged draft's top caveat: the
  original Discovery Report treated "Unite-Hub" (CRM/founder cockpit) and "Unite-Group"
  (Authority-Site/Empire dashboard) as two distinct repos at 2026-06-04 inspection time;
  both are normalized to "Unite-Group" per the 2026-06-27 canonical naming decision, and
  the functional distinction is preserved in the Appendix asset-inventory row
  descriptions so no signal was silently dropped.

## Added, never removed

- Top caveat added (staleness warning, per instruction).
- Path/name-fix caveat added (transparency on the Unite-Hub/Unite-Group normalization).
- Struck-item section added at the bottom, preserving the original Action #1 text and
  metadata for the record, with the required strike comment inline in the Gap Matrix
  row and repeated at the bottom section.
- No rows, columns, or narrative content were deleted from any of the three source
  docs (only the one instructed strike).

## Zero-writes-outside-sandbox confirmation

All writes for this task were confined to
`/Users/phill-mac/2nd Brain/2nd Brain/_system/wiki-growth/drafts/nexus-gap-matrix/`.
The three live source files (`NEXUS_GAP_AND_PRIORITY_MATRIX.md`,
`NEXUS_ECOSYSTEM_DISCOVERY_REPORT.md`, `NEXT_10_ACTIONS_FOR_AGENTIC_NEXUS.md`) were
read-only inputs and were not edited or moved.

## Promotion instruction

This is a sandbox draft only. To promote:
1. Pilot reviews `NEXUS_GAP_AND_PRIORITY_MATRIX.MERGED.md` in place.
2. Refresh the stale P0 rows against current state (2026-07-02 baseline: Nexus ~45%
   autonomous, 3 critical-path blockers) before treating any row as actionable.
3. If approved, pilot manually copies/renames the merged file over the live
   `NEXUS_GAP_AND_PRIORITY_MATRIX.md` in the vault root, and separately decides
   whether to archive/delete the two absorbed source files (this draft does not do
   that — Lane A sandbox drafts never touch live vault pages).
4. Do not auto-promote; no agent should copy this into the vault root without
   Phill's explicit go-ahead.
