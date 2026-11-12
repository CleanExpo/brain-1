---
type: sketch
component: one-shot-idea-method
status: grilled
rabbit_holes: [answer-clock-outside-working-hours, paid-run-cost-unmeasured, lead-settles-own-plan-dispute, abliteration-ccw-and-daily-cap-defaults, jev-approval-files-other-repos, one-week-fit]
no_gos: [second-pipeline-or-store, auto-merge, paid-engines-other-than-jev-and-abliteration, abliteration-before-sign-in-and-rule-change, jev-on-ccw-without-toby-approval, paid-fallback-at-quota, live-word-without-observed-run, changing-runner-labels-beyond-decision-5]
created: 2026-11-12
---

# Sketch: Method to one-shot an idea (Mission Control)

Detail and evidence: `~/session-handoffs/one-shot-idea-method-20261112.md`. Grill: [[26-one-shot-idea-method-2026-11-12]].

Phill, 12/11/2026: "add this to Mission Control as the "Method to 1 Shot an Idea" and have Fable 5.2 diagnose, research, scout, and present a Flow to build upon (Grill me session) ... and Cross LLM Vendor Red Team Discussions to better enhance and develop the "One Shot Prompt" to better now built through to done live the idea".

## Fat-marker flow

```
1 Idea in (you) -> 2 Diagnose and scout (Fable leads, Haiku collects) -> 3 Grill session (you)
-> 4 Red team (other vendors) -> 5 One-shot prompt (Opus: spec + finish lines)
-> 6 GO (you) -> 7 Build (Opus decides, Sonnet builds) -> 8 Prove (another vendor opens it)
-> 9 Merge (you), live check, lesson
```

Exists in Mission Control today (Pi-Dev-Ops `origin/main` `1b2bcd96`): steps 1, 6, 7 and the merge in 9, plus a single-pass read-only plan review (`mesh/plan_lane.py`). New: steps 2, 3, 4, 5, 8.

## Already decided (not grilled)

- Internal tooling starts on its own after the checks; everything else waits for GO (decision 5, 12/11/2026).
- Merge is Phill's. Subscription accounts only; Jev is the one API exception.
- RED TIER: "Real work is not called done until a model from a different vendor has tried to break it and the builder has answered every point in writing."
- Two red-team rounds at most on a plan.

## Open branches (TBD, in dependency order)

1. Which ideas enter the method: every idea, or only the ones Phill marks.
2. Which kind of idea the first version handles.
3. Where the grill happens: Mission Control panel, desktop chat, or phone.
4. What happens when a grill question goes unanswered.
5. Which engines the first red team uses.
6. Who decides when builder and challenger still disagree after two rounds.
7. Where the one-shot prompt is kept.
8. Allowance cap per idea.
9. What "live" means for an idea with no web page.
10. Appetite (time budget for the build).

## Answered from the codebase, not asked

- The plan lane runs one `claude -p` call with no model named and with Bash, Edit and Write denied.
- The idea card store is JSON under `.harness/idea-pipeline/`; the panel takes a one-word verdict only.

All ten branches resolved on 12/11/2026; answers and the final state are in the grill transcript.

RABBIT HOLES:
- Whether the one-hour answer clock pauses outside working hours.
- Cost of one Jev or abliteration run is unmeasured against the $1 per idea stop.
- The lead settles plan-stage disputes it is party to.
- Abliteration off CCW and inside the $20 a day: lead's defaults awaiting Phill's word.
- Jev approval files for product repositories other than Pi-Dev-Ops.
- Whether one week holds.

NO-GOS:
- A second pipeline, store or panel.
- Auto-merge.
- Any paid engine other than Jev, and abliteration once Phill has signed in and changed the accounts-only rule; no abliteration call before both.
- Jev on CCW code or data without Toby's written approval.
- Moving to a paid engine because a subscription engine is at its limit.
- Writing "live", "working" or "deployed" on a card where nothing was seen running.
