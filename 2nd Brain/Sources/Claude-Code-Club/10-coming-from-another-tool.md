---
title: "Claude Code Club — 🔄 Coming From Another Tool"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "🔄 Coming From Another Tool"
lessons: 25
---

# 🔄 Coming From Another Tool

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️ Start Here — Make Claude Code Your Main Driver

`[image: course-fromtool-main-driver.png]`

> **You'll walk away with:** a single clear goal for this whole module: not to learn another tool, but to make Claude Code the hub everything you build runs through — so the rest of this course actually pays off for you.

Let's be honest about why you're here. You've already got a tool — Codex, Gemini, Antigravity, Cursor, Copilot, something. It works. You're not looking to throw it away. Good — you don't have to. **This module is not about teaching you another tool. It's about making Claude Code your main driver.**

Here's the difference, and it matters.

#### What "main driver" actually means

A main driver is the place you start by default. The hub. The thing every project flows into, even when other tools help along the way. Right now your other tool is the hub and Claude Code is a curiosity you poke at. By the end of this module, that flips: **Claude Code is the hub, and your old tool becomes one input that feeds it.**

You're not abandoning anything. You're changing what runs the show.

#### Why this is the whole game

This course — every phase, every Skill, every MCP, every agent move — is built on Claude Code being your center of gravity. The memory file that compounds across sessions, the specialists you switch on, the real-tool connections, the community of people shipping with it: **none of that helps you if Claude Code is your backup tool.** It only pays off when it's your default.

> If your work lives in another tool and Claude Code is where you visit occasionally, you'll get maybe 10% of what this course offers. Make it your main driver and you get all of it — plus a room full of people building the same way.

#### How we'll do it (and why it sticks)

One lesson per tool you might be coming from — Codex, Gemini CLI, Antigravity, then a catch-all for everything else. **Each one ends with the same kind of homework: move one real piece of work from that tool into Claude Code.** Not reading. Not a demo. An actual migration you do this week.

That's deliberate. You don't become a Claude Code operator by understanding it. You become one by moving your real work into it — once, then again, then again, until starting anywhere else feels backwards. The reps compound. That's how the hub gets built.

Skip the lessons for tools you've never touched. Do the one that's yours, then the catch-all, then the capstone. Every step pulls real work across.

> **✅ Done when:** you can state the goal in one sentence — make Claude Code the hub my work runs through — and you've named the one tool you'll start migrating from this week.

## 🤖 Coming From Codex (OpenAI)

`[image: course-fromtool-codex.png]`

> **You'll walk away with:** a concrete path to pull a real Codex project into Claude Code and run it there — so Claude Code becomes where that work lives, not Codex.

**Codex** is OpenAI's coding agent — you've probably met it as the Codex CLI in your terminal, a panel in your editor, or the cloud agent that picks up tasks in a sandbox. Under the hood it reads your repo, plans, edits files, runs commands, and reports back. That loop is exactly how Claude Code works too, which is great news: the muscle you built driving Codex transfers whole. The job now is to make Claude Code the place that loop runs.

#### The one file that moves you 90% over

If you wrote an [**AGENTS.md**](http://AGENTS.md) to give Codex standing instructions, you already wrote your Claude Code memory file. It just needs a new name.

- Copy the contents of your [AGENTS.md](http://AGENTS.md) into a [**CLAUDE.md**](http://CLAUDE.md) at your project root.
- Claude Code reads [CLAUDE.md](http://CLAUDE.md) automatically every session — same idea as [AGENTS.md](http://AGENTS.md), no setup beyond the file existing.
- Your reusable Codex prompts become **Skills** you invoke by name (covered in the Skills phase).
That's the heart of the migration. Your project's brain comes across in one copy-paste.

#### Your repo doesn't move — you re-point the driver

Your code is already on disk. Migration isn't a download; it's making Claude Code the agent that drives that same folder.

> 🖥️ **If you're using the Claude desktop app:** open the app, add your real Codex project folder as a workspace, and create a [CLAUDE.md](http://CLAUDE.md) inside it with your old [AGENTS.md](http://AGENTS.md) content. Send one message and confirm Claude has read your standing context back to you.

> ⌨️ **If you're using CLI (terminal):** navigate to your project and start Claude there — exactly where you'd have started the Codex CLI. Copy [AGENTS.md](http://AGENTS.md) to [CLAUDE.md](http://CLAUDE.md), then ask Claude to summarize its standing instructions so you know it's live.

> One honest difference: Claude Code tends to make larger, more confident multi-file edits in a single pass. Brief it like you briefed Codex — describe the outcome — and let it take more of the job at once.

#### Your homework (do it this week)

**Move one real Codex project into Claude Code.** Pick a live repo or half-finished build you actually care about — not a toy. Create its [CLAUDE.md](http://CLAUDE.md) from your [AGENTS.md](http://AGENTS.md), open it in Claude Code, and run one genuine task there end to end. The point isn't to understand the mapping. It's to make Claude Code the place that project now lives.

> **✅ Done when:** one real Codex project is open in Claude Code with a working [CLAUDE.md](http://CLAUDE.md) seeded from your [AGENTS.md](http://AGENTS.md), and you've completed one actual task in it — Codex was not the driver.

## ✨ Coming From Gemini CLI

`[image: course-fromtool-gemini.png]`

> **You'll walk away with:** a clean way to bring a real Gemini CLI workflow into Claude Code and run it there by default — making Claude Code the hub your context flows into.

**Gemini CLI** is Google's open-source terminal agent, powered by the Gemini models. You run it in your project; it reads files, edits code, runs commands, searches the web, and holds a very large amount of your codebase at once. The day-to-day rhythm will feel familiar in Claude Code immediately. Your job here is to make Claude Code the place that rhythm happens.

#### What moves over directly

- [**GEMINI.md**](http://GEMINI.md) → [**CLAUDE.md**](http://CLAUDE.md)**.** Same job — a project file of standing instructions the agent reads on startup. Copy your [GEMINI.md](http://GEMINI.md) content straight into a [CLAUDE.md](http://CLAUDE.md) at the project root and Claude reads it every session.
- **Gemini's built-in tools** (file read/write, shell, web) → **Claude's native toolbelt.** Nearly one-to-one; you won't miss the basics.
- **Your MCP servers.** Both tools speak the Model Context Protocol, so connectors you already configured for Gemini usually port over to Claude with the same setup. This is the part people don't expect to be easy — and it is.
- **Your saved prompts / custom commands** → **Skills** you invoke by name.

#### One habit shift worth making

Gemini leans on a huge context window — paste a lot, it remembers a lot. Claude Code leans on structured memory instead: a tight [CLAUDE.md](http://CLAUDE.md) plus Skills and connectors it pulls in on demand. So write a shorter, sharper context file and let the structure carry the detail. It's a small change, and it makes Claude Code a cleaner hub to run everything through.

#### Bring a workflow across

> 🖥️ **If you're using the Claude desktop app:** add your project as a workspace, recreate your [GEMINI.md](http://GEMINI.md) as a [CLAUDE.md](http://CLAUDE.md) inside it, and re-add any connectors you used via the **+** menu under **Connectors**. Sign in once each.

> ⌨️ **If you're using CLI (terminal):** start Claude in the same project folder, copy [GEMINI.md](http://GEMINI.md) to [CLAUDE.md](http://CLAUDE.md), and run the MCP setup once. If you had MCP servers configured for Gemini, the same server configs usually need only minor edits.

> Resist the old habit of dumping your whole codebase into the first message. Write the tight [CLAUDE.md](http://CLAUDE.md), point Claude at the folder, and let it read what it needs.

#### Your homework (do it this week)

**Move one Gemini workflow into Claude Code.** Pick a real, repeated job you do in Gemini CLI — a build loop, a research-and-edit pass, whatever you reach for most. Recreate its [CLAUDE.md](http://CLAUDE.md), reconnect at least one MCP you relied on, and run that exact workflow in Claude Code instead. Next time you'd reach for Gemini, reach for Claude Code first.

> **✅ Done when:** your [GEMINI.md](http://GEMINI.md) is now a [CLAUDE.md](http://CLAUDE.md) Claude reads, at least one MCP you used in Gemini is reconnected in Claude, and you've run one real Gemini workflow inside Claude Code.

## 🛸 Coming From Antigravity

`[image: course-fromtool-antigravity.png]`

> **You'll walk away with:** a way to bring a real Antigravity build into Claude Code and direct it there — turning Claude Code into the hub you supervise work from.

**Antigravity** is Google's agentic IDE — a full editor built around the idea that agents, not you, do most of the typing. You hand work to agents in a workspace, they plan across the browser, terminal, and editor, and you review their progress in a task or mission feed. It's a strong model: you supervise runs instead of driving one cursor. Claude Code shares that agent-first DNA — and the goal here is to make it the place you supervise from.

#### How the model maps

- **Antigravity's agent workspace** → **Claude Code's project + agent loop.** You point an agent at a folder and direct it the same way. The shift: Claude Code is one strong agent you direct, with sub-agents on demand, rather than a dashboard of many parallel runs.
- **The task / mission feed** → **Claude's plan + permission prompts.** You still see the plan before it acts and approve the risky steps. It's a conversation rather than a board, but you keep the same oversight.
- **Multi-agent runs** → **sub-agents and background tasks.** When you genuinely need parallel work, Claude can dispatch sub-agents and run jobs in the background (covered in the Agents phase).
- **Browser / terminal / editor surfaces** → **MCPs + native tools.** Browser control, shell, and file editing all live behind Claude's toolbelt and connectors.

#### Your real asset comes with you

Your value in Antigravity was never the IDE chrome — it was your **project on disk** and your **way of briefing agents.** Both transfer. Making Claude Code your driver just means pointing that briefing skill at a Claude agent in the same folder.

> 🖥️ **If you're using the Claude desktop app:** add your project folder as a workspace. If you wrote standing agent instructions in Antigravity, distill them into a [CLAUDE.md](http://CLAUDE.md) at the project root so Claude carries the same context.

> ⌨️ **If you're using CLI (terminal):** start Claude in the project folder and create your [CLAUDE.md](http://CLAUDE.md) there. For the browser or automation work you did in Antigravity, connect the relevant MCPs once and Claude can drive those surfaces too.

> The honest trade: Antigravity's parallel-agent dashboard is genuinely nice for fanning out many tasks. Claude Code trades some of that visual orchestration for depth and control on the one job in front of you. Most people find they fan out less than they thought, review more carefully, and ship better for it.

#### Your homework (do it this week)

**Move one Antigravity build into Claude Code.** Pick a real project you've had agents working on in Antigravity. Bring its context into a [CLAUDE.md](http://CLAUDE.md), open it in Claude Code, and direct one agent task end to end — the way you used to supervise a run in Antigravity. From now on, that build's home base is Claude Code.

> **✅ Done when:** a real Antigravity project is open in Claude Code with a [CLAUDE.md](http://CLAUDE.md), and you've directed one agent task end to end there — Claude Code is now where that build is supervised.

## 🌉 Coming From Any Other Tool (Cursor, Copilot, et

`[image: course-fromtool-any-tool.png]`

> **You'll walk away with:** a single repeatable pattern for importing ANY tool's work into Claude Code — so it doesn't matter what you came from, you can always make Claude Code the hub.

Maybe you're not on Codex, Gemini, or Antigravity. Maybe it's **Cursor**, **GitHub Copilot**, **Windsurf**, an in-editor assistant, or something brand new that didn't exist last month. Doesn't matter. The pattern for making Claude Code your main driver is the same for every one of them — because they all share the same three things, and those three things are exactly what Claude Code adopts.

#### The universal pattern (works for any tool)

Every AI dev tool, no matter the brand, comes down to these. Move all three and you've migrated.

- **1 — The project.** Your code, repos, and files live on disk, not inside any tool. Claude Code reads the same folders Cursor or Copilot did. Nothing to move — just re-point the driver at the folder.
- **2 — The standing context.** Whatever file or settings panel held your "always do it this way" rules — Cursor rules, custom instructions, a config — becomes a [**CLAUDE.md**](http://CLAUDE.md) at your project root. If your tool had no such file, write a short one fresh: what the project is, how you like work done, what to avoid.
- **3 — The connections.** Any real tools your old assistant reached — GitHub, a database, your notes — reconnect as **MCPs/connectors** in Claude Code. Many tools already speak the same Model Context Protocol, so configs often port over with light edits.
That's it. Project, context, connections. Master this and you can pull any future tool into Claude Code in an afternoon.

#### Do it for your tool

> 🖥️ **If you're using the Claude desktop app:** add your project folder as a workspace, create a [CLAUDE.md](http://CLAUDE.md) from your old tool's rules/instructions, and re-add your connectors via the **+** menu under **Connectors**.

> ⌨️ **If you're using CLI (terminal):** start Claude in the project folder, write or copy your [CLAUDE.md](http://CLAUDE.md) there, and run the MCP setup once for each real tool you relied on.

> The mindset that makes this stick: tools will keep changing. The operator who can absorb any of them into one hub — Claude Code — never has to start over again. That portability is the real skill.

#### Your homework (do it this week)

**Connect your current tool's work to Claude Code.** Take a real project from whatever you're using now, run the three-step pattern — project, context, connections — and complete one genuine task in Claude Code. Whatever you came from, the goal is the same: make Claude Code the hub it now flows through.

> **✅ Done when:** you've run the project/context/connections pattern on a real project from your current tool and finished one real task in Claude Code.

## 🧭 Claude Code As Your Hub

`[image: course-fromtool-hub.png]`

> **You'll walk away with:** a clear picture of why Claude Code becomes the main driver — and how your other tools feed into it instead of competing with it.

By now you've moved real work across. This lesson names why Claude Code earns the hub seat — and how to keep the other tools around without letting them pull you back to scattered, tool-hopping work.

#### Why Claude Code is built to be the driver

- **Memory that compounds.** A [CLAUDE.md](http://CLAUDE.md) plus structured context means every session starts knowing your project, not blank. The hub gets smarter the longer you use it.
- **Specialists on tap.** Skills are bottled experts you switch on by name — design, research, writing — so repeatable jobs get done the right way every time.
- **Real-tool reach.** MCPs/connectors let it act in GitHub, your notes, your database — not just talk about them. The hub doesn't just think; it does.
- **One front door.** Desktop app or terminal, it's the same brain. You stop asking "which tool for this?" and just start in Claude Code.
- **A room building the same way.** The whole course and community runs on Claude Code as the center. Being a main-driver user is what makes you a core, active member instead of a tourist.

#### How the other tools feed in (honest version)

Making Claude Code your hub doesn't mean burning everything else. The tools read the same files on disk, so they cooperate fine. A few still earn a place as inputs:

- **Big-context survey.** Gemini CLI's huge window is handy for a first read of a sprawling, unfamiliar repo — then you hand the actual changes to Claude Code to ship.
- **Ecosystem fit.** If your team lives OpenAI-native, Codex's cloud-task flow can stage exploratory work — which you then bring into Claude Code to finish.
- **Parallel fan-out.** Antigravity's dashboard is genuinely nice for watching many runs at once — but the winning approach comes home to Claude Code for careful execution.
> The shape that works: other tools feed the hub; the hub ships the work. Survey or explore wherever you like — but finish in Claude Code, where your memory, Skills, and connectors live.

#### The one trap to avoid

Tool-hopping mid-task. Pick the tool for this job, finish the job in Claude Code, then move on. Switching tools is cheap. Switching every five minutes is how you lose an afternoon and never build a hub at all.

#### Your homework (do it this week)

**Run the feed-the-hub pattern once for real.** Take a real task, do any survey or exploration in your old tool if it helps, then bring it into Claude Code and ship it there. Feel the difference: the hub finishes the work, the other tool was just an input.

> **✅ Done when:** you can name two reasons Claude Code is your default hub and describe, in one sentence, how one old tool now feeds into it rather than competing with it.

## 🎯 Homework — Make Claude Code Your Main Driver

`[image: course-fromtool-homework.png]`

This is the capstone. The earlier homeworks moved single pieces across. This one makes the switch official. Don't move on until all of these are true:

- You picked **one real workflow** you do regularly — a live repo, a weekly job, an active build. Not a toy, not a demo.
- You set **Claude Code as your default starting point** for it — desktop app or CLI — so the next time this job comes up, you open Claude Code first, on purpose.
- That project has a working [**CLAUDE.md**](http://CLAUDE.md) at its root, seeded from your old tool's instructions (or written fresh), and Claude has read it back to you correctly.
- You reconnected **every real tool that workflow leaned on** as MCPs/connectors — GitHub, notes, database, whatever it touched.
- You ran **one complete, real task** in Claude Code end to end — change made, reviewed, accepted — with Claude Code as the driver and any old tool only feeding in.
- You wrote yourself a **two-line note:** what felt better with Claude Code as the hub, and what (if anything) you'll still let an old tool feed in. Honesty beats loyalty.
> The fastest way to stop visiting Claude Code and start running on it is to make one real workflow live there fully. Migration isn't a download — it's the first real job you finish with Claude Code in the driver's seat. Do this with something that matters this week.

> **✅ Done when:** one real workflow now starts in Claude Code by default, with a working [CLAUDE.md](http://CLAUDE.md) and reconnected tools, you've shipped one genuine task as the driver, and you've written your honest hub note.

## ✅ Summary

`[image: course-fromtool-summary.png]`

You came in with a tool that works and no intention of starting over — and that's exactly what you got to keep. The shift wasn't throwing anything away. It was changing what runs the show.

You learned the real goal: not to study another tool, but to make **Claude Code the hub your work runs through.** You saw how Codex, Gemini CLI, Antigravity, and any other tool map onto Claude Code — and, lesson by lesson, you moved real work across instead of just reading about it. You learned the universal three-step pattern (project, context, connections) that pulls any tool into Claude Code, why the hub compounds where scattered tools can't, and how to let the others feed in without losing your center of gravity.

The tool was never the moat — the operator is. You just made yourself the kind of operator the whole course and community is built for: one whose main driver is Claude Code.

#### You can now

- Make Claude Code the hub a real project runs through
- Migrate work from Codex, Gemini, Antigravity, or any tool using one repeatable pattern
- Let old tools feed the hub without slipping back to tool-hopping
- Start your real work in Claude Code by default, on purpose

## ✍️ Your Mission

`[image: course-fromtool-mission.png]`

Post in the community, titled **"Made Claude Code My Main Driver"** — name the tool you came from, the one real workflow you moved over, and the thing that surprised you once Claude Code was the hub instead of a side visit. If you hit a snag mid-migration, drop it in the post and tag **Duncan** — someone who's made the exact same jump will get you unstuck fast.

## 🤝 Get Involved

`[image: course-fromtool-get-involved.png]`

Almost everyone in this room came from another tool, so your "made it my main driver" story is worth more than you think. Post what moved over cleanly and what tripped you up — you'll save the next person hours and earn your place as a core member, not a lurker. Then find one person still treating Claude Code as their backup and give them the honest nudge: it only pays off when it's the hub. Help them move their first real workflow across. That's how the whole room levels up — and how the switch sticks for you too.

## 📄 Mistral OCR MCP — Turn Scanned PDFs Into Markdo

> **You'll walk away with:** Mistral OCR wired in so any scanned PDF, photo of a whiteboard, or screenshot of a contract turns into clean markdown Claude can quote, summarise, or chunk for RAG.

Claude reads text. It doesn't read pixels. The second you hand it a scanned PDF — a contract, a receipt, a textbook page, a photo of your whiteboard — it falls back to vague vibes instead of the actual content. **Mistral OCR fixes that, cleanly, in one MCP.**

#### What it does

The Mistral OCR MCP wraps Mistral's `mistral-ocr-latest` model and turns any image or PDF into structured markdown — preserving headings, tables, lists, and even math. Output is chunk-ready: drop it straight into Qdrant, Pinecone, or pgvector and you've got a searchable knowledge base out of a stack of paper.

#### Install

```
"mistral-ocr": {
  "command": "npx",
  "args": ["-y", "mistral-ocr-mcp"],
  "env": { "MISTRAL_API_KEY": "your_mistral_api_key_here" }
}
```
Grab a key at `console.mistral.ai`. Free tier covers a few hundred pages — plenty to learn on. The key IS the permission; keep it in the config block, never in committed code.
```

#### Worked example

Drop a 40-page scanned PDF of a partner contract into `~/Desktop/contract.pdf`. Then run:

> "Use the Mistral OCR MCP to convert ~/Desktop/contract.pdf into markdown. Save it next to the original as contract.md, then give me the 3 clauses I'd push back on as a buyer."

Two outputs land on disk: the clean markdown, and Claude's reading of it. The whole loop takes under a minute.

#### #1 beginner mistake

Running OCR on text-native PDFs (ones already typed in a word processor). Waste of credits — Claude can read those directly. Save Mistral OCR for **scans, photos, and screenshots** where the text is actually pixels.

#### Source

Surfaced by Chase Reiner and the broader RAG circuit in 2025 as the cleanest OCR-to-RAG pipeline (`gap-youtube-rag.md §2`). Pairs perfectly with Qdrant (next lesson).

**Prompts**

> Use the Mistral OCR MCP to convert every PDF in ~/Desktop/scans into markdown. Save each output next to the original with a .md extension. Return a 1-line summary per file — title + page count + one-sentence topic. No preamble.

> OCR ~/Desktop/whiteboard.jpg with the Mistral OCR MCP. Return the clean markdown plus the 3 action items I clearly wrote on that board. If you can't make out a word, mark it [?] — don't guess.

> Take the scanned contract at @~/Desktop/contract.pdf. OCR it with mistral-ocr, save to contract.md, then give me the 3 clauses a buyer would push back on. One sentence per clause, with the exact quoted text.

## 🧠 Qdrant MCP — A Local Vector DB Claude Can Talk

> **You'll walk away with:** Qdrant running on your own machine, wired to Claude as an MCP, and your first set of documents searchable by meaning instead of keyword — no cloud bill, no API limits.

Pinecone is great until you realise every embedding costs credits and your "second brain" lives on someone else's server. **Qdrant is the local-first alternative**: same vector-search power, runs on your laptop, free forever, your data never leaves the machine.

#### What it does

Qdrant is an open-source vector database. The Qdrant MCP lets Claude create collections, upsert documents, run semantic searches, and delete entries — all against a Qdrant instance you control. Pair it with Mistral OCR (previous lesson) and you've got a private RAG pipeline that costs $0/month.

#### Install

First, run Qdrant locally with Docker:```bashdocker run -d -p 6333:6333 -p 6334:6334 -v $(pwd)/qdrant_storage:/qdrant/storage qdrant/qdrant```Then add the MCP:```json"qdrant": {"command": "uvx","args": ["mcp-server-qdrant"],"env": {"QDRANT_URL": "[http://localhost:6333](http://localhost:6333)","COLLECTION_NAME": "claude-memory","EMBEDDING_MODEL": "sentence-transformers/all-MiniLM-L6-v2"}}```The embedding model runs locally too — first call downloads ~80MB, then it's offline forever.

#### Worked example

You've OCR'd 30 client transcripts with Mistral OCR. Now:

> "For every .md file in ~/Desktop/transcripts, store it in the Qdrant 'clients' collection. Then run a semantic search for 'objections about pricing' and return the top 5 chunks with the client name."

Claude embeds, upserts, and searches. The whole index lives in `./qdrant_storage` — back it up by zipping the folder.

#### #1 beginner mistake

Treating Qdrant like a dump. Tagging matters: pass `metadata` with each upsert (client, date, source). Without it, semantic search returns 50 chunks of context-free text and you've built a faster way to be confused.

#### Source

`MASTER-ADD-LIST T3` — listed as the self-hostable counterpart to Pinecone for members who don't want a cloud vector bill.

**Prompts**

> Spin up Qdrant locally on Docker, install the Qdrant MCP, and prove it's live: create a collection called 'test', upsert these three sentences as documents, then search for one of them with different wording. Show me the top match and its score.

> For every .md file in ~/Desktop/transcripts, embed and upsert into a Qdrant collection called 'clients' — include filename and date as metadata. Confirm count after upsert, then run one semantic search ('pricing objections') and return the top 5 chunks with their client names.

> Wipe the Qdrant collection called 'test'. Recreate it, upsert my project [README.md](http://README.md) and [CLAUDE.md](http://CLAUDE.md) as a single search corpus, and return the top 3 results for 'how do we deploy?'. If the matches are off, tell me what's missing from those docs.

## 🦙 Ollama MCP — Run a Local Model As A Tool Inside

> **You'll walk away with:** Ollama installed, a local model pulled, and Claude calling it as a tool — for the cheap, private, fast-path tasks that don't need frontier-model horsepower.

Not every task deserves a Sonnet call. Categorising 5,000 support tickets. Summarising your daily journal. Cleaning OCR output. **These are jobs for a small local model, called as a tool by Claude.** Ollama makes that trivial — and the Ollama MCP makes Claude orchestrate it.

#### What it does

Ollama runs open-source models (Llama 3.2, Qwen 2.5, Mistral, Gemma) locally on your laptop. The Ollama MCP lets Claude pick a local model and run a prompt against it — sub-second latency, zero API cost, total privacy. Claude becomes the orchestrator; the local model is its cheap intern.

#### Install

First, install Ollama (`brew install ollama` on Mac) and pull a model:```bashollama pull llama3.2:3b```Then add the MCP:```json"ollama": {"command": "npx","args": ["-y", "ollama-mcp"],"env": { "OLLAMA_HOST": "[http://localhost:11434](http://localhost:11434)" }}```The 3B model runs comfortably on any modern laptop. Bigger Macs can host 13B+ for harder jobs.

#### Worked example

You've got 500 LinkedIn comments in a CSV and you want each tagged "positive / neutral / negative":

> "Read ~/Desktop/comments.csv. For each row, call llama3.2 via the Ollama MCP and tag sentiment. Write a new CSV with the tag column added. This is bulk routine work — don't use the main Claude for each row, use the local model."

The whole batch finishes in a couple of minutes, and your Anthropic bill stays flat.

#### #1 beginner mistake

Routing the wrong jobs to local. Use Ollama for **high-volume, low-stakes, deterministic** work (classification, tagging, summarisation). Keep main Claude for reasoning, planning, code. The skill is knowing which is which.

#### Source

`MASTER-ADD-LIST T3` — surfaced as the cheap-fast-private complement to frontier-model calls. Pairs with Qdrant for fully-local RAG pipelines.

**Prompts**

> Install the Ollama MCP after running 'ollama pull llama3.2:3b'. Prove it's live: send the local model one prompt — 'in 1 sentence, what is Ollama?' — and return both the answer and the latency in milliseconds.

> Read ~/Desktop/comments.csv (500 rows). For each row, route to llama3.2 via the Ollama MCP and tag sentiment as positive/neutral/negative. Write the tagged result to comments_tagged.csv. Don't burn main-model tokens on routine classification — that's the whole point.

> I'm running a batch job tonight: 2,000 product descriptions need a 1-line summary each. Plan the work: tell me which model size to pull, the exact ollama pull command, the Claude-side script that calls the Ollama MCP per row, and the expected wall-clock time. Don't execute yet — plan first.

## 📱 Telegram MCP — Thumbs-Only Remote Agent Control

> **You'll walk away with:** a Telegram bot wired to Claude, so your long-running agents can ping you on your phone for approval and you reply with a thumbs-up or a one-line correction — from anywhere.

You kick off a 40-minute agent loop, close the laptop, go to the gym. Halfway through, the agent hits a fork — should it push to prod or stage? Right now: nothing happens until you're back. **With the Telegram MCP: the agent texts you, you tap 👍 or type "stage," and it keeps going.**

#### What it does

The Telegram MCP gives Claude two superpowers via your own Telegram bot: (1) send messages to your DM mid-task, (2) listen for your reply and act on it. Both directions. Combined: thumbs-up approval loops for long-running agents, no laptop needed.

#### Install

Create a bot via `@BotFather` in Telegram — `/newbot`, name it, save the token. Find your own chat ID with `@userinfobot`. Then:```json"telegram": {"command": "npx","args": ["-y", "telegram-mcp"],"env": {"TELEGRAM_BOT_TOKEN": "123456:ABC-DEF...","TELEGRAM_CHAT_ID": "your_chat_id_here"}}```The bot only talks to the chat IDs you whitelist. No one else can drive it.

#### Worked example

You're running an outbound campaign. Claude drafts 20 cold emails, but you want eyes before they ship:

> "Draft 20 cold emails using my voice file. Send each one to me via the Telegram MCP with the recipient name in the header. Wait for my reply — 👍 means send via Smartlead, 👎 means skip, anything else means rewrite with that feedback. Process one at a time."

You approve from the gym. The campaign goes out. The laptop stays closed.

#### #1 beginner mistake

Letting the bot fire critical actions on a single 👍 with no read-back. Build a confirmation step: when you 👍, the bot replies "Sending to alice@acme.com — confirm?" Two-tap commits beat one-tap regrets.

#### Source

Jack `cNf7uVff11Y`, Chase `WWtRA7quQKA` — both shipped this pattern in 2025 as the dominant remote-supervision loop for agents (`gap-youtube-rag.md §4.4`).

**Prompts**

> Install the Telegram MCP with my bot token and chat ID. Prove it's live: send me a message saying 'Telegram MCP online' and wait 30 seconds for my reply. Echo my reply back so I know both directions work.

> Draft 20 cold emails using my voice file at @voice.md and the leads in @leads.csv. For each one, ping me via Telegram MCP with the recipient + the email body. Wait for my reply: 👍 = send via Smartlead, 👎 = skip, anything else = rewrite with that feedback. One at a time, never batch.

> I'm starting a 40-min refactor. Run plan mode first, then push the plan to me via Telegram MCP and wait. If I reply 👍, execute. If I reply with edits, integrate them and ping me the revised plan. Don't touch code until I've approved a plan from my phone.

## ✨ 21st.dev Magic MCP — AI-Powered UI Components Cl

> **You'll walk away with:** [21st.dev](http://21st.dev) Magic MCP wired in, so when you ask Claude for a hero section or a pricing table it builds production-grade components from a 1M+ Tailwind library instead of writing generic divs from scratch.

Claude can write any React component. The problem: left to its own devices it writes the generic one. Plain grey card, default spacing, AI-vibes design. [**21st.dev**](http://21st.dev)** Magic MCP fixes that** by giving Claude a real library of 1,000,000+ designer-built Tailwind components to pull from.

#### What it does

[21st.dev](http://21st.dev) is a community library of polished UI components (think shadcn/ui at 100× scale). The Magic MCP exposes that catalogue to Claude — you describe the section ("animated pricing table with three tiers, monthly/annual toggle"), Claude searches the library, picks a strong match, and drops it into your project, ready to customise.

#### Install

```
"magic": {
  "command": "npx",
  "args": ["-y", "@21st-dev/magic"],
  "env": { "API_KEY": "your_21st_dev_api_key_here" }
}
```
Sign up at `21st.dev` for the key. Free tier is generous; paid scales for high-volume builds.
```

#### Worked example

You're building a landing page. Don't ask Claude "write me a hero section":

> "Use the Magic MCP to find a hero section with a glassy header, a heavy headline left, and a product screenshot floating right. Drop it into client/src/pages/landing.tsx and adapt the copy to my product (described in @[product.md](http://product.md)). Take a screenshot of the result with Playwright."

What lands: a designer-built hero, not a Claude hallucination of one.

#### #1 beginner mistake

Treating Magic as a one-shot "generate my whole site." It's a component-by-component tool. Use it for hero sections, pricing tables, testimonial walls, footers — one piece at a time — then stitch them together. That's how you ship a site that doesn't look AI-generated.

#### Source

Surfaced in early-adopter Claude Code stacks throughout 2025 (`gap-earlyaidopters-cc §5` + `MASTER-ADD-LIST T3`). Pairs with [Aura.build](http://Aura.build) (two lessons down) for full visual upgrade combos.

**Prompts**

> Install the [21st.dev](http://21st.dev) Magic MCP. Prove it's live: search the library for 'animated hero section' and return the top 3 matches with one-line descriptions. Don't write any code yet — I want to see the catalogue first.

> Use the Magic MCP to find a 3-tier pricing table with a monthly/annual toggle. Drop it into @client/src/pages/pricing.tsx, replace the dummy copy with the tiers in @[offers.md](http://offers.md), and screenshot the live result with Playwright. Don't write the component from scratch — pull it from Magic.

> Audit @client/src/pages/landing.tsx. Identify the 3 weakest sections visually. For each one, search the Magic MCP for a stronger replacement and propose the swap with the Magic component ID. Wait for my go before editing.

## 🌐 Chrome's Native MCP — Browser Automation Withou

> **You'll walk away with:** the Chrome DevTools MCP installed and proven — Claude driving your real browser session, with your real logins, no Playwright runtime to babysit.

Playwright is great. It's also a 300MB headless Chromium binary, a separate process, and a different browser than the one you actually use. **Chrome DevTools MCP** drives the Chrome you already have open: the tabs you already have, the cookies you're already signed in to — through the same DevTools protocol your browser already speaks.

#### What it does

Chrome DevTools MCP wraps Chrome's DevTools Protocol as an MCP server. Claude can list your open tabs, navigate to URLs, click, type, take screenshots, run JavaScript in the page console, and read network requests — all inside your real Chrome session. No headless instance. No separate login flow.

#### Install

It's an npm package — no Chrome setting to flip. Add it to your Claude config and `npx` fetches it on first run:```json"chrome-devtools": {"command": "npx","args": ["-y", "chrome-devtools-mcp@latest", "--autoConnect"]}````--autoConnect` attaches to your already-running Chrome over the DevTools protocol (the same remote-debugging channel you see at `chrome://inspect`). Restart Claude Code and the Chrome tools are live.

#### Worked example

You're debugging a checkout flow on your live site, signed in as a real test user:

> "Use the Chrome MCP. Find the tab open to my staging checkout. Click 'Buy Now', watch the network tab for any 4xx or 5xx responses, and screenshot whatever error state the page lands on. Return the failing request URL plus the response body."

Because it's your browser, you're already logged in. Playwright would have to re-authenticate.

#### #1 beginner mistake

Pointing Chrome MCP at production tabs you're logged into as admin. Same risk as giving Claude your laptop. Use a dedicated Chrome profile (Profile 2) for MCP work and keep your real banking + admin tabs out of it.

#### Source

`MASTER-ADD-LIST T3` lists it as the Playwright alternative — the `chrome-devtools-mcp` package that drives your real Chrome over the DevTools protocol. For pure scripting jobs, Playwright still wins; for "drive my actual session," Chrome DevTools MCP wins.

**Prompts**

> Install the Chrome DevTools MCP and prove it's live: list every tab currently open in my Chrome window, return URL + title for each. No actions yet — just visibility.

> Using the Chrome MCP, find my staging checkout tab. Click 'Buy Now', monitor the network panel, and return the first failing request (4xx or 5xx) with its URL, status code, and response body. Screenshot the error state and save it to ~/Desktop/checkout-fail.png.

> Use the Chrome MCP on Profile 2 (not my main profile). Open my LinkedIn analytics, screenshot the last-7-days stats panel, and pull impressions + engagement rate into a 2-line summary. Don't touch any tab outside the LinkedIn one.

## 🎨 Aura.build — Full-Website Templates Claude Can

> **You'll walk away with:** Aura.build wired in so Claude can pull a full designer-built website template — not just a component — and adapt every section to your brand in one structured pass.

21st.dev Magic gives Claude components. **Aura.build gives Claude whole templates.** When you need a full site shipped today — landing, pricing, about, blog, footer — pulling from Aura beats writing 12 pages of generic AI markup.

#### What it does

Aura.build is a service that produces complete, polished website templates (think landing-page-as-a-service). The integration lets Claude browse templates, pick one that fits your brief, and adapt every section — copy, colours, images — to your brand in one structured run. You go from "I need a site" to "here's the deployed URL" inside an hour.

#### Install

Aura runs as a hosted HTTP integration. Sign up at `aura.build`, grab your API key, then:```json"aura": {"type": "http","url": "https://mcp.aura.build/mcp","headers": { "Authorization": "Bearer your_aura_api_key" }}```Free tier covers one template per month; paid scales for agencies shipping multiple client sites.

#### Worked example

You just closed a client and they need a landing page in 48 hours:

> "Use Aura.build to find a SaaS landing template — clean, dark mode optional, with hero / features / pricing / FAQ / footer. Adapt every section to my client's brand using @client-brief.md and the colours in @brand.json. Drop the final code into client/src/pages/[client-slug].tsx and ship it to Vercel staging. Return the staging URL."

Five sections, brand-matched, deployed — one prompt.

#### #1 beginner mistake

Picking a template that's beautiful but wrong-shape for the client. Read the brief first, then ask Aura. A B2B SaaS template forced onto a coaching offer = visual whiplash. Match the template to the offer, not your taste.

#### Source

`MASTER-ADD-LIST T3` + `gap-earlyaidopters-cc §5` — flagged as the "two-tool visual upgrade combo" with 21st.dev Magic for builds that need to look designed, not generated.

**Prompts**

> Connect Aura.build. List 5 SaaS landing templates that match a clean, dark-mode optional, hero+features+pricing+FAQ+footer shape. Return template name + one-line vibe summary + thumbnail URL for each. Don't pick one yet — I want to choose.

> Use Aura template ID [paste]. Adapt every section to my client's brand using @client-brief.md and the colours in @brand.json. Drop the final code into client/src/pages/[client-slug].tsx, push to a new Vercel preview, and return the preview URL.

> Audit @client/src/pages/landing.tsx against the 3 closest Aura templates. For each section in my current page, tell me whether Aura's version is stronger — and if it is, what specifically I'd copy. One row per section. Don't edit yet.

## 🔍 Tavily MCP — A Search-Agent API Tuned For Real

> **You'll walk away with:** Tavily wired in as a cheap, agent-friendly search API — the SerpAPI replacement for newsletter, research, and clipping workflows that would otherwise eat your Brave or Perplexity budget.

Brave Search is great for quick lookups. Perplexity is great for synthesis. **Tavily fills the gap in between**: a search API designed for agents, priced for high-volume use, returning ready-to-summarise content instead of just URLs. Cheapest path to a daily-newsletter or research-agent build.

#### What it does

Tavily takes a query, runs a search, fetches the top results, extracts clean content, and returns a structured payload — title, URL, content snippet, relevance score — in one call. Per-query cost is a fraction of SerpAPI's. For agent loops that hit search 50+ times a run, that math matters.

#### Install

```
"tavily": {
  "command": "npx",
  "args": ["-y", "tavily-mcp"],
  "env": { "TAVILY_API_KEY": "tvly-xxx_yours_here" }
}
```
Free tier at `tavily.com` covers 1,000 queries/month — enough for a small daily-clip workflow.
```

#### Worked example

You run a weekly Skool newsletter and you want it built from fresh sources:

> "Use the Tavily MCP. Search for the top 5 Claude Code news items from the last 7 days. For each one, pull the headline + a 2-sentence summary + the source URL. Format as a Skool-ready post using my voice file at @voice.md. Don't write the post yet — show me the 5 sources first so I can veto any."

Five sources in seconds. Newsletter draft after one more prompt.

#### #1 beginner mistake

Using Tavily for one-off questions a human would ask Perplexity. Wrong tool. Tavily shines in agents — repeated, scripted, high-volume search inside a loop. For one-shot synthesis with citations, use Perplexity.

#### Source

Chase `rggz_jdvoJo` — surfaced as the SerpAPI replacement built for agents, particularly for newsletter and clipping workflows (`gap-youtube-rag.md §2.11`).

**Prompts**

> Install the Tavily MCP. Prove it's live: search 'Anthropic Claude Code release notes 2026' and return the top 5 results — title, URL, 1-sentence snippet for each. No preamble, no synthesis yet.

> Use Tavily to find the top 5 Claude Code news items from the last 7 days. Pull headline + 2-sentence summary + source URL for each. Format as a Skool post draft using @voice.md. Show me the 5 sources first — I want to veto any before you write the post.

> Build a clipping agent. Every 24 hours, the agent should: (1) Tavily-search 'AI video tools' for the last day, (2) deduplicate against ~/clips/seen.json, (3) append new items to ~/clips/daily.md with date+title+URL. Plan the cron + the code first — don't ship until I approve.

## 📞 Apollo MCP — Outbound Sales Source Wired Into Y

> **You'll walk away with:** Apollo MCP installed and pulling real B2B contacts directly into Claude — so the lead source step of your outbound stack stops being a manual CSV export and starts being a structured tool call.

Outbound has three stages: source, enrich, send. Tools exist for the last two (Firecrawl, Smartlead, Instantly). The source step is where most agents fall back to manual CSV exports. **Apollo MCP closes that loop** — Claude pulls leads directly from Apollo's 275M+ contact database as part of the same prompt that enriches and sends.

#### What it does

Apollo is a B2B contact database — companies, titles, verified emails, phone numbers. The Apollo MCP lets Claude search by industry, title, company size, location, and signal (recently funded, hiring, etc.), then return structured lead lists ready to enrich with Firecrawl and ship to Smartlead.

#### Install

```
"apollo": {
  "command": "npx",
  "args": ["-y", "apollo-mcp"],
  "env": { "APOLLO_API_KEY": "your_apollo_api_key_here" }
}
```
Apollo's free tier gives you a handful of credits to test. Paid plans scale with volume — and the credits ARE the budget, so cap your searches.
```

#### Worked example

You're running an outbound campaign to SaaS founders who just raised:

> "Use the Apollo MCP to find 25 founders of US-based SaaS companies (10-50 employees) who raised a seed round in the last 90 days. Return name + title + company + verified email + LinkedIn URL. Save the result to leads.csv. Don't enrich or send yet — just the source list."

Twenty-five qualified contacts, ready for the next agent in the chain.

#### #1 beginner mistake

Burning credits on broad searches ("all SaaS founders"). Apollo costs per credit. Tight filters (industry + size + signal + geography) return fewer but more useful leads — and your budget lasts the campaign.

#### Source

Chase `WBSNjimEe7Y`, Jack `elOF2kB7YqM`, Nate `DiCjeWKgNj0` (16,846 leads in one build) — three creators converged on Apollo as the lead-source link of the outbound agent stack (`gap-youtube-rag.md §2.10 + §5.1`).

**Prompts**

> Install the Apollo MCP. Prove it's live: search for 'CEO of US-based SaaS companies, 10-50 employees' and return JUST 3 contacts with name + title + company + verified email. No enrichment, no extras — I want to see what the raw return looks like.

> Use Apollo MCP to find 25 founders of US SaaS companies (10-50 employees, seed-funded in last 90 days). Save to leads.csv with: name, title, company, verified email, LinkedIn URL. Cap the search at 25 — I don't want to burn credits on a wider scrape.

> Plan the outbound chain: Apollo → Firecrawl → Claude personalisation → Smartlead → Sheets. For each step, name the exact MCP, the input it takes from the previous step, and the budget per lead. Don't build yet — I want to see the cost model first.

## 🕸️ LightRAG MCP — Graph-RAG When Plain Vector Sea

> **You'll walk away with:** LightRAG installed and proven on a real corpus — graph-augmented retrieval that finds the connections between entities (people, projects, decisions) that pure vector search misses every time.

Pinecone and Qdrant search by meaning. That's enough until you ask "what did Sarah decide about pricing on the YC call?" — three entities, one event, scattered across 80 transcripts. **Plain vector search returns vague vibes. Graph-RAG returns the answer.**

#### What it does

LightRAG indexes your corpus twice: once as vectors (for meaning), once as a knowledge graph (entities + relations). On query, it walks the graph to find connected facts, then pulls the relevant chunks. The result: dramatically better recall on long-form, entity-heavy domains — client transcripts, research libraries, project notes.

#### Install

```
"lightrag": {
  "command": "uvx",
  "args": ["lightrag-mcp"],
  "env": {
    "WORKING_DIR": "/Users/you/lightrag-store",
    "OPENAI_API_KEY": "sk-xxx_yours_here"
  }
}
```
LightRAG uses an LLM (OpenAI by default, swappable for Ollama) to extract entities during ingestion. The working dir is where the graph + vector indices live.
```

#### Worked example

You've got 80 client-call transcripts. Plain RAG can't tell you who said what when:

> "Use the LightRAG MCP. Ingest every .md file in ~/Desktop/transcripts. Then answer: which 3 clients have raised pricing concerns in the last 60 days, what was the specific concern each one raised, and which calls did each concern surface on?"

LightRAG walks the (Client → Concern → Date → Call) graph. Plain vector search would have returned 50 chunks containing the word "pricing."

#### #1 beginner mistake

Pointing LightRAG at a tiny corpus. The graph overhead doesn't pay off until you've got 50+ docs with overlapping entities. Below that, plain Qdrant is faster and cheaper. The right call is corpus-size dependent.

#### Source

Chase `QHlB-RJfx8w`, `YGRO2FHOOCU`, `kQu5pWKS8GA` — three videos converging on LightRAG as the upgrade path from pgvector/Qdrant for entity-heavy domain corpora (`gap-youtube-rag.md §2.7`).

**Prompts**

> Install the LightRAG MCP pointed at ~/lightrag-store. Ingest 5 sample .md files from ~/Desktop/transcripts as a proof run. Return: number of entities extracted, number of relations, and the top 3 entities by mention count. No queries yet — I want to see what the graph looks like.

> LightRAG-ingest every .md in ~/Desktop/transcripts. Then answer: which 3 clients raised pricing concerns in the last 60 days, what was the specific concern each one raised, and which call surfaced each one? Return as a 3-row table with citations.

> Compare LightRAG vs Qdrant on the same query: 'Which projects has the engineering team decided to pause this quarter?' Run the same query through both. Return both answers side-by-side and tell me which is more useful and why. One sentence per system.

## 📝 Notion MCP — Schema-Aware Writes That Hit The R

> **You'll walk away with:** the Notion MCP upgraded from generic 'create page' to schema-aware writes — Claude knows your exact database columns and types, so it sets Status, Priority, Owner, Due Date directly instead of dumping everything into a free-text page.

The basic Notion MCP (Category 3 of the Super Pack) gets you reads and generic writes. **The schema-aware pattern is the upgrade**: teaching Claude the actual column names and types of your databases so it writes structured records — not blobs of prose pretending to be one.

#### What it does

The Notion MCP can call `databases.retrieve` to fetch a database's schema (column name → type: Status / Select / Multi-Select / Date / Person / Number). Once Claude has the schema in context, every `pages.create` call fills the right fields with the right types. Status='In Progress', Priority='High', Owner=@you, Due='2026-06-15' — set as real database properties, not pasted into the page body.

#### Install

You already have the Notion MCP installed (Category 3). The schema-aware pattern is a prompting move on top of it. Make sure your integration has been **shared with the specific databases** you want Claude to write to (Notion's "..." menu → Connections).

#### Worked example

You're triaging a list of bug reports from a Slack channel into a Notion tasks DB:

> "Read the last 30 messages in #bugs. For each one that looks like a real bug: (1) call notion.databases.retrieve on my 'Engineering Tasks' DB to fetch the schema, (2) create a new page with Title=bug headline, Status='Triage', Priority=high/medium/low based on severity, Owner=me, Source='Slack'. Confirm the field types match before writing. Return URLs for each new task."

Ten clean structured records in Notion — sortable, filterable, dashboard-ready. Not ten free-text dumps.

#### #1 beginner mistake

Skipping the `databases.retrieve` step. Without the schema, Claude guesses field names ('priority' when it's actually 'Priority Level') and writes fail silently. Always retrieve schema first, especially across different databases.

#### Source

Nate `m0YrxLnFPzQ` — the schema-aware writes pattern that turns the Notion MCP from "second brain" into a structured ops tool (`gap-youtube-rag.md §4.3`).

**Prompts**

> Connect the Notion MCP. Retrieve the schema of my 'Engineering Tasks' database — list every column with its type (Status / Select / Date / Person / etc.). Don't write anything yet — I want to verify the integration sees the right shape.

> Read the last 30 messages in #bugs via the Slack MCP. For each one that's a real bug, create a structured row in my 'Engineering Tasks' Notion DB: Title=bug headline, Status='Triage', Priority=high/medium/low by severity, Owner=me, Source='Slack'. Call databases.retrieve first to confirm field types. Return the new page URLs.

> Audit my 'Content Pipeline' Notion database. Retrieve its schema, then for each of the last 10 rows tell me which fields are blank that shouldn't be. Don't fix anything yet — I want a punch list. One row per item with the missing field name and what should go there.

## 🌉 Coming From Lovable — The Bridge Strategy

> **You'll walk away with:** a clean way to keep Lovable for what it's genuinely best at — the first-look UI — and move the actual build into Claude Code, so you ship a real codebase instead of getting stuck inside a one-vendor sandbox.

**Lovable** is the prompt-to-app tool a lot of members started on. You type "build me a landing page for X," watch a working UI appear in the browser in thirty seconds, and tweak it by chatting. It's genuinely good at one thing: **the first render.** What it's not good at is the long tail of a real product — custom data flows, your existing repo, weird integrations, the moment a feature stops fitting the template. That's exactly where Claude Code earns its seat. The bridge strategy means you get both: Lovable's instant UI, Claude Code's real build.

#### The pattern in one sentence

**Prototype in Lovable. Build in Claude Code.** Lovable is the napkin sketch you can click. Claude Code is the codebase you actually ship from. The export-import sequence is the bridge between them — and it's a ten-minute move once you've done it once.

#### When this bridge is worth it

Two situations, both common.

- **The visual feedback loop in Lovable beats Claude Code's first render.** You're starting from zero, you don't know what you want yet, and seeing a real screen in thirty seconds unblocks you faster than describing it in words. Use Lovable for the first three or four "what if it looked like..." passes, lock in the shape, then bridge.
- **You already have a Lovable project and want to extend it.** Maybe you built something three months ago, hit the wall on what Lovable could do, and want to add a feature it doesn't support — a custom Stripe flow, a real database, an MCP-connected workflow. The bridge unblocks the second 80%.

#### The export → import sequence

Lovable saves projects to its own workspace by default. To get them into Claude Code, you push the project to **GitHub** (Lovable has a one-click GitHub connection in the project settings — sign in once, name the repo, push). The repo now exists in your account as a normal Next.js / React / Vite project. From there, you clone it into a folder on your machine and open Claude Code in that folder. That's the whole bridge: **Lovable → GitHub → **`git clone` → Claude Code.

The first thing to do once you're in Claude Code is write a tight [**CLAUDE.md**](http://CLAUDE.md) at the project root. The repo is real code now — your standing instructions, your style choices, the parts you don't want Claude to touch, all live there. Don't skip it; the difference between Lovable's chat memory and Claude Code's [CLAUDE.md](http://CLAUDE.md) memory is exactly why this bridge unlocks the second 80%.

#### The honest trade-off

Lovable's strength is also its lock-in. Inside Lovable, you can't run `npm install` for an arbitrary package, you can't fork the build for a custom integration, and your CI / hosting / domain story has to fit their lanes. Claude Code is the inverse: it can do anything a real codebase can do, but you own the responsibility for "and now make it work." That trade is fine as long as you make it on purpose. The bridge strategy lets you delay the trade until you actually need the flexibility — keep prototyping in Lovable for free; only cross the bridge when you've hit Lovable's ceiling on this project.

#### Your homework (do it this week)

**Bridge one real Lovable project into Claude Code.** Pick a project that's already past the "I'm just playing" stage. Push it to GitHub from Lovable's settings, clone it locally, open Claude Code in that folder, write a [CLAUDE.md](http://CLAUDE.md), and run `npm run dev` from the terminal. That's the moment the bridge is real — when the same project that lives in Lovable's preview also boots on your machine under your control.

> 🖥️ **If you're using the Claude desktop app:** After the GitHub push, clone the repo locally with `git clone <repo-url>`, then add the cloned folder as a workspace in the Claude desktop app. Create the [CLAUDE.md](http://CLAUDE.md) in there and ask Claude to read it back to you. For the dev server, you'll still need a terminal open alongside — `npm install` then `npm run dev` — but everything else (briefing, edits, new features) can happen in the desktop app.

> ⌨️ **If you're using CLI (terminal):** Push from Lovable to GitHub once. `git clone <repo-url>` into your projects folder. `cd` in. Start Claude there. `npm install` once. `npm run dev` to confirm the project boots. Write a [CLAUDE.md](http://CLAUDE.md) and have Claude read it back. From this point on, every new feature on this project starts in Claude Code, not Lovable.

> **✅ Done when:** a real Lovable project is now pushed to GitHub, cloned locally, opens in Claude Code with a working [CLAUDE.md](http://CLAUDE.md), and `npm run dev` boots it on your machine — Lovable was the prototype, Claude Code is the build.

**Prompts**

> Decide whether to bridge my Lovable project to Claude Code right now or keep iterating in Lovable. Ask me one question at a time — what the project is, what I'm trying to add next, and whether I've hit a wall Lovable can't get past. Then give me a one-line verdict — `bridge now` or `keep prototyping` — and the 2-sentence reason. No fence-sitting.

> Walk me through the export-import sequence. Ask me my Lovable project name and whether I've connected GitHub before. Then return a numbered 6-step checklist: GitHub push from Lovable, clone command (with the exact repo path slot), `cd`, `npm install`, `npm run dev`, and the [CLAUDE.md](http://CLAUDE.md) seed I should write. Format the commands as code blocks I can paste.

> Seed my [CLAUDE.md](http://CLAUDE.md) for a freshly-bridged Lovable project. Ask me 2 things: what the project does in one sentence, and one rule Lovable kept breaking that I want Claude Code to respect. Then write the [CLAUDE.md](http://CLAUDE.md) as 6 short sections — Project, Stack, Style, Do-Not-Touch, Verify-With, Open-Questions — under 200 words total. Ready to paste at project root.

## 📁 Anthropic Files API + Code Execution — When To

> **You'll walk away with:** a clear call on when two of Anthropic's newest primitives — Files API + Code Execution — earn their cost, and when they don't.

Anthropic shipped two server-side primitives most people in this course haven't touched yet: the **Files API** (upload a file once, reference it across sessions) and **Code Execution** (a hosted sandbox where Claude runs Python, reads files, returns charts). Both are powerful. Both are easy to misuse. Here's the honest rule.

#### Files API — what it actually is

A storage layer for files Claude can read by ID. Upload your CSV once → it lives on Anthropic's servers → reference it by file ID in any future prompt without re-uploading. Useful when the same file shows up in 5 sessions and you're tired of attaching it. Files persist; you delete them when you're done.

#### Code Execution — what it actually is

An isolated Python sandbox Claude can run code in, with pandas, matplotlib, and friends pre-installed. Hand it a CSV, ask for a chart, get back a real PNG. No local Python install, no "what version of pandas do you have." It runs server-side.

#### When they're the right tool

- **One-shot analyses** — "summarise this 20MB sales CSV and chart monthly revenue." Local Python would take you 30 minutes; this takes 30 seconds.
- **Heavy data crunching** you'd rather not run on your machine.
- **Repeatable workflows** where the same reference file gets used over and over (Files API earns its keep here).

#### When they're not

- **Production traffic.** These are interactive primitives, not a backend. Don't put them behind a customer-facing endpoint.
- **Tiny scripts.** If the work is 10 lines of Python you already know, run it locally — these have real cost per call.

#### The cost gotcha

Code Execution bills by sandbox time and tokens. A 20-minute exploration can quietly cost more than the same exploration in your terminal. Set a mental cap of ~$5/session and check usage when you stop.

> **Done when:** you've uploaded one CSV via the Files API, run a Code Execution call that returns a chart, and saved the file ID so you can hit it again from a fresh chat tomorrow.

**Prompts**

> Upload this CSV via the Files API: [path]. Return the file ID. Then run Code Execution: load the file with pandas, group by month, plot total revenue as a bar chart, and return the PNG. After it runs, tell me roughly what the call cost in tokens + sandbox time so I know my budget.

> I have a CSV I reference every Monday in my weekly review. Upload it via Files API once, save the file ID into my [CLAUDE.md](http://CLAUDE.md) as a comment with today's date, and write the 5-line standing prompt I'll run every Monday to re-query it without re-uploading.

> You're my use-case picker. I want to: [describe the task]. Ask me one question — is this a one-shot or a recurring job, is the data sensitive, is the file >5MB. After my answer, give me ONE recommendation: Files API, Code Execution, both, or 'just run it locally — these are overkill.' One line of why. No hedging.

## 📚 Citations + PDF API — Claude's Built-In Source

> **You'll walk away with:** a way to make Claude cite its own work — page-numbered, auditable — without bolting on a third-party citation library or pasting PDFs into a separate chat.

Two more native Anthropic features that get less airtime than they deserve: the **Citations API** and the **PDF API**. Used together, they're a research stack that fits inside one prompt — no LangChain, no vector store, no embedding pipeline.

#### PDF API — Claude reads PDFs natively

You pass a PDF directly. Claude reads it — text, tables, layout, images on the page — without OCR, without conversion, without the markdown-extraction dance most people are still doing in 2026. Up to 100 pages per file, multiple files per request. The model sees the document the way you do.

#### Citations API — every claim gets a footnote

Turn citations on, and every factual claim Claude makes comes back with a structured reference: which document, which page range, which exact snippet of text the claim came from. Not "the model thinks" — the highlighted line. You can render it in your UI, audit it by hand, or hand it to a reviewer.

#### Where this combo actually pays

- **Legal review.** Summarise a contract, get back every claim tied to a clause and page number.
- **Research papers.** "What does this paper say about X?" with page-cited answers, not vibes.
- **Compliance docs.** Auditable summaries — the citation IS the evidence trail.
- **Client deliverables** where "Claude said so" isn't enough — you need a footnote you can defend.

#### The gotcha

Citations only fire on text Claude pulled from the source document. Stuff it inferred or generalised won't get cited — which is the feature, not a bug. If a paragraph has no citation, treat it as model opinion, not paper fact. That distinction is worth the whole price of admission.

> **Done when:** you've uploaded one PDF, asked for a summary with citations on, and clicked through one citation to verify it points to the exact page and paragraph it claims to.

**Prompts**

> Read this PDF via the PDF API: [path or file ID]. Turn Citations on. Give me a 200-word summary of the paper's main argument. Every claim must carry a citation pointing to the page and quoted snippet it came from. If a sentence has no source in the doc, mark it [model inference] inline — don't smuggle it in uncited.

> I'm reviewing a 60-page contract. Upload it via the PDF API. With Citations on, give me: (1) every dollar amount mentioned with the clause it's in, (2) every date with the clause, (3) the top 3 risk clauses for a buyer. Each line ends in (page X, clause Y). No summary paragraph at the top — just the audit table.

> Give me the 5-line [CLAUDE.md](http://CLAUDE.md) rule that turns Citations on by default whenever a PDF is in the context, and tells Claude to mark uncited claims as [model inference]. ≤80 words.

## 🌐 Running Claude Code Inside Replit Agent — Cloud

> **You'll walk away with:** a path to run Claude Code from any browser on any machine — no local install, no Mac/Windows worry, no 'I'm on my work laptop today' excuse.

Most people install Claude Code on one machine and that's it. The hidden trick: you can run Claude Code inside a **Replit Agent** session — a hosted Linux environment in the cloud — and drive it from any browser. iPad on the train. Borrowed laptop. Locked-down work machine that can't install CLIs. Doesn't matter; the cloud has Claude Code.

#### What this actually looks like

You spin up a Replit Agent workspace. It hands you a real shell. You run `npm i -g @anthropic-ai/claude-code` inside it, then `claude`, and now Claude Code is running — but on Replit's servers, not yours. You drive it from the browser. Your repo lives in the workspace. Your sessions persist. Close the tab, come back tomorrow, pick up where you left off — from a different device if you want.

#### When this is the right call

- **You bounce between devices** and want one consistent build environment.
- **Your main machine can't install things** (work laptop, school, locked-down org).
- **You're teaching someone** and want them up in 5 minutes without a local setup detour.
- **You need a clean sandbox** — disposable, no risk to your local files.

#### The honest trade-offs

- **Latency.** Every keystroke and every file operation round-trips to Replit. Local Claude Code is faster for tight feedback loops.
- **Cost.** Replit Agent isn't free past the starter tier. Run the math — for full-time work, a local install is cheaper.
- **No native MCP for everything.** Some MCPs assume local filesystem access — they'll work in the Replit shell but feel less seamless than on your laptop.
The pattern most members land on: **local Claude Code as the daily driver, Replit-hosted Claude Code as the travel rig.**

> **Done when:** you've spun up a Replit Agent, installed Claude Code in it, run one real task end-to-end (a small build or a code review), and closed the laptop knowing you can resume from your phone tomorrow.

**Prompts**

> I'm setting up Claude Code inside a Replit Agent for the first time. Walk me through it as a checklist — exactly 7 steps, each one verb-first (open, click, run, paste, verify, test, commit). After step 7 I should have Claude Code running, my [CLAUDE.md](http://CLAUDE.md) in place, and one successful test prompt run. No backstory, no 'great choice!' — just the checklist.

> You're my surface picker. I need to: [task]. Ask me one question — am I traveling, is the work sensitive (real DB / customer data), and will I keep working on it tomorrow. After my answer, ONE recommendation: local Claude Code, Replit-hosted Claude Code, or both. One line of why. No hedging.
