---
title: "Claude Code Club — STAGE 5 - SKILLS & MCPS"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "STAGE 5 - SKILLS & MCPS"
lessons: 21
---

# STAGE 5 - SKILLS & MCPS

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️  STAGE 5 — Start Here

`[image: course-skills-start-here.png]`

Up to now you've been describing things and Claude has been building them. This phase is where Claude stops just knowing things and starts doing things — with real tools, in the real world.

Two words to learn, both plain-English:

#### The two power-ups

- **A Skill** = a ready-made set of instructions you switch on, so Claude does a whole job the right way every time — like handing it a trained specialist instead of explaining from scratch.
- **An MCP** = a connection that lets Claude touch a real outside tool — your GitHub, your Notion, your design files, a database — instead of you copy-pasting back and forth.

#### What you'll walk away with

- A plain-English grip on what a Skill is and why it can 10× your output
- At least one real Skill installed and used on a build
- The beginner MCP pack connected so Claude can reach real tools
- One end-to-end thing done that you could not do before this phase
- A simple rule for what to turn on — and what to leave off
You do not build either of these. **Other people already built them. You just plug them in.** That's the entire phase.

This is the line where casual users and serious builders split. Casual users keep typing everything by hand. You're about to give Claude hands.

> Stuck more than 10 minutes on anything here? Post a screenshot in the community or reach out to **Duncan**. Plugging things in should be quick — if it's not, ask fast.

## 📋 What You'll Walk Away With

`[image: course-walk-away-with.png]`

#### What you'll walk away with

- A plain-English grip on what a Skill is and why it can 10× your output
- At least one real Skill installed and used on a build
- The beginner MCP pack connected so Claude can reach real tools
- One end-to-end thing done that you could not do before this phase
- A simple rule for what to turn on — and what to leave off
You are not learning to configure software. You're learning to **equip** the thing that does the work for you. Same director-not-typist mindset — you're just handing your builder sharper tools.

## 🪄 What Is A Skill, Really?

`[image: course-skill-metaphor.png]`

> **You'll walk away with:** a clear mental model of Skills — so you stop re-explaining the same job and start invoking it.

Imagine you hired a great assistant, but every single time you asked for something you had to re-explain exactly how you like it done. Exhausting. A **Skill** fixes that.

A Skill is a packaged set of instructions (sometimes with helper files) that teaches Claude to do one job well, the same way, every time. Someone already figured out the right steps and bottled them up. You switch it on and say "go."

#### Why this 10×'s your output

- **No re-explaining.** "Design this nicely" becomes a 200-word brief Claude already has.
- **Consistency.** The 5th thing you make looks as good as the 1st.
- **It can act, not just answer.** A good Skill reads files, runs steps, and produces a finished result — not advice about a result.
Think of the difference between "give me tips on writing a sales page" and a Skill that just writes the sales page using a proven structure. Same Claude. Wildly different leverage. The whole point: you stop being the person who knows how. The Skill knows how. You just decide what and when.

## 📦 Finding & Installing Your First Skill

`[image: course-finding-installing-skill.png]`

> **You'll walk away with:** one real Skill installed and showing up in your session — your first plug-in.

> 👉 **On the Claude desktop app? Read this first.** The `/plugin` marketplace can't open inside the desktop app's chat box — if you type `/plugin` there you'll get "not available in this environment" or a generic reply, and that's expected. The marketplace is a live interactive screen, so it only opens in a real **terminal**. Before you start: open a terminal (VS Code's built-in terminal via View → Terminal, the Mac [**Terminal.app**](http://Terminal.app), or **iTerm**), run `claude` there, and follow along. Then `/plugin` opens fine.

Skills come from **marketplaces** — think of it like an app store for Claude. The official Anthropic marketplace is called `claude-plugins-official`, and it's already there the moment you open Claude Code; you don't add anything.

> ⚠️ **Don't** run `/plugin marketplace add anthropics/claude-code` to get the official skills — that's a separate demo marketplace, and installs that expect the official catalog will fail. The official one (`claude-plugins-official`) is auto-present.

Here's the whole flow, in order:

> 🖥️ **If you're using the Claude desktop app:** the desktop app doesn't have a browsable skill store — it's for adding a skill you already have. Click the **+** button next to the prompt box, choose **Create skill**, then **Upload a skill** and point it at your skill's ZIP. To discover new skills, use the CLI `/plugin` marketplace below (the verified browse-and-install path) and they're available everywhere. **Heads up:** `/plugin` only opens inside a real terminal, so if you type it in the desktop app's chat box you'll get "not available in this environment" — that's expected. Open a terminal (VS Code's built-in terminal, [Terminal.app](http://Terminal.app), or iTerm), run `claude` there, and the marketplace opens fine.

> ⌨️ **If you're using CLI (terminal):** Type `/plugin` — a panel opens with tabs: **Discover** (browse), **Installed** (what you have), **Marketplaces**, **Errors**. Go to **Discover**, find one that fits what you do, press Enter to see it (it even shows a "context cost" so you know how heavy it is), pick **User scope** (use it everywhere) and install. Then run `/reload-plugins` to switch it on for the session.

> 🛠️ **Marketplace not showing? (Discover empty, only a **`local`/`official-local` entry, or an install says "not found") — the fix, in order. Step 1 solves it ~90% of the time:1. **Update Claude Code and fully restart it.** The official store auto-loads on current builds; an old build is the usual reason it's missing. `npm i -g @anthropic-ai/claude-code@latest` (or `brew upgrade claude-code`)2. **See what you actually have:** `/plugin marketplace list` — you want `claude-plugins-official` in the list.3. **If it's missing, add it** (note: `claude-plugins-official`, NOT `claude-code`): `/plugin marketplace add anthropics/claude-plugins-official`. **If it's listed but empty/stale:** `/plugin marketplace update claude-plugins-official`4. **Remove a stray **`official-local` entry — it's a stale local marketplace shadowing the real one. Delete it in the `/plugin` → Marketplaces tab.5. **Retry:** `/plugin install <name>@claude-plugins-official`, then `/reload-plugins`.(Reminder: `anthropics/claude-code` is the demo marketplace — adding it will NOT get you the official skills. Always use `claude-plugins-official`.)

> 🚫 `/plugin` says "not available in this environment" (or the marketplace just never opens)? You're not in an interactive terminal. This is the single most common reason the marketplace "won't show," and it has nothing to do with the catalog. The `/plugin` panel is a live, interactive screen, so it only runs inside a **real terminal session**. The fix: open an actual terminal and run `claude` there, then type `/plugin`. Any of these work: **VS Code's built-in terminal** (View → Terminal, then run `claude`), macOS [**Terminal.app**](http://Terminal.app), or **iTerm**. The Claude desktop app's chat box and some embedded panels are not interactive terminals, so `/plugin` cannot open there. In the desktop app, install connectors/skills via the **+ → Connectors** button instead, or switch to a terminal whenever you want the full browsable marketplace.

Or skip the menu and install directly with the prompt below. After it's in, a Skill shows up as a command named after its plugin — like `/commit-commands:commit`. That's Claude saying "I now know how to do this whole job."

#### What beginners get wrong

- **Hoarding.** Installing 30 Skills you'll never use. More is not better — it just clutters the menu and you forget what you have.
- **Forgetting **`/reload-plugins`. Installed but didn't activate, then think it's "broken."
- **Not reading the one-line description.** It tells you exactly what the Skill does. Read it.
**Prompts**

> Open the plugin marketplace, show me what's available, and recommend ONE skill that fits someone who builds websites and landing pages. Tell me in one sentence what it does before I install it.

> Install commit-commands@claude-plugins-official for me, run /reload-plugins, then confirm it's active and show me the new command it added.

## ⌨️ Terminal - Finding & Installing Your 1st Skill

> **You'll walk away with:** one real Skill installed and showing up in your session — your first plug-in.

Skills come from **marketplaces** — think of it like an app store for Claude. The official Anthropic marketplace is called `claude-plugins-official`, and it's already there the moment you open Claude Code; you don't add anything.

> ⚠️ Don't run `/plugin marketplace add anthropics/claude-code` to get the official skills — that's a separate demo marketplace, and installs that expect the official catalog will fail. The official one (`claude-plugins-official`) is auto-present.

#### Install one (in the terminal)

In your **terminal**, run `claude` to launch Claude Code, then type `/plugin` — a panel opens with tabs: **Discover** (browse), **Installed**, **Marketplaces**, **Errors**. Go to **Discover**, find one that fits what you do, press Enter to preview it (it even shows a "context cost" so you know how heavy it is), pick **User scope** (use it everywhere), and install. Then run `/reload-plugins` to switch it on.

#### Marketplace not showing?

(Discover empty, only a local/official-local entry, or an install says "not found" — the fix, in order. Step 1 solves it ~90% of the time.)

- **Update Claude Code and fully restart it.** `npm i -g @anthropic-ai/claude-code@latest` (or `brew upgrade claude-code`).
- **See what you have:** `/plugin marketplace list` — you want `claude-plugins-official` in the list.
- **If it's missing, add it** (note: `claude-plugins-official`, NOT `claude-code`): `/plugin marketplace add anthropics/claude-plugins-official`. If it's listed but stale: `/plugin marketplace update claude-plugins-official`.
- **Remove a stray **`official-local` entry in the **/plugin → Marketplaces** tab — it shadows the real one.
- **Retry:** `/plugin install <name>@claude-plugins-official`, then `/reload-plugins`.
Or skip the menu and install directly with the prompt below. After it's in, a Skill shows up as a command named after its plugin — like `/commit-commands:commit`.

#### What beginners get wrong

- **Hoarding.** Installing 30 Skills you'll never use. More is not better — it just clutters the menu.
- **Forgetting **`/reload-plugins`. Installed but didn't activate, then think it's "broken."
- **Not reading the one-line description.** It tells you exactly what the Skill does. Read it.
**Prompts**

> Open the plugin marketplace, show me what's available, and recommend ONE skill that fits someone who builds websites and landing pages. Tell me in one sentence what it does before I install it.

> Install commit-commands@claude-plugins-official for me, run /reload-plugins, then confirm it's active and show me the new command it added.

## 🔌 What Is MCP — In Plain English

`[image: course-what-is-mcp.png]`

> **You'll walk away with:** a no-jargon understanding of MCP, so 'connect a server' stops sounding scary.

By default, Claude only knows what's in your conversation. It can't peek at your GitHub, your Notion, your database, or your design files unless you paste it all in by hand. That's the wall.

**MCP knocks the wall down.** MCP (Model Context Protocol) is just an agreed-upon way for Claude to plug into a real outside tool and use it directly. "Server" is the scary-sounding word — ignore the word, keep the idea: **a connection to one of your real tools.**

Once a tool is connected, you stop copy-pasting and start saying things like:- "Put this project on my GitHub and push it."- "Pull the latest design from Figma and match the site to it."- "Save this to a new page in my Notion."- "Look at the database and tell me which users signed up this week."

Notice the pattern: you describe the outcome, Claude does it in the real tool. That's the leverage. The web search you did earlier was knowledge; MCP is **action on your actual stuff**. If you ever find yourself copy-pasting the same data into Claude from another app, that's the signal: there's probably an MCP for it.

## 🖥️ Desktop App - The Beginner MCP Pack — What To

> **You'll walk away with:** a short, deliberate starter pack connected — not a bloated mess.

Here's the secret most people miss: the official marketplace (`claude-plugins-official`) already bundles pre-configured MCP connections as plugins. You don't hand-type server addresses — you add them in a couple clicks, sign in once, done.

#### The beginner pack (turn these on, in this order)

- **GitHub** — a safe home for everything you build; lets Claude save and update your projects. Install first, always.
- **Figma** — if you design anywhere, Claude can read your designs and match them.
- **Notion** — if you live in Notion, Claude can read and write your pages.
- **Supabase** — only once you're building something with a database (later phases).
Three to four is plenty.

#### Turn them on (in the desktop app)

Click **+ → Connectors** (Connectors = MCPs). Find the tool — start with **GitHub** — click **Add**, and sign in once when the window pops. That same Connectors list is where you see everything connected and whether it's signed in. No commands, no `/reload-plugins`.

> 🛠️ If a tool won't show or connect, make sure Claude Code is up to date (`npm i -g @anthropic-ai/claude-code@latest`) and restart.

#### What beginners get wrong

- **Connecting everything "just in case."** Every connected tool adds to what Claude has to juggle — too many and it gets worse at picking the right one. Install 3–5, no more.
- **Not knowing what they've got.** Check what's connected any time. If you can't list it, you don't really have it.
- **Skipping the sign-in.** Many tools pop a one-time login. Do it once; you're set.
**Prompts**

> Walk me through connecting the GitHub Connector, one click at a time, in plain English. Confirm it shows connected.

> Tell me in plain words exactly which tools Claude can currently reach, and whether each one is working.

## ⌨️ Terminal - The Beginner MCP Pack — What To Turn

> **You'll walk away with:** a short, deliberate starter pack connected — not a bloated mess.

Here's the secret most people miss: the official marketplace (`claude-plugins-official`) already bundles pre-configured MCP connections as plugins. You don't hand-type server addresses — you install the plugin with the explicit suffix, sign in once, done.

#### The beginner pack (turn these on, in this order)

- **GitHub** — a safe home for everything you build; lets Claude save and update your projects. Install first, always.
- **Figma** — if you design anywhere, Claude can read your designs and match them.
- **Notion** — if you live in Notion, Claude can read and write your pages.
- **Supabase** — only once you're building something with a database (later phases).
Three to four is plenty.

#### Turn them on (in the terminal)

Install each plugin explicitly — e.g. `/plugin install github@claude-plugins-official` — then run `/reload-plugins`. Run `/mcp` any time to see exactly what's connected and whether it's working, and to do the one-time sign-in each tool pops. Do it once; you're set.

> 🛠️ If Discover is empty, shows only a `local` entry, or an install says "not found": `/plugin marketplace update claude-plugins-official`. If `/plugin` is an unknown command, update Claude Code (`npm i -g @anthropic-ai/claude-code@latest`) and restart.

#### What beginners get wrong

- **Connecting everything "just in case."** Every connected tool adds to what Claude has to juggle — too many and it gets worse at picking the right one. Install 3–5, no more.
- **Not knowing what they've got.** Check what's connected any time. If you can't list it, you don't really have it.
- **Skipping the sign-in.** Many tools pop a one-time login. Do it once; you're set.
**Prompts**

> Install the GitHub integration plugin from the official marketplace, run /reload-plugins, then walk me through signing in via /mcp one click at a time, in plain English. Confirm it shows connected.

> Run /mcp and tell me in plain words exactly which tools Claude can currently reach, and whether each one is working.

## ⚡ The Full Move: A Skill + An MCP On A Real Build

`[image: course-skill-mcp-full-move.png]`

> **You'll walk away with:** one tangibly better result, done by Claude using tools — the feeling of doing vs. describing.

Time to feel it. Go back to the website or landing page you built in Phase 3 or 4 — your real one. We're going to make it visibly better and get it safely stored, using a Skill and an MCP together in one flow.

The end-to-end you're about to run:- A **design Skill** does a real polish pass — better type scale, spacing, one cohesive palette — using a proven method, not vibes.- The **GitHub MCP** then takes that improved project and saves it to a real repo you own, so it's backed up and shareable.

That's the whole builder loop levelled up: a specialist did the work, a real tool stored the result, and you just directed. You did neither by hand.

#### What to watch for

- Ask for a **before/after** so you can actually see the Skill earned its keep.
- If GitHub asks you to sign in, that's the one-time login — one click, you're through.
- Notice how little you typed for how much happened. That ratio is the entire point of this phase.
> 🖥️ **If you're using the Claude desktop app:** Add the design Skill from **+** → **Skills**, and connect GitHub from **+** → **Connectors** (Connectors = MCPs), signing in once. With both on, run the two prompts below — no commands needed.

> ⌨️ **If you're using CLI (terminal):** Install the design Skill with the explicit marketplace suffix — `/plugin install frontend-design@claude-plugins-official` — and run `/reload-plugins`. Install GitHub the same way (`/plugin install github@claude-plugins-official`, then `/reload-plugins`), connect it with `/mcp` (sign in once), then run the two prompts below.

**Prompts**

> Use the design skill to make my existing site look premium: tighter type hierarchy, more whitespace, one cohesive 5-colour palette. Show me a clear before/after.

> Now use the GitHub MCP to create a new private repo for this project, commit everything, and push it. Give me the repo link and confirm it's saved.

## 🎯 STAGE 5 — Homework

`[image: course-skills-homework.png]`

Don't move on until you've actually plugged things in — reading about tools isn't using tools.

> 🖥️ **If you're using the Claude desktop app:** Add **one** real Skill from **+** → **Skills**, then connect **GitHub** from **+** → **Connectors** (Connectors = MCPs) and sign in once. Open the Connectors list and read out loud what Claude can now reach.

> ⌨️ **If you're using CLI (terminal):** Install **one** real Skill and run `/reload-plugins`. Connect the **GitHub MCP** and sign in via `/mcp`. Run `/mcp` and read out loud what Claude can now reach.- Use the Skill + GitHub MCP on a **real Phase 3/4 build** (polish it, push it).- Write down **one thing Claude just did that you couldn't do before** this phase.

> **✅ Done when:** `/mcp` shows GitHub connected and one of your builds is improved by a Skill and pushed to a real repo.

## ✅ STAGE 5 — Summary

`[image: course-skills-summary.png]`

You just crossed the line most people never cross. Claude isn't only smart now — it's **equipped**. You learned what a Skill is (a bottled specialist you switch on), how to find and install one, what MCP really is in plain English (a connection to your real tools), the small starter pack to turn on first, and the trap of over-installing. Then you ran the full move: a Skill + an MCP doing real work while you directed.

From here you compose capability instead of grinding it out by hand. That's the difference between a hobbyist and an operator.

**Your progress:**- ✅ STAGE 1 — Start Here- ✅ STAGE 2 — Memory- ✅ STAGE 3 — Your First Website- ✅ STAGE 4 — Landing Pages- ✅ STAGE 5 — Skills & MCP- ⬜ STAGE 6 — Video & Content- ⬜ STAGE 7 — Agents- ⬜ STAGE 8 — Get Paid- ⬜ STAGE 9 — Scale & Automate

## ✍️  STAGE 5 — Your Mission

`[image: course-skills-mission.png]`

Post in the community titled **"Phase 5 Mission"**: name **one Skill or MCP you turned on** and the one thing it let Claude do that you couldn't do before. One screenshot of the result beats a paragraph. Tag **Duncan** if you want a recommendation for the next Skill to add for your kind of work.

## 🤝 Get Involved

There's a running **community stack thread** where members share their favourite Skill + MCP combos — it's pure gold and saves you weeks of trial and error. Drop yours in, then go find one person in Phase 1–4 still copy-pasting by hand and show them their first MCP. Teaching the plug-in move is how it sticks for you too.

## 🥇 Skill #1 — The Frontend Design Skill (your tast

`[image: course-skill-1-frontend-design.png]`

> **You'll walk away with:** the single Skill that makes anything you build look like a real product instead of a hackathon demo — installed, switched on, and proving itself on your existing site within 10 minutes.

If you only ever install one Skill in your life, this is it. Most beginner builds in Phases 3 and 4 work fine — they just don't look finished. Generic font, ten random shades of grey, buttons that float in the middle of nothing, three competing accent colours. Not because Claude can't design — because nobody briefed it on how. A **frontend design Skill** is that brief, bottled. It teaches Claude the rules a senior product designer would apply on a real client project: a single cohesive palette, a real type scale, deliberate whitespace, hierarchy that actually leads the eye somewhere, and — the part most people skip — restraint. The output isn't louder. It's quieter. Calmer. More expensive-looking. Same site, ten minutes later, suddenly looks like something you'd be proud to put on a business card.

#### What it actually does, concretely

When you invoke it on an existing page, it does roughly this in one pass:- Audits your current layout against real design rules (contrast ratios, spacing rhythm, type ramp, alignment).- Picks **one** primary colour, **one** accent, and the neutrals to sit around them — no more rainbow.- Sets a proper type scale (usually 4–6 sizes max) and locks line-height so paragraphs breathe.- Tightens spacing into a system — typically 4px or 8px increments — so nothing looks "almost aligned."- Replaces filler illustrations and stock-looking blocks with components that feel intentional.- Hands you back a working before/after on the same content, so the upgrade is undeniable.

#### Install it — the exact steps

> 🖥️ **If you're using the Claude desktop app:** the desktop app has no browsable third-party skill marketplace — installing `frontend-design` is a **Claude Code** move. Use the Code tab and `/plugin` (below). (Anthropic's built-in skills are toggled separately under **Customize → Skills**.)

> ⌨️ **If you're using CLI (terminal):**• In Claude Code, type `/plugin` and press Enter.• Tab to **Discover** and find `frontend-design` (it's in the official `claude-plugins-official` marketplace, auto-present).• Read the one-line description before installing — make sure it's the design/UI Skill, not a generic "make it pretty" wrapper.• Install it explicitly: `/plugin install frontend-design@claude-plugins-official` (or hit Enter on it and pick **User scope** so it works in every project, not just this one).• Run `/reload-plugins` to switch it on for the current session. That's the step beginners forget — and then think the install failed.• If Discover is empty or the install says "not found," run `/plugin marketplace update claude-plugins-official`; if `/plugin` is unknown, update Claude Code (`npm i -g @anthropic-ai/claude-code@latest`) and restart.

#### How to actually invoke it

Once installed, you can either name it directly (`use the frontend-design skill to…`) or just describe the job and Claude will pick it up. The cleanest first prompt:`Use the frontend design skill to do a full visual pass on my landing page. Pick ONE primary colour, ONE accent, set a real type scale, tighten spacing to an 8px grid, and rebuild any section that looks generic. Show me a clear before/after.`

#### How to know it's working

Three tells:- Claude **announces** which Skill it's using ("Loading frontend-design skill…") before it touches code. If you don't see that, it didn't pick it up — re-run `/reload-plugins`.- The first thing it does is **audit**, not edit. A real design Skill diagnoses before it prescribes. If it jumps straight to "I'll change the button to blue," it's vibing, not Skilling.- The output uses **fewer** colours and fonts than the original, not more. Restraint is the signature. Sites that look more expensive almost always look simpler.

#### What beginners get wrong

- **Asking for "modern and clean and bold and minimal and futuristic."** That's six contradictions in one breath. Pick a feeling and commit. The Skill follows your lead — vague brief in, vague taste out.
- **Running it once and stopping.** A design pass is iterative. After the first sweep, push back: "tighten the hero further," "the testimonials section still feels heavy." That second round is where it goes from "better" to "Wow."
- **Mixing the Skill with hand-edits in the same minute.** You edit a button, the Skill edits the same button, now you both have stale state. Let the Skill finish a pass, then you tweak.
- **Forgetting to ship the before/after.** The proof is the comparison. Always ask for it — both for your own confidence and for the social post you're about to make.
**Prompts**

> Open the plugin marketplace, find a frontend design / UI design skill, read me its description in one sentence, install it at User scope, then run /reload-plugins and confirm it's active.

> Use the frontend design skill to do a full visual pass on my landing page: ONE primary colour, ONE accent, real type scale, 8px spacing grid, no rainbow palette. Show me before/after.

## 🥈 Skill #2 — The Skill Creator (build your own, o

`[image: course-skill-2-skill-creator.png]`

> **You'll walk away with:** the meta-Skill that turns your repeated workflow into a permanent one-command move — so the second time you do anything, you never type the long brief again.

Here's the thing nobody tells beginners about Skills: the most valuable Skill you'll ever own isn't one you install — it's one you make. Every week you find yourself typing the same long brief over and over. "Write me a launch post in my voice, hook first, three bullets, soft CTA at the end, no emoji-spam, max 150 words." That brief is a Skill waiting to be born. The **Skill Creator** is the official, Anthropic-style tool that bottles your own working method into a reusable command — so the second time you do that job, you just type `/yourskill` and it runs. Once you grasp this, Skills stop being something you download and start being something you manufacture. Your library becomes uniquely yours, shaped to the work you actually do, and the leverage compounds week after week.

#### What it actually does, concretely

You point the Skill Creator at a workflow — either by describing it, or by showing it three or four chats where you already did the job by hand. It then:- Extracts the **pattern** — the steps you always take, the constraints you always apply, the format you always want back.- Writes the Skill's instruction file in the exact structure Claude expects (a `SKILL.md` with a name, a description, a trigger condition, and the procedure).- Names the Skill, tags it with the situations that should trigger it, and slots it into your local library.- Optionally bundles helper files (templates, example outputs, reference docs) right alongside the instructions, so future runs have everything in arm's reach.- Hands you back the trigger command and an example invocation, so you know exactly how to fire it next time.

#### Install it — the exact steps

> 🖥️ **If you're using the Claude desktop app:** the desktop app has no browsable third-party skill marketplace — installing the Skill Creator is a **Claude Code** move. Use the Code tab and `/plugin` (below). (Anthropic's built-in skills are toggled separately under **Customize → Skills**.)

> ⌨️ **If you're using CLI (terminal):**• Type `/plugin` and search **"skill creator"** in **Discover**.• It's in the official `claude-plugins-official` marketplace (auto-present) — pick that one, not a community fork, on your first go.• Install it explicitly: `/plugin install skill-creator@claude-plugins-official` (or hit Enter and pick **User scope** — you want this available everywhere; Skills are personal infrastructure).• Run `/reload-plugins`.• If your Claude Code build has the slash form, you can also just type `/skill-creator` directly — same Skill, faster entry.• If Discover is empty or the install says "not found," run `/plugin marketplace update claude-plugins-official`; if `/plugin` is unknown, update Claude Code (`npm i -g @anthropic-ai/claude-code@latest`) and restart.

#### How to actually invoke it

The two ways to brief it well:- **By description:** `Use the skill creator to bottle this workflow: when I say "draft a launch post," I want a hook-first, 3-bullet, soft-CTA, no-emoji-spam, max-150-word post in my voice. Trigger on the phrases "launch post" or "drop a launch post." Name it launch-post.`- **By example:** paste 3–4 finished outputs you're proud of and say `Build a Skill from these examples. Reverse-engineer the structure, voice, length, and CTA pattern. Name it and write the SKILL.md file.`

#### How to know it's working

Three tells:- It asks you **clarifying questions** before writing anything — name, trigger phrase, edge cases, what not to do. A Skill Creator that doesn't ask is guessing.- It writes a real file in your project's skills folder (or your user-scope skills folder) — you can open the `SKILL.md` and read the brief in plain English. If there's no file, no Skill was made.- Right after creation, when you say the trigger phrase in a fresh chat, Claude announces "loading [skill name]…" and follows the recipe. That handoff is the proof.

#### What beginners get wrong

- **Building Skills too early.** If you've only done the workflow once, you don't know the pattern yet — you're guessing at your own habits. Do the job by hand three or four times first, then bottle it. Cheap rule: the third time you copy-paste the same brief, that's the moment.
- **Naming them lazily.** `my-skill`, `thing`, `test` — three months later you have eight Skills and no idea what any of them do. Name them after the job, not the version. `launch-post`, `weekly-review`, `client-onboarding-email`.
- **Stuffing five jobs into one Skill.** One Skill = one job. If your Skill is doing onboarding and invoicing and follow-ups, split it into three. Single-purpose Skills compose; multi-purpose Skills rot.
- **Skipping the trigger phrase.** Without a clear trigger ("when I say X, run this Skill"), Claude won't reliably pick it up. Give it a phrase you'd naturally say anyway.
**Prompts**

> Use the skill creator to bottle this workflow: when I say 'draft a launch post,' produce a hook-first, 3-bullet, soft-CTA, no-emoji-spam, max-150-word post in my voice. Name it launch-post. Ask me clarifying questions before you write the SKILL.md.

> Here are 4 finished examples of my weekly review posts. Build a Skill from these — reverse-engineer the structure, length, voice, and CTA pattern. Name it weekly-review and write the SKILL.md file. Then show me where it lives.

## 🥉 Skill #3 — The Web Research Skill (a real analy

`[image: course-skill-3-deep-research.png]`

> **You'll walk away with:** a Skill that turns vague 'look this up for me' moments into structured, sourced, decision-ready briefs — so you stop opening 14 browser tabs and start receiving research the way a partner at a consulting firm would receive it.

Most beginners use plain Claude for research and get a confident-sounding paragraph with no sources, no structure, and no way to tell what's real. A proper **web research Skill** (sometimes labelled "deep research," "research assistant," or "market research") gives Claude the spine of a junior analyst: a search plan, multiple queries, source ranking, cross-checking, citations, and a final brief in a format you can actually act on. This is the Skill that turns "Claude, what should I charge for my offer?" from a guessing game into a five-page memo with comparable pricing from real competitors, screenshots of their pages, ranges by package tier, and a recommended position. Same model, same minute — completely different output, because the Skill knows how a real analyst does research and runs that recipe instead of vibing.

#### What it actually does, concretely

When you fire it, the Skill walks Claude through a stepped process you'd recognise from any decent research firm:- **Plan first** — restates your question, drafts 5–10 sub-questions, picks the search angles before searching.- **Search wide** — fires multiple queries across multiple framings, not one lazy search.- **Rank sources** — weights primary sources (official sites, filings, founders' own posts) above secondhand summaries.- **Cross-check** — when two sources disagree, it flags it instead of picking the louder one.- **Cite everything** — every claim ends with a link. You can verify any line in one click.- **Synthesise** — gives you a one-page executive summary up top, then the detailed findings underneath, then an appendix of raw sources. Briefcase-ready.

#### Install it — the exact steps

The exact skill: `deep-research` in the **everything-claude-code** marketplace. Verified, free, has the source-ranking + citation step built into its method (which is what separates a real research Skill from one that just "browses").

> 🖥️ **If you're using the Claude desktop app:** the desktop app has no browsable third-party skill marketplace — installing `deep-research` is a **Claude Code** move. Use the Code tab and `/plugin` (below).

> ⌨️ **If you're using CLI (terminal):**> • `deep-research` lives in the community **everything-claude-code** marketplace, so add that marketplace first: `/plugin marketplace add <the everything-claude-code repo>`.> • Type `/plugin`, search **"deep-research"** in **Discover**, and install it explicitly: `/plugin install deep-research@everything-claude-code` (or hit Enter and pick **User scope**).> • Run `/reload-plugins`.- If your Claude Code session also has the **web search** connector or an **Exa / search MCP** enabled (Phase 5 MCP section coming up), this Skill gets dramatically better because it has real search to lean on rather than a frozen model. Pair them whenever possible.

#### How to actually invoke it

Cleanest first prompt:`Use the research skill to give me a sourced brief on: pricing for 1:1 coaching offers in the $2k–$10k range, in the productivity/founder niche, sold via short-form social. I want a one-page exec summary, then competitor table with 5–8 examples and links, then a recommended price band for me with reasoning.`Notice the shape: question + scope + format. That's the brief the Skill is built to receive.

#### How to know it's working

Three tells:- Claude **shows the plan first** — sub-questions, search angles, what it's about to do — and asks if you want to narrow before it burns time.- Findings come back with **inline citations** (real, clickable links — not "[1]" with no link). If there are no links, it didn't research; it riffed.- It **flags uncertainty** instead of hiding it. "Two sources conflict here — A says $X, B says $Y; here's why I'd weight A." That hedge is the analyst signature.

#### What beginners get wrong

- **Asking infinitely broad questions.** "Research the coaching market" gets you Wikipedia. "Research pricing for 1:1 coaching in the productivity niche, $2k–$10k tier, sold via LinkedIn" gets you a memo. Tight scope > big scope.
- **Not specifying the format you want back.** If you don't say "exec summary up top, competitor table, recommendation at the bottom," you'll get a wall of prose. Format is free leverage on every research run.
- **Running it without a search MCP underneath.** The Skill is the method; an MCP gives it the eyes. Together they're powerful. Apart, the Skill is just structure with no fresh data.
- **Not auditing one citation before trusting the rest.** Click one link from every research output, at least at first, to calibrate. After a few audits you'll know which Skill outputs you can trust at a glance.
**Prompts**

> Open the marketplace, find a deep research / market research skill that explicitly cites sources and ranks them, read me the description, install at User scope, and run /reload-plugins.

> Use the research skill: sourced brief on pricing for 1:1 coaching offers $2k–$10k in the productivity/founder niche sold via short-form social. Format: one-page exec summary, competitor table with 5–8 examples + links, recommended price band with reasoning. Show me the plan before searching.

## 🔌 MCP #1 — GitHub (your projects, backed up and s

`[image: course-mcp-1-github.png]`

> **You'll walk away with:** Claude saving, updating, and shipping your real projects to real repos — so nothing you build ever lives only on your laptop again, and one prompt can publish a private repo in under a minute.

This is the first MCP you install. Not Figma. Not Notion. Not the shiny one your friend recommended. **GitHub.** Reason: every other thing you build in this course needs somewhere to live — backed up, versioned, shareable, recoverable when your laptop dies (and one day it will). Without a real repo, every project is a single accident away from gone. With the GitHub MCP wired in, Claude becomes the thing that commits and pushes for you — you describe the intent ("save this project, name the repo, push it"), it runs the git commands, creates the repo on [github.com](http://github.com), and hands you back the link. The new capability isn't "git" — beginners can already `git push` with effort. The new capability is **never having to remember a git command again**, and never losing work.

#### What it unlocks

Concretely, once it's wired:- "Create a new private repo for this project and push everything" — runs in 20 seconds, no terminal gymnastics.- "Update the repo with what I changed this morning" — Claude diffs, writes the commit message, pushes.- "Open a PR from this branch with a clean description of what changed" — full PR workflow, in English.- "Show me what changed in the last three commits" — Claude reads the repo and explains it like a teammate.- "Make this repo public when I'm ready to share it" — one prompt, one click.The shift: GitHub stops being a tool you use and starts being a place your work lives that Claude keeps in sync for you.

#### Install — the exact steps

> 🖥️ **If you're using the Claude desktop app:** the desktop app has no browsable third-party MCP marketplace — wiring up the GitHub MCP is a **Claude Code** move. Use the Code tab and `/plugin` (below), then sign in via `/mcp`.

> ⌨️ **If you're using CLI (terminal):**• Type `/plugin` and search **"GitHub"** in **Discover**.• Pick the **official** GitHub plugin — it's in the `claude-plugins-official` marketplace (auto-present); community forks come later.• Install it explicitly: `/plugin install github@claude-plugins-official` (or hit Enter and pick **User scope**), then run `/reload-plugins`.• If Discover is empty or the install says "not found," run `/plugin marketplace update claude-plugins-official`; if `/plugin` is unknown, update Claude Code (`npm i -g @anthropic-ai/claude-code@latest`) and restart.• Now type `/mcp` — you'll see GitHub listed but probably marked **disconnected** or **sign in required**.• Click into it; a GitHub OAuth window opens. **Sign in with the GitHub account you actually want your work in** — your real account, not a throwaway. (This is the #1 mistake — people sign in with a test account, then can't find their repos.)• Approve the requested scopes. For a beginner, scope it to **repo (read/write) and pull requests**. Skip "delete repos," "admin," "org-wide access" — you don't need those yet and you don't want Claude having them.• Back in Claude, run `/mcp` again — it should now show **connected**. That's the green light.

#### The first prompt that proves it's wired in

Don't test with anything important. Test with a throwaway:`Use the GitHub MCP to create a new PRIVATE repo called ccc-test-repo on my account, with a single README that says "wired in." Push it. Send me the repo link.`If you get a real [github.com](http://github.com) link back and you can open it in your browser — you're wired. If it errors, 90% of the time it's the sign-in scope: re-run `/mcp`, sign in again, approve repo write.

#### What it needs (permissions, in plain English)

- **Repo: read + write.** So it can create repos and push.
- **Pull requests: write.** So it can open and update PRs.
- **(Optional) Workflow / actions: read.** So it can read CI status and tell you why a build failed.
- You do **not** need: delete, admin, org-wide access, security alerts. Beginners should keep the smallest scope that works.

#### What beginners get wrong (and the "don't yet" caveats)

- **Signing in with the wrong account.** Your test repo lands in some account you forgot you had. Always check `/mcp` shows the right username before pushing.
- **Pushing secrets.** If your project has API keys in a `.env` file, double-check there's a `.gitignore` that excludes it before the first push. Ask Claude: "Before you push, confirm no secret keys are in any tracked file." This one habit saves you a leaked-key panic later.
- **Going straight to public repos.** Default to **private** until you've shipped something polished. You can always flip a repo public in one click; you cannot un-share a public repo that already got indexed.
- **"Don't install this yet" warning:** skip the org-admin / enterprise GitHub plugin variants until you actually work inside a company org with permissions to manage. They ask for far more scope than a solo builder needs.
**Prompts**

> Install the official GitHub integration plugin from the marketplace, run /reload-plugins, then walk me through /mcp sign-in one click at a time. Use repo + PR scope only. Confirm /mcp shows it connected with my correct username.

> Use the GitHub MCP to create a new PRIVATE repo called ccc-test-repo with a README that says 'wired in'. Before you push, confirm no secret keys or .env contents are in any tracked file. Give me the repo link.

## 🔌 MCP #2 — Filesystem (Claude reading and writing

`[image: course-mcp-2-filesystem.png]`

> **You'll walk away with:** Claude reading, organising, and editing the real files on your computer — so you stop copy-pasting documents into a chat window and start handing it whole folders the way you'd hand them to an assistant.

The second MCP is the one that closes the biggest day-to-day annoyance: **the wall between Claude and your actual files.** Without it, every time you want Claude to work with a document, a CSV, a folder of notes, a transcript, a screenshot — you copy-paste, drag, or upload, one at a time. With a **filesystem MCP** wired in (Anthropic ships one, and there's a well-maintained official MCP server for filesystem access), you point Claude at a folder once and say "this is your workspace." From that moment on, "summarise everything in /Documents/clients/Acme" is a one-liner. "Rename these 40 screenshots by their content" is a one-liner. "Read all 12 transcripts in this folder and pull the recurring themes" is a one-liner. It's the move that makes Claude feel less like a chat window and more like an operating system layer.

#### What it unlocks

- **Bulk reading.** "Read every `.md` in /Notes from this month and summarise the recurring questions" — done in one pass, no uploads.
- **Bulk editing.** "Rename every file in this folder from `IMG_XXXX` to a descriptive name based on its content."
- **Cross-file synthesis.** "Compare the meeting transcripts in /Sales-Calls/Q1 and tell me which objections keep coming up."
- **Persistent project context.** "This folder is my business — anytime I ask about my offer, my voice, or my clients, read from here first."
- **Working with code you didn't write.** "Read this entire repo I just cloned and explain the architecture in plain English." Massive Phase 6+ unlock.

#### Install — the exact steps

> 🖥️ **If you're using the Claude desktop app:** the desktop app has no browsable third-party MCP marketplace — wiring up the filesystem MCP is a **Claude Code** move. Use the Code tab and `/plugin` (below), then scope the folders via `/mcp`.

> ⌨️ **If you're using CLI (terminal):**> • Type `/plugin` and search **"filesystem"** in **Discover**.> • Pick the **official filesystem MCP** in `claude-plugins-official` (auto-present). There are community variants; start with the official.> • Install it explicitly: `/plugin install filesystem@claude-plugins-official` (or hit Enter and pick **User scope**), run `/reload-plugins`.> • If Discover is empty or the install says "not found," run `/plugin marketplace update claude-plugins-official`; if `/plugin` is unknown, update Claude Code (`npm i -g @anthropic-ai/claude-code@latest`) and restart.> • Now the important part: **scope the folders it can see.** When you run `/mcp` and click into the filesystem server, you'll be prompted for which directories to expose. **Do not give it your whole home directory.** Pick one or two specific folders:- A "Claude" workspace folder you create on purpose (e.g. `~/Claude-Workspace/`).- Your active project folder for whatever you're currently building.- Save the config. Run `/mcp` again — filesystem should show **connected** with the scoped paths listed under it.- Some installs require a Claude restart after adding folder paths. If a prompt fails, restart Claude Code and re-check `/mcp` before debugging anything else.

#### The first prompt that proves it's wired in

`Use the filesystem MCP to list every file in my Claude-Workspace folder. Then read the README if there is one and summarise it in three bullets. If there's no README, create one called README.md that says "filesystem MCP wired in — [today's date]" and save it.`If you get back a real list, or a new README that actually appears in Finder/Explorer — you're wired. If it returns "no access" or "path not allowed," the folder isn't in the allowed list. Re-run the `/mcp` setup and add the path explicitly.

#### What it needs (permissions, in plain English)

- **Read + write access to the specific folders you allow.** Nothing else. Files outside those paths are invisible to it — by design.
- Most installs let you mark certain folders **read-only** if you want extra safety (e.g. expose your /Documents but as read-only so Claude can summarise but never overwrite).
- On macOS, the OS may pop a one-time "allow this app to access this folder" dialog — say yes once, don't see it again.

#### What beginners get wrong (and the "don't yet" caveats)

- **Exposing your entire home directory.** Worst install mistake. Now Claude can see your tax returns, your saved passwords, every cached file on your machine. Always scope tight. Two or three folders, deliberately chosen, named on purpose.
- **Forgetting it's two-way.** Filesystem MCPs usually have **write access** — meaning Claude can delete, rename, overwrite. Treat it like giving a contractor a key to the office: you wouldn't hand over the whole building. Same here.
- **Not having a dedicated workspace folder.** Make one called `Claude-Workspace` (or whatever) and route Claude's work through there. Keeps experiments and real projects from bleeding into each other.
- **"Don't install this yet" warning:** skip filesystem MCPs that ask for **root** or **system-level** access on day one. Standard user-scope folders is everything a beginner needs. Anything asking for more, postpone until you genuinely know why.
**Prompts**

> Install the official filesystem MCP from the marketplace, run /reload-plugins, then walk me through scoping it ONLY to my ~/Claude-Workspace folder via /mcp — no broader access. Confirm /mcp shows it connected with that single path listed.

> Use the filesystem MCP to list every file in my Claude-Workspace folder, read any README if it exists, and summarise it in three bullets. If no README, create one that says 'filesystem MCP wired in' with today's date.

## 🔌 MCP #3 — Web Fetch / Search (Claude with live e

`[image: course-mcp-3-web-fetch.png]`

> **You'll walk away with:** Claude reading live web pages and running real searches on demand — so it stops being a frozen-in-time know-it-all and starts being a teammate who can actually look something up before answering.

The third MCP closes the last beginner ceiling: **Claude's knowledge cutoff.** Out of the box, Claude only knows what it was trained on. Ask about a competitor who launched last month, a new pricing page, today's tweet from a founder you follow — frozen-eyes. A **web fetch / web search MCP** (Anthropic ships one, and tools like Exa, Brave, Firecrawl, and others publish their own) gives Claude live access: it can pull a specific URL and read it, run a real search and return ranked results, or scrape a structured page and hand you back JSON. Pair this with the **research Skill** from earlier in this phase and you've built yourself a real analyst on call — the Skill is the method, the MCP is the eyes. Most "Claude got it wrong" moments in research collapse the moment you wire this in.

#### What it unlocks

- **Fresh data.** "Pull the current pricing from competitor.com/pricing and put it in a table next to mine." Real numbers, today.
- **Verifiable claims.** "Before you tell me what X said about Y, fetch the original source and quote the exact line." End of hallucination on factual claims.
- **Live monitoring.** "Once a day, check this URL and tell me if the price changes." (Pairs with scheduled agents in Phase 7.)
- **Real research.** Every "deep research" Skill becomes 5× better when it can actually hit the web instead of relying on training data.
- **Inbox-style scanning.** "Fetch these 6 URLs, summarise each in one line, flag the two most relevant to my offer."

#### Install — the exact steps

> 🖥️ **If you're using the Claude desktop app:** the desktop app has no browsable third-party MCP marketplace — wiring up a web fetch / search MCP is a **Claude Code** move. Use the Code tab and `/plugin` (below), then paste any API key via `/mcp`.

> ⌨️ **If you're using CLI (terminal):**• Type `/plugin` and search **"web fetch,"** **"web search,"** **"exa,"** or **"firecrawl"** in **Discover**.• For an official option, install from `claude-plugins-official` with the explicit suffix (e.g. `/plugin install <plugin>@claude-plugins-official`). **Exa**, **Brave**, and **Firecrawl** are **community** MCPs — add their marketplace first (`/plugin marketplace add <that plugin's repo>`), then install with the matching `@<that-marketplace>` suffix.• Pick **User scope**, run `/reload-plugins`.• If the MCP requires an API key (Exa, Firecrawl, etc.), it'll prompt you. Sign up on the provider's site, copy the key, paste it into the `/mcp` config for that server. Most have generous free tiers — you don't need to pay anything on day one.• Run `/mcp` — the server should show **connected**.

#### The first prompt that proves it's wired in

`Use the web fetch MCP to pull https://www.anthropic.com and tell me in one sentence what the homepage's main headline currently says. Quote it exactly. Don't summarise from memory — actually fetch it.`If it returns a quote that matches what's actually on the page right now — you're wired. If it gives a generic "Anthropic is an AI safety company…" type answer with no fresh quote, it's running from memory. Re-check `/mcp` and confirm the server's connected; sometimes the issue is the API key didn't save.

#### What it needs (permissions, in plain English)

- **Outbound network access** to fetch arbitrary URLs. (This is mostly automatic — modern OSes don't block it for installed MCP servers.)
- **An API key** for paid providers like Exa or Firecrawl, scoped to your account. Treat the key like a password — never commit it to a public repo. (See: the GitHub MCP secret-warning above. Same rule.)
- No filesystem access. No GitHub access. Web-only — by design. That tight scope is part of why this is a safe, easy day-one install.

#### What beginners get wrong (and the "don't yet" caveats)

- **Trusting fetches blindly.** Just because Claude fetched a page doesn't mean every claim it makes about the page is correct. Spot-check the quote against the URL on your first few runs — calibration.
- **Burning the free tier with one massive search.** Some search MCPs charge per query. Be specific: "search these 3 queries" beats "research this topic broadly" when you're testing.
- **Installing five web MCPs at once.** Pick one. Get it working. Live with it for two weeks. Then consider a second if you hit a real limit. The "shop until you find the right MCP" loop is the #1 way beginners waste a Saturday.
- **"Don't install this yet" warning:** skip **headless-browser / full-automation MCPs** (the ones that drive a real browser — Playwright-style) on your first day. They're powerful but they introduce a whole new category of "what is this thing doing on my machine right now" debugging. Add them in Phase 7 when you're ready for agent workflows. Web fetch is plenty for now.
**Prompts**

> Install a web fetch / web search MCP from the marketplace (Anthropic official, Exa, or Firecrawl — recommend ONE for me and tell me why). Run /reload-plugins, set up any API key it needs, then confirm /mcp shows it connected.

> Use the web fetch MCP to pull https://www.anthropic.com and quote its current homepage headline exactly. Don't answer from memory — actually fetch it. Then fetch one competitor's pricing page and give me their current price.

## 🎯 10 Proven Skills & MCPs Prompts

These are **10 proven prompts** for Skills & MCPs — inspired by the top Claude Code builders and real founder breakdowns. They're all different. Copy any one, fill in the **[BRACKETS]**, and send.

## 1. Install the Skill CreatorThe Skill Creator turns skills from a black box into measurable software — it A/B tests with-skill vs without-skill so you actually know a skill helps.

> Install the official Skill Creator plugin for me (run /plugin, search 'skill creator', install it). Once it's in, confirm it's ready — I'm going to use it to build, benchmark, and trigger-tune all my future skills.

## 2. Create a Skill the Right WayThe clarify-one-question-at-a-time pattern extracts everything from your head before any build, producing a reliable, reusable skill.

> Use the skill-creator skill to build me a new skill called [SKILL NAME]. It should [WHAT IT DOES, INPUTS AND OUTPUTS]. First clarify your understanding by asking me questions one at a time until you're 95% confident, then discuss the data sources and tools, then build it. Save it to my global skills directory so it works across every project.

## 3. Skill-ify a Repeatable WorkflowTurns a repeated multi-sentence prompt into a one-command skill — the right mindset is 'standardize it, then skill-ify it.'

> I keep doing this same multi-step workflow by hand: [DESCRIBE THE WORKFLOW]. First repeat the whole process back to me step by step so we agree on it. Then run /skill-creator and turn that exact process into its own skill so I can trigger it with one command in the future.

## 4. Benchmark a SkillEvals turn 'use the skill more to make it better' into a measurable answer and tell you objectively when a skill should be kept, improved, or retired.

> Benchmark my [SKILL NAME] skill: run the same test task with the skill loaded and without it, and show me a side-by-side of pass rate, total time, and total tokens so I can see the actual uplift. Then tell me honestly whether this skill is worth keeping, improving, or retiring.

## 5. Install an MCP Server SecurelyKeeps API keys out of conversation history and public repos; the .env pattern is the standard secure MCP setup.

> I want to connect to the [SERVICE] MCP server. Read its documentation here: [DOCS URL]. Install everything needed and create the .mcp.json config yourself. Do not put my API key in our chat — create a .env file and tell me exactly where to paste the key. When done, tell me to reload the window so you can use it.

## 6. Audit and Trim MCP ToolsThree MCP servers can eat ~66% of the context window before any work begins; trimming unused tools restores the budget and fights context rot.

> Run /context and /mcp and show me exactly how many tokens each MCP server and its tools are costing me before I've even started working. Then disconnect any MCP servers I'm not using this session, and help me get my total enabled tool count under 50.

## 7. Prefer a CLI Over an MCPCLIs are purpose-built for terminal agents and carry no config/overhead bloat — the Playwright CLI did the same job as its MCP for ~90k fewer tokens.

> I need [BROWSER AUTOMATION / WEB SCRAPING / GOOGLE WORKSPACE ACCESS]. If a CLI tool exists for this, install the CLI instead of the MCP server — CLIs live in the terminal like you do and use far fewer tokens. Install the CLI and its matching skill together so you know how to drive it.

## 8. Adversarial Code Review With CodexAn LLM flatters its own code; a different model doing adversarial review catches critical bugs (soft-locks, save-rollback data loss) the author misses.

> Install the Codex plugin for me and run codex setup. Then run an adversarial review on everything you've just built — pressure-test it across the 7 attack surfaces (auth, data loss, rollbacks, race conditions, degraded dependencies, version skew, observability gaps) and return severity-ranked findings. After, I'll have you implement the fixes.

## 9. Use Context7 for Current DocsModels are trained on stale docs; Context7 keeps integrations current and prevents debugging loops caused by deprecated APIs.

> Install the Context7 MCP server for me. From now on, whenever you integrate or recommend any library or API, use Context7 first so you pull the latest version-specific documentation and live code examples — I don't want you suggesting deprecated or renamed APIs from stale training data.

## 10. Reverse-Engineer a Site Into a SkillTurns any admired website into a reusable, structured design system — far better than a lossy 60-70% HTML copy.

> I want to turn a website I love into a reusable design skill. Point at [LIVE SITE URL], capture its layout, colors, fonts, spacing, and hover interactions, and build that into a skill. Then I'll be able to say 'build me a [TYPE OF SITE] in that style' and get a near one-shot starting point.

📎 **Download:** the full Skills & MCPs Prompt Pack PDF is attached to this lesson — all 10 prompts, copy-paste ready, in one file.

## 🚥 When An MCP Shows Red (The 'It Failed' Fix)

> **You'll walk away with:** a calm, 4-check routine for the moment an MCP shows red or 'failed to connect' — so the exact spot where casual users quit becomes a 60-second fix for you.

This is the line where casual users and serious builders split. You install an MCP, run **/mcp**, and instead of green it shows **red / failed**. The casual user assumes they broke something and quits. The serious builder knows: **red almost always means one of four boring, fixable things.** Here's the routine.

#### First: read what it's actually telling you

Run **/mcp** — it lists every server and its status. A red one usually shows an error line. Don't skim past it; that line is the answer 80% of the time. If you're not sure what it means, paste it straight to Claude and ask "what's this MCP error telling me and how do I fix it?"

#### The 4 checks (in order — stop when it goes green)

**1. Missing or wrong API key.** The #1 cause. Most MCPs need a key or token in the config. Did you paste it fully, with no extra spaces or quotes, into the right field? Re-paste it carefully.

**2. The server isn't actually installed.** Some MCPs need their package present before they'll run. The error often says "command not found" or similar — that means install the server per its docs, then retry.

**3. You didn't restart after editing the config.** MCP config is read at startup. If you added or changed a server, **fully quit and reopen Claude Code** — this alone fixes a huge share of "red" servers.

**4. A typo in the config.** One wrong character in the command, path, or a missing comma breaks the whole entry. Have Claude check your MCP config file for valid formatting.

#### The meta-move

You don't have to diagnose alone. Paste the red error into Claude and say: **"My [name] MCP is showing red with this error — walk me through fixing it one step at a time."** It can read your config, spot the problem, and fix it with you.

> Red is not "you broke it." Red is a checklist: **read the error → key → installed → restart → typo.** Work it top to bottom and it goes green. This is the exact moment most people quit — don't. It's a 60-second fix.

> **✅ Done when:** you can read an MCP's status in /mcp, and you've worked the 4-check routine (key → installed → restart → typo) on a red server until it connects.

**Prompts**

> My [name] MCP is showing red / failed in /mcp. Here's the error it shows: [paste the error]. Walk me through fixing it ONE step at a time — check the API key first, then whether the server's installed, then whether I need to restart, then my config for typos. Read my MCP config file and tell me exactly what's wrong before changing anything.
