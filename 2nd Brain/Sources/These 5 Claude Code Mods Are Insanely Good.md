---
title: "These 5 Claude Code Mods Are Insanely Good"
source: "https://www.youtube.com/watch?v=uAVtz4vQiGU"
author:
  - "[[The Stack]]"
published: 2026-10-20
created: 2026-10-21
description: "Five Claude Code mods that save you, Blast Radius stops destructive commands, Replay Theater shows edits in order, and three more that catch what the built-ins miss.Claude Code shipped mods on Octob"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=uAVtz4vQiGU)

Five Claude Code mods that save you, Blast Radius stops destructive commands, Replay Theater shows edits in order, and three more that catch what the built-ins miss.  
  
Claude Code shipped mods on October first: small TypeScript functions that draw side panes, add status bands, or step in front of tool calls. Here are five that earn their keep by showing you something the built-in features, like slash diff, do not, right when it matters most. Blast Radius freezes destructive commands like rm -rf, git reset hard, force pushes, and database migrations, showing the exact files or commits at risk before you choose Proceed or Cancel. Replay Theater steps through file edits one by one in chronological order when a single turn touches multiple files. The CC PR tracker parks your pull request's merge state, review decision, and required checks on one line above the prompt, feeding Claude the failing log link automatically. Transcript-redactor swaps API keys for placeholders before Claude reads them and restores the real values when commands run on your machine. Flightdeck docks a live dashboard showing your subagents, permission checks, context usage, and turn costs in one unified view. Each mod runs with your full permissions and is not sandboxed, so always run claude plugin validate on a cloned repo before installing to inspect which events it hooks and what external actions it requests. Two of these are Anthropic samples shared as-is without support; three are community plugins. Best for builders running Claude Code with auto mode, subagents, or shell commands who want tighter visibility and safety before changes hit disk.  
  
Chapters:  
0:00 Intro  
0:47 PR Tracker  
2:22 Replay Theater  
4:32 Redactor  
6:44 Flightdeck  
9:08 Blast Radius  
11:44 Verdict  
  
Tools & resources mentioned:  
\- Claude Code Mods documentation: https://code.claude.com/docs/en/plugins/mods/overview  
\- Replay Theater: https://github.com/anthropics/claude-code-playground  
\- Blast Radius: https://github.com/anthropics/claude-code-playground  
\- CC PR Tracker: https://github.com/sezaakgun/cc-pr-tracker  
\- Transcript-redactor: https://github.com/ray-amjad/claude-code-mods  
\- Flightdeck: https://github.com/scasella/claude-flightdeck  
  
About The Stack  
The Stack helps you build with AI. Each video takes one tool, model, or workflow and shows how it works in a few focused minutes, with the real benchmarks and real costs.  
  
We go deep on Claude Code and Cursor for AI coding, AI agents and MCP servers, the open-source AI tools and GitHub repos most people miss, RAG and vector search, fine-tuning, and running local LLMs on your own machine with Ollama and LM Studio. We compare models like ChatGPT and Claude, test AI automation with Zapier, Make, and n8n, and flag the tools that actually ship.  
  
Subscribe for new breakdowns: https://www.youtube.com/@the-stack-ai?sub\_confirmation=1  
  
#claudecode #aicoding #devtools

## Transcript

### Intro

**0:00** · Clawed is about to run R M dash R F on a build folder. Before it touches your disk, a pane freezes the command, lists the nine files it would delete, one point one megabytes, and waits with Cancel already selected. That is Blast Radius, an Anthropic sample mod, and it is number one on our list today. Anthropic launched mods on October first: small TypeScript functions running inside Clawed Code that can draw side panes, add status bands above the prompt, or step in front of tool calls.

**0:27** · Clawed Code actually ships some of its own features as built in mods, including slash diff, which already shows your changes per file and per turn. So a mod only earns a spot here if it shows you something the built ins do not, right when it matters. Here are the five that genuinely earn their keep, ranked from five to one by what each one saves you from. Starting at number five, how do you stop constantly checking GitHub while C I runs on the pull request Clawed just opened?

### PR Tracker

**0:52** · The answer is the C C P R tracker, which parks each pull request's merge state, review decision, and required checks on a single line right above your prompt, alerts you when a check flips, and hands Clawed the failing check's log link automatically.

**1:08** · If you look at what Clawed Code already ships out of the box, you get a pull request link in the footer, but its underline color only tells you the review state, not whether your test suite just exploded. The author's capture shows what the mod actually gives you instead. Paste a pull request link, or let Clawed create one with G H P R create, and it sits above the prompt, refreshing every minute. In the screenshot, one pull request is blocked with a red cross on a failing required check, while another sits clean and approved.

**1:35** · When a check flips, you get an alert, and Clawed gets a note on its next turn with the failing check's log link. Clawed can also query your pull requests on demand with the mod's built in status tool, meaning a prompt like "why is my pull request red?" needs no manual log pasting.

**1:52** · Installing any mod works the same way: a mod ships inside a plugin, so it's slash plugin marketplace add with the author's repository, slash plugin install, then slash reload plugins. Mods are on by default in current Clawed Code. The catch is that you need the G H command line logged in on your machine, and it only works with github dot com, not GitHub Enterprise. It is genuinely worth it if you ship through GitHub pull requests with C I and have the G H command line logged in.

**2:19** · Number four tackles a different headache: what exactly did Clawed change in that massive turn, one edit at a time? Clawed Code already ships a built in mod called slash diff, which gives you uncommitted changes and a per turn view of your files. When one turn edits the same file several times, slash diff shows that file's net change for the turn, not the order Clawed got there. Anthropic’s sample mod, Replay Theater, preserves the actual sequence.

### Replay Theater

**2:46** · Right after a turn that touches code, a subtle hint pops up above the prompt reading Replay: five edits. Run slash replay, and it docks a dedicated side pane that steps through each individual change in chronological order, showing the file, the tool used, lines added and removed, and a crisp red and green diff labeled step one of five. In Anthropic’s own test, renaming a function across three files produced five discrete edits, and the pane lets you scrub through each one with Previous and Next buttons.

**3:15** · Subagent edits are included in the same replay, so you do not lose track of side tasks. It's an Anthropic sample shared without support, so you clone Anthropic's playground repository and load it with the plugin dir flag; Blast Radius, our number one, comes from the same clone.

**3:30** · Diffs cap out at twelve lines per step to keep the pane readable, and the whole replay lives purely in session memory, vanishing the second you restart Clawed Code. Crucially, Replay Theater records edits when the tool is called, so a denied or failed edit still shows up, meaning a step in the replay is not proof the change actually landed on disk. Fun detail: Clawed wrote the idea for this mod and built it from a one line prompt, and Clawed Code ships a skill so it can write one for you too.

**3:56** · It is an invaluable inspection tool for long, tangled turns, as long as you treat it as an edit flight recorder rather than git commit history.

**4:06** · Hold up one sec, before we go any further, please consider subscribing for more. If you wanna get a lot more then consider joining the Stack membership where I'll even show you my production workflow and how I produce these videos. Anyways, yeah, so... while our first two picks show you what Clawed already did, number three steps in to control what Clawed is allowed to read in the first place. That is number three: transcript redactor, a community mod by Ray Amjad, and it exists because a key that reaches the conversation stays there.

### Redactor

**4:32** · As the mod's documentation points out, once a secret lands in your conversation transcript, it is in there for good. That single pasted token or accidental cat dot env gets sent to the model on every later turn, saved to your session file on disk, and copied straight into forks and subagents. Transcript redactor catches those keys in both directions. Keys become placeholders on the way in, whether in your prompt, your CLAUDE.md file, or a file you mention, before Clawed gets to read them.

**5:02** · They also get swapped on the way out, across every tool result, so running cat dot env never exposes the raw values. When Clawed writes a placeholder into a shell command or a file, the mod restores the genuine key first, so an authenticated curl request still succeeds. In the author's own walkthrough, Clawed inspects a fake dot env file containing a port, an email, a database password, and two API keys. The port and the email come back as written, while the database password and the two keys return as masked placeholders.

**5:32** · When asked to check the length of an Anthropic key, Clawed retrieves the exact character count directly from the shell without ever seeing the key itself. Installation follows the standard plugin routine: add Ray Amjad's marketplace, install transcript redactor, and run slash reload plugins. Once installed, there are no extra commands to manage; it runs automatically across every turn. That said, its protections have very definite limits that you need to know upfront. As the author emphasizes, the mod hides what Clawed reads, not what Clawed does.

**6:06** · It stops keys landing in the transcript by accident, but it is not a sandbox against a model trying to leak a key. If Clawed writes a placeholder into a curl command to an arbitrary external server, the mod faithfully swaps in the real key before dispatching the request. Files Clawed writes to disk also get the real value, and a plain word password with nothing like password equals beside it can slip past entirely. So while it neatly cleans up accidental token exposure, watching what your agents are actually executing remains your responsibility.

**6:33** · Number two is built for exactly that: Flightdeck, a community mod by scasella that docks a live dashboard right beside your transcript. Clawed Code already gives you basic subagent visibility with a panel below the prompt and slash tasks, but it does not show your running subagents, permission checks, context gauge, and costs in one unified view. In the author's capture, you can watch five audit subagents fan out as cards and finish their work, showing live token usage, steps, and a running clock.

### Flightdeck

**7:04** · Right above that sits the gate strip, which dedicates one cell to every single permission check. In that demo session, twenty five checks took place: eight were allowed without asking, zero were denied, and seventeen were waved through entirely by the auto mode classifier while the human operator presumably stared into space. That is the blind spot Flightdeck fixes, showing you who approved what, how full your context is at sixty seven percent, and exactly what that last turn cost you.

**7:32** · Setting it up is the same two commands, then slash flightdeck; it docks beside the chat in a wide terminal and also draws in the Desktop app. Now, this dashboard brings us to the one rule every Clawed Code user needs to know before installing anything. Anthropic is very explicit that mods run with your full permissions inside Clawed Code and are not sandboxed. A mod can act on your machine as you, read your secrets and environment variables, start background processes, and approve tool calls before you ever see them.

**8:00** · Because letting an unknown script roam your filesystem is a great way to discover new and exciting regrets, you should always inspect a plugin before you load it. If you clone a mod's repository and run claude plugin validate on its directory, Clawed Code prints the exact events it handles under hooks and every external action it requests under calls, without executing any code. Look closely at that calls line: anything requesting network fetches, process spawning, file writes, or environment variables deserves some serious side eye.

**8:30** · Flightdeck is a good example: its README says it only watches, with no network requests, programs or file access, and points to claude plugin validate so you can check that yourself. Keep in mind that Flightdeck's advisor timeline uses inferred moments rather than raw measurements, and the author notes that the underlying mods API can change between releases. But if you run auto mode or rely on subagents, it earns its place by keeping those autonomous background approvals visible.

**8:56** · Which brings us to number one: can a mod stop a destructive shell command before it runs and show you exactly what it would destroy? The answer is Blast Radius, an Anthropic sample that freezes commands like R M dash R F, git reset hard, git clean, force pushes and database migrations in their tracks. It works out what they would delete or drop, opens a preview pane, and sits on its hands waiting for you to choose Proceed or Cancel. In Anthropic's own demo, Clawed was asked to clear out a build directory.

### Blast Radius

**9:27** · Instead of executing the command immediately, the whole call paused. A side pane popped up with the exact breakdown: nine files, one point one megabytes, complete with a file list. Crucially, the Cancel button has focus by default, so reflexively hammering Enter refuses the command instead of executing the shortest career change in computing. When the authors hit Cancel, Clawed got the refusal note, accepted that the folder remained untouched, and did not try to run it again. On a second run with Proceed, the command went through and deleted the files. It handles more than file deletions.

**9:59** · For git reset hard or git restore, it lists your uncommitted changes. For git clean, it lists the untracked files. For a force push, it checks your last fetch and shows the remote commits your local HEAD is missing, which the push would overwrite. And for framework migrations, it runs the tool's status command to report pending database changes. The real reason this tops the countdown is how it works with permissions. In Clawed Code, a mod's tool call hook sees an action before the built in permission check ever evaluates it.

**10:27** · That means Blast Radius pauses and shows its pane even if you have auto mode turned on.

**10:34** · Once you press Proceed, your normal permission rules take over and finish the job. Setup comes from the same Anthropic playground repository clone we used for Replay Theater, shared as is without support. If you plan to run both mods together, make sure your terminal is around a hundred and forty four columns wide so Blast Radius gets its own side pane; otherwise it drops into the band above the prompt, which only one mod can claim at a time.

**10:58** · Now for the catch, because this is not an impenetrable vault. Blast Radius reads raw command text rather than fully parsing shell syntax. That means bash dash c strings, subshells, aliases, scripts that internally call R M, and wrappers like xargs or timeout slip right past it. Anthropic explicitly documents this as a safety net rather than a formal permission system, so keep your hard deny rules firmly in place.

**11:21** · If Clawed runs shell commands you do not approve one by one, this is the one to install first, as an extra safety net on top of your existing rules. So that's the install order: Blast Radius first, then Flightdeck if you lean heavily on auto mode or spawn fleets of subagents, the transcript redactor if API keys

**11:41** · or production tokens ever pass through your terminal, Replay Theater if you spend half your afternoon reviewing messy, multi file edit turns, and the PR tracker the second you find yourself alt tabbing to GitHub just to see if your build went red. Each one earns its spot by showing you something Clawed Code's built in tools leave out, right before it costs you real time, tokens, or uncommitted files. Just remember the universal catch: in headless claude dash p runs, none of these visual panes draw at all, in VS Code's chat panel they need a recent extension, and none of these tools count as an impenetrable security boundary.

### Verdict

**12:12** · Before you install any mod—including these five—clone the repo and run claude plugin validate to read which events it hooks and what it asks Clawed Code to do. And if none of these solve your specific headache, remember you can always open a session and describe what you want, because Clawed Code will happily write the mod for you. Anyways, that's all folks.