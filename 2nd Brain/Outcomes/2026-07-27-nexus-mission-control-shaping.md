---
type: outcome
component: nexus-mission-control
status: shaped
created: 2026-07-27
---

# Outcome — Nexus Mission Control shaping (2026-07-27)

## What was done

Shaped Mission Control end-to-end from sketch to importable Linear epic spec, without writing
application code. The reframe: Mission Control is **not a dashboard** but a *founder-decision
queue with receipts*, answering one question in under 60 seconds — "what is blocked on me, and
can I release it in one governed action?"

- Ran the grill to closure: **Q1–Q12 all resolved**, one question per turn.
- Persisted sketch (rev 3), grill transcript, and pitch (2w appetite, 18-move spine).
- Wrote the importable Linear epic definition — M1–M18, gate issues B1–B3, DoD ①–⑦, R1/R2
  marked do-not-open.
- Wrote the M1–M3 substrate design after read-only inspection of `apps/web` changed M1's shape.

## Evidence paths

| Artefact | Path |
|---|---|
| Sketch | `../Sketches/13-nexus-mission-control.md` |
| Grill | `../Grills/13-nexus-mission-control.md` |
| Pitch | `../Pitches/13-nexus-mission-control.md` |
| Epic spec | `../Specs/NEXUS_MISSION_CONTROL_LINEAR_EPIC.md` |
| Substrate design | `../Specs/NEXUS_MISSION_CONTROL_M1_M3_SUBSTRATE.md` |
| Session state | `~/.claude/plans/build-out-the-unite-group-clever-bunny.md` |

Commits on `main` in this vault: `2a778eb` (shaping set + epic spec) · `1fbc190` (substrate
design) · `ea25b1a` (M1 scope ratified) · `edb4055` (M1 finding corrected).

## What the code inspection found

Three findings from read-only inspection of `CleanExpo/Unite-Group` `apps/web`, each grounded:

1. **The source classifier is duplicated.** `SourceBadge` is imported by 24 files, but the *mode
   decision* is reimplemented six times with no shared export and inconsistent argument order.
   Two are effectively identical duplicates; three carry real behavioural divergence; one
   (`CoachBriefs.tsx:77`) maps a server-declared field and is a different problem — carved out.
   **None of the six can express `stale`**, which is the finding that justifies M1 on its own.
2. **A latent false-live at `WorkPacketLane.tsx:79`.** `loaded && !data && !error` returns
   `'live'` — a live claim over absent data. Founder ratified fixing it inside M1.
3. **`cc_decisions` records a verdict, not execution state.**
   `apps/web/src/lib/command-centre/decisions.ts:90` is a lone `.insert(...)` with no update path,
   and the DDL at `20260604010000_cc_command_centre_phase2.sql:89–99` has `verdict`/`rationale`/
   `personas`/`at` — no `executed_at`, no status. It cannot represent "decided-but-not-done".
   Bound to M8, M9 and gate ⑦.

## Build phase (same day, after founder authorisation)

M1, M3 and M4 are built and green; M2 is partially built and blocked. Branch
`feat/uni-mission-control-m1-source-resolver` off `origin/main` `d08eba889`, isolated worktree,
**nothing pushed**. Commits `8063459ad` (M1) · `98c5b9ba0` + `c58465de0` (M2) · `d7c14d8b5` (M3) ·
`7c49b9637` (M4) · `34bf873aa` (bug fix).

Gates: `tsc --noEmit` 0 · `eslint src/` 0 · `vitest run` **3737/3737**.

**Blocker:** M2's migration has never executed. No `brew`, no Postgres server binaries, Docker
client without a daemon, `psql` client with no reachable server — a local database cannot be
started. The four CHECK constraints are [UNCONFIRMED] until a Supabase database branch runs, which
is billable, founder-gated infrastructure.

**Bug found and fixed en route:** `listInProgressPRs` used `deps.token ?? process.env.GITHUB_TOKEN`,
so an explicit `token: undefined` fell through to the ambient environment. Its no-token test was
green in CI and red on any machine with the variable set — a test that could not fail where it
mattered. Fixed with `'token' in deps`; the suite went from 3736/3737 to fully green with
`GITHUB_TOKEN` still set, proving the fix rather than the environment.

**Method note worth keeping:** every move's core guarantee was mutation-tested — break the
protection, watch the right tests fail, restore. M1 → 2 failures, M2 → 1, M3 → 4, M4 → 4. Tests
written alongside their own implementation prove nothing until shown they can fail.

## What is still missing

- **The Linear epic is not opened.** Deliberate — a standing no-go across sketch, pitch and spec.
  The spec is the importable definition only.
- **No application code exists.** M1 is unauthorised; `git -C ~/Unite-Group status` returns clean.
- **B3 opens against a known gap.** ElevenLabs is wired in `apps/web` (21 files, 8 env names) but
  every route is Conversational AI. There is **no TTS route** — zero matches for `text-to-speech`,
  `textToSpeech`, `/v1/text`. Only synthesis is `scripts/brand-video-worker.mjs:134`, a build
  script. Q11's read-out route is net-new, not a reuse.
- **Four rabbit holes**, each its own shaping job: $2B trajectory model (Q10) · governed
  Brain/Pi-CEO bridge via the `signals/ingest` seam (Q6) · operator-gateway deletion + salvage
  review (Q8) · voice-path re-costing (Q11).
- **Sizing flag stands against B2**: slice 1 carries fourteen issues to slice 2's four.

## Next action

Open the Linear epic from `NEXUS_MISSION_CONTROL_LINEAR_EPIC.md` (founder call), then authorise
M1. M1 is the critical path — every later move inherits its resolver.

## Approval requirements

| Item | Gate |
|---|---|
| Opening the Linear epic | Phill — standing no-go on auto-creation |
| M1 build start | Phill — no code authorised to date |
| M2 migration | Supabase **branch only**; never applied to prod `lksfwktwtmyznckodsau` |
| R1 write-then-confirm | Separate founder approval; explicitly not a spine commitment |
| R2 dead-man's switch | Separate founder approval; explicitly not a spine commitment |

## Process notes worth carrying forward

- The founder twice corrected question-bundling; grill hard rule 1 (one question per turn) was
  reinstated and held for the remainder. Self-resolution from evidence applies only to questions
  `grep` can answer — never to design or priority calls.
- Two claims were asserted before verification and both were wrong: receipts "write on confirm"
  (there is no receipt writer at all) and "six divergent classifiers" (three were unread; two are
  duplicates). Both corrected in place with tool output. The pattern — *assert, then get caught by
  a reviewer, then verify* — is the one to invert.
