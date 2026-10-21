---
type: wiki
name: Founder cockpit — what the one box Mission Control screen should look like (D9)
description: What the one-box founder cockpit should look like - one-screen hierarchy, idea-to-live run timeline in plain English, one-tap approval card, honest-unknown pattern, phone version, which of the /control tabs to delete, with Codex, Devin, Cursor, Copilot, Linear, Vercel, v0, Replit, Lovable, Claude Code web as references
updated: 2026-10-22
council: D9
---

# Founder cockpit (D9)

## Bottom line

One screen, one question: "what did I ask for, where is it, and what do you need from me?" Everything else is a drawer.

1. Top: the box. Type or speak an idea. Nothing competes with it.
2. Below: a list of runs, one row each, with one plain-English state and one verb on the right ("Approve", "Answer", "Open").
3. Tap a row: the run page. One vertical timeline from "Got it" to "Live, proven", with the approval card pinned on top when it is the founder's turn.
4. Machines, models and cost appear only as a small per-run strip ("Mac Mini, Claude, $0 extra"), never as their own destination.
5. Anything the system cannot prove says "Not known yet" with the reason. Never a blank, never a green tick it did not earn.

Every leader converges on the same shape: a task list, a per-task session you can follow, a diff you review, and a human gate before it goes live. None put a dozen tabs between you and the answer. Mobbin itself was not opened for this page (login wall); references below are public docs, so the visual look is [UNVERIFIED] and must be checked against Mobbin screens before build.

## How the leaders do it

- **Claude Code on the web.** Sessions sit in a sidebar list; each shows a diff indicator like +42 -18; you open the diff, leave inline comments, send them with your next message, then create a PR. A CI status bar has an Auto-fix toggle. Sessions keep running when the laptop closes and can be steered from the phone Code tab. A queued message can be taken back with an X. (https://code.claude.com/docs/en/claude-code-on-the-web)
- **Codex cloud.** Each task gets its own workspace and keeps running while the computer sleeps; you inspect changed files, ask for follow-ups, then commit or open a PR; you can continue from the mobile app, but creating a new environment needs web or desktop. Status values were not documented on the page [UNVERIFIED]. (https://learn.chatgpt.com/docs/cloud)
- **Cursor background agents.** Start and manage at cursor.com/agents on any device and in the iOS app; the agent pushes to a separate branch for merge-ready PRs; you can take over its remote desktop, test, then release it; viewers are read-only unless an admin enables follow-ups. (https://cursor.com/docs/cloud-agent)
- **Devin.** Conversational session view with live shell, embedded IDE and browser; you take over once there is a first draft; returns draft PRs; can be tagged from Slack or Teams. (https://docs.devin.ai/get-started/devin-intro)
- **GitHub Copilot coding agent.** Start from the agents panel, a conversation or an issue; it plans, edits and runs tests in a cloud environment, pushes a branch, opens one PR per task; logs show work and tools used, and the doc states "Logs do not replace your own review and testing". (https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent)
- **Linear agents.** You delegate by assigning an issue (it stays in My issues so you can track it) or by @mention; session state updates automatically from the activities the agent emits, the agent does not set it; the agent must acknowledge within 10 seconds. Lesson: status is computed from evidence. (https://linear.app/docs/agents-in-linear, https://linear.app/developers/agents)
- **Vercel deployments.** Preview and Production are two named places; Promote to Production is one action; rollback is a routing-layer change that takes effect within seconds, so undo is cheap. Deployment detail shows commit, build time, logs. (https://vercel.com/docs/deployments, https://vercel.com/docs/deployments/rollback-production-deployment)
- **v0.** Prompt, live preview with progress indicators for agent actions, automatic error fixing, one-click deploy, or open a PR for review. (https://v0.app/docs)
- **Replit Agent.** Plan mode shows an ordered task list you approve before building; checkpoints let you return to an earlier state; paid actions need confirmation ("Allow once"). (https://docs.replit.com/replitai/agent)
- **Lovable.** Publish dialog with a roughly 10 second Quick scan, a dot on the Publish button for unpublished changes, "Your website is live" confirmation, "Try to fix" replacing Publish on build errors, optional admin approval policy. (https://docs.lovable.dev/features/publish)

Patterns to steal: list of runs, one timeline per run, evidence one tap down, one primary button, a visible unpublished-changes marker, cheap undo. Pattern to avoid on the front: Devin-style live shell and IDE panes; they serve engineers, not a time-poor founder.

## The one screen

```
+--------------------------------------------------------------+
| [  What do you want built?                       ] [mic] [Go]|  1 the box
+--------------------------------------------------------------+
| NEEDS YOU (1)                                                |  2 only if non-empty
| +----------------------------------------------------------+ |
| | Add booking button to DR site   Ready for you            | |
| | Tested, checked by another model.  [Approve] [Look]      | |
| +----------------------------------------------------------+ |
| RUNNING                                                      |  3 run list
|  Fix CARSI quiz timer    Building      Mac Mini   2h ago     |
|  RA invoice wording      Being checked MacBook    20m ago    |
| DONE THIS WEEK                                               |
|  CCW footer link         Live, proven  13:02 today           |
+--------------------------------------------------------------+
| Today: 3 runs . machines 2 of 3 up . extra spend $0          |  4 one-line footer
+--------------------------------------------------------------+
Tap a row -> run page:
  Approval card (if it is your turn)
  Timeline: Got it > Planning > Building > Testing > Being checked > Ready for you > Going live > Live, proven
  Per-run strip: machine, model, cost, time  ("Not known yet" allowed)
  Drawer (collapsed): diff, logs, plan
```

Hierarchy, in order: (1) the box, (2) what needs the founder, (3) what is moving, (4) what finished, (5) one footer line of fleet health. Cost, machines and models live in the footer and the per-run strip, which meets the brief's goal of seeing every machine, model and dollar for that run on one screen (brief.md section 7).

## Run states in plain English

Eight steps; internal names stay in the drawer.

1. **Got it** - idea saved, nothing started.
2. **Planning** - split into parts, looking things up.
3. **Building** - writing the change on a named machine.
4. **Testing** - automatic checks running.
5. **Being checked** - a different model is reviewing it.
6. **Ready for you** - waiting for the one tap. The only state that asks for the founder.
7. **Going live** - approved, shipping.
8. **Live, proven** - we loaded the real site and saw the change at the shipped commit.

Side states: **Stuck, needs an answer** (a question for the founder; cloud Claude Code sessions likewise wait for the user's answer and resume, https://code.claude.com/docs/en/claude-code-on-the-web), **Failed, here is why**, **Paused, quota or machine down**, **Rolled back**. "Done" must never fire on merge: brief.md section 2 row 9 records that today "complete" fires on merge, not live proof. Step 8 turns on only after a live probe.

## Approval card

One card, fixed shape, pinned at the top of the run page and of the list.

```
Add booking button to DR site                       Ready for you
What changes for customers: a Book now button on the home page.
Proof so far:  Tests passed (24/24)   Second model checked: no blockers
               Preview: [open]        Size: 3 files, +41 -6
Cost of this run: $0 extra (subscription)   Machine: Mac Mini
If it goes wrong: one tap puts the old version back (seconds)
[ Approve and ship ]     [ Look first ]     [ Not now ]
```

Rules: (a) first line is the customer effect in plain English, not a PR title; (b) each evidence tick links to the real output, echoing Copilot's "logs do not replace your own review" warning (GitHub doc above); (c) state how to undo, modelled on Vercel's routing-layer rollback; (d) the button is disabled with the reason if required evidence is missing or stale or the head moved; (e) approval is bound to the exact commit shown. Founder law keeps merge and production deploy as founder action-time approval (brief.md section 4); this card is that tap. Replit's "Allow once" and Lovable's optional admin approval show one-tap gates are normal.

## Honest-unknown pattern

- Three display values only: **Known** (value, when, from where), **Not known yet** (grey, one-line reason), **Unavailable** (red, who can fix it). No dashes or zeros standing in for missing data.
- A seed or sample value is labelled "Example" with a stripe. This answers the standing problem that Mission Control shows synthetic data as real (memory: mission-control-shows-synthetic-as-real).
- Every number carries a small age ("2 min ago"); past a threshold it greys to "stale".
- Cost shows "$0 extra" only when metered spend was actually read as zero; otherwise "Not known yet, quota feed not connected".
- Status derives from emitted evidence, as in Linear where session state updates from agent activities (https://linear.app/developers/agents).
- "Live, proven" requires a probe record; without one the state reads "Merged, not yet proven live".

## Phone version

Cursor, Claude Code and Codex all treat the phone as a monitor-and-steer device (links above); here it is also the main approve surface.

- Same screen, single column. The box sits at the bottom (thumb reach) with a large mic button, because the founder is video- and voice-first.
- Top shows only "Needs you (1)" as a full-width card. No swipe-to-approve (accidental ships); approve is press-and-hold or a confirm sheet.
- Timeline becomes 8 dots with the current step named; tap to expand.
- Push notification for three events only: Ready for you, Stuck, Live proven.
- Creating a machine or environment is not a phone task (same limit Codex states).
- 16px minimum text, no tables, no logs on the front.

## Tabs to delete

The task listed twelve names (Live, Goal, Swarm, Models, Health, Roles, Build, Runs, Curator, Margot, Pipeline, Terminal). Proposed fate [UNVERIFIED against code; I did not open the dashboard]:

| Tab | Fate |
|---|---|
| Goal | Becomes the box |
| Live, Runs, Pipeline, Build | Merge into the run list and run page |
| Models | Becomes the per-run strip plus footer |
| Health | Becomes the footer line; detail in a drawer |
| Swarm, Roles | Delete from founder view; engineer-only drawer |
| Curator, Margot | Move to drawer; agents, not destinations |
| Terminal | Delete from founder view |

Also retire the separate Unite-Group command-centre as a second cockpit; brief.md section 3 already names two Mission Controls and four intakes as our own duplication.

## Musk lens

Delete first: twelve tabs to zero founder-facing tabs. Simplify: one noun (run), one verb (approve). Speed up: the scarce time is founder time, so aim for under 10 seconds from notification to approved. Automate last, only after one manual run through the screen is honest end to end. Test for every widget: what decision does it help the founder make this minute? If none, it goes in a drawer.

## Trump lens

The headline: "I typed an idea and it was live by lunch, and I tapped once." The leverage: the products documented above stop at the PR (Copilot, Cursor, Codex cloud) or at one-click publish (Lovable, v0); none of the pages read show proof-it-is-live plus per-run cost on the same screen [UNVERIFIED as a market-wide claim]. Make "Live, proven" the visible signature of the product.

## Open questions

1. One tap for merge and deploy together, or two? Founder law says action-time approval; a combined tap needs Phill's explicit ruling.
2. Should the approval card include a screenshot of the changed page (video-first founder)? Likely yes; a short recording is a stretch goal.
3. Mobbin screens for Codex, Devin and Cursor lists were not viewed [UNVERIFIED]; a pass on the logged-in browser profile is needed before visual design.
4. What does the backend expose today for live proof and per-run cost? If nothing, the first build shows "Not known yet" for them, by design.
5. Where does the engineer drawer live so Swarm, Roles and Terminal stay reachable on the Mini?

## Sources (accessed 2026-10-22)

- https://code.claude.com/docs/en/claude-code-on-the-web
- https://learn.chatgpt.com/docs/cloud (redirect from developers.openai.com/codex/cloud)
- https://cursor.com/docs/cloud-agent
- https://docs.devin.ai/get-started/devin-intro
- https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent
- https://linear.app/docs/agents-in-linear
- https://linear.app/developers/agents
- https://vercel.com/docs/deployments
- https://vercel.com/docs/deployments/rollback-production-deployment
- https://v0.app/docs
- https://docs.replit.com/replitai/agent
- https://docs.lovable.dev/features/publish
- Internal: /Users/phillmcgurk/.local/state/gs/projects/nexus-mission-control/spm/2026-10-22-idea-to-live-second-brain/brief.md
