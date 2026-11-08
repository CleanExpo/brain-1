---
type: pitch
component: harness-guardrail-audit
status: draft
appetite: 1w
sketch: ../Sketches/16-harness-guardrail-audit.md
grill: ../Grills/16-harness-guardrail-audit.md
rabbit_holes: ["does grill Q5 'merged' grant merge authority? (constitutional — not assumed)", "signing legitimate hook output so a real control can be told apart from injected text"]
no_gos: ["no agent removal or weakening of a security hook", "no gate that opens when its backend is unreachable", "no rule dropped when the Bash guards merge", "no money, secrets, destructive git or production in this work", "no Mission Control UI here — this pitch only produces the record the chip reads"]
linear_epic: TBD
created: 2026-09-17
---

# Pitch — Harness guardrails that say what they did

## Problem

Six control points sit on every Claude Code tool call. When one breaks, it looks exactly like a
real "no". Seen between 13 and 17 September 2026:

- The phone-gate token expired on 13 Sept. Every L3 action was blocked for four days and nothing
  showed it was down.
- A hook path that points at a missing file exits 2, and exit 2 means "block". It happened in
  incident 2, and it is **still live** in the `TaskCompleted` entry for `dod_gate.py` (grill Q6).
- The release-gate hook matches the letters `pr` in raw text, so it blocked
  `gh run list --workflow pr-checks.yml` and a prose heredoc append (grill Q3).
- The L6 reviewers told agents "REWRITE REQUIRED" from one reply with no context. This looked
  like spoofing but was the real hook (grill Q4).
- The per-turn rules note contradicts `CLAUDE.md` §7 on when to stop (grill Q5).
- Three systems each decide "done" (grill Q6).

## Appetite

**1 week.** Anything that does not fit is cut, not extended.

## Before the build — founder only (one ask)

- **F1.** Delete the one `TaskCompleted` entry in `~/.claude/settings.json` whose args are
  `/Users/phillmcgurk/.claude/hooks/TaskCompleted/dod_gate.py`. The file does not exist, the
  entry exits 2 on every event, and the plugin already runs `dod_gate.py`. The agent's attempt
  was refused as self-modification, correctly.
- **F2.** Refresh the phone-gate token (expired 2026-09-13T06:25:13Z).
- **F3.** Name the owner of the uncommitted work on `~/.claude` branch
  `fix/phone-gate-outward-token-overgate`. It holds the softened L6 injector that move 4 needs.

## The moves

1. **One harness health record.** An append-only JSONL with `source`, `state`
   (working / misfiring / down), `rule`, `reason`, `observed_at`. It carries no secret values.
   *Verify:* schema test; a planted "down" line is read back by a reader test.
2. **Phone gate writes "cannot ask" (Q2).** When the server is unreachable or the token has
   expired, the call still blocks, and the gate writes a `down` record at the same moment.
   *Verify:* with an expired-token fixture, the call is blocked **and** one `down` record exists.
   With the fixture removed, no record.
3. **One Bash guard (Q3).** Merge `no_cd_in_bash.py` and the release-gate hook into one script
   with a JSON verdict. Rules match parsed tokens. A crash or missing file is reported as a
   labelled block.
   *Verify:* regression tests for all three misfires: `gh run list --workflow pr-checks.yml`
   → allow; a heredoc whose body mentions `gh pr merge` → allow; guard file missing → labelled
   block, not a bare exit 2. Every existing release-gate test still passes. `gh pr merge 1` →
   block, as the positive control.
4. **L6 advice only, everywhere (Q4).** Ship the softened injector through the release gate so
   no machine prints "REWRITE REQUIRED". Each L6 NO adds a `misfiring`-class count to the record.
   *Verify:* `grep` for "REWRITE REQUIRED" across the synced tree finds nothing. A planted NO
   verdict produces an advisory block and a record line.
   **Review 2026-10-01:** if the verdicts are mostly noise, remove L6.
5. **Rules note matches §7 (Q5).** Rewrite the "Hand back when the asked task is done … Do NOT
   auto-chain" paragraph so agents loop until every task in play is tested, pushed, merged and
   Done. Trim the banned phrases already in `communication-contract.md`.
   *Verify:* the injected text no longer contains "Do NOT auto-chain"; hook tests pass.
6. **donectl is the only Done judge (Q6).** `dod_gate.py` asks `donectl status` instead of
   judging on its own. `04_evidence_gate.py` stays as the no-tool-use tripwire. Commit
   `skills/done-harness/`. Make the `rules/done-gate.md` command work on macOS and Windows.
   *Verify:* `donectl selftest` 7/7 on two machines; `dod_gate` blocks when the contract is
   absent and allows when it passes.

## Rabbit holes

- **Q5 and merge authority.** Phill's answer says loop until tasks are "merged". The Global PR
  release law still requires a human merge, except under UG-AUTONOMY-001. This pitch does not
  treat the answer as a grant. If it is meant as one, that is a constitutional amendment to
  ratify separately.
- **Signing hook output.** Telling a real control apart from injected text may need signing.
  That is not in this appetite.

## No-gos

See frontmatter. Above all, no agent removes or weakens a security hook. F1 is a founder
action for that reason.
