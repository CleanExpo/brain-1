---
type: outcome
component: test-catalogue
status: draft
created: 2026-09-27
---

# Jev + 9-skills ingest, and the RestoreAssist test catalogue — 2026-09-27

## What was done

- Two Web Clipper videos distilled into Wiki: [[opus55-jev-routing-2026-09-27-ingest]], [[nine-claude-skills-dubibubi-2026-09-27-ingest]]. Raw notes archived to `Sources/Completed/` (they were never committed before, so they were added there directly).
- Claims checked on the web: Jev API, price and question types VERIFIED; Jev hosting region NOT published; Caveman's 65% token saving measured at 8.5% by JetBrains.
- [[test-catalogue-100-2026-09-27]]: 92 tests, counted from the file — 8 built, 41 already exist, 41 to do, 1 live defect, 1 covered elsewhere.
- RestoreAssist branch `tests/security-catalogue-20260927`, commit `3f8e836d`:
  - Real defect fixed: an admin with no organisation saw Live Teacher cost, citation and completeness figures pooled from every other org-less account. Test failed on origin/main 43b846cc (2 of 3 cases), passes after the fix (8/8 in that folder).
  - `tests/unit/security-invariants.test.ts`: 11 tests, portable. Two planted real-code defects both turned it red.

## Evidence

- Test runs: Node 22.22.3, `npx vitest run --config config/vitest.config.js <files>`.
- Route-safety scan PASS; API audit exit 0; ESLint exit 0 (with `--no-ignore` — the default run silently skipped the worktree).
- Done contract `w_4cab95b520a2` LOCKED with 3 criteria (RA worktree `.claude/done/`, not committed).

## Still missing

- RA branch not pushed: it touches tenancy, so it needs the full independent review lane before push.
- Type-check: UNPROVEN. Full tsc re-run gave 205 errors, 0 in the changed files; the errors come from the stale symlinked main-checkout node_modules, not this change. Needs a clean install to prove.
- Live defect SEC-TOKEN-01 (portal token in localStorage) not fixed — next experiment.
- 41 TODO tests.

## Next action

Run the release gate + independent review on `3f8e836d`, push, open PR. Then SEC-TOKEN-01.

## Approval needed

None for the branch. Before any trial of Jev on real data: TypeSafe must confirm hosting region and retention in writing.
