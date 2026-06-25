# Clean-Context Reviewer Design

## Why the reviewer has no builder context

The builder is biased by its own plan and may rationalise partial work. The reviewer must start clean so it judges evidence, diffs, tests, and DoD coverage rather than the builder narrative.

## What it reviews

- changed files;
- test/type-check/lint outputs;
- DoD coverage probe results;
- evidence ledger records;
- audit records;
- dashboard status;
- safety booleans;
- PR body/checklist when present;
- false-completion language.

## Evidence received

The reviewer receives only:

- objective and approved scope;
- prohibited actions;
- file list/diff;
- exact commands run and real outputs;
- generated artifacts;
- evidence/audit paths;
- declared gates crossed/not crossed.

It does not receive the builder’s intermediate reasoning unless necessary for a specific issue.

## Reporting issues

Reviewer output must be fixed-shape:

- verdict: PASS / REQUEST_CHANGES / BLOCKED;
- blocking issues;
- non-blocking issues;
- missing evidence;
- false-completion risk;
- safety-boundary violations;
- required next action.

## Preventing false completion

The reviewer blocks completion if:

- a brief is presented as project done;
- UNKNOWN/human items are counted as done;
- a synthetic static boolean is counted as executable coverage;
- required DoD hard-gate evidence is missing;
- tests were not run after implementation;
- dashboard/evidence/audit not refreshed;
- prohibited action occurred.

## When it blocks PR/merge

- failing validation;
- missing required evidence;
- unresolved review findings;
- merge/deploy/prod DB gate not authorised;
- BLOCKED-OP lane touched;
- source changes exceed approved scope;
- no executable oracle for a claimed done item.
