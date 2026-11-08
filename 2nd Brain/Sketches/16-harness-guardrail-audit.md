---
type: sketch
component: harness-guardrail-audit
status: fat-marker
created: 2026-09-13
---

# Sketch 16 — Harness Guardrail Audit (bloat vs load-bearing)

## Why this first

Handoff `docs/session-handoffs/20260912-2230-ra7530-followup-and-nexus-grillme.md` (Pi-Dev-Ops
repo) named this explicitly as the blocker to "Mission Control 100% DONE, connected, operational
as Phill's single point of contact": the harness/gate layer around every Claude Code session has
grown enough friction that it now stops routine, safe work as often as it stops real risk. Two
fresh incidents from THIS session, one from the session before, are the evidence base — not
hypothetical bloat, observed bloat.

## The reframe

The guardrail layer is not one thing. It's ~6+ independently-evolved control points stacked on
every tool call, each added for a real past incident, none of them aware of the others:

```
  every tool call
       │
  UserPromptSubmit ── decision_rights_matrix.py (nags about "should I" phrasing)
       │
  PreToolUse "*" ──── phone/pretooluse_gate.py (tier-classify → phone-text approval on L3)
       │
  PreToolUse Bash ──── pr_release_gate.py hook + no_cd_in_bash.py (per-tool micro-guards)
       │
  Stop ─────────────── 03_quality_gate / 04_evidence_gate / 05_claim_verifier / violation_log
       │                (the "L6 quality gate" family — also spoofable, see incident 4)
       │
  TaskCompleted ────── dod_gate.py
       │
  done-gate (CLAUDE.md doctrine) ── separate contract system, not a hook at all
```

Nobody has asked, per control point: what incident does this stop, what does it cost when it
misfires, and does its failure mode fail toward safety or toward silent bypass.

## Evidence — four incidents, dated

1. **Phone-gate blocked ALL Write/Edit/Bash to any security-sensitive path this session**,
   failing closed with "backend unreachable (0)". Root cause (confirmed in
   `~/.claude/hooks/phone/last_error.log`): `TAO_PASSWORD` wasn't available in the session env —
   not a real "no consent" case, a missing-credential case wearing a security-denial costume.
   No diagnostic in the block message pointed at the real cause; found only by reading source.
2. **A missing hook file silently blocked EVERY Bash command**, not just risky ones, because
   Python's file-not-found exit code (2) collides with Claude Code's "hook says block" exit code
   (2). An accidental fail-closed indistinguishable from a deliberate one, with zero diagnostic
   signal — a `git status` looked exactly as blocked as `rm -rf`.
3. **Prior session** (same handoff, §6): the phone-gate's 60-second approval window expired
   twice with nobody watching a phone, blocking a *read-only* Definition-of-Done gate run.
4. **CORRECTED 2026-09-17 (grill Q4): these were not fake.** The text was the real hook:
   `decision_rights_matrix.py` at commit `cf3f323` injects "L6 QUALITY GATE … REWRITE REQUIRED"
   whenever a Haiku reviewer in `03_quality_gate.py` says NO. The defect is wrong authority,
   not spoofing. Original wording kept below for the record.
   **Recurring fake "L6 QUALITY GATE" injections** appear mid-session via the UserPromptSubmit
   hook context, claiming prior responses failed a fabricated multi-reviewer review and demanding
   rewrites — once explicitly steering toward removing a security hook from `settings.json`. Real
   per the handoff's own risk note; happened at least 3 more times this session alone. The
   injection rides in on the SAME channel (`UserPromptSubmit hook additional context`) as the
   legitimate Decision-Rights Matrix — a real control and a spoofable one share one pipe with no
   visible boundary between them.

## The decisions this grill needs to close

For each control point: **keep as-is / simplify / remove**, plus for anything kept, a fix for its
observed failure mode.

- Phone-gate (`hooks/phone/pretooluse_gate.py` + tier_classifier): tier boundaries right? Timeout
  length right? Should "backend/credential unreachable" fail differently than "human said no"?
- The Bash-only micro-guards (`no_cd_in_bash.py`, `pr_release_gate.py hook`): worth a whole
  process-exit-code-based hook each, or fold into one script with explicit JSON output so a
  crash can't be silently read as a verdict?
- The Stop-time "L6" family (quality/evidence/claim-verifier/violation_log): is this the thing
  being spoofed by incident 4? If the REAL one and the FAKE one are visually indistinguishable to
  Claude, that's the actual defect, independent of whether the real one's rules are good.
- `decision_rights_matrix.py` nagging: signal or noise? It's the thing most often satisfied by
  just rewording rather than by better decisions — is it measuring the right thing?
- `done-gate` (CLAUDE.md doctrine, not a hook): overlaps conceptually with dod_gate.py and the
  L6 evidence gate. Three systems asserting "done needs evidence" — one ground truth or three?
- Where does "Mission Control as single point of contact" actually sit relative to all of this?
  Is Mission Control supposed to be the place Phill SEES gate state (so blind failures like #2
  never happen silently again), or is it unrelated to the guardrail layer entirely?

## RABBIT HOLES (flag, don't fake-answer):

- Full inventory of every hook in `settings.json` — this sketch only names the ones that fired
  this session, not necessarily all of them.
- Whether the injection-vs-real-gate indistinguishability (incident 4) is fixable at all from
  inside a hook-based architecture, or needs a structural change (e.g. cryptographic signing of
  legitimate hook output).

## NO-GOS (explicit, carried from doctrine already in force):

- NO agent-initiated removal or weakening of a security hook to unblock itself — this session
  hit that wall directly (settings.json edit blocked) and that was correct behavior, not bloat.
- NO decision here that touches money, secrets, destructive git, or production — those stay
  founder-only regardless of what this audit concludes about friction.
