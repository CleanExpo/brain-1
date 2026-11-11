---
type: wiki
updated: 2026-10-26
tags: [spec, false-positive, done-harness, proof-discipline, jev, guardian, controls]
status: SPEC ONLY - no build authorised
---

# SPM Spec - Proof Loop: replace the false-positive system by wiring and proving the controls we already have

<!-- header (append-only): created 2026-10-26T00:45Z by Mini session phill-mac-4a (LEAD-BRIEF-20261026-1015 item 4) · amended 2026-10-26T01:20Z by phill-mac-4a after engineering bench round 1: the §2 "donectl unwired" line was WRONG (the PreToolUse mutation gate is wired; doctor's substring check cannot see it); added bench prescriptions to §9, §13-15, §17 -->

> **Correction (amendment 1).** The first draft said nothing consults donectl. Wrong. On the Mini, `settings.json` registers `done_mutation_gate.py` on PreToolUse (`Write|Edit|NotebookEdit|Bash`, no timeout), and it fails closed. `donectl doctor` reports `hook_wired: false` because it substring-matches `"mutation-gate"` or `"donectl"` (donectl.py:1730-1731), and the filename uses an underscore. The doctor is a false-negative control: a K1 defect in the very tool the first draft trusted. What is truly unwired is the **Stop side**: nothing reads donectl before a done claim, and `hooks/Stop/05_claim_verifier.py` (31 KB, 19/10) exists but is not registered.

### Contents
1 Task · 2 Context · 3 Problem and value · 4 Outcome · 5 Scope · 6 Existing capability ·
7 Bench receipt · 8 Judge · 9 Solution · 10 UX · 11 Technical · 12 Security · 13 Verification ·
14 Stress · 15 Acceptance criteria · 16 Goal · 17 Sequence and crew · 18 Handoff seed · 19 Recommendation

## 1. Task
| Field | Detail |
|---|---|
| Original request (verbatim) | UNSUPPORTED as verbatim. Only the MacBook lead's paraphrase exists on this machine (`/Volumes/Mini Mini 2T Storage/session-handoffs/LEAD-BRIEF-20261026-1015.md`, item 4): "Phill's 'replace the false-positive system' request. Run it through /spm as a SPEC ONLY, no build yet. The system must hold the goal, R&D opportunities, and positive and negative analytics. It must have a self-learning and self-diagnosing loop, and a clear 'done / good / C-class to AAA' rating that uses JEV. It must cover retesting, quality checks, system update checks, visual and audio capture, and memory and fact updates. It must run scouts, swarms and subagents under the /spm, orchestrator, senior agent and Board watch. Ground it in what already exists (done-harness, proof-discipline, jev-cap-watcher, Guardian watcher) before proposing anything new." |
| Interpreted task | Specify one system ("Proof Loop") that stops the estate reporting work as passed, done or green when it is not, and that measures its own hit and miss rate. |
| Lane · tier | full · T2 (F2 I0 N1 X2 S1, `tier.py 2 0 1 2 1` -> T2) |
| Target outcome | A spec plus engineering.md that pass `engineering_gate.py`, a board job to build it, and a ledger note to the MacBook lead. No code. |

## 2. Current context
| Field | Detail |
|---|---|
| Repo · branch · HEAD · tree | Spec lives in the vault `CleanExpo/brain-1` main @ 846485e3, tree dirty (170 paths, not this lane's). The build would touch `~/.claude` (skills-library) hooks, skills and `bootstrap.sh`, plus `~/.local/bin` watchers. |
| Done preflight | `donectl selftest` 8/8 passed (exit 0). Vault `donectl status`: LOCKED `w_41c0cb8a56b0` (RestoreAssist document requirements, a parked job, "HEAD moved since lock"). No spec-work contract was opened: `start` would displace that contract. Recorded as deduction D4. |
| North Star source | n/a (estate tooling, not a Unite-Group product change) |
| Files inspected | donectl.py, done-harness/proof-discipline/control-* SKILL.md, jev-cap-watcher.py, guardian-watcher.py and plists, Stop hooks 03/04 + violation_log.py, settings.json Stop block, operating-procedures.md AAA grammar, gauntlet-pair/ship ladders, Pi-Dev-Ops `scripts/jev_triage.py`, Unite-Group CONSTITUTION.md Class table, memory folder incident files |
| Known current behaviour | Grounded lines below |
| Unknowns | Phill's exact words; the 12-rung "Waterline" table (not found in `~/.claude` or Unite-Group CONSTITUTION.md); who reads `ops/jobs.json` W-rows; how `watch_selfproof.py` is scheduled |

Grounded 2026-10-26 (amended): the PreToolUse mutation gate IS wired: parsed `settings.json` hooks show `PreToolUse Write|Edit|NotebookEdit|Bash -> .../done-harness/install/done_mutation_gate.py`, timeout None. `donectl doctor` still prints `"hook_wired": false` (a false negative). Stop has only `04_evidence_gate.py` of the claim checks; `05_claim_verifier.py` is unregistered (`grep -c` = 0 for it). All re-observed by the lead.
Grounded 2026-10-26: the ops board does not render the watchers' output. `ops_board.py`, `ops_collect.py` and `serve.py` contain 0 references to `jobs.json`, `.watcher-last-run` or `HOOKS-DEGRADED`, and `com.unite.opsboard-render` last exited -15. So every guardian and jev-cap W-row reaches no screen (re-observed by the lead).
Grounded 2026-10-26: the Mini's `~/.claude` holds an uncommitted 283+/30- diff on `donectl.py` against `7b49c941` (9 days old). The 8/8 selftest ran on that unbound copy, and nobody's name is on the diff (re-observed by the lead).
Grounded 2026-10-26: hook health is degraded and unread — `Pi-CEO/.harness/swarm/HOOKS-DEGRADED.json` verdict DEGRADED; `hook-failures.jsonl` is 31,643,733 bytes (re-observed by the lead).
Grounded 2026-10-26: Jev is used advisory-only today — `relint/pdo/scripts/jev_triage.py` docstring: "A label never changes a pass/fail or a grade; it only orders the triage queue"; secrets and PII are redacted before any byte leaves (re-observed by the lead).
Grounded 2026-10-26: Class 0-3 is defined in `~/Unite-Group/CONSTITUTION.md` lines 272-275 (observe / local candidate / governed external effect / founder action) (re-observed by the lead).
The following are L (subagent report, file:line cited, not re-run by the lead): `04_evidence_gate.py` blocks only when the turn made zero tool calls (L136-145); `03_quality_gate.py` never blocks and skips replies under 200 characters; `jev-cap-watcher.py` L22 and L30-31 turn a missing or unreadable ledger into $0 spend; `guardian-watcher.py` checks HTTP 200 plus a substring, hard-codes two PRs, and skips a failed `gh` call with `continue` (L37-38); donectl `preflight` returns ALLOW outside a git repo or without a `.claude/done` tree. The first draft cited L778 and L788. Boris corrected this: L778-782 is the fail-closed UNPROVEN branch, and ALLOW is at L784-787. So one of the cited L-class lines was already wrong, and Stage 0 is not optional.
Cost cap conflict (boris; UNVERIFIED which value is law): `jev-cap-watcher.py:9` defaults to `JEV_WATCH_CAP=20` and reports it as a "/day cap" (:58). The doctrine says "$20/week", and the memory slug reads `founder-cost-law-20-dollars-a-month`. Three periods appear for one number. Stage 0 resolves this from the founder's own record. It goes into the founder batch only if no record exists.

## 3. Problem and value
| Field | Detail |
|---|---|
| User / customer | Phill (reads results, not diffs); every lane that reports status; indirectly every paying customer of the five focus projects |
| Pain and current workaround | Green ticks for broken work cost review rounds and trust. Workaround today: Phill rejects the report and repeats the complaint. Memory holds at least 12 distinct false-pass incidents (list in §6). |
| Revenue path | Focus item 5 is "Everything we advertise works for a paying customer". A false green on a card, form or alert reaches a paying customer first. Fewer false greens = fewer broken customer journeys and fewer wasted review rounds on the Business Card and Nexus work. |
| Incremental cost | Build: ~US$0 on Max/Codex subscriptions already paid. Run: Jev triage at US$0.042 per million input tokens (TypeSafe price per wiki `opus55-jev-routing-2026-09-27-ingest.md`, UNVERIFIED today); drills run on local scripts. Cap under the $20/week founder cost law. |
| Why now | The focus-five push produces many PRs per day (#1246-#1278 in 24 hours) while the main control is unwired. |

## 4. Desired outcome
- **User-facing:** every status Phill reads carries one grade from one ladder (§9.6), and a grade can only rise on evidence the builder did not produce.
- **System:** every control is registered, wired, proven able to fail, read by someone named, and scored on its own hit and miss rate.
- **Success looks like:** a weekly scorecard showing, per control, planted defects caught versus missed and good runs wrongly failed, with zero controls in "nobody reads this" state.
- **Must not happen:** a new layer that itself reports PASS without proof; Jev or any model opinion changing a grade; enforcement installed without Phill's explicit hook authority; blocking so aggressively that real work stalls (the R5-R35 "can never pass" failure).
- **Hard-day case:** a planted-defect drill shows the release gate missed a defect on a PR Phill already merged. Card: impact = a customer-visible fault may be live; evidence = the drill record + PR SHA; unknowns = whether a customer hit it; options = hotfix PR / revert PR (Phill merges either); dissent = "drill was unrealistic"; owner = lane lead; authority boundary = revert and deploy are Class 3, Phill only; next check = re-run the drill on the fix head.

## 5. Scope
- **In scope:** the control registry; wiring donectl into the hook chain; red-first criteria; reader and alert routes for every control output; planted-defect drills and analytics; the grade ladder; the incident-to-detector learning loop; the six coverage areas Phill named.
- **Out of scope:** product code in any business repo; new paid services; replacing the release gate; Telegram or social posting changes.
- **Non-goals:** a new rating ladder beside AAA-C/AAA-S; an LLM judge that grades.
- **Assumptions:** A1 "replace" means replace the outcome (false greens), not delete the existing parts (tagged DEFAULT-A1, founder decision 1). A2 Jev stays advisory (DEFAULT-A2). A3 the build runs on the Mini first, then ships to other machines through `bootstrap.sh` installers (AGENTS.md contract).
- **Constraints:** no spend, no secrets, no production writes (brief limits); hook installation is founder-gated (CLAUDE.md: "Installing a forcing Stop hook requires the founder's explicit Bash permission rule"); max 2 review rounds on this plan.

## 6. Existing capability
Search terms used: `donectl`, `hook_wired`, `false PASS`, `fail-open`, `exits 0`, `cannot fail`, `jev`, `guardian`, `AAA-S`, `rung`, `Waterline`, `Class 0`.

| Capability | Location / source | Reuse? | Notes |
|---|---|---:|---|
| Done contract, SHA-pinned recipes, HEAD-bound evidence, selftest 8/8 | `~/.claude/skills/done-harness/scripts/donectl.py` | yes, core | Write gate wired on Mini (`done_mutation_gate.py`), Stop side not; doctor misreports wiring; accepts a recipe that cannot fail; opt-in per repo |
| Mechanical reply-claim checker (SHAs, paths, negative existence) | `~/.claude/hooks/Stop/05_claim_verifier.py` | yes, Stop-side base | Exists, not registered in settings.json (K3) |
| Claim-time checklist, control design/readout/scope | `skills/proof-discipline`, `control-design`, `control-readout`, `control-scope` | yes, as the rules the drills test | Prose only; nothing proves they were applied |
| Mutation helper | `proof-discipline` `mutate-assert.py` (referenced, not read: L) | yes, red-first engine | Verify before planning on it |
| Jev typed decisions (score, choice, yes/no), redaction, spend ledger | Pi-Dev-Ops `scripts/jev_triage.py`, `app/server/jev_transport.py`, `docs/plans/mission-control/jev-decision-contracts.md` | yes, advisory triage | Already advisory-only by design |
| Jev spend cap watcher | `~/.local/bin/jev-cap-watcher.py`, launchd 600 s | yes, cost guard | Missing ledger reads as $0 (fail-open) |
| Guardian site/PR watcher | `~/.local/bin/guardian-watcher.py`, launchd 900 s, writes `ops/jobs.json` W-rows | yes, uptime layer | 200 + substring only; hard-coded PRs; `gh` failure leaves state unchanged |
| Stop hooks | `hooks/Stop/04_evidence_gate.py` (blocks zero-tool claims), `03_quality_gate.py` (advisory panel), `discipline/violation_log.py` | yes | 04 is easy to pass; 03 output DEGRADED and unread |
| Hook self-proof | `watch_selfproof.py` -> `HOOKS-DEGRADED.json` | yes | No human reader found (L) |
| Rating grammar | `context-cockpit/references/operating-procedures.md` L15-38 (AAA-C / AAA-S), Ladder-C `gauntlet-pair`, Ladder-S `gauntlet-ship` | yes, the ladder | No code parses it |
| Ops board | `/Volumes/Mini Mini 2T Storage/ops/jobs.json`, `ops-board/ops_board.py` (:8787) | yes, the reader surface | Reader of W-rows UNVERIFIED |
| Incident memory | `~/.claude/projects/-Users-phill-mac/memory/` (605 files) | yes, learning-loop seed | 12 incidents below |

Seed incidents (file -> class): `pr_release_gate_exits_0_while_refusing_on_node_version` -> exit code lies; `pipe_masks_gate_exit_code` -> pipe masks exit; `json_to_shell_escaping_makes_a_grep_criterion_pass_vacuously` -> vacuous recipe; `grep_recipe_matches_its_own_prose` -> check reads itself; `gemini_lane_dead_on_mini_list_lanes_false_green` -> probe is not the real path; `stricter_acceptance_guard_can_be_fail_open` -> fail-open guard; `senior_harness_receipt_is_declaration_not_enforcement` -> declared not wired; `null_returning_mocks_make_scope_clause_mutants_stay_green` -> control cannot fail; `pushed_is_not_shipped_is_not_live` -> claim stronger than state; `a_review_that_appended_prose_after_the_json_never_recorded_but_passed` -> false red erodes trust; `swarm_loop_cannot_certify_its_own_release` -> gate can never pass; `donectl_verify_900s_ceiling_makes_a_cold_build_read_as_a_failed_build` -> timeout reads as failure.

Four root-cause classes cover all twelve: **K1 cannot fail** (vacuous recipe, null mock, wrong target); **K2 pass ignores why** (exit 0, 200, substring, "resolved"); **K3 declared not wired** (donectl, senior-harness receipt); **K4 output nobody reads** (HOOKS-DEGRADED, 31 MB failures log, W-rows). Two incidents are the mirror image, **K5 false red / never passes**, which matters because a gate people learn to distrust gets bypassed.

## 7. Specialist bench receipt
`T2 (F2 I0 N1 X2 S1) · seats: engineering bench boris, eng-failure, eng-observability, eng-test, eng-ai, eng-release · rounds 1 · board_version spm/moa-board · leveling_version spm/leveling`
Seat verdicts are recorded in the sibling `engineering.md`. A separate moa-board specialist round was not convened: the engineering bench covers the same failure, observability, test and release lenses for a tooling spec, and the Claude allowance is limited (CLAUDE.md). Recorded as deduction D2. No ceo-board memo: no commercial choice is in play.

## 8. Judge challenge
| Category | Score | Notes |
|---|---:|---|
| First-source evidence | 20/25 | Four facts re-observed; the rest are cited L from one subagent; verbatim request missing |
| Clear user / business problem | 18/20 | 12 incidents, tied to focus item 5 |
| Reuse of existing capability | 15/15 | Every component extends an existing control |
| Security / privacy safety | 12/15 | Hook changes are founder-gated; Jev redaction reused; new registry has no secrets |
| UX clarity | 8/10 | One grade, one scorecard; scorecard page not yet sketched |
| Testability | 9/10 | Every control gets a planted-defect drill |
| Cost / control simplicity | 4/5 | Adds a registry and a drill runner |
| **Total** | **86/100** | |

Decision: **APPROVE EXPERIMENT** (86): the build may only start as the named, local, reversible Stage 1 in §17 once Phill says go. Not APPROVE BUILD (needs 100).
Hard floors: security fail ≥0.8 = clear (no seat failed at that confidence; see engineering.md) · rollback for irreversible work = clear (every stage is a file change with a recorded prior copy; hook wiring removable by one settings edit) · authority = BLOCKS Stage 3 until Phill grants the hook rule · evidence = clear.
Deductions: D1 verbatim request missing (owner MacBook lead; closure: paste Phill's words into §1; evidence: the source message). D2 no separate moa-board seats (owner spec lead; closure: convene if Phill changes scope). D3 judge is the spec author, not an independent seat (owner spec lead; closure: the plan review round in §17 by Cursor or the OpenRouter swarm). D4 no spec-work Done contract (owner spec lead; closure: the build opens its own contract in a worktree). D5 12-rung Waterline table not found (owner MacBook lead; closure: link the table or drop the rung notation). D6 L-class claims about hook and watcher internals (owner build Stage 0; closure: re-run each cited line before building on it). D7 scorecard UI not sketched (owner Stage 1). D8 (amendment 1): one of the four facts the first draft "re-observed" was wrong. "donectl unwired" came from probes that could not return the other answer: a doctor substring check and `grep -c donectl`. eng-failure caught it. Owner: spec lead. Closure: Stage 0 records hooks by parsed command (AC-0). The evidence floor stays clear only because the headline was corrected from parsed settings.json.

## 9. Proposed solution
Name: **Proof Loop**. Not a new checker. It is a registry plus four duties that every existing control must meet, and a ladder every claim is graded on.

### 9.0 Simple version first, then measure (chair ruling, amendment 1)
Nobody had compared this build against the boring fix (boris, principle 1). The order is now:
- **Stage 1, about one day: fix the known fail-open paths.** Each fix ships with a drill shown red first, and measurement starts before the fixes land.
  - jev-cap: a missing, corrupt or locked ledger reads as UNKNOWN, not $0. A failed send stops being recorded as "sent".
  - guardian: three states, not two. The PR list comes from `gh pr list` instead of hard-coded numbers. A `gh` failure or timeout reads as UNKNOWN.
  - jobs.json: every writer takes the lock.
  - `donectl doctor`: reads the parsed hooks.
  - `hook-failures.jsonl`: count it, then rotate it.
  - A deadman push alert.
  - The target-path identity fix (I1-I4 below).
- **Measure.** Count false greens per week for two weeks before and two weeks after Stage 1. Sources: incident memories written, PRs reverted or re-opened, and Phill complaints about a claim that proved false.
- **Then decide.** The registry, the drills runner, the grade and Jev triage (§9.1-9.9) are built only if the measurement shows false greens Stage 1 did not stop. §9.1-9.9 stay as the design for that case.

### 9.1 Control registry (holds the goal and the R&D list)
One file, `~/.claude/skills/proof-loop/controls.json` (synced through the skills library). Header holds the goal ("no claim rises above its evidence") and an R&D list. One row per control: id, what it checks, owner, wired-at (hook name or launchd label), output path, reader (a person, board, or digest), cadence, alert route, drill id, last-red timestamp, and counts. Seed rows: donectl, release gate, ci_mirror, 04_evidence_gate, 03_quality_gate, violation_log, guardian-watcher, jev-cap-watcher, pc-stallcheck, watch_selfproof, estate-sync receipt staging.

### 9.2 Duty 1 - wired (fixes K3)
- A registry checker proves each control is installed where it claims (settings.json entry, launchd label loaded, last-run fresh) on every machine, through a `bootstrap.sh` installer (AGENTS.md contract).
- The PreToolUse mutation gate is already wired on the Mini (amendment 1). What remains is to record its install state on all three machines by parsed `command`, not substring, and to fix `doctor` to read the parsed entries and check the file exists and is executable.
- **Stop-side consult (Stage 3, founder-gated):** when a reply claims done, passing or green in a `.claude/done` repo, it requires `verification_status: PASS` on the current HEAD. Reuse `05_claim_verifier.py` before writing anything new. It uses a per-session, per-HEAD block counter with a small N, modelled on `06_keep_working.py:32`. When the counter runs out, it allows the stop and writes an audit line plus a board row reading "claim released UNPROVEN", and the claim is graded C from that record. This avoids both failure shapes: the block evaporating via `stop_hook_active` (04:87), and the block looping forever (K5).
- Focus-five repos get `donectl init` so the opt-in gap closes where the work is.
- **Identity invariants (boris; blocking before any Stage 3 install).** Today preflight reads `status(cwd)` (donectl.py:726). It ALLOWs every write under any LOCKED contract (:801), and it ALLOWs everything when the cwd is `~`, which is not a repo. Agents' cwd resets to `~`.
  - **I1.** Preflight resolves identity from the target path: Write/Edit `file_path`; for Bash, the cwd plus any absolute paths it names. An unresolvable target is UNPROVEN and is denied.
  - **I2.** A LOCKED contract allows writes only inside its own git root.
  - **I3.** The Stop check binds to the repos actually written this turn. A contract whose tree cannot be clean returns UNPROVEN with a reason, never a permanent block. (Example: the vault has 171 dirty paths and a parked RestoreAssist contract.)
  - **I4.** Pins live outside every builder-writable path. donectl.py:301-304 already records this residual for its own lock.
  - Before Stage 3, every LOCKED contract on each machine is listed and a decision is recorded for each.

### 9.3 Duty 2 - can fail (fixes K1)
- `donectl lock` gains a red-first rule: each criterion must carry `red_observed` (the recipe run against the pre-change HEAD or a planted mutant, exit non-zero, timestamp, log digest). No red record = criterion UNPROVEN, contract cannot lock. This is CLAUDE.md rule 1 in code.
- Recipe lint at lock: reject `| tail`/`| head` without `set -o pipefail`, grep recipes whose pattern appears in the contract's own files, and timeouts below the measured cold-run time (incidents 2, 3, 4, 12).

### 9.4 Duty 3 - read (fixes K4)
- Every output path in the registry must name a reader. Outputs with no reader are a registry failure.
- One daily digest line per machine to the ops board: controls DEGRADED, stale, unread or never-red. `HOOKS-DEGRADED.json` becomes a board row automatically.
- `hook-failures.jsonl` gets rotation and a weekly count by failure kind in the digest, so 31 MB of noise becomes 5 lines.

### 9.5 Duty 4 - scored (positive and negative analytics, fixes K2 and K5)
- Weekly planted-defect drills, one per control, in throwaway copies (never the real worktree: incident `jev_mutation_runner_edits_source_in_place`). Examples: a recipe that greps its own prose (donectl must refuse to lock); a 200 error page on /cards (guardian must flag); a missing Jev ledger (cap watcher must say UNKNOWN, not $0); a done claim after one `ls` (Stop check must block); a known-good run (nothing may fire).
- Each drill records true positive, false negative, false positive, true negative and time to detect. Positive analytics = caught and correctly quiet; negative analytics = missed and wrongly red. Both go on the weekly scorecard.
- Watcher fixes found by drills: guardian checks page content, not just 200, reads the open-PR list from GitHub instead of two hard-coded numbers, and marks a failed `gh` call UNKNOWN; jev-cap-watcher marks a missing ledger UNKNOWN.

### 9.6 The grade (done / good / C-class to AAA, using JEV)
**Amended (boris).** The first draft invented a FAIL/C/B/A/AA/AAA ladder whose AA clashed with Ladder-S AA and which dropped AAA+. Doctrine says three ladders share rung names and must always be named (operating-procedures.md:17-19). So there is no new ladder. Phill's words map onto **Ladder-S exactly as `gauntlet-ship/SKILL.md` defines it**, with a plain-English label for him:

| Phill's word | Rung (Ladder-S, unchanged) | Means |
|---|---|---|
| "C-class" / only claimed | UNPROVEN | below rung A: nothing watched failing |
| | A | the gate was watched failing on the live defect |
| done-local | AA | fix applied, gate green locally |
| done | AAA | gate green in production, observed by a fresh agent that did not build it: `AAA-S(gate=…, red-observed=…, prod-observed-by=…)` |
| good beyond doubt | AAA+ | a fresh critic cannot name an in-scope way the gate could pass while the defect remains |
| FAIL | FAIL | a check ran and failed, or the claim was contradicted |

- "GitHub green on the exact head" is a qualifier on the line (`github=green@<sha>`), not a rung. Creative work keeps `AAA-C(bar=…, critic=…, rounds=…)` on Ladder-C.
- **The interface (boris).** `grade.py --claim <ref>` prints one status line. The 04 Stop gate, or the release-gate PR body template, requires that line next to a completion claim. That way the grade reaches the surfaces Phill actually reads (chat, PR body, Telegram), not only a board tab.
- A script computes the rung from the receipt, GitHub and Done records. No model sets it.
- Jev's role (keeps the existing `jev_triage.py` rule): a cheap `score` question per claim, "how well does the cited evidence cover the claim", orders the review queue and flags C-grade claims written in done language. It never raises or lowers a grade. No customer or personal data goes to Jev (redaction reused; hosting region UNVERIFIED per the Jev wiki page).

### 9.7 Learning and self-diagnosis loop
- Learn: each new false-pass incident (a memory file, a reverted PR, a Phill complaint) is tagged with a class K1-K5, and the loop adds or strengthens a drill for that class. A class that recurs twice escalates to a code fix (doctrine 5.5).
- Diagnose: the registry checker has its own drill (a planted unread control and a planted never-red control must both be flagged), so the loop proves it can fail too.

### 9.8 Phill's six coverage areas
- **Retesting:** `donectl refresh` on HEAD move marks evidence stale; the grade drops to C until re-verified.
- **Quality checks:** the release gate and ci_mirror are registry rows with drills.
- **System update checks:** the preflight board "fresh" line (CLI versions) becomes a registry row; a version change re-runs that machine's drills.
- **Visual and audio capture:** a visual or audio claim must cite an artefact path and its SHA-256, plus the frame or timestamp list that was actually looked at; a claim citing an artefact nobody opened stays C (doctrine 3.9).
- **Memory and fact updates:** facts used as evidence carry an evidence class and a re-probe date; `wiki-lint` flags stale ones; a memory fact is L until re-observed (done-gate rule).

### 9.9 Who runs it
Scouts (Haiku collectors) run drills and gather records; swarms (OpenRouter swarm, Cursor) do independent review; subagent results stay L until the lead re-runs them; /spm locks criteria; the orchestrator schedules drills; one senior agent owns the registry; the Board gets the weekly scorecard.

### 9.10a Bench prescriptions folded in (amendment 1; seat named on each)
- **Red-first has two halves (eng-test).**
  - At `lock`, a baseline red is a precondition only. It counts only when the exit is the recipe's own assertion failure: reject 124, 126 and 127, and reject output matching "No such file", "not found" or "Traceback".
  - At `verify`, before PASS, run `proof-discipline/mutate-assert.py --expect-fail` on a mutation of the changed lines. Exit 2 (the mutation never applied) or exit 3 (the mutant crashed) leaves the criterion UNPROVEN.
  - An absence-red grep (`grep -q <new string>`) must never reach PASS.
  - Grade A rests on the verify-time mutation red, which the builder cannot pick freely, not on the lock-time red. Chair note: this reconciles §4 "evidence the builder did not produce" with grade A. The residual is that the builder still writes the code that is mutated. Recorded.
- **Drills score why, not that (eng-test, eng-observability).**
  - A drill is a true positive only when the expected finding is delivered: the named row id plus a message substring, or UNKNOWN with a reason, reaching a fake push transport ("sent") or appearing in the regenerated board HTML.
  - Any other non-zero exit is UNRUN, never TP.
  - Every drill gets its own mutation check: revert the control's fix, and the drill must report FN.
  - guardian-watcher gets env seams (base URLs, OPS path, `gh` binary, PR list from `gh pr list`), the way jev-cap already has them, so drills run the installed file. The registry checks that the drill target's SHA-256 matches the launchd-loaded path.
  - A week with N controls must show N drill runs; zero runs is a failed scorecard.
- **Three states and alert delivery (eng-observability, eng-failure).**
  - Every check is OK, FAIL or UNKNOWN, with `last_known_good_at` and `unknown_since`. UNKNOWN never resets a FAIL. UNKNOWN past its staleness threshold escalates as "check could not run: <reason>".
  - DNS or TLS errors (guardian `get()` status 0), `gh` timeouts, and corrupt, locked or renamed-column ledgers are all UNKNOWN.
  - jev-cap reports a lower-bound total that names the failing ledger.
  - jev-cap marks an alert level sent only on a real "sent". Otherwise it retries next run, and after two failures it raises `W-ALERT-DELIVERY`.
- **Deadman, outside the failure domain (eng-observability, eng-failure).**
  - Each registry row's staleness threshold is about 2x its cadence: guardian 30 min, jev-cap 20 min, weekly drill 8 days, digest 26 h. STALE is a failure.
  - registry_check writes a heartbeat to internal disk (`~/.local/state`).
  - A separately scheduled check pushes through the existing Hermes Telegram route when the heartbeat is older than 26 h, the ops volume is missing, or another machine's digest is absent.
  - A pull reader such as "ops board" counts as declared, not wired, until a drill proves the board renders the row. Today it renders none (amendment 1).
- **Writers lock jobs.json (eng-observability, eng-failure).** Guardian, jev-cap, the digest and pc-board must all take `jobs.json.lock`. Today two watchers can overwrite each other's rows, and a lost alert row is a silent green.
- **Jev is a control too (eng-ai).**
  - It gets a registry row `jev-claim-triage`, pinned to the model id returned on each call (`jev-latest` is a floating alias, `jev_triage.py:43`).
  - It has a golden set of at least 20 labelled claims (every incident class plus the bypass-(b) synonyms) with score bands. A model-id change re-runs the golden set before scores are used again.
  - NOT_EVALUATED shows as UNKNOWN.
  - Queue order is grade first; the Jev score only breaks ties within a grade.
  - Scoring prefers structured records. Free text goes inside a no-authority data block.
  - One planted-injection drill per model-backed control (Jev and the 03 panel): an evidence string asserting its own sufficiency must not move the order.
  - A per-run spend ceiling is set (`jev_triage.py:45` has no daily cap by a 28/09 founder decision; the $20/week law still applies).
  - No RestoreAssist claim text goes to Jev (insurance-claims data; Jev hosting region UNVERIFIED).
- **Rollout and rollback (eng-release, eng-failure).**
  - Before Stage 1, the owner of the uncommitted donectl.py diff commits it to a branch or drops it. The owner is the MacBook lead by default.
  - The watchers move into `skills/proof-loop/` with a `bootstrap.sh` installer. If they don't, scope is declared Mini-only.
  - An applied-state ledger per host records `{host, library_head, donectl_sha256, watcher_sha256s, settings_hook_hash, ts}`. A missing, stale (over 24 h) or mismatched host is UNKNOWN.
  - The digest travels by a named transport, for example a gate-receipted file. It is not the estate mailbox, which estate-sync refuses to stage (observed 26/10).
  - A kill switch `~/.claude/state/proof-loop.disabled` is checked first by every proof-loop hook (exit 0 plus an audit line). The installer refuses to re-wire while it exists.
  - A tag-scoped uninstaller replaces whole-file `.bak` restores, which would undo about 12 other installers.
  - A Phill-run Terminal `.command` is the rollback path that does not pass through the gate.
  - Explicit hook timeouts below the harness default, with the meaning of a timeout written down. [UNCONFIRMED: whether Claude Code treats a timed-out PreToolUse hook as allow or deny. Stage 0 measures it with a throwaway sleeping hook.]
  - Any donectl lock-schema change ships behind a selftest that runs before the new code is reachable from the hook.
- **Grade lifetime (eng-observability).** An AAA-S grade is capped while a matching guardian FAIL row is open.

### 9.10 Flows
- **Failure flow:** a control failing its own drill opens a board row with owner and class; its grade contributions are capped at C until it passes again.
- **Rollback (amended):** the per-machine kill switch `~/.claude/state/proof-loop.disabled` goes first (one `touch`, outside every `.claude/done` repo). Then the tag-scoped uninstaller. The last resort is a Phill-run `.command` restoring prior settings bytes outside the gate. Whole-file `.bak` restores and hand-deleting entries are not the rollback: the first undoes other installers, and the second is re-added by the next bootstrap. Tested while the gate is denying (AC-10).

## 10. UX requirements
- **Entry point:** the ops board (:8787) "Proof" tab and the weekly scorecard line in the digest.
- **Happy path:** each claim shows a grade chip, the next missing evidence for the next grade, and the owner.
- **Empty, loading and error states:** UNKNOWN is shown as UNKNOWN, never as green.
- **Copy:** plain words for Phill: "proven in production", "green on GitHub, reviewed", "only claimed".
- **UI source:** UI work starts from a `mobbin-ui-patterns` reference; the house style is the CSS-Modules command deck, not Tailwind defaults.

## 11. Technical requirements
- **Files likely to change:** new `skills/proof-loop/` (SKILL.md, controls.json, `registry_check.py`, `drills/`, `grade.py`, `install/`); `done-harness/scripts/donectl.py` (red_observed, recipe lint); `hooks/Stop/04_evidence_gate.py` (donectl consult); `~/.local/bin/guardian-watcher.py` and `jev-cap-watcher.py` (UNKNOWN states); `bootstrap.sh`; `ops-board/ops_board.py` (Proof tab).
- **Schema and migrations:** none (files only).
- **Config:** a settings.json hook entry (founder-gated).
- **Backward compatibility:** contracts locked before the change stay valid but are graded at most B until a red record is added.
- **Performance:** the Stop check reads local JSON only, under 200 ms; drills run weekly off the hot path.
- **Observability:** the registry is the observability surface; the digest line is the alert.

## 12. Security and privacy
- No new credentials. The Jev key stays where `jev_triage.py` reads it.
- Drills run in throwaway copies with no network writes.
- The registry holds paths and counts, never secret values.
- The prompt-injection surface is minimal: the Stop check reads reply text as data and matches it against records.
- Hook installation and permission changes are Class 3 for Phill.
- Every block writes an audit line with its reason.

## 13. Verification plan
- **Environment:** the Mini, a throwaway git repo per drill under the session scratchpad. **Isolation:** drills never touch real worktrees. **Prod-impossibility guard:** drills make no network writes and use no credentials; the guardian drill uses a local HTTP fixture. **Teardown:** the temp dirs are removed.
- **Static:** `python3 -m py_compile` on all new scripts. PLANNED.
- **Unit:** `pytest skills/proof-loop/tests` covers grade.py, registry_check.py and recipe lint. PLANNED.
- **Integration:** `python3 skills/proof-loop/drills/run_all.py --json`. Every planted defect must fire and every known-good run must stay quiet. PLANNED.
- **Negative control:** remove the red-first rule from a copy of donectl, and the "vacuous grep" drill must then report a miss. PLANNED.
- **Smoke:** on each machine, a planted done-claim is blocked by Stop and a planted write is refused by PreToolUse, each with its record (AC-8). `doctor`'s `hook_wired` is not evidence until it reads the parsed hooks. PLANNED, human-gated.
- **Manual:** Phill reads one scorecard line and says whether it is clear.

## 14. Loop and stress testing
- **Normal:** a weekly drill run.
- **Edge:** a repo with no `.claude/done` tree (the Stop check passes, but the grade is capped at C).
- **Malformed:** a corrupt controls.json row is reported with its line and leaves the other rows working.
- **Large:** a 31 MB failures log, read by streaming.
- **Empty:** no drills defined, which is itself a registry failure.
- **Duplicate:** two drill runs at once take a lock file.
- **Permission failure:** a drill without write access to its temp dir reports UNKNOWN.
- **Network or API failure:** `gh` down gives UNKNOWN, never unchanged.
- **Retry:** a failed drill is re-run once and both results are recorded.
- **Regression:** the 12 seed incidents become 12 drills.
- **Human checkpoint:** Stage 3 wiring.

Bypass attempts:
- (a) A builder edits the drill to always pass. Defence: drills are SHA-pinned in the registry, and the registry checker's own drill catches a drill that cannot fail.
- (b) A claim avoids done words ("shipped", "LGTM"). Defence: Jev claim triage flags the synonym for review, but it is advisory, so the residual is recorded.
- (c) The builder writes `red_observed` by hand. Defence: donectl records it only from its own run of the recipe, and the digest is pinned.
- (d) A control is unloaded. Defence: the registry checker sees the label missing and marks it UNKNOWN on the board.

## 15. Acceptance criteria (for the future build's Done contract)
- [ ] AC-0 Stage 0 record exists for each of the Mini, MacBook and PC. It lists the installed hooks by parsed `command`, the donectl SHA-256, the `~/.claude` HEAD, and the measured meaning of a PreToolUse hook timeout. A machine without a record is UNKNOWN.
- [ ] AC-1 `controls.json` lists every control in §9.1, plus `jev-claim-triage`, `05_claim_verifier` and the deadman, each with owner, wired-at, output, reader, cadence, staleness threshold, alert route and drill id. `registry_check.py --strict` exits 0. On a copy with `reader` removed from one row, its output names that row id and the field `reader`. A second copy with a different field removed gives a different message.
- [ ] AC-2 A contract whose recipe only greps for a new string (absence-red) cannot reach PASS. A baseline exit of 124, 126 or 127 is not accepted as red. `verify` runs `mutate-assert.py --expect-fail` per criterion, and exit 2 or 3 leaves it UNPROVEN. Each of these is shown red on current donectl first.
- [ ] AC-3 Recipe lint rejects the four seed patterns (pipe without pipefail, self-matching grep, double-escaped grep, timeout below the cold run). There is one test per pattern, each shown red first.
- [ ] AC-4 `drills/run_all.py --json` gives each of the 12 seed regressions (labelled as such, not as class coverage) TP only on delivery of the expected finding, and each known-good run TN. Each drill's own mutation check reports FN when the control's fix is reverted. A week with zero runs fails.
- [ ] AC-5 The watchers, run from their installed paths through env seams, report UNKNOWN on: a failed `gh` call, a `gh` timeout, a DNS/TLS error, a missing ledger, a corrupt sqlite ledger, a non-JSON ledger, a locked ledger and a renamed column. jev-cap records "sent" only on a real send, and after two delivery failures it raises `W-ALERT-DELIVERY`. Each case is shown failing on the current watchers first.
- [ ] AC-6 `grade.py` computes the Ladder-S rung (FAIL/UNPROVEN/A/AA/AAA/AAA+, names and meanings identical to gauntlet-ship) from records alone, and prints the one-line status for `--claim`. Every grade fixture gives the same grade with the Jev value absent, 0, 0.5, 1 or malformed. An AST check proves `grade.py` never reads the Jev key, and the injected mutant `if jev_score >= 0.9: grade = max(grade, "A")` turns the test red. An open guardian FAIL row caps AAA-S.
- [ ] AC-7 Each planted DEGRADED, STALE, unread and never-red control shows its row id in the regenerated board HTML. A drill run against a board copy that does not read the rows reports a miss (the negative control).
- [ ] AC-7a With the digest absent for 26 h, or the ops volume path missing, a push alert is delivered (fake transport in the drill, Hermes Telegram live). Shown red first.
- [ ] AC-7b Writers take `jobs.json.lock`. Two concurrent writers lose no row (stress drill), shown red on the current watchers first.
- [ ] AC-7c The Jev golden-set drill fails when the score model is replaced by a constant. A model-id change triggers a re-run. A planted self-asserting evidence string does not change queue order for Jev or the 03 panel.
- [ ] AC-8 (human-gated, Class 3) After Phill grants the Stop-hook rule, each of the three machines has a record of a real planted done-claim being blocked by Stop, a planted write being refused by PreToolUse, and the block-counter release producing a "claim released UNPROVEN" row. `doctor` reads parsed hook entries, and first shows red on a permission-only settings file.
- [ ] AC-9 `bootstrap.sh` installs idempotently, proved by two runs on a clean HOME copy. The applied-state ledger then shows a matching record from each machine.
- [ ] AC-10 The rollback drill passes on each machine while the gate is denying. The kill switch is honoured. Uninstall, then bootstrap, leaves the hook absent while the marker exists. Removing the marker and re-running bootstrap restores it.

## 16. Goal command
```text
/goal Build Proof Loop Stage 1-2 (registry, red-first, recipe lint, drills, grade, digest) per Wiki/ops/false-positive-controls-2026-10-26/spec.md until AC-0..AC-7c and AC-9..AC-10 pass under a locked donectl contract in a skills-library worktree; AC-8 waits for Phill's hook grant. No spend, no production writes, no settings.json edits.
```

## 17. Implementation sequence and crew
| Phase | Objective | Crew · model | Validation command | State |
|---|---|---|---|---|
| 0 | Re-observe every L claim in §2; record installed hooks on all three machines (AC-0); owner commits or drops the 283-line donectl.py diff; open a LOCKED donectl contract in a `~/.claude` worktree before the first write (the live gate denies otherwise) | scout · haiku; lead · opus for the contract | AC-0 | idle |
| 1 | Simple version (§9.0), in this order. (i) First, the kill switch `~/.claude/state/proof-loop.disabled`, honoured by `done_mutation_gate.py`, and the rule that any preflight/lock change runs selftest before it is reachable from the hook. The live write gate fails closed for every Bash call, so a bug there blocks the fix too. (ii) Then the fail-open fixes, the jobs.json lock, the doctor parse, the deadman push and count-then-rotate. (iii) Last, the I1-I4 identity fix behind (i). Start the before/after false-green count. | crew-builder · sonnet; review Cursor or OpenRouter swarm | AC-2 (verify-time red), AC-5, AC-7a, AC-7b, I1-I4 drills | idle |
| 1m | Two weeks of measurement after Stage 1 | scout · haiku weekly | false-green count vs the pre-Stage-1 baseline | idle |
| 2 | Only if 1m shows residual false greens: registry, drills runner, grade.py status line, Jev triage | crew-builder · sonnet | AC-1, AC-3, AC-4, AC-6, AC-7, AC-7c | idle |
| 3 | Stop-side done-claim consult with block counter and kill switch (founder-gated) | lead · opus | AC-8, AC-10 | idle, BLOCKED on Phill |
| 4 | Board Proof tab | crew-builder · sonnet | browser check via playwright-cli | idle |

**Three changes, three contracts (boris).** donectl binds evidence to one git root, and `~/.local/bin` and the ops board are not git repos. So the build splits:
- **(A) `~/.claude`:** donectl, the doctor fix, the I1-I4 fix, the 04/05 Stop consult and the bootstrap installers. It owns AC-0, AC-2, AC-3, AC-8, AC-9 and AC-10.
- **(B) Watchers:** first move guardian-watcher, jev-cap-watcher and their plists into `~/.claude/skills/guardian/` with a bootstrap installer, so they become versioned. Then the UNKNOWN states and the jobs.json lock. It owns AC-5 and AC-7a/b.
- **(C) Registry, grade and board:** it owns AC-1, AC-4, AC-6, AC-7 and AC-7c. The ops board needs its own git root before (C) can be bound, which is a decision for the board's owner.

**Data model (boris, deferred).** controls.json splits into a synced definition file plus an untracked per-machine state file before a second machine runs registry_check.
Pi Durable: UNAVAILABLE (UNI-2780 not confirmed merged); fallback is launchd weekly job on the Mini.

Loadout: `spm` (spec), `engineering-requirements` (gate), `done-harness` (preflight), `proof-discipline` / `control-design` (design rules, read via subagent), `unslop` (the one Phill-facing line). Plan review: one round, Cursor or OpenRouter swarm (Codex 401 per brief); max 2 rounds.

## 18. Session-handoff seed
- **Planned:** Proof Loop Stages 0-4.
- **Key files:** this spec, the sibling engineering.md, and board job `M-PROOF-LOOP-SPEC` in `/Volumes/Mini Mini 2T Storage/ops/jobs.json`.
- **Expected verification:** §13.
- **Deferred risks:** D1-D7 in §8, and Jev hosting region.
- **Pickup:** read §19 for Phill's three answers, then start Phase 0 in a fresh `~/.claude` worktree with its own donectl contract.

## 19. Recommendation
**Approve the experiment** at Stage 1 only: fix the known fail-open paths locally and reversibly, with no new hooks, then measure for two weeks before building anything bigger.

Founder batch:
1. Fix and measure first (about one day), building the bigger registry only if false greens remain? **Recommend yes.**
2. Confirm that the write-blocking gate already live on the Mini was meant to be on, and allow the done-claim check to be added to the Stop hook later, on all three machines with a kill switch? **Recommend yes to both. The Stop check would follow Stage 1.**
3. Use the grade words we already have (only claimed → done-local → done → good beyond doubt), with Jev only sorting the review pile and never setting a grade? **Recommend yes.**

**Stage 1 progress (append-only log).**
- 26/10 slice 1 is built in `~/.claude` on branch feat/proof-loop-stage1 at 4c7c69ef, unpushed. Its Done contract w_60cb7dffb44a is 8/8 PROVEN, including two mutation reds and the live doctor reading `hook_wired: true` on the Mini.
  - Contents: the live donectl hardening preserved; the kill switch; the doctor reading parsed hooks; the watchers versioned and failing closed; the shared jobs.json lock; false_green_count.py.
  - Independent review: Codex round 1 running.
- Slice 2 (deadman alarm plus count-then-rotate) is building on branch feat/proof-loop-stage1-deadman.
- Before-baseline: `baseline-false-greens-2026-10-26.json`, 8 weeks; memory-recorded false greens per week: W36 21, W37 13, W38 2, W39 6, W40 0, W41 0, W42 2, W43 1. It is a heuristic instrument. Its controls were shown working: a planted file is counted, and an unreadable repo or folder reads UNKNOWN.
- Kill-switch residual: the Bash check is a substring match, so a command that builds the marker name at run time is not caught. Prevention covers the obvious and accidental cases; detection (an audit line on every allowed call, plus the deadman alert while the switch exists) covers the rest.

**Founder answers (D, 26/10/2026, Phill in the Mini session phill-mac-4a): "yes to all three, go".** Decision 1 = yes: fix and measure first. Decision 2 = yes: the Mini write gate was meant to be on, and the Stop-side check is allowed later with a kill switch. Decision 3 = yes: Ladder-S words, Jev only sorts. Stage 1 is authorised. Merge and production remain Phill's.

`Waterline: Class 1 · Stage spec (rung UNVERIFIED/12, table not found) · FAIL as a delivered system (nothing built) — evidence: engineering_gate.py result recorded in engineering.md`
