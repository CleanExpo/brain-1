# Executable DoD Probe Roadmap

## Current probe types observed/required

The current DoD registry uses probe categories such as:

- file/docs artifact existence;
- route existence;
- test existence;
- dashboard artifact existence;
- static boolean placeholders;
- local command validation;
- human gate status.

The supplied `coverage_check.py` reference sets the correct honesty rule: PASS/FAIL come from machine-checkable probes; UNKNOWN is never counted as done.

## Required executable probe types

### path_exists

Checks a repo-relative path exists. Good for docs, routes, test files, generated status files.

### command

Runs a trusted local command and checks exit code. This is the strongest local oracle for type-check, lint, test, schema validation, and negative fail-closed gates.

### HTTP smoke

Hits a URL and checks status/body. Unreachable hosts are UNKNOWN, not false FAIL, unless the environment is required for the phase.

### DB assertion

Future gated probe. Requires sandbox/prod DB authority depending target. Must remain blocked in this batch.

### route/API assertion

Local route module existence plus focused test invocation. Live API calls require appropriate environment authority.

### test-suite assertion

Runs focused or full safe local tests and records exact output.

### dashboard artifact assertion

Checks generated founder-visible dashboard JSON/Markdown exists and contains expected fields.

### evidence artifact assertion

Checks evidence ledger/audit JSONL appended records exist and parse.

## Rollout order across projects

1. Replace static booleans with `path_exists` or `dashboard_artifact_assertion` where possible.
2. Add `command` probes for projects that already have safe local tests.
3. Add route/API assertions for founder-guarded local routes.
4. Add evidence/audit artifact assertions to every completion lane.
5. Add HTTP smoke only for already-approved reachable environments.
6. Add DB assertions only after explicit sandbox/prod authority.
7. Keep human-only items as UNKNOWN until attested.

## Project order

1. CARSI — next-lowest coverage project; convert missing static/human/documentation gaps into executable artifacts.
2. Unite-Hub / Nexus Mission Control — deepen API/dashboard route probes.
3. Agentic Nexus / Pi-Dev-Ops — add supervisor/conductor/reviewer probes.
4. RestoreAssist — maintain 100% with periodic executable recheck, not prose-only status.

## Completion rule

A project cannot be called done until:

- required executable probes pass;
- hard gates have no missing evidence;
- UNKNOWN items are either attested or explicitly excluded from done percentage;
- false-done prevention remains active.
