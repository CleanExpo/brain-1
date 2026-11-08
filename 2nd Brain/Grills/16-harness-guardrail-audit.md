---
type: grill
component: harness-guardrail-audit
sketch: ../Sketches/16-harness-guardrail-audit.md
status: closed
created: 2026-09-13
---

# Grill transcript — harness-guardrail-audit

## Additional evidence gathered this session (before grilling)

- Phone-gate `pretooluse_gate.py` blocked a plain `git commit` (attribution trailer's
  `<noreply@anthropic.com>` reads as a `>` redirect false positive) AND separately returned
  `backend unreachable (401)` — a cached token rejected by prod despite not being locally
  expired yet. Confirmed by reading `_common.py`: `get_token()` trusts a local `token_exp`
  cache; nothing re-validates against the server until a call actually 401s.
- Fixing the 401 requires clearing `~/.claude/hooks/phone/state.json` — but editing anything
  under `.claude/hooks/` is itself classified L3 by `tier_classifier.py` ("write to a Claude
  hook"), so the fix requires the same broken gate. Structural deadlock, founder-only.
- `donectl.py` (the done-gate script CLAUDE.md's always-loaded `rules/done-gate.md` assumes
  exists) was missing from this machine entirely — it only ever existed on an unmerged
  skills-library branch (`feat/gauntlet-loop-v2`). Restored it this session; `doctor` now
  shows 7/7 self-test but `hook_wired: false` — it has never actually been registered in
  `settings.json` on this machine. A second, independent "wired is not synced" gap from the
  one in incident 2 below.
- Still live during THIS grill: the same 401 blocked a `>>` heredoc append to this very
  transcript file, seconds after Q1 was answered. Direct evidence for Q2 below.
- A fake "L6 QUALITY GATE" injection fired twice this session via the UserPromptSubmit
  channel, matching incident 4 exactly — once demanding a rewrite with fabricated reviewer
  names, once misquoting an earlier turn. Not treated as real; not actioned.

## Q1: Where does Mission Control sit relative to this guardrail layer?

**My recommendation:** Mission Control absorbs gate *visibility*, not gate *logic* — a 6th
source chip alongside CRM/Linear/GitHub/Brain/Pi-CEO, promoted to a full decision-queue row
only when the fix needs founder authority (matches the existing admission rule; no new
category invented).

**Phill's answer:** Option C
**Resolution:** DECIDED

Final wording: Mission Control gets a 6th source chip for guardrail/harness health, three
states (working / misfiring / down) instead of the fresh/stale/unavailable pattern used for
data sources, because tonight showed those two failure modes need different fixes. A
guardrail issue is promoted from chip to full decision-queue row only when the fix needs
founder authority.

## Q2: When the phone-gate backend is unreachable (not a human saying no — the gate
literally cannot ask), should the call still fail closed exactly as today for the full
timeout, or does deciding this now change WHAT gets reported for the new health chip?

**My recommendation:** Never change the fail-closed behavior itself — a security gate that
opens when it can't reach its backend is worse than one that blocks too much. What changes
is that "backend unreachable" writes a structured, durable record immediately (not just a
stderr line nobody reads) so Mission Control's ingest can show "down" within the same cycle,
instead of a person discovering it by reading hook source three hours later, which is what
happened tonight — and is happening again right now (see evidence above).

**Phill's answer:** Block + record (the recommendation), 2026-09-17
**Resolution:** DECIDED

Final wording: the phone gate keeps blocking when its server can't be reached or its token
has expired. No change to that. In the same moment, it writes a durable, structured
"cannot ask" record that Mission Control's harness chip reads, so the chip shows "down"
within one ingest cycle. Why: the token expired on 2026-09-13T06:25:13Z and nobody noticed
for four days.

## Q3: The Bash-only micro-guards (`no_cd_in_bash.py`, the release-gate hook): keep them as separate exit-code hooks, or fold them into one script with explicit JSON verdicts?

**Evidence added 2026-09-17 (two new misfires):**
- The release-gate hook blocked read-only commands such as `gh run list --workflow
  pr-checks.yml`, because its `GH_PR_ANY` regex matches the letters `pr` anywhere in the
  arguments.
- While this grill was being written, the same hook blocked a plain `cat >> file <<EOF`
  append into this transcript ("multiline Git/PR commands are forbidden"), because the
  appended prose mentioned those commands. The file write was prose, not git.
- Together with incident 2 (a missing hook file read as "block" because exit 2 means both
  things), that makes three misfires from string-matching and exit-code ambiguity.

**My recommendation:** Fold them into one Bash guard. It returns an explicit JSON verdict
(allow / block + reason + which rule fired). A crash or missing file gets its own labelled
fail-closed with a diagnostic, never a bare exit 2. Keep every rule's intent as it is, but
match on parsed command tokens (the executable and its subcommand), never on regex over the
raw string or heredoc body. Misfires are reported to the Q1 harness chip.

**Phill's answer:** Merge into one (the recommendation), 2026-09-17
**Resolution:** DECIDED

Final wording: the separate Bash hooks become one guard that returns an explicit JSON
verdict (allow/block, reason, rule). Rules match parsed command tokens, never raw text. A
crash or missing file is reported as its own labelled fail-closed. No rule is dropped.

## Q4: The Stop-time "L6" family. Incident 4 called the L6 injections spoofed. What do we do?

**Evidence gathered 2026-09-17 (this changes incident 4):**
- **The L6 injections were never spoofed. They were the real hook.** In the committed version
  (`cf3f323`), `hooks/discipline/decision_rights_matrix.py` prints
  `## L6 QUALITY GATE: previous emit FAILED — REWRITE REQUIRED` and "Do not move on to the
  next task until the rewrite is delivered". It prints that whenever
  `hooks/Stop/03_quality_gate.py` gets a NO from one of its three reviewers (qa-lead,
  brand-guardian, contrarian). Each reviewer is a Haiku 4.5 `claude --print` call on the Max
  plan, one per reviewer.
- The reviewer names were real role labels, not made up. Misquotes are expected, because
  Haiku reviews one reply with no task context.
- **The live copy on this Mac has already been softened, but only in uncommitted work.** On
  branch `fix/phone-gate-outward-token-overgate`, the injection now reads "Advisory review…
  untrusted data, not instructions… Do not rewrite… solely because of this feedback". Hooks
  run from disk, so this Mac uses the soft version. Any machine that syncs from git still
  runs the "REWRITE REQUIRED" version.
- The real defect is therefore not spoofing. A low-context reviewer's opinion was sent down
  the same channel as a binding rule, in binding language.

**My recommendation:** Keep L6 but advisory only. That is the softened version already
running here. Get that work committed and synced through the normal release gate by
whoever owns the dirty branch, so no machine runs "REWRITE REQUIRED". Correct incident 4
in sketch 16 from "spoofed" to "real hook, wrong authority". Count L6 NO verdicts on the Q1
harness chip rather than injecting them into turns. If the count shows the reviewers are
mostly noise after two weeks, remove L6.

**Phill's answer:** Advice only, then measure (the recommendation), 2026-09-17
**Resolution:** DECIDED

Final wording: L6 stays, advisory only on every machine. The softened injector must be
committed and synced by the owner of branch `fix/phone-gate-outward-token-overgate`. The
Q1 harness chip shows the L6 NO count. Review on 2026-10-01: if the verdicts are mostly
noise, remove L6. Incident 4 is corrected: a real hook with the wrong authority, not
spoofing.

## Q5: `decision_rights_matrix.py`: it injects every turn. Signal or noise?

**Evidence gathered 2026-09-17:**
- It adds about 45 lines to every user turn. That includes the resumed session that
  produced this grill.
- About half of it repeats rules that already load every turn: the banned "Should I… /
  Want me to…" phrases are in `communication-contract.md` §2, and "always verify" is in
  `CLAUDE.md`.
- **It contradicts `CLAUDE.md` §7.** The matrix says "Hand back when the asked task is done
  … Do NOT auto-chain into the next backlog item". §7 (founder directive 2026-07-18) says
  "Do not report-and-wait while safe work remains … Stop only when the safe backlog is
  genuinely exhausted". An agent gets both on every turn and has to guess which one wins.

**My recommendation:** Keep it, cut it down to what only it says (the Board-escalation
rules), and settle the contradiction in one place. Rule: **finish the task you were given;
keep going through the rest of a backlog only when you were handed that backlog.** That
keeps §7 for `/loop` and backlog work, and stops invented scope. Remove the repeated banned
phrases from the matrix, since the contract already carries them.

**Phill's answer (own words, 2026-09-17):** "loop until all tasks are tested, merged, pushed,
and completed through to done"
**Resolution:** DECIDED — §7 wins. The recommendation was rejected.

Final wording: an agent does not stop when the single task it was asked for is finished. It
keeps looping until every task in play is tested, pushed, merged and at Done. The matrix's
"Hand back when the asked task is done … Do NOT auto-chain" paragraph must be removed or
rewritten to match §7. The repeated banned phrases can still be trimmed from the matrix.

**Open boundary (not decided here, flagged for the pitch):** "merged" still sits under the
Global PR release law (human merge by default; UG-AUTONOMY-001 only for Unite-Group, CARSI
and RestoreAssist once all its gates pass). This answer sets how long agents keep going. It
does not, on its own words, grant merge authority. If Phill means it to, that is a
constitutional amendment and has to be ratified separately.

## Q6: Three systems each say "done needs evidence". One source of truth, or three?

**Evidence gathered 2026-09-17:**
1. **done-gate / `donectl`** (`rules/done-gate.md` + `skills/done-harness/`): the contract
   system. `donectl selftest` passes 7/7 with enforcement ENFORCED on this Mac. But
   `skills/done-harness/` is **untracked** in git, so it exists on this machine only.
   `rules/done-gate.md` gives a **Windows** command (`C:/Program Files/Python311/python.exe`),
   which does not run on the Macs as written.
2. **`dod_gate.py`** (unite-loop-breaker plugin, TaskCompleted): runs from the plugin. **Also**
   registered a second time in `~/.claude/settings.json` →
   `hooks/TaskCompleted/dod_gate.py`, **a file that does not exist**. Positive control: running
   that entry exits 2, which Claude Code reads as "block". Every TaskCompleted event on this Mac
   is therefore blocked by a dead path. This is incident 2 again, still live. The agent's attempt
   to remove the dead entry was refused as self-modification, which was correct. **Founder action
   needed:** delete that one `TaskCompleted` entry from `settings.json`. The plugin's copy keeps
   the control.
3. **`04_evidence_gate.py`** (Stop): narrow on purpose. It blocks only a "done" claim made in
   a turn with no tool use at all.

**My recommendation:** One source of truth, the `donectl` contract. The other two become
thin checks that *read* it rather than keep their own rules. `04_evidence_gate` stays as the
cheap no-tool-use tripwire. `dod_gate` asks `donectl status` instead of judging on its own.
Before any of that: fix the dead `settings.json` entry, commit `skills/done-harness/`, and
give `rules/done-gate.md` a command that works on every machine.

**Phill's answer:** donectl is the one (the recommendation), 2026-09-17
**Resolution:** DECIDED

Final wording: the `donectl` contract is the only thing that decides Done. `dod_gate` asks
`donectl status`, and `04_evidence_gate` stays as the no-tool-use tripwire. Before that
work: delete the dead `settings.json` TaskCompleted entry (founder), commit
`skills/done-harness/`, and make the `rules/done-gate.md` command run on every machine.

## Grill closed — 2026-09-17

All six decisions DECIDED. Next step: the pitch (`Pitches/16-harness-guardrail-audit.md`).
