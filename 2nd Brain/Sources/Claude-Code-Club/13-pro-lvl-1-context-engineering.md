---
title: "Claude Code Club — PRO LVL 1 - Context Engineering"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "PRO LVL 1 - Context Engineering"
lessons: 10
---

# PRO LVL 1 - Context Engineering

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️ Start Here — The Skill Behind Every Pro Result

`[image: course-adv-ctx-01.png]`

There's a reason the same prompt gives one person a clean, working build and another person a confused mess. It's almost never the prompt. It's the **context** — the pile of messages, files, and tool output Claude is carrying while it works. Manage that pile well and Claude stays sharp for hours. Let it bloat and Claude gets slower, pricier, and quietly dumber — even though you never changed a word of your prompt.

Anthropic named this discipline. In their writeup Effective Context Engineering for AI Agents, they call context a **finite resource with diminishing returns** — every model has an "attention budget," and the more you spend on noise, the less is left for your actual task. Context engineering is the skill of spending that budget on signal.

#### What you'll walk away with

- Why long chats rot — and the exact moves that stop it
- The CLI-over-MCP rule that can halve your token bill in one decision
- How to break a big job into atomic tasks Claude can't lose the thread on
- A `/context` → `/clear` discipline you'll run on reflex
- Your own Plan Mode, and how the pros offload work to sub-agents
This is the module that separates people who use Claude Code from people who run it. None of it is hard — it's a handful of habits. Once they're automatic, every build you do is cheaper, faster, and noticeably smarter.

> This is an advanced module. If you haven't done **💸 Cost & Context Mastery** yet, do that first — this one goes deeper on the same muscle.

## 🧟 Context Rot — Why Long Chats Get Dumber

`[image: course-adv-ctx-02.png]`

> **You'll walk away with:** a clear mental model of why a Claude session degrades over time — and the one number you watch to catch it before it costs you.

Here's what nobody warns you about: a Claude Code session doesn't fail loudly. It **decays.** Hour one, it's brilliant. Hour three — same model, same you — it starts forgetting decisions, re-reading files it already read, contradicting itself. That slow slide has a name: **context rot.**

The cause is simple. Everything in your session — every message, every file pulled in, every command's output — lives in the **context window**, Claude's working memory. As that fills, two bad things happen at once. It gets **more expensive** (Claude re-reads the whole pile every turn) and it gets **less accurate** (the signal you care about gets buried under noise).

And here's the kicker: independent research (the Chroma context-rot study) found that model quality **degrades as you pile on input tokens** — and not gently or evenly, but in surprising, non-uniform ways — regardless of how big the advertised window is. A million-token window doesn't save you. A bloated one still rots.

#### The tell

Watch your **context percentage** — Claude Code shows it in the status bar near the input. Treat it like a fuel gauge:

- **Under ~50%** — sharp. Build freely.
- **~50–70%** — getting heavy. Compact or wrap the task.
- **Past ~85%** — danger zone. Auto-compact may kick in, but quality already slipped. Don't start important work up here.
Every technique in this module — atomic tasks, `/clear` discipline, sub-agents, the CLI rule — is a different weapon against the same enemy: keep the working pile small and high-signal so Claude never rots. Once you see context rot, you can't un-see it.

> 🖥️ **Desktop app:** No context bar, so use a behavioral tell — the moment Claude repeats itself, forgets a decision, or "re-discovers" a file, that's rot. Start a fresh chat.

> ⌨️ **CLI (terminal):** Watch the status-bar percentage. Run `/context` any time to see exactly what's eating the window (more on that soon).

> **✅ Done when:** you can explain, in one sentence, why a 3-hour chat gives worse answers than a fresh one — and you know the % threshold where you'll act.

## 🧱 Context Isolation — One Job Per Window

`[image: course-adv-ctx-03.png]`

> **You'll walk away with:** the core principle the pros build everything on — isolating each job in its own clean context so unrelated work never poisons the result.

If context rot is the disease, **context isolation** is the cure. The principle is one line: **give each distinct job its own clean context, and never let one job's clutter leak into another.**

Picture how an amateur works — one marathon chat. They built a landing page, then debugged an API, then drafted some copy, then went back to the page. By move four, Claude is dragging API stack traces and copy drafts into a CSS question that has nothing to do with either. The relevant signal is 10% of the window; the other 90% is poison. The result feels "off" and nobody can say why.

A pro isolates. Landing page? One context. API bug? Fresh context. Copy? Fresh again. Each window holds only what that job needs — so Claude's full attention budget points at the actual problem.

#### The three ways to isolate

- `/clear` between tasks — the manual reset. New job, new window.
- **Sub-agents** — spin a heavy side-quest (research, a big file scan) into its own window so it never touches your main one. Only the clean answer comes back. (Dedicated lesson later.)
- **Scaffolding frameworks** — tools like GSD (`github.com/gsd-build/get-shit-done`) take this to the limit: they break a project into atomic tasks and run each in a fresh context, explicitly to "combat context rot." That's isolation as an architecture.
The mental shift: stop thinking of "my Claude chat" as one long river you pour everything into. Start thinking **one window = one job.** That single reframe is most of context engineering.

> 🖥️ **Desktop app:** Open a separate chat per real task. Resist keeping one "main" chat for the whole day — that's the river, and it always silts up.

> ⌨️ **CLI (terminal):** `/clear` between jobs; reach for sub-agents (the `Task` tool / "use a subagent to…") when a side-quest would otherwise dump junk into your main window.

> **✅ Done when:** you've named the last time a single mega-chat gave you a worse answer — and you can describe how isolating that job would have fixed it.

## ⚙️ The CLI-Over-MCP Rule — Free Up Half Your Windo

`[image: course-adv-ctx-04.png]`

> **You'll walk away with:** the single highest-leverage token decision in this module: when to drop a heavyweight MCP server for a CLI, and reclaim the context it was silently eating.

This one lesson can move your token bill more than any prompt trick. MCP servers are wonderful — but here's the hidden cost: **every connected MCP loads its full tool list into your context at startup, whether you use it or not.** Pack in a few chatty servers and you've spent tens of thousands of tokens before you type a word. The n8n MCP server alone runs about **30K tokens** of overhead — a third of your sharp-thinking budget gone to a tool you might touch once.

The fix is a rule Chase puts bluntly: **anytime you can move from an MCP to a CLI, do it.** A CLI tool lives in the terminal exactly like Claude Code does. (A CLI — "command-line interface" — is just a tool you run by typing a command.) It loads nothing into your context up front. Claude runs the command only when it actually needs to, and only the result comes back. Less overhead, fewer tokens, often more functionality.

#### The rule, applied

- **Web scraping** — Firecrawl ships both an MCP and a CLI. The CLI keeps your window lean and returns LLM-ready data.
- **Browser automation** — the Playwright **CLI** does everything the MCP does at far lower token cost (it returns an accessibility-tree summary, not a full-page dump).
- **Heavy MCPs you rarely use** — disconnect them. A tool you touch once a week shouldn't tax every session all week.

#### The pro move: Skills as the instruction manual

There's a sharper trick. Instead of loading a giant MCP's tools into your system prompt forever, wrap it in a **Skill** — a small markdown instruction file Claude reads on demand. The n8n community did exactly this: Skills that teach Claude how to drive the MCP "without bloating the context window… it actually saves tokens in the long run." Load knowledge **when needed**, not **always**.

#### The decision, in one breath

Before you add an MCP, ask: Is there a CLI for this? If yes — use the CLI. If you must use an MCP, ask: Do I use it every session? If no — disconnect it until you do.

> ⌨️ **CLI (terminal):** `claude mcp list` shows what's connected and taxing you. Prune anything you're not actively using; reach for CLI tools and Skills first.

> **✅ Done when:** you've listed your connected MCPs, identified at least one you could replace with a CLI or disconnect, and you can state the rule from memory.

**Prompts**

> Audit my Claude Code setup for context bloat. I'll paste the output of `claude mcp list`. For each MCP, tell me: roughly how much context overhead it adds, whether a CLI alternative exists, and how often I'd actually need it. Then give me a 3-line verdict — which to keep, which to swap for a CLI, which to disconnect — and the exact commands to do it.

## 🔬 Atomic Tasks — Decompose So Claude Can't Drift

`[image: course-adv-ctx-05.png]`

> **You'll walk away with:** the decomposition habit behind every reliable agentic framework — breaking a big job into atomic tasks so Claude finishes each one before context can rot.

Hand Claude one giant request — "build me the whole app" — and watch what happens: it sprawls across dozens of files, the window fills, context rots mid-build, and by the end it's lost the plot. Work that should have been clean comes out tangled. The problem isn't capability. The job was too big for one clean window.

The fix is the move every pro framework shares: **decompose the big thing into atomic tasks.** An atomic task is the smallest unit of work that produces a verifiable result — "add the login form," not "do authentication." GSD describes itself this way: it "turns your idea into a PRD, breaks the PRD into atomic tasks, and launches sub-agents — each with their own context window — to complete said tasks, minimizing context rot." The Ralph loop does the same: it "attacks one task at a time and **starts a new session every single attempt.**" Different tools, identical insight: **small task + fresh context = reliable output.**

#### You don't need a framework

The principle works by hand, today:

- **Spec first.** Before any code, have Claude write a short plan listing the atomic tasks in order. (That's all a PRD is — a task list with context.)
- **One task per stretch.** Execute a single task, verify it works, then move on.
- **Reset between the big ones.** After a chunky task lands, `/clear` (or compact) before the next — so each starts clean instead of inheriting the last one's clutter.
- **Persist the plan to a file.** Keep the list in `PLAN.md` so a fresh session can pick up exactly where you left off. The plan survives the reset.
Stop asking Claude to hold the entire project in its head at once. Give it one well-defined brick at a time. Bricks are reliable. Cathedrals-in-one-prompt are not.

> ⌨️ **CLI (terminal):** Have Claude write the task list into `PLAN.md`, then run tasks one at a time with `/clear` between the heavy ones. For a fully automated version of this loop, that's exactly what frameworks like GSD are for.

> **✅ Done when:** you've taken one real project, broken it into a numbered list of atomic tasks in a PLAN.md, and run at least the first one in its own clean context.

**Prompts**

> Be my decomposition partner. I'll describe a project I want to build. Don't write any code. Instead, break it into atomic tasks — each one the smallest unit that produces a verifiable result — ordered so each builds on the last. For each task give me: a one-line title, the files it touches (`@path`), and the one thing that proves it's done. Output as a PLAN.md I can save and execute one task at a time.

> Look at this task: [paste]. Is it atomic, or is it actually 3-4 jobs hiding in a trenchcoat? If it's too big, split it into atomic sub-tasks I can do one at a time without my context rotting. If it's already atomic, say so and tell me what 'done' looks like.

## 🔍 The /context → /clear Discipline

`[image: course-adv-ctx-06.png]`

> **You'll walk away with:** a two-command reflex that lets you SEE what's filling your window, then surgically reset it — so you stop flying blind on the thing that controls your quality.

Most people manage context by vibes — they keep going until it "feels slow," which means they've already paid the rot tax before they react. The pros don't guess. They **look.** Claude Code gives you a command that x-rays your window: `/context`.

Run `/context` and you get a breakdown of what's consuming the window right now — system prompt, loaded MCP tools, files you've read, message history — all of it, with token counts. The abstract "my chat feels heavy" becomes concrete: "Oh — that one MCP is eating 30K, and I've got three huge files loaded I haven't touched in an hour." Now you can act with precision instead of nuking everything.

#### The discipline, as a loop

- **Feel a slowdown?** Don't push through — run `/context`.
- **Read the breakdown.** What's the biggest line? A fat MCP? A huge file? A sprawling history?
- **Act on it.** History bloated and task done → `/clear`. Mid-task but heavy → `/compact` with a goal. A heavy MCP you don't need → disconnect it.
- **Re-check.** Run `/context` again to confirm the window's actually lean.

#### /clear vs /compact — the quick rule

You learned these in Cost & Context; here's the discipline version. **New task → **`/clear` (full reset — cheapest, cleanest move there is). **Same task, just long → **`/compact` (squeeze the history to its essentials and keep going). The mistake is grinding through a 90%-full window hoping it improves. It won't. `/context` tells you which move you need — you just have to look before you act.

The whole shift is from reactive to deliberate. Amateurs notice context after it's hurt them. You'll inspect it on purpose and keep the window clean by choice.

> 🖥️ **Desktop app:** No `/context` command — use the behavioral tell (repeats itself, forgets decisions) as your trigger, and start a fresh chat to "clear."

> ⌨️ **CLI (terminal):** `/context` to inspect, `/clear` to reset between tasks, `/compact` to squeeze a long one. Run `/context` at the start of a big task and again when it feels heavy — you'll quickly learn your own danger threshold.

> **✅ Done when:** you've run /context on a real session, identified the single biggest consumer of your window, and cleared or compacted based on what you saw — not on a guess.

**Prompts**

> I just ran /context — output pasted below. Read it like a coach: tell me in 3 lines what's eating my window the most, whether that's normal or a leak, and the one move to make right now (`/clear`, `/compact` with a specific goal, or disconnect a named MCP). No essay.

## 🗺️ Build Your Own Plan Mode

`[image: course-adv-ctx-07.png]`

> **You'll walk away with:** a reusable planning ritual that front-loads thinking into a cheap, isolated step — so execution starts from a dense, pre-thought brief instead of a vague kickoff.

Claude Code's built-in Plan Mode (**Shift+Tab**) is great. But the pros run a richer version as a deliberate ritual — because planning is the highest-leverage place to spend context. Get the plan right in a small, clean window and execution becomes cheap, fast, and accurate. Get it wrong, and you pay to build the wrong thing, then pay again to undo it.

The principle is **plan and execute in separate contexts.** Thinking and doing are different jobs with different needs. Planning wants room to explore, ask questions, weigh options. Execution wants a tight, settled brief and a clean window. Smush them together and each makes the other worse.

#### Your Plan Mode, step by step

- **Plan in isolation.** Use plan mode (**Shift+Tab**), or do the thinking in a separate Claude.ai browser tab where iterating is free. Either way, planning happens away from your execution window.
- **Make Claude interrogate you.** A good plan starts with questions, not answers. Tell it: "Ask me one question at a time until you can write a plan a junior could follow." Anthropic's own guidance: have the agent ask clarifying questions and get your approval before it switches into build mode.
- **Demand a tight artifact.** The output is a plan — one-paragraph goal, numbered atomic tasks with `@file` references, an open-questions block. Cap it. If the plan is longer than the code, you over-planned.
- **Save it to **`PLAN.md`. Now the plan is a durable artifact, not a chat that vanishes.
- **Execute from a fresh window.** `/clear`, then: "Read @PLAN.md and execute task 1. Stop for my approval before task 2."
That's the loop: **isolate the thinking → produce a dense brief → hand it to a clean executor.** Same muscle as Ultraplan, formalized into something you run every time a task is non-trivial.

> 🖥️ **Desktop app:** Use a Claude.ai browser tab as your plan room (free to iterate), then paste the finished plan into a fresh chat to execute.

> ⌨️ **CLI (terminal):** **Shift+Tab** for built-in plan mode, or plan in the browser → save `PLAN.md` → `/clear` → execute task by task with approval gates.

> **✅ Done when:** you've run a real task through your own plan ritual: a PLAN.md produced in an isolated context, then executed task-by-task from a fresh window.

**Prompts**

> You're my planning partner, not my builder — write zero code. Ask me ONE question at a time about what I'm building, what already exists, and what 'done' means, until you could write a plan a junior dev could follow. Then output a PLAN.md: one-paragraph goal, a numbered list of atomic tasks (each with the `@files` it touches and its 'done' check), and a 3-item open-questions block. Cap it at 400 words. End with the exact one-line prompt I should paste into a fresh session to start executing task 1.

## 🏷️ Structured Planning — Tag Your Docs So Claude

`[image: course-adv-ctx-08.png]`

> **You'll walk away with:** a formatting habit that makes your plans and context files dramatically easier for Claude to parse — using explicit structure and tags instead of a wall of prose.

Two plans with the exact same information can perform very differently — purely based on how they're structured. Claude doesn't read your plan like a human skimming for gist; it parses it. The more explicit your structure, the more reliably it extracts what each part means instead of guessing from a paragraph soup.

Anthropic's context-engineering guidance leans on this: **structured note-taking** and clearly organized context are core techniques for keeping agents on track over long tasks. The translation: when you write a plan, a spec, or a `CLAUDE.md`, **give it bones.** Explicit sections. Labeled blocks. A predictable shape Claude can lock onto.

#### Prose vs. structure — the same plan, two ways

A wall of prose ("First we should probably set up the database and then maybe do the auth, and the homepage needs a hero, oh and don't forget…") forces Claude to infer the boundaries between ideas. A structured doc hands them over:

```
## GOAL
A working lead-capture page.

## TASKS
1. <task id="db">Set up the leads table — @schema.sql — done: row inserts</task>
2. <task id="form">Build the capture form — @form.tsx — done: submits to db</task>

## OPEN QUESTIONS
- Which email provider for the confirmation?
```

Notice the explicit sections and the lightweight tags around each task. Claude reads that hierarchy directly — goal vs. task vs. question — instead of reconstructing it from punctuation. HTML-style tags (`<task>…</task>`), tight markdown headers, or a labeled list all win the same way: **structure removes ambiguity, and removed ambiguity is reclaimed attention budget.** (It's also why the famous design-spec repos hand Claude a structured `design.md` instead of vibes — structure travels better than prose.)

#### The habit

Anywhere Claude has to parse a document — `PLAN.md`, `CLAUDE.md`, a spec, a long brief — write it with explicit sections and labeled blocks, not as an essay. Save your prose for messages; save your structure for documents.

> Structure isn't more words — it's clearer ones. A tagged 200-word plan beats a rambling 600-word one on both cost and accuracy.

> **✅ Done when:** you've rewritten one of your existing plans or context files with explicit sections and labeled task blocks, and can point to where the structure removed an ambiguity.

**Prompts**

> Take the plan I'm about to paste and restructure it for a machine reader, not a human skimmer. Output explicit sections (## GOAL / ## TASKS / ## OPEN QUESTIONS), wrap each task in a lightweight tag with an id, the `@files` it touches, and a 'done:' check. Cut every word that isn't a fact, a file, or a decision. Don't add information — just impose structure on what's there.

## 🛰️ Sub-Agent Offloading — Outsource The Heavy Rea

`[image: course-adv-ctx-09.png]`

> **You'll walk away with:** the pro move for big research and big scans — spinning the heavy work into a sub-agent's OWN context so only the clean conclusion ever touches your main window.

Here's the trap that rots more windows than anything else: a task that requires reading a ton to produce a little. "Search the codebase and tell me where auth is handled." "Read these 12 files and summarize the data model." Claude does it — and dumps thousands of tokens of raw file content into your main window forever, just to hand you a two-sentence answer. You paid for the haystack to keep the needle.

**Sub-agents** are the fix, and they're pure context engineering. A sub-agent is a separate Claude instance with its **own context window** (in the CLI it's the `Task` tool). You hand it the messy job; it does all the heavy reading in its window; only the **clean, distilled result** comes back to yours. The haystack stays over there. Your main window stays lean.

This is exactly why frameworks built it in. Chase on GSD: it "launches sub-agents — and sub-agents have their own context window — to complete said tasks." Nate's Sub-Agent Driven Development "dispatches fresh sub-agents for each task with built-in reviews." Same principle every time: **isolate the expensive work, return only the answer.** It's context isolation turned into a tool you fire on demand.

#### When to reach for it

- **Research & exploration** — "find where X lives," "summarize how this system works." Tons of reading, small answer. Perfect.
- **Big file scans** — auditing many files for one thing. The sub-agent wades through; you get the report.
- **Parallel side-quests** — a chunk of work that would otherwise derail your main thread. Offload it, keep building.

#### The cost caveat (so you spend it wisely)

Sub-agents aren't free — one spins up its own context, reads its own files, reasons, and returns a result that gets re-read into your chat. The rough community number is that this round-trip costs several times what an inline answer would. So the rule: **offload jobs where the reading dwarfs the answer.** That's where the math wins big — a one-time premium to keep your main window clean for the rest of a long session. For a quick inline question, just ask inline.

> ⌨️ **CLI (terminal):** Trigger one in plain English — "Use a sub-agent to find every place we handle payments and report back just the file list and a one-line summary of each." The sub-agent reads; your window receives only the summary.

> **✅ Done when:** you've run a real research or scan task through a sub-agent, confirmed your main window stayed lean afterward (check with /context), and can name a job where offloading clearly beat doing it inline.

**Prompts**

> Use a sub-agent for this so it doesn't pollute our main context: explore the codebase and find every place [X] is handled. The sub-agent should do all the file reading in its own window and return ONLY a clean report — a numbered list of the relevant files with a one-line summary of each, plus the single best entry point to start from. Don't dump raw file contents into our chat.

> Decide for me: should this be a sub-agent or an inline ask? Here's the task: [paste]. Judge it by one test — does the reading required dwarf the answer I'll get back? If yes, give me the exact sub-agent prompt to fire. If no, just answer it inline. One-line verdict first.

## 🎯 Mission — Run a Real Build on Pure Context Disc

`[image: course-adv-ctx-10.png]`

> **You'll walk away with:** a non-trivial build that you finished the way a pro does — planned, decomposed, isolated, inspected — with your context window deliberately managed start to finish.

Time to put the whole module together on one real task. You'll take something non-trivial — a multi-step build you actually want (a small landing page, a working automation, a script with a few moving parts) — and run it on **nothing but context discipline.** No marathon chat. No vibes. The point isn't just to finish; it's to finish with your window **deliberately managed** the entire way.

#### The run

- **Plan in isolation.** Use your Plan Mode ritual (Shift+Tab or a browser tab). Make Claude interrogate you, then produce a structured `PLAN.md` — explicit sections, atomic tasks with `@file` refs and 'done' checks. (Lessons 7–8.)
- **Check your starting window.** Run `/context` before you build. Note the number. If a fat MCP you won't use is eating tokens, disconnect it first. (Lessons 4 & 6.)
- **Execute atomically.** One atomic task at a time. After each heavy one, `/clear` or `/compact` so the next starts clean. (Lesson 5.)
- **Offload one heavy read.** Somewhere in the build, use a **sub-agent** for a research or scan step — so the heavy reading never lands in your main window. (Lesson 9.)
- **Check your ending window.** Run `/context` again. A disciplined run finishes lean — not pinned at 90%.

#### What "done" looks like

The build works — that's the point. And it got there on a managed window: you planned in isolation, ran atomic tasks with resets between the heavy ones, offloaded one heavy read to a sub-agent, and your ending `/context` is still lean instead of pinned at 90%. That's running Claude Code like an operator, not just typing into it.

#### Optional — share what you learned

Context discipline is an invisible craft; staying lean isn't a screenshot people gasp at. So there's no forced show-off here. If you want to post, the useful thing to share is the lesson: your start-vs-end `/context` numbers, the one heavy read you offloaded, and the single habit that kept your window flattest — the kind of debrief that actually helps someone whose chats balloon to 90%. Tag **Duncan** if you want your workflow pressure-tested.

> The win isn't a flashy artifact — it's that the build shipped and your window stayed flat the whole way. That's the discipline most people never learn.

> **✅ Done when:** you've completed a multi-step build using a structured PLAN.md, atomic tasks with resets, and at least one sub-agent offload — and confirmed via /context that your window finished lean. Posting is optional.

**Prompts**

> Be my context-discipline coach for this build: [describe what you want to build]. Step 1, interrogate me one question at a time, then write a structured PLAN.md (## GOAL / ## TASKS with @files and done-checks / ## OPEN QUESTIONS) breaking it into atomic tasks. Flag which task is heavy enough to offload to a sub-agent. Then stop and wait — we'll execute task by task, and you'll remind me to /clear between the heavy ones. Don't write any build code until I approve the plan.
