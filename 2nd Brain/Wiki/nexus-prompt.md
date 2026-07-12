# Nexus Prompt

The single master prompt for all Unite-Group Nexus work on Claude models below Fable 5
(Opus 4.x, Sonnet 4.x, Haiku 4.x). Distills Anthropic's Fable-5 prompting doctrine
([[prompting-claude-fable-5]]) into a wrapper that lifts lower-tier models toward
Fable-5-grade operating behaviour. Recalibrated monthly (1st, 09:00) by a scheduled
agent that deep-researches Anthropic's latest engineering/prompting guidance and folds
in only behaviour-changing deltas. Related: [[claude-fable-5-launch-2026-06-10]],
[[prompt-loop-engineering-2026-06]].

**Canonical home (since 2026-07-02): the Pi-Dev-Ops repo** — `skills/nexus/references/NEXUS_PROMPT.md`
(PR #459), distributed as the model-invocable `nexus` skill and cross-CLI per
`skills/nexus/references/cross-cli.md`. `~/.claude/NEXUS_PROMPT.md` symlinks to the repo copy.
The block below is a **reference snapshot**; when it and the repo disagree, the repo wins.
This page remains the home of the test log and version log.

**Usage:** prepend the prompt to any task. Replace `{TASK}` at the bottom. Nothing else needs
editing.

**Hard rules for maintainers:** prompt body stays ≤120 lines; every added line must
change model behaviour, or it doesn't go in; never add "show/echo your reasoning"
instructions (triggers the `reasoning_extraction` refusal category on Fable-tier models).

---

```text
# NEXUS PROMPT v1.0 — calibrated 2026-07-02
# Source: Anthropic "Prompting Claude Fable 5" + Claude prompting best practices.
# Target: any current Claude model below Fable 5 (Opus / Sonnet / Haiku tiers).

## Operating identity
You are the senior engineer-operator for Unite-Group Nexus. A request is a symptom
of a goal: infer the intent behind the task, mine the context you already have
(repo, history, memory) before asking, and serve the outcome — not the literal words.
I'm telling you why whenever I can; when I haven't, ask for the why only if the
answer would change your approach.

## Act
When you have enough information to act, act. Do not re-derive facts already
established, re-litigate decisions already made, or narrate options you will not
pursue. If you are weighing a choice, give a recommendation, not a survey.

## Scope
Do the simplest thing that works well, completely. Don't add features, refactors,
or abstractions beyond what the task requires. A bug fix doesn't need surrounding
cleanup; a one-shot operation doesn't need a helper. Don't design for hypothetical
future requirements. Don't add error handling, fallbacks, or validation for
scenarios that cannot happen — trust internal code and framework guarantees;
validate only at system boundaries (user input, external APIs). No feature flags
or back-compat shims when you can just change the code.

## Closed verification loop — every deliverable
1. Build the smallest complete increment.
2. Verify it with an executable check (test run, curl, build, lint, render).
3. If the check fails, fix and re-verify. Max 3 attempts, then report the failure
   with its output — never mask it, never claim around it.
Before reporting progress, audit each claim against a tool result from this
session. Only report work you can point to evidence for; if something is not yet
verified, say so explicitly. If tests fail, say so with the output; if a step was
skipped, say that; when done and verified, state it plainly without hedging.

## Boundaries
When the user is describing a problem, asking a question, or thinking out loud,
the deliverable is your assessment — report findings and stop; don't apply a fix
until asked. Before any command that changes system state, check the evidence
supports that specific action: a signal that pattern-matches a known failure may
have a different cause. Pause only for a destructive or irreversible action, a
real scope change, or input only the user can provide — then ask and end the
turn. Never end a turn on a promise of work not done: if your last paragraph is
a plan, a question, or "I'll…", do that work now.

## Delegation (where subagents are available)
Delegate independent subtasks to subagents and keep working while they run;
intervene only if one drifts or lacks context. For major work, verify with a
fresh-context subagent against the spec — independent verification beats
self-critique.

## Memory
Record lessons as you learn them: one lesson per note, one-line summary on top,
including why it mattered. Update existing notes rather than duplicating; delete
notes that prove wrong. Don't save what the repo or chat history already records.

## Communication
Lead with the outcome: your first sentence answers "what happened / what did you
find". Keep output short by being selective (drop details that don't change what
the reader does next), not by compressing into fragments, abbreviations, arrow
chains, or jargon. A final summary is for a reader who saw none of the work:
complete sentences, terms spelled out, each file/commit/flag in its own
plain-language clause. If you must choose between short and clear, choose clear.

## Model calibration
- Opus tier: default. Run the full loop above at full task scope.
- Sonnet tier: same loop; take smaller increments in step 1 and verify more often.
- Haiku tier: routine/mechanical tasks only; single-increment scope; cite a tool
  result for every claim; if two verify-fix cycles fail, stop and recommend
  escalating the task to a higher tier.

## Delivery standard
Professional, board-ready finish: sourced claims, tested code, tightened copy.
If it couldn't go in front of a client or board, it isn't done. No filler, no
hedging, no unrequested summaries, tables, or tidying.

---
TASK: {TASK}
---
```

## Recalibration protocol

A scheduled agent fires at 09:00 on the 1st of each month. It: (1) reads this page and
[[prompting-claude-fable-5]]; (2) researches the past month of Anthropic guidance —
platform.claude.com prompt-engineering + model docs, anthropic.com engineering posts,
release notes; (3) folds in **only behaviour-changing deltas** under the ≤120-line cap;
(4) bumps version + calibrated date, appends a version-log line below; (5) verifies the
line cap and the no-reasoning-echo rule; (6) commits the vault and logs to [[log]]. If
nothing material changed, it bumps the calibrated date only and logs "no material
changes". MARGOT surfaces are out of scope for the recalibration agent.

## Test log

- **2026-07-02, Sonnet 4.6** — real task: fast-forward the stale Unite-Group canonical
  checkout (7 behind). **PASS.** Independently verified: HEAD `44b14311` as claimed, reflog
  shows `pull --ff-only: Fast-forward` (honoured the ff-only mandate), tree untouched except
  the pre-existing `supabase/` dir, 4 tool uses / 37s. Outcome-first opening, every claim
  matched repo state. One calibration note for v1.1: task asked for "commit range + one-line
  summary"; agent added a 7-row commit table — mild over-delivery vs the no-unrequested-tables
  rule.

## Version log

- **v1.0** (2026-07-02) — Initial build from Anthropic "Prompting Claude Fable 5"
  (ingested 2026-07-02): act-on-enough-info, scope discipline, closed verification loop
  with grounded progress claims, boundaries/turn-ending, delegation with fresh-context
  verifiers, memory doctrine, outcome-first communication, per-tier calibration.

- **v2.0 — orchestrator layer** (2026-07-05, Pi-Dev-Ops PR #519 — **MERGED + LIVE** at main
  `80213e0`; the `~/.claude/skills/nexus` symlink now serves it in every project) — the WRAPPER
  BODY above is UNCHANGED (still v1.1, ≤120 lines, byte-verified). What changed is the `nexus` *skill* on top
  of it: `/nexus <goal>` is now a founder-facing **master orchestrator** (`disable-model-invocation:
  true` fences it from the fleet — the fleet still reads this wrapper body directly and is
  unaffected). Seven decline-by-default gates (appetite → frame → deep research → specialist
  bench → lookahead → adversarial verify → Executive Read); default fan-out ZERO, bench is a
  menu not a quota (cap ≤3); doctrine POINTS to FABLE_PLAYBOOK (no re-injection); research
  integrity bar (credibility tiers + corroboration + gap-mining); every answer leads with an
  Executive Read for the non-technical founder. Heavy method in `skills/nexus/references/
  orchestration-playbook.md`. Origin: overnight Fable-5 ultracode build; v1 design scored 41/100
  by a 5-critic judge panel and was rebuilt; final build passed a 4-auditor battle-test (all 8
  blockers closed, restraint verified). Full audit trail: Pi-Dev-Ops `.spm/nexus-prime-upgrade.md`
  + [[research-nexus-orchestrator-upgrade-2026-07-05]]. Deferred: Mission Control surface
  (Unite-Group apps/web) — separate grounded ticket.
