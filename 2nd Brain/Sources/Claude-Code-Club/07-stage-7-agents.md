---
title: "Claude Code Club — STAGE 7 - AGENTS"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "STAGE 7 - AGENTS"
lessons: 28
---

# STAGE 7 - AGENTS

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️  STAGE 7 — Start Here

`[image: course-agents-orgchart.png]`

Until now, you sat in the chat and drove every step. This phase is the leverage jump: you stop doing the work and start **directing workers that do it for you** — including while you sleep.

This is the single biggest mindset shift in the whole course. It's the same shift a solo operator makes when they hire their first assistant: you stop being the one with hands on the keyboard and become the one who **assigns, reviews, and approves**.

#### Why this is the hinge of the whole course

Every previous stage made you better at directing Claude. This stage makes Claude run without you. The unlock isn't "more powerful AI" — it's that **your output stops being capped by your hours**. Get this mental shift first (you're a manager now, not a typist) and every tactic below makes sense. Skip it and you'll build a fancy chatbot instead of an actual worker.

#### What you'll walk away with

- A clear, plain-English picture of what an "agent" actually is — no jargon
- One real multi-step task fully handed off to an agent and reviewed by you
- One useful job set to run **on a schedule**, without you sitting there
- A repeatable habit: scope it → watch it once → trust it → stack the next one
Nothing here is harder than what you did in Phase 3. It's the same describe-and-direct skill — you're just pointing it at a worker instead of a build.

> Stuck more than 10 minutes? Post a screenshot in the community or reach out to **Duncan**. The skill here is learning to delegate cleanly, and that's exactly what we'll drill.

## 🧠 What An Agent Actually Is (Plain English)

`[image: course-agents-orgchart.png]`

> **You'll walk away with:** a jargon-free mental model of agents you can explain to a friend in one sentence.

Forget the sci-fi. Here's the whole idea:

> **An agent is Claude given a goal, the tools to reach it, and permission to take several steps on its own — then report back.**

You already use the "do it yourself" mode: you ask, Claude answers, you ask again. An agent is the **"go handle this and come back" mode.** You brief it once, it works through the steps alone, and it returns a result for you to check.

A **subagent** is a helper Claude spins up inside the same session for a side job — research, checking something, processing a pile of output. It works in its own separate space so it doesn't clutter your main conversation, then hands back just the summary. Claude Code already ships with built-in ones (called **Explore**, **Plan**, and **general-purpose**) and uses them automatically when a task fits.

The mental model that matters: **you are now the manager, not the worker.** A manager's job isn't to do every task — it's to scope the task well, hand it off, and check the result. That's the entire skill of this phase.

## 📋 Scoping A Job So It Finishes Without You

`[image: course-scoping-the-job.png]`

> **You'll walk away with:** the briefing formula that makes the difference between an agent that nails it and one that wanders off.

When you do a task yourself, you course-correct every few seconds. An agent doesn't get that — it gets your brief, then runs. So a vague brief produces a vague result, multiplied across every step it took. Scoping is the skill.

#### A weak hand-off (don't do this)

> "Clean up my notes folder."

Clean up how? Which folder? What does "done" look like? The agent has to guess at every fork.

#### A scoped hand-off (do this)

> "Look at every file in the `/notes` folder. For each one: give it a clear title based on its contents, fix obvious typos, and add a one-line summary at the top. Don't delete anything. When you're done, give me a list of what you changed so I can review before anything is final."

Notice the four ingredients in every good brief:- **The exact scope** — which files/inbox/folder, nothing wider- **The steps**, in order, in plain words- **The guardrails** — what it must not do ("don't delete", "don't send anything yet")- **The report-back** — what it shows you, so you stay the final approver

Same effort to think it through; the difference between a worker you'd rehire and one you'd never trust again.

## 🚀 Hand Off Your First Real Multi-Step Task

`[image: course-handoff.png]`

> **You'll walk away with:** one genuine multi-step job done end-to-end by an agent — with you watching it happen once.

Time to actually do it. Pick the prompt closest to a real chore you have, paste it into Claude Code, and **ask to see the plan first.** Watch it run once, all the way through. The goal isn't "perfect" — it's seeing a real task leave your hands and come back done.

#### Watch for

- **Always ask for the plan before it acts.** "Show me the plan first, then go" is your safety belt.
- It may say it's spinning up a helper to dig through files — that's a subagent doing the grunt work in its own space. Normal. Let it.
- If you want to keep working while it runs, press **Ctrl+B** to send the agent to the background; check on it later with **/tasks**.
- Your job the whole time is **review**, not redo. Read what it changed before you call it done.
**Prompts**

> Go through every file in [folder]. For each: add a clear title, fix obvious typos, and put a one-line summary at the top. Don't delete anything. Show me the plan first, then run it once and give me a list of every change so I can review.

> Take [my raw spreadsheet/list]. Clean it up: standardise the formatting, fix obvious errors, flag anything that looks wrong, and produce a tidy final version plus a short report of what you changed. Plan first, then do it while I watch.

> Research [topic] across [3 sources I name]. Pull the key points, resolve anything that conflicts, and write me one clean one-page summary. Show me your approach before you start.

## ⚠️  What Beginners Get Wrong

`[image: course-agent-beginners-wrong.png]`

Three mistakes sink almost everyone's first delegated task. Knowing them in advance is most of the cure:

- **Vague delegation.** "Sort out my emails" gets you nothing useful. The agent inherits exactly the clarity you gave it — no more. If you couldn't hand the brief to a new assistant and walk away, it's not scoped yet.
- **No review gate.** Letting an agent send, delete, publish, or pay without you approving first is how people get burned. Every hand-off ends with "show me before it's final." You are always the approver. Build that in from message one.
- **Over-automating before it works once.** People try to put a job on a schedule before they've ever watched it succeed manually. Backwards. The rule is: **make it work once with you watching → then trust it → then automate it.** Never schedule a thing you haven't seen work.
> The fix for all three is the same instinct: scope tight, watch the first run, keep the final yes. Speed comes after trust, never before it.

## 🌙 Make Work Happen Without You (Scheduling)

`[image: course-agent-scheduling.png]`

> **You'll walk away with:** one useful job set to run on a schedule — output waiting for you instead of you doing it.

This is where output stops being capped by your hours. Claude Code can re-run a task on a schedule so it just happens. There are three ways, simplest first:

- `/loop` (in-session, quickest). Type `/loop 30m check [thing] and tell me what changed` and it re-runs that prompt every 30 minutes while your session is open. Press `Esc` to stop it. Note: it lives in this session and auto-expires after 7 days — perfect for "watch this for me this afternoon."
- **A one-time reminder.** Just say it in plain English: "remind me at 3pm to post the update" or "in 45 minutes, check whether that finished." Claude schedules it and fires once.
- **Routines (runs even with your computer off).** For "every morning, forever" jobs, a Routine runs on Anthropic's own servers — no terminal open, no machine on. Use the `/schedule` command in Claude Code to set one up (these run at most once an hour).
Start with `/loop` on something low-stakes you can watch. Graduate a job to a Routine only after you've seen it run clean a few times.

**Prompts**

> /loop 1h check [inbox/folder/feed] for anything matching [criteria] and post me a one-line summary of anything new

> Every weekday morning, summarise [thing I check daily] into 3 bullets and leave it ready for me. Set this up as a routine so it runs even when my computer is off — but show me one sample run first.

## 🔗 Chain A Tiny Automation You'll Actually Use

`[image: course-chain-automation.png]`

> **You'll walk away with:** one small end-to-end automation a non-coder genuinely benefits from — built and proven once.

An automation is just a scoped hand-off plus a schedule, pointed at something you repeatedly do by hand. Don't reach for clever. Reach for **annoying and weekly.**

Good first automations for a non-coder:- "Every Friday, gather the week's [wins/numbers/notes], draft a short recap, and leave it for me to approve before anything goes out."- "Each morning, scan [folder/feed] and draft replies for anything matching [criteria] — leave them as drafts, don't send."- "Once a week, take new entries in [list] and turn them into a clean formatted summary I can paste anywhere."

Every one of these keeps a **human approval gate** ("leave it for me", "don't send", "draft only"). That's deliberate — a good automation does the work, you keep the yes.

Build one. Run it manually once and watch it. Only then put it on a `/loop` or a Routine. That sequence — works once, then automated — is the whole discipline.

## 🎯 STAGE 7 — Homework

`[image: course-agents-homework.png]`

Don't move on until you've actually done this — directing beats reading.

- **Scope and hand off one real multi-step task.** Use the briefing formula (scope · steps · guardrails · report-back).
- **Watch it run once, end to end.** Read what it did before you call it done.
- **Capture it as something visual.** A screen-recording of the run, or have Claude turn the output into a one-pager / results card you can show off — not raw text. This is what you'll post.
- **Set one job on a schedule** — a `/loop` or a Routine — with a human approval gate built in.
- Write down the one chore you'll never personally do again. Pin it where you'll see it.
> **✅ Done when:** an agent has completed at least one multi-step task end-to-end without you driving it, you've captured a screenshot/recording of the result, AND one job is now running on a schedule with a review gate.

## ✅ STAGE 7 — Summary

`[image: course-agents-summary.png]`

You just crossed the line that separates people who use Claude Code from people who get leverage from it. You learned what an agent really is (a worker you brief once), the scoping formula that makes a hand-off succeed, the three mistakes that sink beginners (vague briefs, no review gate, automating before it works), and how to make real work happen on a schedule — even with your computer off.

You're no longer the typist. You're the **director**. Output is no longer capped by your hours.

**Your progress:**- ✅ STAGE 1 — Start Here- ✅ STAGE 2 — Memory- ✅ STAGE 3 — Your First Website- ✅ STAGE 4 — Landing Pages- ✅ STAGE 5 — Skills & MCP- ✅ STAGE 6 — Video & Content- ✅ STAGE 7 — Agents- ⬜ STAGE 8 — Get Paid- ⬜ STAGE 9 — Scale & Automate

## ✍️  STAGE 7 — Your Mission

`[image: course-agents-mission.png]`

Post **proof your agent actually ran — and make it ****visual****, not a wall of text — titled "Phase 7 Mission". Lead with one of: a short screen-recording of the agent doing the work on its own, or a clean visual one-pager / results card** of what it produced (have Claude generate it — a styled summary of the wins, the table, the before/after). Show the outcome so someone stops scrolling and goes "wait — it did all that on its own?" If the only output is plain text, have Claude turn it into a visual one-pager first. Then drop your brief underneath so others can steal it, plus the one job you put on a schedule. Bonus points if it's a chore you'll genuinely never do by hand again. Tag **Duncan** if you want your hand-off pressure-tested.

## 🤝 Get Involved

Your best automation is worth more shared — people will copy it, tweak it, and post their version, and that's exactly the point. Drop your scheduled job in the community and go reply to one person still in Phase 3–6 who's stuck on delegating. Teaching the hand-off skill is the fastest way to lock it in for yourself.

## 🧬 The 5-Part Agent Recipe (Every Agent You'll Eve

`[image: course-agent-recipe.png]`

> **You'll walk away with:** a single, repeatable formula for writing any agent — so you stop staring at the screen wondering 'what goes in the file?' and start shipping one in under ten minutes.

Every agent worth keeping has the same five ingredients. Miss one and it either wanders, breaks, or quietly does something you'll regret. Learn the recipe once and you can write a new agent in under ten minutes for the rest of your life. This is the most important page in the whole phase — bookmark it.

#### The five parts (memorise these in order)

- **Name.** A short handle — `inbox-triage`, `code-review-buddy`, `daily-draft`. Lowercase, dashes, no cuteness. The name is how you'll call it; you'll type it a hundred times. If you can't say it out loud without smirking, rename it.
- **Soul.** A 2–3 sentence identity. Who is this agent? Voice, attitude, what they care about, what they refuse to do. This is the personality file — same SOUL idea you saw earlier in the course. It's not decoration; it's what stops a generic-feeling result. The agent inherits this every single run, so write it like you're hiring a permanent assistant.
- **Job.** ONE sentence mission. If you can't write it in one sentence, the agent's not scoped — split it. "Read every unread email, label it by urgency, draft a 2-line reply for anything in the top tier, send nothing." That's a job. "Help with my inbox" is a wish.
- **Keys.** What tools and folders it's allowed to touch. Read-only? Can it write files? Can it run terminal commands? Can it touch the internet? This is the seatbelt. **Tight by default, loosened on purpose.** A read-only content agent has no business holding the keys to your terminal.
- **Stop-condition.** How does it know it's done? "When every email is labelled and drafts are saved to `/drafts`." Without a stop-condition agents keep going, waste tokens, and overshoot the target. Vague stop-conditions ("when it's good") = wandering. Measurable ones ("when 3 files exist in /drafts/[date]/") = clean exits.

#### Worked example — `inbox-triage`

- **Name:** `inbox-triage`
- **Soul:** "You are a calm, ruthless executive assistant. You protect my attention. You never write fluff. You'd rather say 'no reply needed' than pad a draft. You treat every minute of mine as if it were billable."
- **Job:** "Sort every unread email in the last 24 hours into URGENT / RESPOND / FYI / IGNORE, and draft a 2-line reply for anything in URGENT or RESPOND."
- **Keys:** Read Gmail. Write to `/drafts/inbox-triage/`. **No sending. No deleting. No labels touched yet.**
- **Stop-condition:** "Every email accounted for; drafts saved; one-line summary printed back to me."

#### Why these five and not seven

Beginners want to add fields. "Personality archetype." "Voice guidelines doc link." "Success metrics dashboard." All of it bloats the file and dilutes the SOUL. The five above are load-bearing — drop any one and the agent breaks in a predictable way (named in the breakage lesson coming up). Add a sixth and you just made every future agent harder to write.

Print the five lines on a sticky note. Every agent you ever build follows the same five lines. New agent? New sticky? Five lines. That's the whole template, forever.

## 🛠️  Building Your First Agent End-To-End

`[image: course-build-website.png]`

> **You'll walk away with:** one real, working agent committed to your project — that you can invoke any time with one command and that drafts content in your actual voice.

Stop reading. We're building one. Target: `daily-content-draft` — an agent that, on command, drafts 3 post options in your voice from one rough idea, leaves them as text files in a folder, and **never posts anything**. By the end of this lesson there will be a real file in your real project with your name attached to it.

#### Step 1 — Make the folder and file

In your project root, ask Claude Code to create the agent file at the canonical path: `/.claude/agents/daily-content-draft.md`. (Claude Code looks here automatically — both project-scoped and user-scoped agents live in `.claude/agents/`. Project agents take priority, so if you ever override one, you'll know where to put the version.) Just say:

> "Create a new agent file at `.claude/agents/daily-content-draft.md` and open it for me to edit. Don't write anything in it yet — I'm pasting the structure."

#### Step 2 — Write the file (in plain English)

Paste this exact structure inside the file. Fill in the brackets with your real details — your name, your voice, your library path:

```
---
name: daily-content-draft
description: Drafts 3 post options in my voice from one rough idea. Saves drafts only — never posts.
tools: Read, Write
---
```

## SOULYou are [your name]'s ghostwriter. You write the way they actually talk —[paste 4–6 sentences describing your voice. Punchy or thoughtful?Lowercase or sentence case? Emojis, sparingly or never? Profanity?Long sentences or short ones? Stories or frameworks?].You'd rather write one sharp post than three mid ones. You never usethe words "leverage," "unlock," or "in today's world." You write likea human, not a LinkedIn motivational poster.

## JOBWhen invoked with a rough idea, produce exactly 3 post options:1) a short hook-driven version (under 280 chars)2) a medium story version (3 short paragraphs)3) a long teaching version (with one specific example from my notes if you can find one)

## KEYS- Read access to /content-library/ for voice reference- Write access ONLY to /drafts/daily-content-draft/- Never call the internet. Never post anywhere. Never email.

## STOP-CONDITIONThree files written to /drafts/daily-content-draft/[date]/. Print a 3-line summaryto me listing each filename and its hook. Then stop and wait for me.```

#### Step 3 — Scope its tools (the keys)

Notice the `tools: Read, Write` line at the top — that's the seatbelt. No Bash, no internet, no destructive anything. **Default to the fewest tools that get the job done**, then add one back if you genuinely need it. A drafting agent never needs Bash. A research agent never needs Write. Match tools to job, not "just in case."

#### Step 4 — Trigger the first run

Back in Claude Code, type:

`Use the daily-content-draft agent on this idea: "[your rough idea here]"`

Claude picks up the agent file, takes on its SOUL, runs the job, and stops at the stop-condition. Watch it once, all the way through. Don't multitask. The first run is the one that teaches you what you got wrong in the file.

#### Step 5 — Read the result and adjust the FILE (not the prompt)

The 3 drafts are sitting in `/drafts/daily-content-draft/`. Read them out loud — your ear catches voice problems your eye misses. If the voice is off, **edit the SOUL section** in the agent file, not the prompt you typed. Fix the agent, not the request. That's the whole loop. Every fix to the file is permanent; every fix to the prompt evaporates the moment you close the session.

Run it twice more with two different rough ideas. By the third run, the voice should be uncannily close to yours. If it isn't, your SOUL section is too short — go add 2 more lines and a sample post.

**Prompts**

> Create a new agent file at .claude/agents/daily-content-draft.md and open it for me. Don't write anything in it yet — I'm going to paste the structure.

> Use the daily-content-draft agent on this idea: "[paste your rough idea]". Show me the plan first, run it, then list the three filenames it produced and the hook line of each.

> Read /drafts/daily-content-draft/[date]/ aloud to me one file at a time so I can tell you which version is closest to my real voice. Then suggest 3 specific edits to the SOUL section of the agent file based on what I said was off.

## 🎼 Orchestrator + Sub-Agents (When To Split A Job)

`[image: course-orchestrator.png]`

> **You'll walk away with:** a clean mental model for when to use one agent vs. several — so you don't over-engineer your first month and end up with 8 broken specialists instead of 1 working agent.

One agent doing one job is the default. Don't split work just because it sounds cool or because you saw someone on Twitter with a 12-agent swarm. You split when **one of these three things is true** — and not before:

- **The job has clearly separate specialists.** "Research → Draft → Review" is three different brains. Trying to do all three in one agent makes the voice mushy and the research shallow. The researcher wants to be thorough; the drafter wants to be punchy; the critic wants to be brutal. One personality can't be all three.
- **The job needs a lot of throwaway context.** Reading 200 files to answer one question? Spin up a sub-agent for the reading — it works in its own clean space and hands you back only the summary. Your main session stays uncluttered, and you don't burn your context window on file dumps you'll never read.
- **You want one piece swappable.** If today's drafter is fine but tomorrow you want a different voice (a different brand, a different audience), having the writer as its own file means you swap one agent without rebuilding the whole thing. Modularity is for future you.

#### The orchestrator pattern (in plain words)

The **orchestrator** is the one you talk to. It doesn't do the work — it **routes**. It reads your request, decides which specialist sub-agent to call, hands off a clean brief, gets the result back, and either calls the next specialist or returns the final to you. Think of it as a project manager who never types anything themselves.

A worked example for a content workflow:- `content-orchestrator` — the one you invoke. Job: take a rough idea, route it through the three specialists, return one finished post and the critic's notes.- `content-researcher` sub-agent — reads your content library + any notes, finds the 3 strongest angles, returns them with a one-line case for each. **No writing.**- `content-drafter` sub-agent — takes the chosen angle and writes the post in your voice (same SOUL we built in the previous lesson). **No research, no editing.**- `content-critic` sub-agent — reads the draft cold, flags weak hooks, mid lines, or anything that sounds AI-generated. Returns notes only. **Never rewrites.** That last rule is non-negotiable — once a critic starts rewriting, your voice slowly disappears into theirs.

The orchestrator briefs each one with **only what it needs** — not the whole conversation history. Sub-agents have short attention spans on purpose; that's a feature, not a bug. A drafter who saw the research conversation will try to "justify" the angle in the post. You don't want that.

#### What NOT to over-engineer

- **Don't split until one-agent breaks.** Build one agent first. Only split when you can point at a specific reason ("the voice gets watery when it also does research" or "the context is too heavy for one pass"). Premature splitting is the #1 way beginners spend a weekend building nothing that works.
- **Don't have 6 sub-agents on day one.** Two is great. Three is the limit until you've watched it work for a week. Most "complex" workflows in this course are 2 sub-agents under one orchestrator — and that's plenty.
- **Don't let sub-agents talk to each other.** They report up to the orchestrator. Lateral chatter between sub-agents = chaos, infinite loops, and weird emergent behavior nobody can debug.
- **Don't put the orchestrator on a schedule before the sub-agents are stable.** The orchestrator is only as reliable as its weakest specialist. Stabilise each one alone first, then chain them.

#### The minimal multi-agent test

You're ready to split when you can write down: "specialist A does X, specialist B does Y, the orchestrator calls A then B." If you can't write that in two lines, you're not splitting — you're flailing. Go back to one agent and tighten the SOUL.

> 🧩 **Want the four off-the-shelf patterns?** Once the when-to-split instinct above feels real, the next lesson — **The Four Subagent Patterns (Code Review · Explore-Then-Act · Parallel · Simplifier)** — gives you four named shapes you can copy-paste instead of inventing your own. Read this lesson first for the mental model; that one for the four templates.

## ⚡ Custom Slash Commands — Bottle The Whole Thing

`[image: course-slash-commands.png]`

> **You'll walk away with:** one agent invocation packaged into a custom slash command — so a workflow you run weekly becomes a one-liner forever and you stop re-typing the same wrapper.

Once you've invoked the same agent a few times with the same setup, the brief itself becomes the bottleneck. You're typing "Use the daily-content-draft agent on this idea: …" for the tenth time and thinking "there has to be a faster way." There is. Package it into a **custom slash command**. From then on it's a single keystroke combo and a parameter.

#### What a custom command actually is

A small markdown file Claude Code reads as a named shortcut. Drop it at `/.claude/commands/your-command.md` (project-scoped — lives in this repo) or `~/.claude/commands/your-command.md` (user-scoped — lives in every project you open). The filename becomes the command. Inside, you write the prompt template — with `$ARGUMENTS` as the spot where your input goes when you call it.

#### Worked example — `/draft`

File: `/.claude/commands/draft.md`

```
---
description: Drafts 3 post options in my voice from one rough idea.
argument-hint: <rough idea>
---
```

Use the daily-content-draft agent on this idea: "$ARGUMENTS".Show me the plan, then run. When done, list the three filenames it producedand the hook line of each, then stop.```

That's the whole file. Now in any session you just type:

`/draft my Friday post about firing my first employee`

…and the whole agent fires. No re-typing the wrapper. No copy-paste of the long brief. Just the new input.

#### A second worked example — `/review`

File: `/.claude/commands/review.md` (project-scoped, for the engineer side of you)

```
---
description: Reads the current diff and returns 5 specific code-review notes.
argument-hint: <optional: focus area like "performance" or "security">
---
```

Use the code-review-buddy agent on the current git diff.$ARGUMENTSReturn exactly 5 notes, ordered by severity. No rewrites — notes only.```

Now `/review security` is a one-liner for the rest of your life.

#### What to put behind a slash command (and what not to)

- **Yes:** anything you've already run 3+ times by hand and got a clean result from. Drafting, code reviews, weekly recaps, inbox sweeps, weekly metric pulls, brainstorms.
- **No:** anything still unstable. If the brief still needs tweaking, leave it as a paste-able prompt — wrapping a broken thing in a shortcut just makes the breakage faster.
- **No:** anything that only makes sense once (one-off audits, exploration). Slash commands are for repetition. One-offs are just prompts.

#### Project-scoped vs user-scoped — pick on purpose

- **Project-scoped** (`.claude/commands/`) — lives in this repo, ships with the codebase, available to teammates. Good for: `/review`, `/test-this`, `/deploy-check`.
- **User-scoped** (`~/.claude/commands/`) — lives across every project. Good for: `/draft`, `/inbox`, `/weekly-recap` — things that are about you, not about this codebase.
A simple rule: if the command depends on the project's files, project-scoped. If it depends on your voice or your habits, user-scoped.

#### Beginner mistake to dodge

People wrap commands around agents they've never watched succeed. Result: a one-liner that produces garbage faster than typing. **Watch the agent work cleanly twice → THEN bottle it.** Same rule as scheduling: works first, automated second. The slash command should be the celebration, not the attempt.

**Prompts**

> Create /.claude/commands/draft.md with the structure that calls the daily-content-draft agent and uses $ARGUMENTS as the input idea. Make it user-scoped so it's available in every project. Show me the file when you're done.

> Make me a /weekly-recap slash command that pulls the week's wins from /notes/ and drafts a recap I can approve before posting. Project-scoped. Leave the output as a draft only — no posting.

> List the prompts I've typed manually 3+ times in the last week based on my session history. Suggest which ones are worth turning into slash commands and which aren't. Don't build them yet — just the audit.

## 🪝 Hooks — The Pre-Action Safety Net

`[image: course-hooks-safety-net.png]`

> **You'll walk away with:** a working hook installed that pauses or blocks a destructive action before it fires — so the agent can't quietly nuke something while you're getting coffee.

Agents move fast. Sometimes too fast. A **hook** is a tiny rule that fires before a tool runs — pre-edit, pre-bash, pre-write — and gets a vote on whether it's allowed to happen. Think of it as a bouncer for your agents. The agent says "I want to run this command"; the hook says "let me see ID first."

This is the single most important safety lesson in the whole phase. The phrase "the agent deleted my project" is something you say once in your career — and only if you skipped this lesson.

#### Two hooks every builder should have on day one

- **A pre-bash guardrail.** Before any shell command runs, check it for danger words like `rm -rf`, `drop table`, `force push`, `sudo`, `> /dev/`. If detected, **block it and ask the human.** That single hook prevents 90% of "the agent deleted my project" horror stories. The other 10% are different hooks below.
- **A pre-edit fact-check.** Before the agent edits a file you care about (your `README`, your prod config, your `.env` file, your `package.json`) the hook surfaces a "are you sure?" and shows what's about to change. You stay the approver on the things that matter. Random log files? Let it edit freely. Production config? Hard stop.

#### How to set one up (the low-friction way)

You don't need to write bash from scratch. Just ask Claude Code:

> "Add a pre-bash hook that blocks any command containing `rm -rf`, `drop database`, `git push --force`, or `sudo`. On match, pause and require explicit human approval before running. Put it in `.claude/settings.json`. Show me the file before saving."

Claude writes the hook config, you read it once, save it, and from then on **every agent in this project respects that rule**. It's not per-agent — it's a project-wide rule the agents can't argue with. You can't tell an agent "ignore my hooks." That's the whole point.

#### Other guardrails worth installing this week

- **Scope-lock hook** — the agent can only touch files inside the project folder. Block writes to your desktop, your home dir, anywhere outside the repo. This catches the "agent decided to organise your whole computer" scenario.
- **Draft-only mode for content agents** — block any tool call whose description includes "send," "publish," "post," or "email." Forces every output to land as a file in `/drafts/` first. You become the publish button.
- **Approval gate on commits** — block any `git commit` without an explicit human "go." This keeps your history clean while you're learning and keeps an agent from auto-committing experimental garbage.
- **Network-block for offline-only agents** — your drafting agent shouldn't be calling the internet. A pre-network hook that blocks all outbound calls unless the agent's `tools` line explicitly allows it.

#### What beginners get wrong

- **No hooks at all.** Then they let an agent run unattended overnight and learn the hard way. Don't be the cautionary tale.
- **Too many hooks.** Every action pauses for approval and you've just recreated the slow typing job you were escaping. Two or three sharp hooks > ten paranoid ones. If you're approving more than 5 things per session, your hooks are too tight.
- **Forgetting hooks exist.** Then wondering why an agent "didn't do anything" — it was blocked, and the log says so. Read the hook log. Every time something feels off, the answer is in the log.
- **Putting hooks only in one project.** Some belong globally. The `rm -rf` guard should be in your user-level settings, not per-project — you'll forget to install it in the new project, and that's exactly when the accident happens.

#### A sane starter hookfile

Three hooks: pre-bash danger words, scope-lock to project folder, draft-only mode. Install those once, sleep well. Layer in more only when a specific incident demands it. Hooks are like locks — too few and you get robbed; too many and you can't get in your own door.

**Prompts**

> Add a pre-bash hook to .claude/settings.json that blocks any command containing 'rm -rf', 'drop database', 'force push', or 'sudo'. On match, pause and require explicit human approval. Show me the config before saving.

> Add a draft-only hook for my content agents — block any tool call that would send, publish, or push externally. Force everything to land as a file in /drafts/ instead. Confirm which agents this applies to before saving.

> Audit my current .claude/settings.json. List every hook installed, what it blocks, and whether it's project-scoped or user-scoped. Flag any obvious gaps a beginner usually misses.

## 💥 The 4 Ways Beginner Agents Break (And The Fix F

`[image: course-agent-breaks.png]`

> **You'll walk away with:** a diagnostic cheat sheet — so the first time your agent misbehaves you know exactly which of the four it is and how to fix it in one move, not a two-hour debug spiral.

Almost every "my agent doesn't work" issue is one of four things. Knowing them in advance turns a 2-hour debug into a 2-minute fix. Read this once, screenshot it, save it. You'll come back to it.

#### 1) Soul drift — "it doesn't sound like me"

**Symptom:** the output reads generic, formal, AI-ish. You write all lowercase but the agent capitalises. You don't say "leverage" but the agent says it five times. The post could've come from any LinkedIn motivational poster.**Cause:** SOUL section is too short, too vague, or missing real voice samples. "Write in my voice" tells the agent nothing — it has no idea what your voice is.**Fix:** rewrite the SOUL with **4–6 sentences of real voice rules** and paste in 2 of your actual past posts as reference. "Write the way the examples below sound. Match the rhythm, the sentence length, the word choices. Never use the words [list your AI-tells]." Voice problems are almost always SOUL problems. Don't fix the prompt — fix the file. Permanently.

#### 2) Scope creep — "it did way too much"

**Symptom:** you asked it to triage emails, it also archived 40 of them, "to be helpful." You asked it to draft, it also published. You asked it to read, it also reorganised the folder.**Cause:** the KEYS section gave it tools it didn't need (write/delete/send), and the JOB section didn't say what NOT to do.**Fix:** strip tools to the minimum, and add a "DO NOT" line in the JOB. "Draft only. Do not send, archive, label, move, or delete anything. Touch nothing outside /drafts/." Agents follow restrictions you write down. Restrictions you only thought don't count. If it's important, it goes in the file.

#### 3) Wandering — "it ran for 20 minutes and produced mush"

**Symptom:** the agent keeps thinking, looking at more files, second-guessing, never stops. Tokens burning. Final output: vague, hedged, "I considered three approaches, here's my analysis…" when you wanted a draft.**Cause:** no stop-condition, or one that's vague ("when it's good," "when the post is ready").**Fix:** write a measurable stop-condition. "When 3 files exist in /drafts/[date]/ and a 3-line summary has been printed to me — stop and wait." A stop-condition the agent can literally check is the difference between a tool and a runaway. Bonus: add a time/token budget — "If this takes more than 5 tool calls, pause and ask me."

#### 4) Silent failure — "it said done but nothing happened"

**Symptom:** the agent claims success. You look in the folder — nothing's there. Or worse, half the files are there with truncated content. The summary says "drafted 3 posts" and there are zero files.**Cause:** usually a hook blocked an action mid-run and the agent didn't surface it loudly, OR the agent doesn't have write permission to the path you specified, OR the path it wrote to is subtly different from what it claims ("/drafts/" vs "/Drafts/").**Fix:** **always read the agent's final report against the real folder.** If they disagree, the agent lied (or was blocked). Run `ls` on the target folder yourself; if it's empty, check the hook log and the permissions in KEYS. Two minutes of verification saves a week of phantom progress. Then add a stop-condition rule: "Before printing the summary, verify each file exists with `ls` and include the file sizes."

#### A 5th sneaky one — context bleed (bonus)

**Symptom:** the agent's tone shifts mid-run. Starts professional, ends jokey, or vice versa.**Cause:** the orchestrator forwarded too much chat history to a sub-agent. The sub-agent inherited the wrong vibe.**Fix:** brief sub-agents with only the input they need — never the full transcript. One paragraph in, one paragraph out.

#### The meta-lesson

Four of the five breaks are file problems, not prompt problems. Fix the agent's file, not the request you're typing. Every fix you make in the file is a fix that holds forever; every fix you make in the prompt evaporates the moment you close the session. The instinct to memorise: **when an agent surprises you, open its **`.md` file first, the chat second.

## 📈 Promotion Pattern — From Hand-Run To Automated

`[image: course-promotion-pattern.png]`

> **You'll walk away with:** a clear rule for when an agent has earned the right to be automated — and a checklist for graduating it cleanly without creating an unattended mistake factory.

You will be tempted, often, to schedule an agent on day one. **Don't.** Automation amplifies whatever the agent already is. If it's mostly right, you get a useful machine. If it's mostly wrong, you get an unattended mistake factory that runs every morning at 6am and quietly does the wrong thing for a month before you notice.

#### The promotion rule (memorise this)

**An agent earns automation after 5 successful hand-run executions in a row.** Not 3. Not "it worked once." Five clean runs you watched, where the result was usable without you rewriting it. That's the bar.

Why five? Because 1–2 might be luck. By run 4–5 you've seen the agent handle different inputs, edge cases, and the awkward week where your data was weird. You have a real sample size. Trust isn't a feeling — it's an observation count. If you can't show me five logs, you don't get a cron job.

#### The graduation checklist (do all four)

- **Confirm the count.** Five clean runs, logged. If you can't point to five with timestamps, you're not ready — keep hand-running.
- **Lock the SOUL and the JOB.** If you're still tweaking the agent file every week, it's not stable. Stable means the file hasn't changed in your last 5 runs. Tweaking a scheduled agent's SOUL mid-flight is how you get mid-week voice drift you can't explain.
- **Add a heartbeat report.** Before automating, edit the agent so every scheduled run prints a 3-line summary to a known location (`/agents/logs/[agent-name].log`). Timestamp · input · files produced. You want a paper trail you can scan in 30 seconds on Monday morning.
- **Set a guardrail review cadence.** "Every Monday morning I read the last 7 days of `/agents/logs/`." On the calendar. An automated agent without review is just a slow leak — you won't notice the failure until something bigger breaks.

#### Three promotion levels — graduate gradually

- **Level 1: hand-run.** You type the slash command. (Days 1–2 of any new agent. Every new agent starts here, always.)
- **Level 2: in-session **`/loop`. `/loop 1h /draft check my inbox` — runs while your session is open, you're nearby, you can hit Esc. (Days 3–7. This is where most agents should live for weeks before promotion. `/loop` is the test track.)
- **Level 3: scheduled routine.** Runs on Anthropic's servers, even with your laptop closed. Set with the `/schedule` command. **Only for the proven, boring, drafted-output agents.** Anything that acts on the world (sends, posts, pays, deletes) stays on Level 2 forever, or gets a human-approval gate baked in via a hook.

#### A worked promotion — `daily-content-draft`

- Week 1: hand-run with `/draft [idea]` 5 times. 4 felt great, 1 had voice drift — fixed the SOUL.
- Week 2: `/loop 24h` while you're working. Each morning, agent drafts off your prior day's notes. You read, approve, or discard.
- Week 3+: confidence is high. You promote to `/schedule` Routine every weekday at 7am. **Still draft-only.** Your job: read the drafts at breakfast.
That's a real graduation. Not "I built it Tuesday, scheduled it Thursday."

#### What beginners get wrong here

- **Skipping Level 2.** Going straight from "ran it twice" to "scheduled it every morning." Then it does something dumb at 6am on a Saturday when nobody's watching.
- **Forgetting to review the logs.** The whole point of the heartbeat report is that someone reads it. If nobody reads it, you don't have an agent — you have a slow surprise. Schedule the review like you schedule the agent.
- **Promoting agents that send things.** Agents that draft can be on a schedule. Agents that send/post/pay/delete should keep a human approval gate unless you really, really know what you're doing. The cost of being wrong is asymmetric — the upside of automating "send" is tiny (you save 10 seconds); the downside is enormous (your reputation, your money, your relationships).
- **Promoting more than one agent at a time.** When something goes wrong with the system, you want to know which agent caused it. Stagger promotions by at least a week.
**Prompts**

> Set up a log file at /agents/logs/[agent-name].log for the daily-content-draft agent. Before every run it should append a 3-line entry: timestamp, input, files produced. Show me the change to the agent file.

> Promote my daily-content-draft agent from hand-run to a /loop that fires every weekday morning at 7am. Keep it draft-only — never post anything. Confirm the schedule before activating, and add a Monday-morning reminder to review the log.

> Pull the last 7 days of /agents/logs/daily-content-draft.log and tell me which runs looked clean, which looked off, and which one I should re-read before I trust this thing more. Score each run pass/fail with one-line reasoning.

## 🧱 Putting It All Together — Your Personal Agent S

`[image: course-agent-stack.png]`

> **You'll walk away with:** a written plan for the 3–5 agents you'll actually keep — so you stop building one-offs and start building a stack that compounds and shaves real hours off every week.

By now you can write an agent file, scope its tools, build a slash command around it, hook-guard the destructive bits, and graduate it to automation. The question stops being "can I build one?" and becomes **"which ones are worth keeping?"** That second question is harder and more important.

#### The rule of 5

Most operators only need 3–5 agents. More than that and you stop remembering what each one does, the menu gets crowded, and you quietly revert to typing everything by hand. Pick **the 3 chores you do every single week** and build an agent for each. That's your stack. Anything beyond 5 is bragging rights, not productivity.

#### A working starter stack (steal this template)

- `inbox-triage` — reads new mail, labels by urgency, drafts replies to the top tier. Draft-only. Runs daily on `/loop`. Saves: ~45 min/day.
- `daily-content-draft` — takes a rough idea, returns 3 voice-matched posts. Draft-only. Hand-run via slash command `/draft`. Saves: ~30 min/post.
- `weekly-recap` — every Friday, pulls the week's wins/numbers/notes, drafts a recap. Approval required before anything ships. Scheduled Routine. Saves: ~1 hr/week.
- `code-review-buddy` — on demand, reads a diff, returns 5 specific notes (no rewriting). Slash command `/review`. Saves: ~20 min/PR.
- `research-runner` — sub-agent for one-off "go look across these 3 sources and bring me the answer" jobs. Spun up as needed by the orchestrator. Saves: hours when needed.
That's a real operating system. Five agents, and the chore list shrinks dramatically. Conservative math says you get 5–8 hours a week back.

#### How to actually pick yours

Open a doc. Write down every recurring task you did this week — every chore, every drafting job, every "ugh, again" moment. Be honest, especially about the boring ones. Now:

- **Circle the 3 that bored you most** (these are agent gold — boring work is the most automatable work).
- **Circle the 2 that took the longest** (these are the time-savers).
- Those 5 are your candidates.
Build one this week. One more next week. By the end of the month, your stack exists and your hands-on-keyboard hours dropped by half. Two months in, you'll have forgotten what it felt like to do these chores manually.

#### The naming discipline

Every agent gets a kebab-case name (`daily-content-draft`) and a one-line JOB you can recite from memory. If you can't list your 5 agents and their jobs without looking, you don't have a stack — you have orphans. Write them on a sticky note. Look at it daily. The naming and the recital are how you keep the stack alive instead of letting it rot in a folder you forgot about.

#### What beginners get wrong here

- **Building agents for fun, not for chores.** "Wouldn't it be cool if…" agents never get used. The boring weekly ones do. **Build boring.** The dopamine is in the time saved, not the agent invented.
- **Never naming the stack.** If you can't list your 5 agents from memory, you don't have a stack. Write them down. Make them real.
- **Trying to launch all 5 in week one.** One agent, lived-in for a week, beats five half-built. The compounding is real — but only if each one actually runs and you actually trust it.
- **Not killing dead agents.** If you haven't run an agent in 30 days, delete it. A cluttered `.claude/agents/` is a cluttered head. Curate, don't hoard.

#### The closing instinct — manager, not typist

The whole phase has been about one shift: **you stopped being the worker and became the manager.** Agents are your team. The SOUL files are their onboarding docs. The slash commands are how you call them in. The hooks are the safety policies. The logs are the standups. The promotion pattern is performance review.

Run your business like a manager runs a team — clear briefs, scoped permissions, regular review, fire what's not working — and the output stops being capped by your hours. That's the whole phase. That's the whole point.

**Prompts**

> List every recurring task I do based on my last 7 days of files, notes, and commits. Group them into 'weekly chores I'd happily never do again' and 'creative work I want to keep doing'. Don't suggest agents yet — just the honest list.

> From that list, pick the 5 chores most worth building agents for and write me one-sentence JOB lines for each. No code, no files — just the missions. Rank them by how many hours per week they'd save.

> Audit my .claude/agents/ folder. List every agent, when it was last run, and flag any that haven't run in 30+ days as deletion candidates. I want a tight stack, not a graveyard.

## 🎯 10 Proven Agents & Automations Prompts

These are **10 proven prompts** for Agents & Automations — inspired by the top Claude Code builders and real founder breakdowns. They're all different. Copy any one, fill in the **[BRACKETS]**, and send.

## 1. Workflow Before Agent~50% of business automations need no AI at all and most need only a deterministic workflow — agents add latency, cost, and inconsistency when unnecessary.

> I want to automate this: [DESCRIBE THE TASK]. Before we build anything, walk me through this decision: do I need to be in the loop every time (a simple assistant), are the steps fully logic-based (a plain workflow with no AI), is the order of operations fixed (an AI workflow), or is it genuinely unpredictable (a true agent)? Recommend the simplest option that actually solves it.

## 2. Wireframe the Automation FirstJumping straight into the builder creates messy, over-complicated automations and hours of debugging; wireframing is the Lego instruction manual.

> Before building, help me wireframe this automation on paper. Ask me: what triggers it, what the trigger data looks like, how data moves step to step, where I need conditional logic or an AI decision, where I need an API call or RAG, and what integrations are involved. Map the whole thing out first — more than half our time should be planning, not building.

## 3. Define What 'Done' Looks LikeAgents need a clear finish line or they overcomplicate, loop, and waste tokens — defining 'done' concretely keeps them on track.

> Here's the task: [TASK]. Don't start until 'done' is crystal clear. The finished state is: [EXACT DELIVERABLE — e.g. 'exactly 75 rows in a spreadsheet with name, company, email, and profile link']. Once you have produced exactly that, stop. Confirm you understand the finish line before you begin.

## 4. The 6-Section Agent System PromptA complete, proven skeleton for any tools-agent — the tool section is the most important part, and examples reduce ambiguity.

> Help me write a system prompt for an agent using this 6-section structure: (1) Role — 'You are a [X] agent designed to [Y]; your goal is [Z]'; (2) Context — the input it receives every run; (3) Tools — a numbered list, each with 'use this tool when...' plus any ordering rules; (4) Rules — conditional 'if X then Y' instructions; (5) Examples — input/actions/output, only for mistakes it repeats; (6) Final notes — current date/time, format rules. Keep it lean, no filler.

## 5. Reactive PromptingProactive mega-prompts make debugging impossible; reactive prompting isolates every cause and prevents bloated, confused prompts.

> Let's build this agent reactively, not all at once. Start it with NO system prompt and just one tool. We'll test it, watch what it does, then add exactly one sentence to fix what we saw — and only ever change one thing per cycle so I know exactly what fixed or broke it. Don't paste a giant pre-written prompt.

## 6. Orchestrator + Sub-Agent ArchitectureA delegation-only orchestrator with modular sub-agents stays token-efficient, easy to debug, and reusable — coordination breaks down past ~5 sub-agents.

> Design this as an orchestrator plus specialized sub-agents. The orchestrator gets a short 3-sentence system prompt — 'You are a delegator; you do not do the work yourself, you route each request to the correct sub-agent.' Build each sub-agent (e.g. [research], [email], [content]) as its own modular, reusable unit with its own focused prompt and tools. Never give one agent more than ~10 tools; cap sub-agents at ~5.

## 7. Always Inject the Current DateThe single most common silent agent bug — agents need today's date to resolve relative dates correctly.

> This agent handles dates and scheduling. Add this to its system prompt: 'Today's date and time is [CURRENT DATE], in [TIME ZONE].' Without it, agents resolve 'tomorrow' or 'next week' to the wrong year and create events in the past. Confirm the date is wired in dynamically, not hard-coded.

## 8. Self-Healing LoopAgentic automations should be self-correcting — read the error, fix the tool, update the workflow so the failure never happens again.

> Give this agent a self-healing loop with three layers: (1) fix the script — if it errors, read the error, edit its own code, and retry; (2) fix the prompt — if it spots a way to improve its own instructions, rewrite them; (3) memory log — after each run, overwrite a single status file with what happened so the next run knows the state. When it hits an error it shouldn't quit — it should try other approaches and update itself so the failure never recurs.

## 9. Human-in-the-Loop Before PublishingApproval gates make agents reliable before they touch the public; the latest-version tracking prevents revision loops from losing the current draft.

> For anything this agent posts publicly or sends externally, add a human approval gate. Route the draft to me for review, let me reply with free-text feedback, classify my reply as approval or revision, and if it's a revision send it to a reviser agent and loop back to me. Always keep the latest version tracked so revisions stack correctly. Never auto-publish.

## 10. Schedule It as a 24/7 EmployeeScheduled tasks run Claude agentically on a schedule; the one-file-per-task log gives stateless runs memory without append-log bloat.

> Turn this working automation into a scheduled task. Set it to run on [CRON SCHEDULE]. Structure the prompt as: 'Before doing your job, read [last-run.md](http://last-run.md). Do your main task. Then overwrite [last-run.md](http://last-run.md) with current status, what you did, and any known issues for the next run.' Test it with 'run now' a few times before going live, and have it message me if it fails.

📎 **Download:** the full Agents & Automations Prompt Pack PDF is attached to this lesson — all 10 prompts, copy-paste ready, in one file.

## 👥 Agent Teams vs Sub-Agents (And When `TeamCreate

> **You'll walk away with:** a clean rule for the difference between a sub-agent (a helper inside one session) and an agent team (a roster of specialists you call by name) — so you stop building a 12-agent swarm when one of each would do.

By now you've used **sub-agents** (the helpers Claude Code spins up inside a session to handle a side job and hand back a summary). Most beginners then hit the next confusing word: **agent teams**. They're not the same thing, and treating them like they are is how people end up with twelve overlapping files and zero working workflow.

#### The honest distinction

- **A sub-agent is temporary and invisible.** It's spun up mid-session to handle the dirty part of a job (reading 200 files, double-checking a diff), then disappears. You don't name it. You don't call it next week. It exists for that one task and that one task only.
- **An agent team is named, reusable, and persistent.** It's a small roster of specialists — each with its own `.md` file, its own SOUL, its own JOB, its own tool scope. You point at them by name. The roster shows up the same way every Monday.
The simplest mental model: sub-agents are the contractor your assistant hires for an afternoon. Your team is the staff on payroll.

#### When a team beats one big agent

You earn the right to a team when **one agent's voice can't be everything**. A researcher wants to be thorough. A drafter wants to be punchy. A reviewer wants to be brutal. One personality file can't credibly hold all three — the output goes mushy. Splitting them into a roster keeps each voice sharp.

You also earn the right when **the parts will get swapped**. A drafter that's tuned to one brand can be lifted out and replaced with a different brand's drafter, without rebuilding the rest of the line.

#### `TeamCreate` in one sentence

`TeamCreate` is a shortcut for spinning up a team live in the session: you describe the roster you want and it spawns the teammates as running in-session agents, writing a `config.json` plus a shared task list they coordinate through — not a folder of agent files you hand-edit. (Editing individual `.md` agent files is the separate `/agents` flow, where each specialist's SOUL/JOB/KEYS/STOP-CONDITION lives in its own file.) Reach for `TeamCreate` when you want the roster working now; reach for `/agents` when you want named, hand-tuned specialists you reuse every week.

#### What beginners get wrong

- **Building a "team" before any one specialist works.** One excellent drafter beats a five-person roster that all kind of work. Build the first agent solo, run it five times, then split.
- **Letting team members talk to each other.** Specialists report up to an orchestrator (next lesson on routines covers this). Lateral chatter creates loops and a vibe-mismatch nobody can debug.
- **Confusing the built-in sub-agents (Explore / Plan / general-purpose) with your team.** Those ship with Claude Code and are always-on. Your team is project-scoped and named.
> **✅ Done when:** you can state in one sentence the difference between a sub-agent and a team member — and you've either spun up a live team with `TeamCreate` or hand-written a 3-file roster via `/agents`.

**Prompts**

> Audit @.claude/agents/ and tell me — in plain English — which files are genuine roster members (named specialists I'll reuse weekly) and which are one-off experiments I should delete. Give me a 3-column table: AGENT NAME / KEEP-OR-KILL / 1-LINE REASON. Be blunt — if a file hasn't been run in 14 days and overlaps an existing one, mark it KILL. No preamble.

> Scaffold me a 3-agent content team using the same SOUL / JOB / KEYS / STOP-CONDITION recipe we use for every agent in this course. The roster: `content-researcher` (read-only, returns 3 angles, no writing), `content-drafter` (writes in my voice from my @content-library, no internet), `content-critic` (returns notes, never rewrites). Use plan mode first: show me the 3 files you'll create with their paths, wait for my 'go', then write them. After creating, run `ls -la .claude/agents/` so I can confirm exactly 3 new files exist.

> Read @.claude/agents/[content-drafter.md](http://content-drafter.md) and tell me, line by line, what would happen if I dropped this exact file into a different brand's project tomorrow. Flag every line that's brand-specific (voice references, library paths, banned words) so I know which 4–6 lines to swap when I clone it. Output as a numbered list, max 8 items. Verification path: I'll copy the file, swap the flagged lines, and run it on the new brand — if the voice lands, the modularity holds.

## 🌳 `Claude --worktree` — Two Branches, Two Brains

> **You'll walk away with:** a way to run two Claude Code sessions on the same project at the same time, on different branches — so a long refactor in one terminal doesn't block your tiny urgent fix in the other.

Here's the situation almost everyone hits eventually: Claude is mid-way through a chunky refactor in one terminal. You've been watching it for fifteen minutes. Then a real bug comes in — something that needs a one-line fix on `main` right now. If you interrupt the refactor session, you lose the context and probably the work. If you wait, the bug stays live for an hour. There's a third option.

#### What a worktree actually is

A Git **worktree** is a second copy of your project on disk, pointed at a different branch, sharing the same underlying repo. Two folders. Two branches. One project. `--worktree` is the Claude Code flag that opens a session in one of those parallel folders.

The plain-English version: instead of switching branches inside one folder (which would yank everything out from under your running Claude session), you keep a second folder with its own branch checked out. You launch a separate Claude in there. Two sessions, two brains, zero stepping on each other.

#### The two-brain workflow

- **Brain 1 (the long one).** Working on `refactor/payments` in your usual folder. You let Claude grind on the multi-file change.
- **Brain 2 (the quick one).** You spin up a worktree on `hotfix/login-redirect`. New folder, new terminal, new Claude session. You hand it the one-line fix.
- Both run in parallel. Neither knows about the other. You merge each when it's done.
The key: **each Claude session is sandboxed to its own folder.** They can't fight over files because they're literally not looking at the same ones. Git stitches the branches together when you're ready.

#### When to reach for it

- You're doing **anything multi-hour** in one branch and a small unrelated thing needs to happen on another.
- You want to **A/B two approaches** to the same problem without losing either — one worktree tries approach A, another tries approach B, you compare diffs at the end.
- You're **demoing or reviewing** on a branch while a separate Claude builds on a different one.

#### When NOT to reach for it

- Solo work on one branch — you don't need it. One terminal is fine.
- Anything where the two branches need to share live in-flight state. Git's branches are independent on purpose.
- You haven't yet learned the 3-session ceiling (next lesson). Don't go from one Claude to four.

#### Desktop vs CLI, honestly

Worktrees are a CLI move. The desktop app doesn't expose a friendly "open this worktree" menu — but the worktree folder is just a folder, so the desktop app will happily open it as a project once it exists. Set it up in the terminal, then use whichever surface you prefer per folder.

> **✅ Done when:** you've created one worktree, launched a second Claude session inside it, and shipped a small change on that branch while a longer task ran in the original folder.

**Prompts**

> Walk me through creating my first Git worktree for this repo step by step — and then launching Claude inside it. Ask me one question first: what's the branch name for the small thing I want to handle in parallel (e.g., `hotfix/login-redirect`). Then give me the exact commands as a numbered list: (1) `git worktree add ../[folder] [branch]`, (2) `cd ../[folder]`, (3) launch Claude. After each command, tell me in one short sentence what I should see on screen so I know it worked. End with the one most common 'huh, that's broken' failure (uncommitted changes in the main worktree) and the one-line fix. No preamble.

> I have a worktree at @../project-hotfix on branch `hotfix/login-redirect`. Inside that worktree, fix the redirect bug: `/login` should send authed users straight to `/dashboard`. Use plan mode first — list the files you'll touch with one-line reasons, wait for my 'go', then make the edits. After editing, run the project's test command and paste the output. If a test fails, address the root cause (don't suppress it), re-run, and only then show me the diff.

> Show me, in one table, what each of my active worktrees is doing right now. Columns: FOLDER / BRANCH / LAST COMMIT MESSAGE / CLEAN-OR-DIRTY. Use `git worktree list` and `git status` inside each one. Flag any worktree I haven't touched in 7+ days as a deletion candidate (with the exact `git worktree remove` command to clean it up). No preamble.

## 🧠 The 3-Session Ceiling — Why More Claudes Backfi

> **You'll walk away with:** a hard ceiling on how many Claudes you should run at once — so you stop opening seven terminals and start shipping faster with three.

Once you discover worktrees and parallel sessions, there's a brief honeymoon where you think the answer is more Claudes. Four terminals. Six branches. A whole keyboard symphony. It feels productive for about a day. Then nothing actually ships, because the bottleneck moved — from the typing speed of one Claude to the reviewing speed of one human (you).

The honest ceiling, from people who've tried every flavor of this: **three concurrent Claude sessions, max.** And most days, two.

#### Why three is the ceiling

Each running Claude needs your attention for **two things you can't outsource**: (a) the brief at the start — a clear, scoped hand-off — and (b) the review at the end — reading the result before accepting. Both happen in your head. Your head is the throughput limit.

- At 1 session you're under-utilising the tool.
- At 2 you're in a clean rhythm — brief one, while the other runs, review, accept.
- At 3 you're at the edge of what one human can credibly steer.
- At 4+ you start letting things land unreviewed, which means you start letting things land wrong. Speed becomes mess.

#### The "directing, not typing" trap

The whole point of agents and worktrees is to make you a director. But a director who can't actually watch the show isn't directing — they're just hoping. More Claudes don't multiply your output if you can't keep up with the reviews. They multiply your **liabilities**.

#### How to run three well

- **One long-running session.** The big task — refactor, build, research dump. You check on it between briefs.
- **One short-cycle session.** Quick fixes, small features. High touch.
- **One review-and-merge session.** Used purely for reading what the other two produced and committing it. The "manager" terminal.
That's a real stack. It works because each session has a different shape and you can context-switch cleanly between them.

#### What beginners get wrong

- **Spinning up five worktrees because they can.** The tool let you. That doesn't mean you should.
- **Briefing all of them in 30 seconds each.** Rushed briefs produce wandering results, then you spend an hour cleaning up — slower than just running one Claude with a real brief.
- **Treating an unreviewed merge as "done."** If you didn't read it, it isn't done. You just deferred the bug to next week.

#### The real upgrade

The upgrade isn't running more Claudes — it's making **each one need you less**. A tighter brief, a stricter SOUL, a clearer stop-condition, a verification step the agent runs itself. That's how throughput goes up without your attention going down.

> The instinct to memorise: **add Claudes when reviewing them is genuinely your bottleneck, not when you want to feel busy.** If you're behind on reviewing the two you already have, opening a third makes it worse, not better.

> **✅ Done when:** you can state your personal ceiling — 1, 2, or 3 sessions — and you've named the kind of work each session in your stack handles.

**Prompts**

> Help me audit how many Claude sessions I actually run well. Ask me one question at a time — how many terminals I had open during my last big build day, how many of those sessions I reviewed properly before merging, and how many produced something I had to undo later. Then tell me my honest ceiling — 1, 2, or 3 — and which one specific session pattern I should use most of the time. Output shape: MY CEILING (number + one-line why), MY DEFAULT STACK (named sessions with one-line jobs each, max 3), THE ONE HABIT I'M MISSING (a single behavior to fix). No preamble.

> Give me a 5-question checklist I can run on any new Claude session before I open it. Each question must surface whether the work is scoped enough, whether I have time to review it today, and whether the result has a place to land. Output as a numbered list, max 12 words per question, inside a fenced code block I can pin in my notes. Below the block, give me one line on which question kills the most bad sessions before they start.

## 🎼 Business-Ops Orchestrator + Child Agents (Via n

> **You'll walk away with:** a working pattern for using one orchestrator agent to dispatch child agents through n8n — so your back-office work (lead intake, invoice drafts, weekly recaps) runs as a small org chart instead of a single bloated Claude session.

You've seen the orchestrator pattern already (an agent that routes work to specialists). This lesson is the version that runs **outside the Claude Code session** — where the orchestrator lives on n8n (a self-hostable workflow tool) and dispatches Claude jobs as nodes in a pipeline. That distinction matters: it's how you go from "Claude runs when I open Claude" to "Claude runs when business-events happen."

#### The shape of the org chart

- **n8n is the manager's desk.** A webhook arrives ("new lead form submitted," "new invoice approved," "Friday 5pm"). n8n catches it, formats the brief, and routes it to a child.
- **Claude (or several specialised Claudes) is each child.** One Claude reads + scores + replies to the lead. Another drafts + categorises the invoice. Another writes the weekly recap from the week's data.
- **The output flows back through n8n** — into a Notion doc, a Skool draft, a Gmail draft, a Slack ping. n8n is the postman; Claude is the writer.
Same orchestrator-plus-specialist mental model from the earlier lesson — just lifted into a tool that can fire on a real-world trigger instead of waiting for you to type a slash command.

#### When this pattern earns its keep

- **Repeating business events** that already produce work for you — leads, invoices, recurring emails, weekly metrics.
- **Cross-tool work** that touches more than just code — pulling from a form, writing to a doc, drafting an email, pinging a channel. n8n is the glue that Claude Code doesn't try to be.
- **Things that should happen even when your laptop's closed.** n8n runs on a small server (or [n8n.cloud](http://n8n.cloud)); the children fire on schedule without you.

#### The honest setup, beginner-friendly

- Stand up n8n once (their cloud is the easiest start; self-hosting on a $6/mo VPS is also fine if you're already comfortable in a terminal).
- Build one workflow at a time. Most operators ship their first useful one in an afternoon.
- Every child node is a single Claude call with a tight brief — same SOUL / JOB / KEYS recipe, just expressed as the system prompt of the n8n node.
- Add a **human approval step** between the draft and any external action. n8n has native "wait for approval" nodes — use them. Drafts that auto-send are how you become a cautionary tale.

#### What NOT to do

- **Don't migrate everything to n8n on day one.** Pick the one most-painful repeating task and build that workflow alone. Stabilise. Then add the second.
- **Don't let child agents call each other.** They report up to the n8n orchestrator. Lateral chatter = loops and surprises.
- **Don't auto-send anything you wouldn't manually approve.** Drafts to your inbox, drafts to Notion, drafts to a Slack channel for review — never raw outbound to a customer until the workflow has run cleanly under your eyes for weeks.

#### The mental upgrade

You stop thinking "I'll automate when I'm in Claude" and start thinking "what business event should trigger which child?" That's the shift. The org chart you draw on paper becomes the workflow you wire in n8n.

> **✅ Done when:** you have one n8n workflow with at least one Claude child node, triggered by a real business event, producing a draft in a known location for you to approve.

**Prompts**

> Help me design my first n8n orchestrator workflow for ONE recurring back-office chore. Ask me one question at a time — what business event triggers this (form, schedule, email, webhook), what the finished output looks like, what tools the child agent needs to reach (Gmail, Notion, Skool, Sheets), and where the draft should land for me to approve. Then give me a 3-box org chart in plain text (TRIGGER → CHILD AGENT → OUTPUT NODE), the exact system prompt for the child (using SOUL / JOB / KEYS / STOP-CONDITION), and a one-line description of the approval step. No preamble. Self-check before you finish: could I rebuild this in n8n tonight from your output alone?

> Audit my n8n workflow at [paste workflow name or screenshot description] and tell me which steps are silently shipping work without my approval. Output as a 3-column table: NODE / WHAT IT DOES / HUMAN-APPROVAL STATUS (Required / Missing / Bypassed). Flag any node that sends to a customer, posts publicly, or charges money without an approval gate as HIGH RISK and give me the exact node-type I should insert in front of it. No preamble.

> Walk me through testing my workflow end-to-end without using a real customer event. Use plan mode first: list each node I'll trigger and the exact fake input I'll send, wait for my 'go', then run it. After the run, give me a 3-line VERDICT — what fired correctly, what didn't, and the one fix that unblocks the rest. Verification path: I'll check that the draft landed in the right place AND that nothing external sent — if both hold, we move to production.

## 📲 Telegram Approve/Reject — A Phone-Based Supervi

> **You'll walk away with:** a real human-in-the-loop step on Telegram — so your agent does the work, your phone buzzes with the proposed action, and a single tap approves or rejects it without you opening a laptop.

Once an agent does anything that touches the outside world — sends an email, posts publicly, moves money — the rule changes. You need a **review gate** that doesn't depend on you being at your desk. Telegram (or any chat app with a bot API) is the cleanest answer: the agent finishes its work, sends you the proposed action with two buttons, and waits for your tap.

The loop you're building: **agent works → bot pings you → you tap Approve or Reject → action fires or aborts.**

#### Why Telegram specifically

- You probably already have it on your phone, and it'll work overseas.
- The bot API is free and beginner-friendly — Claude can wire up a working bot in one session.
- Inline buttons ("Approve" / "Reject") are first-class in the API, so your prompt isn't "type yes" — it's a literal tap.
- It works in group chats too, which means you can rope in a teammate to share the approval load.
(SMS, iMessage shortcuts, or Slack work for the same pattern — Telegram is the path of least resistance for most operators.)

#### The minimum viable supervision loop

- **The agent does the work and saves a draft** (post body, email body, transaction details — whatever it's proposing).
- **A small script sends that draft to your Telegram bot** with two inline buttons.
- **You tap.** Approve = the script fires the real action (send the email, post to Skool, run the transaction). Reject = the script logs your "no" and exits.
- **Both outcomes are logged** so you can read the week's decisions on Monday.
The script itself is small — Claude can write it in 20 minutes. The discipline is the part that matters.

#### Where this earns its keep

- **Daily content drafts** — your agent writes three posts; you tap one to publish.
- **Customer responses** — the agent drafts the reply; you approve before it sends.
- **Outbound DMs / cold outreach** — the agent suggests; you decide.
- **Anything financial.** Especially anything financial.

#### The non-negotiables

- **Default to reject on no-response.** If you don't tap within a timeout window, the action does NOT fire. Silence is not consent. This is a one-line rule that saves you from "I was at dinner and the bot decided that meant yes."
- **One action per ping.** Don't batch ten approvals into one button. Each external action gets its own tap. Approval fatigue is a real thing — and a batched "approve all" is how you accidentally ship something dumb.
- **Show the full draft, not a summary.** Your bot message should contain the exact text or transaction details, not "Reply ready — approve?" You're approving the content, not the intent.

#### What beginners get wrong

- **No timeout / default-approve on silence.** This is the single most expensive mistake. Make silence = reject. Always.
- **Wiring approval ****after**** the agent already acted.** That's not a supervision loop, that's a notification. The bot must catch the agent before the action fires, not after.
- **Approving from the laptop "for speed."** Then you stop carrying the gate to your phone, and you stop approving on the move, and the whole point is gone. Keep it phone-first.
> **✅ Done when:** an agent of yours sends a proposed action to your phone via Telegram (or equivalent), you tap Approve or Reject, the action fires or aborts accordingly — and 'no tap' defaults to Reject.

**Prompts**

> Help me wire a Telegram approve/reject loop for my [agent name] before any external action fires. Ask me one question at a time — what external action this agent takes (sends email, posts to Skool, runs transaction), what timeout I want for my response (15 min, 1 hr, 24 hr), and which Telegram chat ID is mine. Then give me: (1) a numbered checklist for creating the bot with @BotFather and grabbing the token, (2) the exact script that wraps my agent's external action behind a Telegram inline-button approval, (3) the one rule that makes silence default to REJECT not APPROVE (this is non-negotiable, because silence-as-yes is how operators get burned). Output shape: SETUP STEPS / SCRIPT / SAFETY RULE. No preamble. Verification path: I'll trigger one fake run, walk away without tapping, and confirm the action did NOT fire.

> Run a dry-run of my approval loop right now. Walk me through it as a numbered checklist: trigger the agent with a safe test input, watch my phone buzz, tap Approve on one run and Reject on the next, confirm the right action fired (or didn't) each time. Output shape: CHECKLIST (numbered steps + expected outcome per step), then VERDICT — 'supervision loop works end-to-end' or 'the one thing that didn't fire is X.' Talk in plain English — if something breaks, name the likely cause in one short sentence (wrong chat ID, missing webhook URL, timeout misconfigured) and fix it. No stack traces unless I ask.

> Audit the last 7 days of my Telegram approval log and tell me three things: how many actions I approved, how many I rejected, and how many auto-rejected on timeout. Then flag any approval that took longer than 2 minutes of my time on the phone — that's the sign the brief was too vague to approve quickly. Output as a 3-row summary table, then a one-line recommendation for tightening the agent's brief so future approvals are faster. No preamble.

## 🤖 ClawdBot — A Claude Backbone Running On A VPS

> **You'll walk away with:** a small always-on Claude ("ClawdBot") living on a cheap virtual private server — so your agents and workflows keep running with your laptop closed, and you can chat to your stack from anywhere.

So far almost everything you've built has lived on your machine. That works until you close your laptop. The next step is moving the backbone — the always-on Claude that listens for triggers, runs your scheduled agents, and answers from your phone — to a tiny server that doesn't sleep when you do. The community shorthand for this setup is **ClawdBot**: a small Claude service on a cheap VPS, hooked into your chat tool of choice.

You don't need to be a sysadmin to do this. You're renting a $6–12/month box, asking Claude Code to set it up, and walking away.

#### What ClawdBot actually is (in plain English)

- **A small server.** Hetzner, DigitalOcean, Hostinger — pick one with a generous free tier or under-$12 price point. A VPS is just a tiny computer someone else keeps plugged in.
- **A Claude process running on it.** Either the Claude Code CLI in headless mode, or a small program that calls the Claude API on triggers (webhook, chat message, schedule).
- **A chat or webhook front-end.** Telegram, Slack, a simple web form — anything that lets you (or a customer event) talk to the bot from outside the server.
The whole thing is "your stack, but it's awake." That's it.

#### What it makes possible

- **Scheduled agents that don't depend on your laptop being open.** Your weekly recap runs at 5pm Friday even if you're at dinner.
- **A "chat with my stack" front door** — text a question or a command to the bot, ClawdBot runs the right agent, sends you back the result.
- **Webhook-triggered children.** New form submission? ClawdBot catches the webhook, dispatches the right agent, returns the draft to your Telegram (see the Telegram supervision lesson).

#### The honest setup curve

This is the most "infrastructure-y" thing in the whole course. Three things to know going in:- **The first time you set up a VPS, set aside a Saturday morning.** It's not hard, but it's new vocabulary (SSH, ports, environment variables). Claude Code can walk you through every command — paste the exact instructions, run them, paste the result back if it errors.- **Keep secrets out of the repo.** Your Claude API key lives in a server-side environment variable, never in code. We covered this in the secrets-blocker hook — it applies here doubly.- **Lock down the box.** Disable password logins (SSH keys only), enable the firewall, and don't expose anything beyond the ports your bot needs. Claude Code knows the recipe — ask for the "first-day hardening" checklist when you provision.

#### When to wait

- If you don't yet have **one agent you trust well enough to schedule**, you don't need a VPS. The work isn't ready.
- If you've never used the command line outside Claude Code, do the **worktree** and **routines** lessons first. The mental model lands easier.
- If your use case is "I want my Mac to do this while I sleep" — a Mac launchd job or a Routine is probably enough. Don't over-build.

#### When to ship it

- You have 1–3 agents that already produce useful drafts on your laptop, and you want them to keep firing while you're away.
- You're starting to receive **real-world triggers** — webhooks from forms, payment events, customer messages — that need a response within minutes, not "when David next opens Claude."
- Your micro-SaaS (Phase 9) needs a worker that runs background jobs on schedule.
> The mental upgrade is not "I have a server." It's: **"my stack is on a job, not on a laptop."** Once you feel that, the next moves get a lot easier — Telegram supervision, n8n orchestrators, scheduled routines all start to compound.

> **✅ Done when:** you have a working ClawdBot on a VPS that responds to at least one trigger (chat message, schedule, or webhook) — and you can shut your laptop and watch the next trigger still fire.

**Prompts**

> Help me provision my first VPS for ClawdBot. Ask me one question at a time — which provider I'm using (Hetzner, DigitalOcean, Hostinger), what region is closest to me, whether I've set up an SSH key before, and which chat tool I want the bot to listen on (Telegram, Slack, plain webhook). Then give me a numbered checklist for tonight: spin up the cheapest box, harden it (disable password SSH, enable firewall, only open the ports my bot needs — these three are non-negotiable because a fresh server is a target within hours), install Node and the Claude Code CLI, paste in my API key as an environment variable (never in a file I commit). Output shape: ORDER OF OPERATIONS (numbered, max 8 steps, with exact command per step) / WHAT TO SEE AFTER EACH / THE ONE THING THAT WILL PROBABLY TRIP ME UP. No preamble. Verification path: at the end I should be able to SSH in and run `claude --version` on the server.

> Walk me through deploying the tiniest possible ClawdBot to my new VPS — it should respond 'hi from the server' to one message on [Telegram or my chat tool]. Use plan mode first: list every file I'll create on the server with one-line purpose each, wait for my 'go', then write the code. Keep the deploy boring (a single Node process under `pm2` or a `systemd` service — pick one and stick with it). After deploy, run the project's smoke test (send one message, expect one reply) and paste the output. If the reply doesn't arrive, diagnose root cause (wrong API key env var? firewall blocking outbound? webhook URL mismatched?) — don't suppress, fix.

> Audit my VPS setup and return a 5-row markdown table: AREA (SSH config / firewall / API keys / running processes / log rotation) / STATUS (Locked Down / Open / Missing) / 1-LINE FIX. Flag anything that's a known fresh-server failure mode (password SSH still enabled, API key in a committed file, no firewall rules, no log rotation — these are the four that hurt). Give me the exact one-line command to fix each gap. No preamble.

## 🧰 The Four Subagent Patterns (Code-Review · Explo

> **You'll walk away with:** a cheat sheet of the four subagent patterns that solve 90% of real work — so you stop guessing when to spin one up and start reaching for the right shape on instinct.

You've already used subagents — the helpers Claude Code spins up inside a session for the dirty parts of a job. The question now isn't "what's a subagent?" — it's **"which shape do I want for this task?"** Almost every useful subagent falls into one of four patterns. Memorise them once and you'll pick the right one every time.

#### Pattern 1 — The Code-Review Subagent

**Job:** read a diff or a file with fresh eyes and flag what's weak. Never rewrites. Returns notes only.**Why a subagent:** the main session is too attached to what it just wrote. Cold context, fresh eyes, blunt feedback — that's the value. A reviewer that also rewrites becomes the writer, and you lose the second opinion.**When to reach for it:** before any non-trivial commit, before merging a long-running branch, before publishing anything you don't want to regret.**The brief:** "Read this diff cold. Flag bugs, missed edge cases, anything that smells AI-generated. Return notes only. Don't rewrite. Maximum 7 notes, ranked by severity."

#### Pattern 2 — The Explore-Then-Act Subagent

**Job:** read a lot (200 files, a whole config tree, a stack of notes), find the small handful of relevant things, hand back a summary and a recommendation. The main Claude then acts on the summary.**Why a subagent:** reading 200 files in your main context wastes your window and clouds the eventual answer with file content you'll never read. The subagent's context is disposable; only the summary survives.**When to reach for it:** "where is X defined in this codebase," "which tests cover this module," "find every place we mention pricing in our content library."**The brief:** "Read across [folder / files]. Find every reference to [X]. Return a list of [file:line](file:line) locations and one-line context for each. Don't propose changes — just the inventory. Max 15 items."

#### Pattern 3 — The Parallel Subagent

**Job:** the same task across many inputs at once. Read ten resumes against the same rubric. Score eight landing pages on the same criteria. Process twelve transcripts the same way.**Why a subagent:** doing them sequentially in the main context is slow and produces drift (the rubric quietly mutates by item 7). Each parallel subagent gets a clean rubric and one item — strict consistency, fast turnaround.**When to reach for it:** anything that fits the pattern "do this same thing to all of these."**The brief (one per item, dispatched in parallel):** "Score this [resume / landing page / transcript] against [exact rubric]. Return the score and one-paragraph reason. Same format every time."

#### Pattern 4 — The Simplifier Subagent

**Job:** take a long, tangled output (the main session's 800-line plan, a verbose draft, a sprawling diff) and return the **shortest version that's still true**. Drops everything that isn't load-bearing.**Why a subagent:** the main Claude is too proud of what it produced to cut it. A cold simplifier has no ego. Returns 3 sharp bullets instead of 12 vague ones.**When to reach for it:** any moment you stare at a Claude output and think "this is too long and I don't know which part matters." Also: end of plan mode, before committing, before sending anything externally.**The brief:** "Cut this to the shortest version that still does the job. Default to deletion. Return only the lines that earn their space. No preamble, no 'here's the shortened version' — just the result."

#### How to pick (a 3-second mental test)

- "Did I just write something?" → **Code-Review.**
- "Do I have to read a pile of stuff before I can answer?" → **Explore-Then-Act.**
- "Am I about to do the same thing 5+ times?" → **Parallel.**
- "Is this output too long and I don't know what to cut?" → **Simplifier.**

#### What beginners get wrong

- **Skipping subagents because they feel like overhead.** They're not — they're context protection. Every minute spent briefing a subagent saves five minutes of context drift in the main session.
- **Letting reviewers rewrite.** Once they rewrite, you've lost the second opinion. Hard rule: notes only.
- **Sequential when parallel was right there.** If you're doing the same thing five times, dispatch five subagents.
> The instinct to install: **stop asking "should I split this?" and start asking "which of the four shapes is this?"** Most useful work fits one of the four cleanly.

> **✅ Done when:** you can name the four patterns from memory, and you've used at least one (Code-Review, Explore-Then-Act, Parallel, or Simplifier) on a real task in the last week.

**Prompts**

> Run a Code-Review subagent on my last commit. Read the diff at @[file or branch] cold — no context from our prior conversation. Flag bugs, missed edge cases, and anything that smells AI-generated (long pointless variable names, em-dashes everywhere, hedged comments). Return notes only — do not propose rewrites, because the second I let you rewrite, I lose the second opinion. Output shape: max 7 numbered notes, ranked by severity (HIGH / MED / LOW), one line each with [file:line](file:line). Then a one-line VERDICT — ship, hold, or rewrite.

> Run an Explore-Then-Act subagent on my codebase. Find every place I reference pricing in the user-facing copy (homepage, landing pages, pricing page, FAQ). Return a markdown table: FILE / LINE / EXACT TEXT. Max 15 rows. Don't propose changes — just the inventory. After the table, give me a one-line summary of how many distinct prices appear and whether they agree. No preamble.

> Dispatch 5 parallel subagents to score the 5 landing pages in @client/src/pages/landings/ against this rubric: (1) headline answers 'what is this' in one sentence, (2) above-the-fold has one clear CTA, (3) social proof appears before the CTA, (4) the page is under 800 words, (5) no AI tells (em-dashes, 'leverage', 'unlock'). Each subagent scores ONE page only — same rubric, no drift. Return a single combined table: PAGE / SCORES (1–5) / TOTAL / ONE-LINE FIX FOR THE LOWEST SCORE.

> Run a Simplifier subagent on the plan I just wrote at @[plan file]. Cut it to the shortest version that's still true — default to deletion. Return only the lines that earn their space. No preamble, no 'here's the shortened version,' no 'I removed the following sections.' Just the result, in a fenced code block. After the block, give me one line on the percentage I cut. Self-check: would deleting any of the remaining lines lose information I actually need? If yes, why was it cut? If no, was the cut bold enough?

## ⏰ Routines + Webhooks — Scheduling Without A Cron

> **You'll walk away with:** a clean way to run agents on a schedule (Routines) and to trigger them from real-world events (webhooks) — so your stack starts firing without you opening Claude.

Earlier in the course you met `/loop` (in-session, fires while you're working) and the one-off "remind me at 3pm" pattern. **Routines** are the third tier — jobs that run on Anthropic's servers, on a schedule, even with your laptop closed. **Webhooks** are the trigger from the other direction — a real-world event (a form submission, a payment, a customer message) pings a URL that fires the agent.

Combined, the two of them let your stack stop being something you run and start being something that runs.

#### Routines, in plain English

A **Routine** is a scheduled instruction. You write it once, set the cadence ("every weekday at 7am," "every Monday at 9am"), and Claude runs it on its own servers from then on. They run at most once an hour, they don't need your machine, and the output lands wherever you tell it to land (a draft folder, a Notion page, an email).

The whole shape:- You set the schedule.- Claude fires the prompt at that schedule.- The result is delivered (a draft, an email, a doc — never a public post unless you explicitly tell it to).- You read the result on your time.

#### When Routines earn their keep

- **Daily drafts.** A weekday-morning prompt that pulls the prior day's notes and drafts 3 posts. You read them at breakfast.
- **Weekly recaps.** A Friday-5pm pull of the week's numbers + wins + open threads, drafted into a doc.
- **Standing research.** "Every Monday morning, summarise what happened in [niche] last week" — into a Notion page you scan over coffee.

#### Webhooks, in plain English

A **webhook** is a public URL that something else (a form, a payment processor, another tool) can ping when an event happens. You give that URL to the external tool. When the event fires, your tool POSTs to that URL, and your agent wakes up with the payload in hand.

The shape:- You generate the URL (via n8n, via your VPS, via a serverless function — multiple options).- You give it to the other tool ("send form submissions here," "send payment events here").- The tool calls your URL with the event data.- Your agent runs on that data — drafts a reply, files a record, pings you on Telegram.

#### When webhooks earn their keep

- **New lead → scored and replied to.** A form on your site → webhook → agent reads the message → scores the fit → drafts a reply to your inbox for approval.
- **New payment → ops follow-up.** Stripe webhook → agent files the customer in your CRM → drafts the welcome email.
- **New comment / DM → response draft.** Skool/X/LinkedIn webhook (via Zapier or n8n) → agent reads → drafts a reply you can approve.

#### The honest pairing

You usually want both. **Routines** handle the predictable cadence (daily, weekly). **Webhooks** handle the unpredictable real-world events. Most operators run 2–3 Routines and 1–2 webhook-triggered children, no more. That's a real stack.

#### What beginners get wrong

- **Going to Routines before hand-running 5 times.** Schedule what you trust, not what you hope. Five clean runs before the cron job — the promotion rule from earlier still applies.
- **Webhooks that auto-act on customer events.** A payment webhook that drafts the welcome email is great. A payment webhook that sends the welcome email unsupervised is how you get a wrong tone going to a customer at 3am. Drafts to a known location → human approves → action fires.
- **Five Routines, none reviewed.** A scheduled agent without a Monday-morning review is a slow leak. Calendar the review. Read the log.

#### Desktop vs CLI, honestly

- **Routines** are configured in Claude Code (set via the `/schedule` command) and run on Anthropic's servers — they don't need your machine awake, and they're the same whether you started in desktop or CLI.
- **Webhooks** are a CLI/server move — they need a public URL, which means n8n, a serverless function, or your ClawdBot VPS. The desktop app doesn't expose this directly.
> **✅ Done when:** you have at least one Routine on a real schedule and one webhook-triggered agent, both producing drafts in a known location for you to approve.

**Prompts**

> Help me set up my first Routine. Ask me one question at a time — what recurring chore I'd most like to delegate (daily draft / weekly recap / Monday research), what cadence makes sense (every weekday morning / Friday 5pm / Monday 9am), and where the output should land (a folder, a Notion page, a Skool draft tab). Then give me the exact `/schedule` command and a one-paragraph prompt for the Routine itself, written with SOUL / JOB / KEYS / STOP-CONDITION shape. Output: SCHEDULE COMMAND (one line) / ROUTINE PROMPT (in a fenced code block) / FIRST CHECK-IN (the calendar event I should set on Monday morning to review the first week's output). No preamble.

> Help me wire one webhook-triggered agent for new leads from my [form / Stripe / Skool / Zapier source]. Ask me one question at a time — what platform sends the webhook, what fields the payload contains, what the agent should produce (score + reply / CRM entry + email / welcome message draft), and where the draft should land for me to approve. Then give me: (1) the webhook URL setup (n8n node, serverless function, or VPS endpoint — pick the simplest for me), (2) the agent's brief inside the webhook handler, (3) the human-approval step that sits between the draft and any external send. Output shape: SETUP / AGENT BRIEF / APPROVAL GATE. No preamble. Self-check: would I trust this to fire while I'm asleep? If not, what's missing — and add it.

> Audit my Routines and webhook agents. Output a markdown table: NAME / TRIGGER (schedule or webhook) / LAST RUN / LAST REVIEWED-BY-ME / STATUS (Healthy / Stale / Never Reviewed). Flag any Routine I haven't reviewed in 7+ days as STALE and remind me that an unreviewed Routine is a slow leak — give me the exact one-line command to pause it until I catch up. No preamble.
