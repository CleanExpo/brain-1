---
type: outcome
component: harness-guardrail-audit
status: draft
created: 2026-09-17
---

# Outcome — harness guardrail grill closed, pitch drafted (2026-09-17)

## What was done
- Grill 16, Q2 to Q6, all DECIDED by Phill: [[../Grills/16-harness-guardrail-audit]].
- Sketch 16, incident 4 corrected: the L6 injections came from the real hook, not a spoofer.
- Pitch drafted (status draft, appetite 1w): [[../Pitches/16-harness-guardrail-audit]].

## Evidence (read or run this session)
- `~/.claude/settings.json` `TaskCompleted` registers `hooks/TaskCompleted/dod_gate.py`. The
  file is missing, and running the entry exits 2, which Claude Code reads as block. The plugin
  registers `${CLAUDE_PLUGIN_ROOT}/scripts/dod_gate.py` separately.
- `git diff` of `hooks/discipline/decision_rights_matrix.py` against `cf3f323` shows the
  removed text "L6 QUALITY GATE: previous emit FAILED — REWRITE REQUIRED".
- `donectl selftest` → 7/7, ENFORCED. `skills/done-harness/` is untracked in `~/.claude`.
- The release-gate hook blocked a prose heredoc append while the grill was being written.

## Still missing
- F1: delete the dead `settings.json` entry. Founder only; the agent's edit was refused as
  self-modification.
- F2: refresh the phone-gate token. F3: name the owner of the dirty `~/.claude` branch.
- Pitch ratification and a Linear epic.

## Next action
Phill ratifies the pitch (or edits it), and does F1–F3. Build moves 1–6 then follow.

## Approval required
Yes: F1–F3 and pitch ratification.
