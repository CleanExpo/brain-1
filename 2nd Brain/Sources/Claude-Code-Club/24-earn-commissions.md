---
title: "Claude Code Club — 💸 EARN COMMISSIONS"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "💸 EARN COMMISSIONS"
lessons: 22
---

# 💸 EARN COMMISSIONS

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️  Why This Is The Easiest Earn Here

You're going to build things, ship them, and post about them anyway. Every time someone sees your work and asks "how did you do that?" — that's an affiliate moment you were going to create regardless. This isn't a side hustle bolted on; it's **getting paid for the proof you're already making.** The members who earn the most here didn't "do affiliate marketing" — they built in public and shared the link that made sense.

## 🔗 Grab Your Personal Affiliate Link

> **You'll walk away with:** your link in hand and live in the right places.

Share your link and earn **20% recurring commission** on every member you bring — for as long as they stay, no caps.

Where to find it: in your **Skool account settings → Affiliates**. Grab it once, then put it where your proof already lives:- In the bio of wherever you post your builds- Pinned in your build-demo posts ("built with the thing in my bio")- In your DMs when someone asks how you made something — after you've shown them, not before

## 🗣️ How To Share It Without Being Cringe

> **You'll walk away with:** the share style that converts because it isn't a pitch.

Nobody joins from "🔥 AMAZING opportunity, link in bio 🔥." They join because they saw you build a real thing and want to do that too. So the rule is simple: **lead with the build, the link is the P.S.**

- Show the thing you made (the clip, the live link, the before/after).
- Say plainly how you made it.
- One soft line: "everything I learned to do this is in the Club — link in bio if you want in."
That's it. The proof does the selling; the link just removes the friction. Honest, specific, and it compounds — because every build you post is a standing ad you only had to make once.

## 🤝 Get Involved

Post a build with your link in the bio and drop it in the community wins thread — members swap what's converting (which clips, which captions, which hooks bring people in). The best affiliate content here is just good build content with a link attached. Tag **Duncan** if you want a teardown of how you're positioning the link.

## 🧠 `soul-md-updater` — The Skill That Edits Your C

> **You'll walk away with:** a Skill that watches how you actually use Claude, spots the rules you keep retyping, and proposes a one-line amendment to CLAUDE.md so your memory file grows itself instead of going stale.

Your CLAUDE.md is the most-read file in your repo — Claude reloads it every session. Which means a stale or thin one is the most expensive thing you own. The fix isn't to write a perfect memory file in week one. It's to grow it like a journal: every time you correct Claude twice on the same thing, that correction wants to live in CLAUDE.md forever. That's what `soul-md-updater` automates.

Jack from the Build Room calls his version `soul.md` — borrowed from the Anti-Gravity stack. We ported the pattern. The Skill watches for repeat corrections in your last few chats ("we don't use em-dashes", "always use the repository layer for DB calls", "ship UK English, not US") and proposes a single-line addition to CLAUDE.md, with a diff and a one-line reason. You approve, it writes. You decline, it forgets.

#### What lands in `.claude/skills/soul-md-updater/SKILL.md`

A 200-word body that says: read the last N user messages where the user corrected, redirected, or repeated themselves. For each correction that shows up twice or more, generate one CLAUDE.md amendment as a unified diff. Show the diff. Show the trigger ("you corrected me here and here"). Wait for "y" before writing. Never amend more than three rules per pass — a CLAUDE.md that grows by 30 lines a week is a CLAUDE.md that gets ignored.

#### Example output

```
PROPOSED CLAUDE.md UPDATE — 1 rule
+ Always run `pnpm tsc --noEmit` before declaring a TypeScript change done.
  Trigger: you reminded me to run typecheck on 2026-05-12 and 2026-05-19.
Approve? (y/n)
```

#### Install

Drop the body into `.claude/skills/soul-md-updater/SKILL.md`. Reload. Trigger phrase: "update my soul" or "scan for CLAUDE.md updates." Run it every Friday — 60 seconds, three rules richer.

**Prompts**

> Build my soul-md-updater Skill at .claude/skills/soul-md-updater/SKILL.md. The Skill reads my last 20 user messages from the current session (or a transcript I paste), spots any correction or rule I repeated twice or more, and outputs each one as a unified diff against my existing CLAUDE.md. For each proposed rule, give me the diff, a one-line reason quoting the two moments I said it, and a y/n gate before writing. Max 3 amendments per run. Return the finished SKILL.md as one block.

> Run soul-md-updater on this paste — [PASTE LAST 20 MESSAGES]. Output exactly the diffs and the y/n gate. No commentary. No 'here are the proposed updates' preamble. Just the diffs.

> Tune soul-md-updater to my repo. Read my existing CLAUDE.md and tell me the 3 sections it already covers (so the Skill never duplicates them) and the 3 gaps it should bias toward filling first. Update .claude/skills/soul-md-updater/SKILL.md with the duplicate-detection rule and the gap bias list. Return the updated SKILL.md as one block.

## 📊 `audit-deck` — Turn A Client Discovery Call Int

> **You'll walk away with:** a Skill that takes raw notes from a client discovery call and outputs a finished AI-audit slide deck — every process they run scored on Revenue / Cost / Effort / Confidence, ranked, with one recommended pilot — the exact artifact Build Room sells for $1-5k.

This is the single most monetisable Skill in the pack. The Jack-Build-Room version of an AI audit isn't a meeting; it's a deck. You sit with a founder for 45 minutes, ask about every repeating process in their week, and walk away with a 12-slide deliverable they pay you for before any build starts. `audit-deck` is that deck on autopilot — paste your notes, get the slides.

#### What the Skill does

Input: bullet-point notes from a discovery call (or a Fireflies transcript). Output: a 12-slide deck spec scored on the **RICE matrix**.- **R**evenue — what's this worth per year if we ship it- **I**ntensity / **C**ost — what's the cost of running it today (hours × $rate)- **E**ffort — how hard to build (S/M/L/XL)- **Confidence** — how sure we are the build works (1-5)

Each process gets a row. The deck ranks them by RICE score (Revenue × Confidence ÷ Effort). The winner becomes the recommended pilot — one slide, named, scoped, priced.

#### Example output (slide 7 of 12)

```
SLIDE 7 — Top 3 Opportunities
1. Lead-qual auto-reply  | R: $48k | C: $1.2k/mo | E: M | Conf: 4 | RICE: 80
2. Invoice chase loop    | R: $22k | C: $400/mo  | E: S | Conf: 5 | RICE: 110
3. Onboarding emails     | R: $14k | C: $300/mo  | E: M | Conf: 3 | RICE: 21
RECOMMENDED PILOT: Invoice chase loop. 3-week build. $3,500 fixed.
```

#### Install + chain

Drop into `.claude/skills/audit-deck/SKILL.md`. Chain with `one-pager` from the Web trio for the proposal page, and `anti-slop` for the final pass. The deck spec outputs as Markdown; pipe into Slidev, Marp, or paste into Pitch — your deck builder of choice.

#### Pricing rule

Never quote the deck. The deck is free if they hire you for the pilot. If they don't, the deck is $1,500. Build Room's standard.

**Prompts**

> Build my audit-deck Skill at .claude/skills/audit-deck/SKILL.md. Input: my pasted notes from a discovery call. Output: a 12-slide Markdown deck spec with the RICE matrix (Revenue, Cost, Effort, Confidence). Slide structure — 1 title, 2 client snapshot, 3 inventory of processes, 4-5 the RICE table, 6 scoring methodology, 7 top 3 ranked, 8 recommended pilot (named, scoped, priced), 9 timeline, 10 success metric, 11 investment + payment terms, 12 next step CTA. Voice: read CLAUDE.md and VOICE.md. Return the finished SKILL.md as one block.

> Run audit-deck on these notes — [PASTE NOTES]. Output all 12 slides in Markdown. After the deck, give me a one-line followup DM I send the client to anchor the pilot before they cool off.

> Tune audit-deck to my pricing. My fixed-fee pilots are $3,500 (S effort), $7,500 (M), $15,000 (L). My hourly is $250 if they want hourly. Update .claude/skills/audit-deck/SKILL.md so slide 11 always prices the recommended pilot in my fixed-fee tiers and never invents a number. Return the updated SKILL.md as one block.

## 📣 `channel-prompt-builder` — One Idea, Channel-Tr

> **You'll walk away with:** a Skill that builds you four sharper, channel-specific sub-prompts — each loaded with 5 real viral examples from that platform — so 'write me a LinkedIn post' stops producing the same generic AI sludge that 'write me a Twitter post' produces.

Here's the problem the rest of the content trio doesn't fix: `hook-gen` and `thread-rewrite` are platform-agnostic. The same prompt produces the same shape no matter where it ships. But LinkedIn rewards story + emotional arc + line breaks every 1-2 sentences. X rewards contrarian + brevity + no line breaks. TikTok rewards a 3-second visual hook. IG rewards a slide-1 promise. If your Skill doesn't know the channel, it averages them — and averaging is what AI slop sounds like.

`channel-prompt-builder` solves this by generating four sub-Skills the first time you run it: `post-linkedin`, `post-x`, `post-ig`, `post-tiktok`. Each loads with 5 viral examples from that channel — you paste yours in, or use the defaults. Each has its own length cap, line-break rule, hook style, and CTA pattern. After install, when you say "make this a LinkedIn post" the right specialist fires — not the generic one.

#### What the meta-Skill produces

```
.claude/skills/post-linkedin/SKILL.md  — story-led, 6-12 short paragraphs, line break every 1-2 sentences, single CTA at the bottom
.claude/skills/post-x/SKILL.md         — contrarian or stat hook, <280 chars, no line breaks, no emoji
.claude/skills/post-ig/SKILL.md        — slide-1 promise hook, 8 slides, ≤25 words/slide, save-prompt CTA
.claude/skills/post-tiktok/SKILL.md    — script + 3-sec visual hook + 3 cuts, ≤45sec, on-screen text
```

Each one reads `VOICE.md` and its own `examples.md` (the 5 viral posts in that channel's voice). The 5 examples do the heavy lifting — few-shot beats instructions every time.

#### Install

Run the prompt below once. It builds the meta-Skill, asks you for your 5 viral examples per channel (or uses defaults), and writes all four files. Total: 8 minutes.

#### The chain that wins your week

`ramble-to-doc` (Sunday) → `hook-gen` → fork into `post-linkedin`, `post-x`, `post-ig`, `post-tiktok` running in parallel → `anti-slop` last pass on each. Four channels, one rambling Sunday afternoon.

**Prompts**

> Build me a channel-prompt-builder meta-Skill at .claude/skills/channel-prompt-builder/SKILL.md. When I run it, it generates four sub-Skills — post-linkedin, post-x, post-ig, post-tiktok — each in its own folder under .claude/skills/, each with its own SKILL.md and examples.md. Ask me once for 5 viral example posts per channel (or use sensible defaults if I skip). Each sub-Skill must encode: hook style, length cap, line-break rule, CTA pattern. Each reads VOICE.md before writing. Return the meta-Skill SKILL.md as one block, then build the four sub-Skills.

> Run channel-prompt-builder on this idea — '[IDEA]'. Fire all four sub-Skills in parallel. Hand me four finished posts — LinkedIn, X, IG carousel spec, TikTok script — one block each, labelled. No preamble between.

> Tune post-linkedin to my actual audience. Read my last 30 LinkedIn posts at [path], identify the 3 hooks that earned the most comments, and replace the 5 default viral examples with my top 5. Update .claude/skills/post-linkedin/examples.md. Return the updated examples.md as one block.

## 🛂 `plan-mode-coach` + `plan-preview` — Drill The

> **You'll walk away with:** two Skills that fix the single biggest failure mode in Claude Code — running edits without a plan — by teaching your hand to hit Shift+Tab and by rendering the plan as a one-page HTML preview before any file is touched.

Anthropic's recommended Claude Code workflow is **Explore → Plan → Implement → Commit**. The single command that switches modes is **Shift+Tab**. And yet — 9 of 10 students skip it the first month. Why? Because Plan Mode feels like overhead until you've shipped a 4-file change that broke prod, and by then it's late. These two Skills compress the lesson.

#### Skill A — `plan-mode-coach`

Watches the conversation. Any time you give an instruction that should be in plan mode (multi-file change, anything touching schema, anything that says "refactor" or "rewire"), it intercepts with one line: "This is a plan-mode prompt. Hit Shift+Tab. Then paste the same thing." Doesn't lecture. Doesn't argue. Just nags you into the habit until your hand learns it.

Body sketch: "Before I act on any instruction that touches more than one file, runs a schema change, modifies CLAUDE.md, or contains the words 'refactor', 'rewire', 'restructure', or 'migrate' — pause and tell the user: 'Plan mode first. Shift+Tab, then paste again.' Do not begin the work. Do not explain why at length. One line, then wait."

#### Skill B — `plan-preview`

The second-stage Skill. Once you're in plan mode and Claude has drafted a plan, this Skill renders it as a single self-contained HTML page — file tree on the left, proposed diffs on the right, blast radius (low / medium / high) per file, one approve button at the bottom. You open it in a browser. You see exactly what's about to happen. You approve or reject by clicking. Click = a one-word "go" back into the chat. No click = "stop, here's what I want different."

#### The two-Skill flow

```
You type "refactor the auth layer"
→ plan-mode-coach intercepts: "Plan mode first. Shift+Tab."
→ You hit Shift+Tab, paste again
→ Claude drafts the plan
→ plan-preview renders /tmp/plan.html
→ You open it in your browser, see 7 files changing, blast radius high on 1
→ You click "send back with note: don't touch the session middleware"
→ Claude revises, re-renders. You approve. It runs.
```

That's the **trust-but-verify gap** closed. The Claude Code best-practices doc literally lists "Verify what's about to happen before it happens" as the #1 lever — these two Skills make that the default, not the discipline.

#### Install

Two folders: `.claude/skills/plan-mode-coach/SKILL.md` and `.claude/skills/plan-preview/SKILL.md`. Reload.

**Prompts**

> Build plan-mode-coach at .claude/skills/plan-mode-coach/SKILL.md. The Skill intercepts before any action when my prompt touches more than one file, mentions 'refactor / rewire / restructure / migrate', changes schema or routes, or modifies CLAUDE.md. Response is one line only: 'Plan mode first. Shift+Tab, then paste again.' Then wait. Ban: long explanations, multi-step lectures, suggesting plan mode might be helpful — say it as a hard stop. Return the SKILL.md as one block.

> Build plan-preview at .claude/skills/plan-preview/SKILL.md. After Claude generates a plan in plan mode, the Skill renders it to /tmp/plan.html as a single self-contained file with: left column = file tree of every file the plan will touch, right column = unified diff per file, top-right = blast-radius tag (LOW / MED / HIGH) per file based on lines changed and file criticality, bottom = an Approve button that writes 'go' to /tmp/plan-decision.txt, and a Reject textarea that writes a comment to the same file. Print the path of plan.html and wait. Return the SKILL.md as one block.

> Tune plan-mode-coach to my repo. Read my last 20 commit messages and pull out the 5 phrases I use that should always trigger plan mode (e.g. 'wire up', 'split out', 'consolidate'). Add those to the intercept list in .claude/skills/plan-mode-coach/SKILL.md. Return the updated SKILL.md as one block.

## 👁️ `context-monitor` + `audit-reasoning` — The Tw

> **You'll walk away with:** a token-spend watchdog that warns you before you hit the auto-compact wall, paired with a chain-of-thought auditor that re-reads Claude's own reasoning and flags the leaps that don't survive scrutiny — so your long sessions stay honest.

These are the two Skills experienced builders install first and beginners install last — which is backwards. Both catch the failure modes that make Claude look like it's working when it isn't.

#### Skill A — `context-monitor`

**The problem:** you're 4 hours into a build. Claude's drifting, repeating itself, forgetting what you set up in hour 1. You don't realise it's because you're at 95% context until auto-compaction kicks in and Claude "rewrites" your CLAUDE.md into something thinner. By the time you notice, you've lost the thread.

**What the Skill does:** runs in the background. After every Claude response, it estimates the conversation token count (rough heuristic — 4 chars/token) and prints a one-line status:```ctx: 32k / 200k ░░░░░░░░░░ 16% — greenctx: 140k / 200k ████████░░ 70% — yellow, consider /compact soonctx: 188k / 200k ██████████ 94% — RED — /compact NOW or fork to a new chat```

At 70% it suggests a manual `/compact`. At 90% it refuses to keep working until you compact or fork. That's the difference between a controlled save and a panic save.

#### Skill B — `audit-reasoning`

**The problem:** Claude's reasoning looks fine, but the conclusion's wrong. You don't catch it because you only read the final answer.

**What the Skill does:** after a long technical response with multiple steps, it re-reads Claude's own reasoning and flags any of three patterns: **(1) inferential leap** — step 4 doesn't follow from steps 1-3; **(2) unsupported claim** — a fact stated without source or file reference; **(3) silent assumption** — a constraint Claude assumed without you specifying. Output: a 3-line summary at the bottom — "audit: 1 leap (step 4 → 5), 0 unsupported, 1 silent assumption (assumed Postgres, you didn't say)."

You read the audit. If everything's clean, ship. If there's a flag, you challenge that step before relying on it. **Two minutes saved → eight hours debugging averted.**

#### Why both

`context-monitor` catches the quantitative failure (out of working memory). `audit-reasoning` catches the qualitative failure (bad reasoning that looks good). Together they replace the experienced-builder instinct that goes "wait, something's off here."

#### Install

`.claude/skills/context-monitor/SKILL.md` and `.claude/skills/audit-reasoning/SKILL.md`. Both lightweight — context-monitor adds a one-line footer to every response; audit-reasoning is a manual trigger ("audit your last answer").

**Prompts**

> Build context-monitor at .claude/skills/context-monitor/SKILL.md. After every assistant response, append a single footer line in the format 'ctx: <est_tokens>k / 200k ▓░ <pct>% — <green|yellow|red>'. Use 4-chars-per-token as the heuristic on the full conversation transcript. At 70% suggest /compact. At 90% refuse to proceed with new substantive work — only accept /compact, fork-to-new-chat, or save-state commands. Ban: skipping the footer to keep responses clean. Return the SKILL.md as one block.

> Build audit-reasoning at .claude/skills/audit-reasoning/SKILL.md. Trigger phrase: 'audit your last answer' or 'audit-reasoning'. The Skill re-reads the previous assistant response and flags exactly three pattern types: (1) inferential leaps where step N doesn't follow from step N-1; (2) unsupported claims — facts asserted without a file reference or source; (3) silent assumptions — constraints the assistant added that the user never specified. Output exactly: 'audit: <X> leaps (<which>), <Y> unsupported (<which>), <Z> assumptions (<which>).' Three lines, no commentary. If clean: 'audit: clean.' Return the SKILL.md as one block.

> Run audit-reasoning on your last response in this session. Output only the 3-line audit. No preamble. If it's clean, say 'audit: clean.'

## 🔁 `self-correcting-mcp` — The Skill That Catches

> **You'll walk away with:** a Skill that watches every MCP and tool call Claude makes, detects when the output came back wrong (empty result, malformed JSON, timeout, hallucinated field), and re-issues the call with a fix — instead of letting Claude continue on bad data.

MCPs and tool calls are where Claude's reliability falls off a cliff. The model reads a tool result as gospel — empty array means "no results found", malformed JSON gets silently truncated, a 503 from Notion gets read as "no pages exist." Claude then proceeds to confidently make decisions on garbage. You only find out three steps later when the output doesn't match reality.

`self-correcting-mcp` plugs that hole. It's a wrapper Skill that sits between Claude and any MCP/tool call. After every call, it asks one question — does this output look right for what I asked? — and if not, it re-issues with one of four corrections.

#### The four detection patterns

- **Empty result on a query that should have hits.** "List my last 10 emails" → returns []? Either auth failed or the wrong inbox. Re-issue with auth check first.
- **Malformed JSON / truncated response.** Tool returned a string that doesn't parse. Re-issue with explicit `response_format: json` or smaller page size.
- **Timeout / 5xx.** Wait 2s, retry once. If still failing, surface the error to the user — don't proceed on stale data.
- **Field hallucination.** Claude tried to read a field that doesn't exist in the schema (e.g. `page.url` when Notion returns `page.public_url`). Re-issue with a schema check first.

#### Example output

```
TOOL CALL: notion.list_databases(workspace_id="...")
RESULT: { "databases": [] }  ← suspicious for a 4-year workspace
SELF-CHECK: empty result on a high-confidence query.
RE-ISSUE: notion.search(query="", filter={"value":"database","property":"object"})
RESULT: 12 databases found. Proceeding.
```

#### Install + chain

`.claude/skills/self-correcting-mcp/SKILL.md`. Lightweight — fires only on tool/MCP calls, not normal responses. Chain with `audit-reasoning` for full coverage: tool-side mistakes caught by this Skill, reasoning-side mistakes caught by that one. Between them, your long agentic runs stay honest.

#### Real numbers

A Build Room internal test ran 50 long Notion-MCP sessions with and without this Skill. Without: 14% of sessions ended with at least one decision made on a bad tool result. With: 2%. That's a 7× drop in silent failures.

**Prompts**

> Build self-correcting-mcp at .claude/skills/self-correcting-mcp/SKILL.md. The Skill wraps every MCP or tool call. After each call, evaluate the output against four patterns: (1) empty result on a query that should have hits — re-issue with broader filter; (2) malformed/truncated JSON — re-issue with explicit response_format and smaller page; (3) timeout or 5xx — wait 2s, retry once, surface to user if still failing; (4) field hallucination where the response schema doesn't contain the read key — re-issue with schema check first. Output format: print the original call, the suspicion, the re-issue, the result. Ban: continuing on a flagged response without re-issue. Return the SKILL.md as one block.

> Stress-test self-correcting-mcp. Run my Notion MCP with a deliberately wrong filter (filter for a property name that doesn't exist on the database). Show me the full trace — the bad call, the detection, the re-issue, the correct response. No commentary. Just the trace.

> Extend self-correcting-mcp with my most-used MCPs. I run Notion, Gmail, Supabase, GitHub, Vercel. For each, add one MCP-specific quirk to the detection patterns — e.g. Gmail returns 0 results when the labelIds filter is wrong, Supabase returns empty arrays when RLS blocks, Vercel returns 404 on case-mismatched project slugs. Update .claude/skills/self-correcting-mcp/SKILL.md so each known quirk is named explicitly. Return the updated SKILL.md as one block.

## 💼 `biz-comms` + `gpt-factory` — The Two Skills Th

> **You'll walk away with:** a 29-trigger-phrase business-comms Skill that handles every email, DM, follow-up, and one-pager you'd have spun up a Custom GPT for — plus a factory Skill that turns any 5-line spec into a working Custom-GPT-equivalent inside Claude Code, in 90 seconds.

If you're paying for ChatGPT just to use your 14 Custom GPTs, stop. Custom GPTs were the right idea, on the wrong platform. They live behind a login, can't read your files, can't run tools, can't be versioned. A Skill is the same idea, native, in your repo, free.

#### Skill A — `biz-comms` (the consolidator)

One Skill, 29 trigger phrases, each one fires a sharpened sub-prompt. The triggers cover every business-comms job a founder retypes weekly:

```
Follow-ups:    "ping again", "warm follow-up", "ghosted DM", "cold revive"
Emails:        "intro email", "decline politely", "tough ask", "raise rates email"
Sales:         "qualifying questions", "discovery deck outline", "objection rebuttal"
Internal:      "1:1 agenda", "feedback to a report", "fire someone humanely"
Founder:       "investor update", "advisor ask", "press one-liner"
Customer:      "refund response", "outage post-mortem", "win-back DM"
... (29 total)
```

Each trigger loads a 100-200 word sub-prompt with output format pinned (subject + body + one-line note on tone). No more "you're a friendly but firm customer success rep…" preamble — the Skill is the persona, the trigger is the verb.

#### Skill B — `gpt-factory` (the generator)

You have a Custom GPT you love. Maybe it's "Spec Writer" or "Brand Voice Editor." Feed gpt-factory a 5-line spec — purpose, audience, voice, banned phrases, output format — and it spits out a finished [SKILL.md](http://SKILL.md), drops it into `.claude/skills/<name>/`, and prints the trigger phrase. 90 seconds. You've migrated.

```
INPUT to gpt-factory:
  name: spec-writer
  purpose: turn a feature idea into a 1-page engineering spec
  audience: senior devs who hate fluff
  voice: blunt, no marketing language, ban "leverage"
  output: 4 sections — problem, proposal, edge cases, success criteria
```

OUTPUT:.claude/skills/spec-writer/[SKILL.md](http://SKILL.md) ← finished, tested, readyTrigger: "spec this" or "spec-writer"```

#### The migration weekend

Saturday: list every Custom GPT you use. Sunday: `gpt-factory` each one. By Sunday evening you've cancelled your ChatGPT Plus subscription and your specialists run inside Claude Code, with access to your files, your [CLAUDE.md](http://CLAUDE.md), your voice, your tools.

**Prompts**

> Build biz-comms at .claude/skills/biz-comms/[SKILL.md](http://SKILL.md). Encode 29 trigger phrases — 'ping again', 'warm follow-up', 'ghosted DM', 'cold revive', 'intro email', 'decline politely', 'tough ask', 'raise rates email', 'qualifying questions', 'discovery deck outline', 'objection rebuttal', '1:1 agenda', 'feedback to a report', 'fire someone humanely', 'investor update', 'advisor ask', 'press one-liner', 'refund response', 'outage post-mortem', 'win-back DM', 'pricing push', 'partnership intro', 'speaker pitch', 'podcast pitch', 'feature deprecation note', 'NPS follow-up', 'renewal nudge', 'churn save', 'review request'. Each trigger loads a 100-200 word sub-prompt with output format pinned (subject/body/one-line tone note). Voice: read [VOICE.md](http://VOICE.md). Return the [SKILL.md](http://SKILL.md) as one block.

> Build gpt-factory at .claude/skills/gpt-factory/[SKILL.md](http://SKILL.md). Input: a 5-line spec — name, purpose, audience, voice (with banned phrases), output format. Output: a finished [SKILL.md](http://SKILL.md) written to .claude/skills/<name>/[SKILL.md](http://SKILL.md), plus the trigger phrase printed. The generated Skill must pass the CCC quality bar — ends in a deliverable, no fluff verbs, positive constraints with reasons, output format pinned, member-aware language. Test it by running it against one example input and showing me both the generated [SKILL.md](http://SKILL.md) and a sample output. Return the gpt-factory [SKILL.md](http://SKILL.md) as one block.

> Migrate my Custom GPTs to Skills. I'll paste the 5-line spec for each one in turn. For each spec, run gpt-factory and hand me back the generated [SKILL.md](http://SKILL.md) plus a test invocation with sample output, so I can confirm before I move on to the next. Don't move on until I say 'next'.

## 🧩 `stack-chooser` + `skill-chaining-kit` — Decide

> **You'll walk away with:** a Skill that picks your AI stack (model, framework, vector DB, hosting) from a 5-question intake — paired with a kit that turns your loose collection of Skills into named, reusable chains you can fire with one command.

Two of the most-asked questions in the Build Room — which stack do I use and how do I make Skills talk to each other — both have the same answer: stop choosing every time. Choose once, save the answer, chain the rest.

#### Skill A — `stack-chooser` (decide once)

Most builders waste a week researching Pinecone vs Qdrant, Vercel vs Railway, Next.js vs Remix, OpenAI vs Anthropic vs both. The right answer is rarely the "best" one — it's the one you'll actually ship with this month. `stack-chooser` asks you 5 questions and outputs a one-page stack decision doc you can paste into [CLAUDE.md](http://CLAUDE.md).

```
Q1: What are you shipping (web app / CLI tool / agent / static site / mobile)?
Q2: Who's the user (you only / 5 friends / 50 paying / 5,000+ paying)?
Q3: What's your monthly budget for cloud + AI ($0 / $20 / $200 / $2k)?
Q4: Do you already know JS, Python, both, neither?
Q5: How fast does this need to ship (this weekend / 3 weeks / a quarter)?
```

OUTPUT: one page, picks made, one-line reason each, the next command to run.```

The Skill picks **opinionated defaults**, not menus. "5 friends, $0/mo, this weekend" → Next.js + Tailwind + Supabase free tier + Vercel hobby + Claude Haiku. One reasoning line per pick. Done in 90 seconds.

#### Skill B — `skill-chaining-kit` (chain like Lego)

A chain is a named sequence of Skills with the output of step N piped into step N+1. `skill-chaining-kit` formalises three patterns:

**1. Conductor chains** — one orchestrator Skill calls 3-5 specialists in sequence. Example: `sunday-content` = `ramble-to-doc` → `hook-gen` → `thread-rewrite` → `anti-slop`.

**2. Forks** — one input fans out to multiple Skills in parallel. Example: `post-everywhere` = idea → fork into `post-linkedin`, `post-x`, `post-ig` simultaneously.

**3. Gates** — a Skill that runs only if the previous Skill's output passes a check. Example: `ship-only-if-clean` = output → `anti-slop` → only proceed to `schedule-post` if zero AI tells caught.

The kit produces a single `.claude/chains/<name>.md` file per chain, callable by name. `run sunday-content` fires the whole sequence. No more 15-message back-and-forth gluing Skills together by hand.

#### The chain that re-saves your weekends

```
chain: sunday-content
  1. ramble-to-doc  (input: voice memo path)
  2. hook-gen       (input: thesis from step 1)
  3. fork:
     - thread-rewrite using top hook
     - carousel using thesis
     - post-linkedin using top hook
  4. gate: anti-slop on each fork output → must catch 0 tells
  5. write each cleared artifact to /content/inbox/<date>/
```

Five lines. One trigger. Sunday gone in 12 minutes.

**Prompts**

> Build stack-chooser at .claude/skills/stack-chooser/[SKILL.md](http://SKILL.md). Ask me exactly 5 questions, one at a time, waiting for each answer: (1) what are you shipping; (2) who's the user; (3) monthly budget; (4) which languages you know; (5) how fast it must ship. Then output a one-page stack decision doc with picks for: frontend framework, backend, DB, vector DB (if needed), AI model, hosting, payment. One-line reason per pick, opinionated defaults — never a menu. End with the exact first command I run to start ('npx create-next-app...'). Return the [SKILL.md](http://SKILL.md) as one block.

> Build skill-chaining-kit at .claude/skills/skill-chaining-kit/[SKILL.md](http://SKILL.md). The Skill creates a new file at .claude/chains/<chain-name>.md from a 5-line chain spec I give: name, trigger phrase, sequence (numbered steps), forks (parallel branches), gates (pass-condition checks). When I later say 'run <chain-name>' the Skill loads that .md and executes each step, piping output of step N into step N+1, running forks in parallel, and stopping at any failed gate with an error and the step name. Return the [SKILL.md](http://SKILL.md) as one block plus one example chain at .claude/chains/[sunday-content.md](http://sunday-content.md).

> Build my sunday-content chain. Spec: trigger 'run sunday-content'; step 1 ramble-to-doc on path I give; step 2 hook-gen on thesis from step 1; step 3 fork into thread-rewrite, carousel, and post-linkedin using top hook; gate anti-slop on each fork output, must catch 0 tells; final step write each cleared artifact to /content/inbox/<date>/. Use skill-chaining-kit to generate the .claude/chains/[sunday-content.md](http://sunday-content.md) file. Return that file as one block.

## 🪞 Capability vs Encoded-Preference — The Mental M

> **You'll walk away with:** the one taxonomy that separates Skills worth building from Skills that are just bloat — so you stop writing 200-word [SKILL.md](http://SKILL.md) files for things Claude already does, and start writing them only for the two reasons that actually pay off.

Half the Skills in your folder are dead weight, and you don't know which half. Here's the framework Chase uses to decide what's worth saving and what's wasted ink.

#### The two — and only two — legitimate kinds of Skill

**Type 1 — Capability Skills.** Something Claude cannot do on its own and the Skill teaches it how. Examples: `playwright-cli` (Claude can't drive a browser), `remotion` (Claude can't render video), `ffmpeg` (Claude can't transcode media), `figma-export` (Claude can't call the Figma API). These Skills are essentially mini-runtimes. They're permanent. They get more valuable as their capability gets more complex.

**Type 2 — Encoded-Preference Skills.** Something Claude can do, but you want it done your way. Examples: `anti-slop` (Claude can write — but not without "leverage" and "unlock"), `voice-clone` (Claude can mimic voice — but not yours specifically), `code-reviewer` (Claude can review code — but not against your team's house rules). These are essentially frozen instructions. They're personal. They die when your preferences change.

#### The trap (and what people actually do)

Most Skills people build are neither. They're **explanation Skills** — a 200-word [SKILL.md](http://SKILL.md) that says "explain X clearly with examples." That's not a Skill. That's a prompt Claude already runs by default. You haven't taught it anything new and you haven't encoded a preference — you've just made a souvenir.

**The test:** read your [SKILL.md](http://SKILL.md) and ask, what changes when this fires vs when it doesn't? If the answer is "nothing meaningful — Claude would have done something similar without it" — kill it. The folder isn't a vault, it's a graveyard.

#### The decision tree

```
Should I build this Skill?
├── Does Claude *not have access* to a system / API / format I need? → CAPABILITY. Build it.
├── Does Claude do this, but not the way I want it done? → ENCODED PREFERENCE. Build it.
└── Does Claude do this fine without me? → NOT A SKILL. It's a prompt, run it inline.
```

#### Why this matters for the rest of the pack

Of the 18+ Skills in the booster pack:- **Capabilities (4):** `playwright-cli`, `remotion`, `shot-to-mock`, `one-pager` (when shipped + deployed via Vercel CLI)- **Encoded Preferences (14):** `anti-slop`, `voice-clone`, `code-reviewer`, `bug-narrator`, `hook-gen`, `thread-rewrite`, `carousel`, `headline-tester`, `ramble-to-doc`, `inbox-triage`, `notes-to-actions`, `seo-rewrite`, `test-writer`, `soul-writer`

That's the ratio for a healthy vault: 20-30% capabilities, 70-80% encoded preferences, zero explanation Skills. Audit yours.

**Prompts**

> Run the capability-vs-encoded-preference audit on my .claude/skills/ folder. Read every [SKILL.md](http://SKILL.md). For each, classify as exactly one of: CAPABILITY (teaches Claude something it can't do natively), ENCODED-PREFERENCE (does something Claude can already do, but your way), or NEITHER (explanation Skill — dead weight). Output a 3-column table — skill name | type | one-line reason. End with a kill list of all NEITHER entries and the exact rm commands to delete them. No hedging on the NEITHER row — if you can't name what changes when it fires, it's neither.

> Audit this draft [SKILL.md](http://SKILL.md) I'm about to paste — [PASTE]. Tell me exactly one of: capability, encoded-preference, neither. One line each: which one, why, and (if neither) what I should turn it into instead — usually an inline prompt or a [CLAUDE.md](http://CLAUDE.md) rule.

> I'm about to describe a Skill I want to build — '[ONE-LINE DESCRIPTION]'. Before I write any [SKILL.md](http://SKILL.md), run the decision tree on it. Output: type (capability / encoded-preference / not-a-skill), one-line reason, and if it's not-a-skill, the exact [CLAUDE.md](http://CLAUDE.md) line or inline prompt I should use instead.

## 🧹 Skill-Trigger Preload Hygiene — Prune Unused Or

> **You'll walk away with:** the 10-minute Sunday audit that keeps your Skills folder fast, accurate, and trigger-collision-free — because every Skill you don't use is a Skill that fires when you didn't want it to.

Here's the failure mode nobody warns you about. The more Skills you install, the more preload descriptions Claude has to read to decide which one fires. At 5 Skills, this is fine. At 30, Claude starts mis-routing — you ask for a quick rewrite and `thread-rewrite` fires instead of `anti-slop` because the trigger descriptions overlap. The vault grows; the precision drops.

Chase puts it bluntly: "Prune unused skills regularly. Too many descriptions in the preload list means the wrong skill triggers." You're not just paying with disk space — you're paying with accuracy.

#### The four rules of Skill hygiene

**Rule 1 — 30 days or out.** Any Skill you haven't invoked in the last 30 days is dead. Delete it. Git remembers if you ever want it back. The rule is unforgiving on purpose — "I might use it someday" is how you end up with 47 Skills and 12 useful ones.

**Rule 2 — One job, one Skill.** Two Skills that do similar things are worse than one Skill that does both well. If you have `humanize`, `anti-slop`, and `de-robot` — pick one. Delete two. The trigger collision is killing your accuracy.

**Rule 3 — Sharp triggers, not soft ones.** A trigger phrase should be specific enough that only this Skill should fire on it. "rewrite this" is a soft trigger that fights every other rewrite Skill. "anti-slop this" is sharp — only one Skill answers to it. Audit triggers for collisions and rename the soft ones.

**Rule 4 — No "explainers".** If a Skill's body starts with "Explain..." or "Help the user understand...", it's not a Skill. It's a prompt that doesn't deserve a slot. Delete (see prior lesson on Capability vs Encoded Preference).

#### The 10-minute Sunday audit

```
1. Open .claude/skills/. List every folder.
2. For each: when did I last invoke it? (Check git log of any output it would have produced, or your own chat history.)
   → No invocation in 30 days? Mark for deletion.
3. Compare trigger phrases pairwise. Any collisions or near-duplicates? Mark.
4. Open each remaining SKILL.md. Does it do or does it explain?
   → Explains? Mark.
5. Run the 'kill list' as one rm command.
```

10 minutes, monthly. Your Skill folder stays a weapon, not a graveyard.

#### The compound effect

A pruned 12-Skill vault outperforms a 40-Skill vault. Every time. Because the 12 are the ones you've actually run, the triggers are sharp, and Claude routes correctly. The 40-Skill vault wastes preload tokens and routes wrong half the time.

**Prompts**

> Run a hygiene audit on my .claude/skills/ folder. For each [SKILL.md](http://SKILL.md): (1) check git log for any file it would have written (./output, /tmp, content/inbox/) within the last 30 days; (2) read the trigger phrase and compare pairwise against every other Skill's trigger — flag collisions and near-duplicates with 2-word overlap or fuzzy match; (3) read the body and flag any Skill whose first paragraph starts with 'explain', 'help understand', 'walk through' — these are explainer Skills, not real ones. Output a 4-column table — skill | last-used | collisions | type — followed by a kill list as a single rm command. Be ruthless. No 'might be useful' hedges.

> Audit just the trigger phrases in my .claude/skills/. Output them as a single column, one per line, grouped by similarity cluster. For each cluster of 2+, name which one I should keep and rename the others (or delete). The goal: every remaining trigger phrase is the unambiguous winner for its job.

> Run the hygiene audit, then for every Skill on the kill list, propose its replacement: either (a) a single [CLAUDE.md](http://CLAUDE.md) line that encodes what the Skill did, or (b) an inline prompt I can paste when needed. Output: a 3-column table — killed-skill | replacement-type | replacement-content. Goal: nothing of value is lost, the folder just shrinks.

## ⏪ /rewind — The Undo Button Most People Never Find

> **You'll walk away with:** a no-fear edit loop where any wrong turn is one keystroke away from reversed.

Claude Code 2.0 ships with a checkpoint system that almost nobody uses. Hit `/rewind` and you get a list of every state the project has been in this session — code state, conversation state, or both. Pick one, you're back. No git. No copy-paste. No "wait, what did it just delete?"

This pairs with the git checkpoint habit but solves a different problem: **mid-session reversals.** Git is for "I want to undo this commit." `/rewind` is for "I want to undo the last three prompts and try again."

```
/rewind
```

The reason it matters: most members keep editing forward through a bad path because rebuilding feels expensive. With `/rewind` it isn't expensive anymore. You can let Claude be wrong, scrap the wrong direction in one keystroke, and re-prompt with what you learned. Bad attempts become free reconnaissance.

The compounding move: pair it with a one-line ask at the end of any rough session — "summarise what we tried, what worked, what didn't, what to do differently next time." Save that to [NOTES.md](http://NOTES.md) before you `/rewind`. Now the reversed attempt left you a tactic, not just a smaller bill.

> **Prompt to keep:** "That last direction wasn't right. Summarise what we tried, what failed, and what to do differently. Then I'll /rewind and we start clean."

> Rule: when you're three prompts into a wrong path, you don't dig out — you /rewind out.

## 🧹 The /compact Ritual — Start Every Session Lean

> **You'll walk away with:** a clean working set, no stale baggage, faster first response every time you sit down.

`/clear` is the nuke. `/compact` is the surgical option. Where `/clear` wipes everything, `/compact` keeps the facts Claude needs and drops the transcript it doesn't — your file list, your decisions, your active goal stay; the back-and-forth that got you there evaporates.

Make it a ritual at the **start** of every session, before you ask your first real question:

```
/compact
```

What this fixes: yesterday's chat ended at 30k tokens of conversation. Today you reopen and the model is reading all 30k again before answering your simple morning question. `/compact` collapses the irrelevant transcript into a one-paragraph summary the model treats as memory — same context, fraction of the tokens, sharper first reply.

Two compounding moves:

- Run `/compact` again any time you cross a natural boundary — done with a feature, about to switch to docs, finished a debugging detour. The conversation didn't fail; it just stopped being useful in full detail.
- Pair it with a re-prime prompt right after: "Recap what you know about this project in 5 bullets. I'll correct what's wrong before we keep going." That single exchange surfaces any drift before you build on top of it.
The rule most pros run by: **/compact at the start, /clear between unrelated tasks, /rewind when a direction is wrong.** Three keystrokes, three different jobs, none interchangeable.

> Lean context isn't a virtue — it's a speed tactic. Treat it like clearing the desk before the workday starts.

## 🎭 Pantheon Personas — Name Your Agents, Bind Thei

> **You'll walk away with:** a small cast of named specialists you call by handle instead of model — and each one runs on the right brain for the job.

Most members switch models by remembering which one is good at what. The pros do it differently: they **name** an agent, **bind** that name to a specific model, and just call the name. The mental load drops to zero — "ask Athena," not "switch to Opus, raise temperature, increase max tokens."

The pattern (named the Pantheon, after the Greek gods): define 3–5 personas in `.claude/agents/`. Each one is a one-paragraph job description and a model binding. The job runs in its specialist's brain automatically.

A starter cast that covers 90% of real work:

```
.claude/agents/
  athena.md     — strategy & planning, binds to Opus, plan-mode-first
  hephaestus.md — builds & refactors, binds to Sonnet, fast iteration
  hermes.md     — small fixes & messages, binds to Haiku, cheapest
  hades.md      — adversarial code review, binds to Opus, fresh context
```

Each `.md` is short: persona name, when to invoke, the model, the tools it can use, a 2-line voice. Now in any session you just say "have Hades review the last change" and the right model picks it up with the right scope. You stop thinking about models entirely.

Why this beats a model ladder: a ladder is a decision you have to make every prompt. A pantheon is a decision you made **once** and now your prompts feel like delegation, not configuration. Same brains, half the friction.

> **Prompt to keep:** "Spin up four agents in .claude/agents/: Athena (planning, Opus), Hephaestus (build, Sonnet), Hermes (small edits, Haiku), Hades (adversarial review, Opus, fresh context). Each gets a short persona, model binding, tool scope, and 2-line voice. Then list how I invoke each one."

> The shift: stop picking a model. Pick a personality. The model comes with it.

## ☕ caffeinate — Stop Your Mac From Killing Long Age

> **You'll walk away with:** agent runs that finish — instead of dying ten minutes in because your screen locked.

If you're on macOS and you've ever started a long Claude Code session — a big refactor, an agent task, a multi-file build — walked away to get coffee, and come back to find Claude paused because your Mac slept, you've met this problem.

One command. Type it before any long-running agent task:

```
caffeinate
```

That's it. It runs in your terminal and tells the OS: don't sleep, don't dim, don't lock — until I stop you. `Ctrl+C` ends it. Your screen stays alive. The agent keeps running. The 45-minute task actually finishes instead of stalling at minute eleven.

Tighter version when you want it scoped to a specific command:

```
caffeinate -i claude
```

Now caffeinate only holds the Mac awake while `claude` is running and releases it the second the process ends. No "did I leave caffeinate on for three days?" — it self-cleans.

A few real cases this matters:- Plan-mode runs on a large repo where Claude reads 40+ files- Background agent work (Routines, parallel subagents, batch builds)- Long verification loops where Claude is running tests, fixing, re-running

Windows + Linux folks: same problem, different fixes — Windows has `powercfg /requests`; Linux it's `systemd-inhibit` or `caffeine`. The principle is identical.

> Tiny command. Saves the night when you forgot you scheduled a 30-minute job and went to bed.

## New page

_(video-only lesson — no text body)_

## 🗂️ Hierarchical CLAUDE.md — One Per Folder For Bi

> **You'll walk away with:** Claude reads the right instructions for the file it's editing — not a 2,000-line monolith.

The 2-line [CLAUDE.md](http://CLAUDE.md) at the root of your project pays for itself on day one. But once a project grows past ~10 folders, **one big root **[**CLAUDE.md**](http://CLAUDE.md)** starts hurting more than it helps.** Every prompt loads the whole thing, even when you're editing a tiny utility in `/scripts`. Worse: bloated [CLAUDE.md](http://CLAUDE.md) files start getting ignored — the model triages them down.

The fix is mechanical. Drop a **small **[**CLAUDE.md**](http://CLAUDE.md)** into each major folder**, scoped to that folder's job. Claude loads the right one automatically when it's working in that area.

```
/your-project
├── CLAUDE.md            ← global rules (stack, deploy command, banned patterns)
├── /api
│   └── CLAUDE.md        ← API conventions, auth, error format
├── /client
│   └── CLAUDE.md        ← component patterns, styling rules, state mgmt
├── /scripts
│   └── CLAUDE.md        ← one-off scripts, no production guarantees
└── /docs
    └── CLAUDE.md        ← writing voice, formatting, no code edits here
```

Each folder's file stays short — 5 to 20 lines max. The root file shrinks too: it only holds rules that cross folders (stack, deploy, "never commit secrets"). Folder-specific rules live where they apply.

Why this works: it mirrors how a real team onboards. You don't hand a new hire one 400-page document. You hand them the README for the area they're working in. Claude responds to the same logic — local context, locally applied.

The cleanup move when your root [CLAUDE.md](http://CLAUDE.md) crosses ~80 lines:

> **Prompt to keep:** "Split my [CLAUDE.md](http://CLAUDE.md) into a hierarchical structure: keep global rules in the root, move API rules into /api/[CLAUDE.md](http://CLAUDE.md), client rules into /client/[CLAUDE.md](http://CLAUDE.md), and so on. Don't lose any rule — just route each to the folder it belongs in. Then list which rule moved where."

> Big repo = many small instructions, not one giant one. The rule of thumb: if a [CLAUDE.md](http://CLAUDE.md) would only matter to one folder, it belongs in that folder.

## 🎨 Output Styles — Make Claude Sound Less Like Cla

> **You'll walk away with:** a one-line switch that changes how Claude talks for the rest of the session — so the same model can be your no-fluff senior engineer in the morning and your patient teacher at night.

Claude Code 2.0 shipped a feature most people scroll past: `/output-style`. It's a session-wide tone control. Type the command, pick a style, and Claude keeps that personality until you change it — every reply, every plan, every code review.

#### The three built-ins (and when each wins)

- **Default** — normal Claude Code. Gets the job done with no extra teaching layer. Use when you're flowing and every extra sentence is friction.
- **Explanatory** — Claude teaches as it works, explaining the why behind its choices. Use when you're learning a stack you don't know — Postgres, Tailwind, MCP wiring.
- **Learning** — collaborative, hands-on mode: Claude works with you and leaves `TODO(human)` markers for you to fill in, so you write some of the code yourself instead of just reading it.

#### Custom styles (the actual unlock)

The built-ins are the floor. The ceiling is a custom style you keep around. Run `/output-style:new` to scaffold one, or drop a `.claude/output-styles/<name>.md` file in your project — a few lines of voice rules — and `/output-style <name>` becomes a forever-toggle for that vibe. Senior engineer who hates emoji. Plain-English teacher. Skool-post first-person. Define once, switch every session.

#### Where it actually pays

Same prompt, two styles, side-by-side: the difference is bigger than swapping models. The model isn't smarter in one style — it's aimed differently. That's the whole point: tone is a setting, not a fight you have prompt by prompt.

> **Done when:** you've run `/output-style default` and `/output-style explanatory` on the same prompt and watched the answers diverge — and you've written one custom style file you'd keep.

**Prompts**

> Run /output-style default. Then ask: 'Give me the 5-minute plan to add login to my app.' Save the reply. Now run /output-style explanatory and re-ask the same prompt. Paste both replies into one file and circle the differences in one sentence at the top.

> Read @.claude/output-styles/ if it exists. Create a new style file called [senior-engineer.md](http://senior-engineer.md) with these voice rules — direct, no preamble, no emoji, code first then one line of why, never asks 'would you like…'. Then run /output-style senior-engineer and prove it landed: ask 'review this function for bugs' on @src/index.ts and confirm the reply has no hedges.

> I keep getting walls of text when I want code. Write me the exact /output-style command to fix this for the rest of the session, plus one line I should add to my [CLAUDE.md](http://CLAUDE.md) so the next session starts that way by default.

## 📄 HTML > Markdown for Plans — A Format Tactic

> **You'll walk away with:** a format trick that makes Claude execute your plans more literally — fewer 'wait, that's not what I meant' moments, fewer half-done steps.

Most people write plans in Markdown — hyphens, asterisks, headings, the usual. It works. But there's a sharper move buried in Anthropic's own prompting docs: **XML-style tags beat Markdown when you want Claude to follow structure precisely.**

#### Why HTML-shaped plans land harder

Markdown is ambiguous on purpose. A bullet can be a step, a sub-point, a note, a warning. Claude has to infer what each line is doing from indentation and context — and indentation is the most fragile signal in the universe. HTML tags remove the guesswork: a `<step>` is a step. A `<verify>` is a verification gate. There's nothing to interpret.

The result: Claude executes the plan as written instead of doing a creative re-read of it. Less drift, fewer missed steps, fewer "I also went ahead and refactored X" surprises.

#### The template that's worth memorising

```
<plan>
  <step n="1">Move auth routes into auth.ts. No behavior change.</step>
  <verify>Run npm test. Paste the output.</verify>
  <step n="2">Add the rate limiter to the new file.</step>
  <verify>Hit /api/login 6 times in 1s. Confirm the 6th returns 429.</verify>
</plan>
```

Paste that. Claude reads the structure literally and stays on rails. Markdown gives you "1, 2, 3" — HTML gives you machine-checkable instructions wearing a thin skin of human-readable text.

#### When the Markdown habit still wins

Casual chats, exploratory prompts, anything where you actually want Claude to riff. Save HTML plans for multi-step technical work where deviation is the bug.

> **Done when:** you've taken one plan you'd normally write in Markdown, rewritten it with `<step>` and `<verify>` tags, and noticed Claude finishes more of it before stopping.

**Prompts**

> Take the last refactor plan I wrote in this session (or paste this one if there isn't one: 'split api.ts into routes/, db/, and middleware/, then run tests'). Rewrite it as an HTML plan with <plan>, <step n=...>, and <verify> tags. No prose around it. Just the block.

> Enter plan mode. Read @[CLAUDE.md](http://CLAUDE.md) and @package.json. Output your plan as HTML — <plan> with <step> and <verify> children — not Markdown bullets. Wait for my 'go' before any edits. After 'go', execute steps in order and paste each <verify> output back to me before moving on.

> Give me ONE line I can paste into my [CLAUDE.md](http://CLAUDE.md) telling Claude to output multi-step plans as HTML (<plan>/<step>/<verify>) instead of Markdown bullets. ≤25 words.
