---
type: wiki
updated: 2026-08-22
---

# CI gate self-reference — a control must not be downstream of what it checks

Distilled from twenty-four consecutive adversarial reviews of one CI gate in `CleanExpo/Unite-Group`
(the `Nexus project-readiness P0 gate`, Aug 2026). Every bypass found — and there were roughly two
dozen — reduces to a single defect, and the defect is structural rather than a coding error. Full
evidence record: `docs/decisions/ship-gate-review-coverage-FINDING.md` in that repo.

## The one defect

**A control that lives inside the thing it protects cannot protect it.** If the attack disables,
skips, or replaces the environment the control runs in, the control never executes — and an absent
control is indistinguishable from a passing one.

Stated as a test you can apply to any gate in five seconds:

> For each check, name the input that would stop it from *running at all* (not from passing). If that
> input is reachable by editing the same file the check inspects, the check is decorative.

## The taxonomy (all the same defect, at different depths)

| Attack | Why the control missed it |
|---|---|
| Delete the completeness test from the list of tests to run | It was the control that would have noticed its own removal |
| `process.exit(0)` above the test runner's spawn | The assertion about the runner lived in the suite that spawn launches |
| Workflow-level `defaults.run.shell: bash -c '... \|\| true'` | Discards every step's exit code, including the objecting one |
| Workflow-level `env.NODE_OPTIONS=--import=…exit(0)` | Node processes `--import` *before* loading the script, so no JS check runs |
| Job-level `env.BASH_ENV` | Bash sources it even under `--noprofile --norc`, before the script's first line |
| Job-level `env.PATH` → a shim directory | CI execs the step's shell **by name**, so the interpreter itself is replaced |
| `with: ref: main` on the checkout | Every in-tree check then inspects a different tree, and matches it |
| Job-level `if: ${{ false }}` | A **skipped job reports SUCCESS** for a required check; no step in it runs |
| Job-level `needs:` → a skipped job | Same, transitively, and without touching this job's own condition |
| Job-level `continue-on-error: true` | Forgives the deliberate failure the control raises |

## What actually works

1. **Move the check upstream of what it guards.** The runner refuses to start when the workflow's
   protected bytes have drifted, rather than the suite asserting it afterwards.
2. **Emit evidence, verify it from a separate step.** The runner writes a manifest of what it ran;
   a different step reads it. An early exit leaves no artefact.
3. **Observe, don't declare.** Record the file list from the *test reporter's own output*, not from
   the config the runner was given — otherwise the manifest is a statement of intent.
4. **Pin the whole set, not the members.** Region checks have ends; a hostile key appended past the
   end matched every fixture. Pinning "the top-level keys are exactly these, in this order" closes
   every spelling at once, including ones nobody foresaw.
5. **Choose an interpreter the attack cannot reach.** POSIX `sh` ignores `BASH_ENV`; an absolute
   `/bin/sh` ignores `PATH`. Then have *that* check refuse the constructs that would disable the
   others — so the thing they cannot silence is what forbids silencing them.
6. **Bind evidence to the artefact.** Compare the checked-out HEAD against the runner-supplied event
   SHA, at *every* step that produces evidence — a point-in-time check in step one says nothing about
   step three.

## Where it terminates, honestly

**It does not fully terminate inside the repository.** A required check can always be made green by
skipping its job, and the list of required checks lives on the forge, not in the tree. The best a
repo-side change achieves is raising the cost from one line to two coordinated edits in two job
regions, both visible in a diff — plus a sibling job that fails loudly. Closing it needs a *second
required context*, which is a branch-protection setting.

Corollary worth keeping: an agent must not make that setting change itself. It is the one control
whose adjustment would stop the gate objecting to the agent's own work.

## Two adjacent lessons that cost the most time

- **Reason-matching beats boolean-matching, but pin an identifier not a sentence.** Controls that
  asserted `fired == True` hid four real defects. Controls that asserted on prose broke six times on
  rewording, each break reporting a regression that did not exist. Stable codes (`[VCS-JOBKEY]`) fix
  both.
- **Run the baseline before trusting a new check.** Two checks here refused the *untouched* tree —
  one counted a key file-wide that legitimately appears in other jobs, one refused a variable the
  shell sets automatically. A check that fails on everything proves nothing when it fails on an
  attack.
- **Where exit 0 is also the healthy answer, the exit code is not the signal.** A shim that exits
  cleanly and a genuine pass are both `0`; only the output length distinguishes them. See
  [[proof-discipline]].
