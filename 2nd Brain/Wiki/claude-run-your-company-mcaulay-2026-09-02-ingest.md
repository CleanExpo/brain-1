---
title: "How to have Claude run your company — James McAulay, $250k/month, zero employees"
source: "https://www.youtube.com/watch?v=F-_q6VIHMS8"
author: "The Next New Thing — Andrew Warner interviews James McAulay"
published: 2026-09-02
ingested: 2026-09-02
type: ingest
tags: [claude-code, agent-operations, revenue, funnel, second-brain, unite-group, pi-dev-ops]
---

# How to have Claude run your company

**One sentence:** a solo founder runs a $250,000-a-month training business with no employees by
connecting every tool he owns to Claude Code and keeping a 2,000–3,000 file markdown wiki as
the memory those agents read from.

**Why this matters here:** the founder asked for this because it looks like the
Unite-Group / Pi-Dev-Ops Mission Control idea, already working, at revenue. It is — but the
resemblance stops at the operating layer. Section 5 is the part that changes what we build.

---

## 1. What he actually sells

He sells **AI training to companies**: a four-week paid programme, plus workshops. The money
comes from *head of people* type buyers who have budget for AI training.

Everything else in the video — the infographics, the landing pages, the email list — is
**customer acquisition for that one product**. None of it is the product.

## 2. The funnel, end to end

This is the whole revenue machine, and it is small enough to copy:

1. **LinkedIn animated infographic.** Built by Claude as an HTML page, animated, exported
   frame-by-frame to a GIF. GIFs get image-level reach on LinkedIn.
2. **Comment-gate.** *"Comment the word `compound` and I'll DM you a skill that improves your
   Claude setup every Friday."* One post: 400 comments.
3. **Lead magnet landing page.** Claude clones an existing high-converting Next.js page from
   the GitHub repo, previews it on localhost, deploys through Vercel.
4. **Kit.com form + tag.** Claude has the Kit API key and creates the tag, creates the form,
   and wires it into the site itself.
5. **Nurture sequence.** They get the free thing they asked for, then one soft line: *"By the
   way, if you want to go further with agents, I run a four-week programme."* No hard sell.
6. **Enrichment.** New signup lands in Attio (CRM), enriched by Apollo. He gets an email:
   company size, estimated revenue, job title. If it matches his ICP he sends a *manual*
   personal reach-out.
7. **Sale.** They join a workshop, then the paid cohort.

**The one manual step he refuses to automate is the nurture email.** His words: *"I don't want
to send them AI slop."*

## 3. The stack, and what each piece is actually for

| Tool | Job | Note |
|---|---|---|
| **Claude Code** (Fable/Opus, terminal) | the operating layer; everything connects to it | GLM 5.2 as the cheap fallback when Claude is down |
| **LLM wiki** — 2–3k markdown files | the business memory Claude reads | *"every single thing I've done in this business over the last eight months"* |
| **WhisperFlow** | voice input, ~150 wpm vs ~100 typing | |
| **PostHog** | analytics; Claude built the dashboards and reads them | **free plan** |
| **Kit.com** | email list, forms, tags, sequences | Claude has API access and creates forms itself |
| **Resend** | transactional email ONLY | deliberately separate, to protect Kit's deliverability |
| **Attio** | CRM | *"really nice MCP, even better API"* |
| **Apollo** | lead enrichment | |
| **Next.js + GitHub + Vercel** | the site Claude edits and deploys | GitHub so he can roll back |
| **Sentry** | error alerts | |
| **Cubic** | AI code review before it goes live | *"Fable is pretty good but will still make mistakes — Cubic will often find one or two issues"* |
| **Playwright** | lets Claude look at and test its own work | |
| **DataForSEO / Lighthouse** | keyword + page speed data on demand | |
| **Vercel Eve** | turns any folder into a cloud agent | one command; replaced his bedroom machine |
| **Telegram / Slack / WhatsApp** | how he talks to the agents | |
| **Granola, Taskade** | meeting notes, tasks | feed the daily briefing |

## 4. The five practices worth stealing

1. **Wireframe before the finished artefact.** His infographic skill produces a black-and-white
   wireframe first. *"The thing I found hardest is getting the layout correct."* Cheap to
   reject, expensive to redo.
2. **Ask clarifying questions instead of guessing.** His Claude is configured to interrogate
   the brief — story angle, three-step or loop, static or animated, how real should the content
   be — before generating anything.
3. **Turn recurring work into a checklist file.** A previous agent left a *lead magnet
   checklist* behind; every later agent follows it instead of re-deriving the process. Work
   done once becomes a template, not a memory.
4. **Structure data for the reader.** Raw health data choked Claude, so he had Claude build a
   single CSV dashboard. *"I've structured the data so it's easier for Claude to find what it
   needs."* Same principle as the wiki: an organised folder costs fewer tokens.
5. **Benchmark before building.** Before making a new landing page he asks how the existing
   ones convert, gets 45%, and that becomes the bar the new page must beat.

## 5. The honest read for Unite-Group — where the analogy breaks

**He is an info-product business. We are a software business.** That difference decides
everything.

| | James McAulay | Unite-Group |
|---|---|---|
| Product | a four-week AI training cohort | CARSI (LMS), RestoreAssist (B2B CRM), DR, CCW |
| Cost to deliver one more sale | close to zero | real software that must work |
| Buyer | head of people at a 400-person company | Australian restoration businesses, contractors |
| What limits revenue | attention — how many people see him | **shipping — whether the product is live and paid-for** |
| His agent layer | acquires attention | ours must *finish and ship products* |

**So copying his stack does not produce his revenue.** His money comes from an audience he
built; the agents feed that audience. Our money comes from software people pay to use, and no
amount of agent infrastructure earns a dollar while the product is not live.

**What genuinely transfers, in order of value to us:**

1. **The funnel is the transferable part, not the framework.** Infographic → gated lead magnet
   → tagged email list → enriched CRM → personal reach-out. That works for CARSI course
   enrolments and for RestoreAssist demos, today, with tools we already have.
2. **PostHog on the free plan, with Claude reading the dashboards.** We currently have no
   equivalent conversion loop. This is the cheapest real upgrade on the list.
3. **Kit-style tag-and-sequence.** We have Resend already, and he makes the case for keeping
   Resend for transactional mail *only*.
4. **Cubic-style pre-deploy AI review.** We already have this and stronger — the
   `pr-release-gate` independent-review chain. This is the one row where our machinery exceeds
   his.
5. **The wiki-as-memory.** We already have this too (2nd Brain). His is 2–3k files and *used
   every day*; ours is larger and consulted less. The gap is habit, not tooling.

**What we should NOT copy:** Vercel Eve as a replacement for Pi-Dev-Ops. He adopted Eve because
he had nothing; we have a built execution layer. Swapping substrate is a Board decision, not a
video takeaway.

## 6. The uncomfortable sentence

He runs a business where **the product is finished and the constraint is attention**. We run
one where **the constraint is that finished work is not shipped** — 194 commits sat unmerged on
a branch on the night this was ingested, and the estate's own memory says it plainly:
*"branches get created, worked, and NEVER LANDED… it is not junk, it is unshipped work."*

Building his acquisition machine on top of unshipped products would send traffic to something
that cannot be bought. **Ship first, then build the funnel.** In that order the funnel compounds;
in the other order it leaks.

---

## Links from the video

WhisperFlow `wisprflow.ai` · PostHog `posthog.com` · Kit `kit.com` · Vercel `vercel.com` ·
Sentry `sentry.io` · Attio `attio.com` · Apollo `apollo.io` · Granola `granola.ai` ·
Taskade `taskade.com`

**Source file:** ingested from `2nd Brain/Sources/How to have Claude run your company.md`
(34,913 bytes, clipped 02/09/2026 on Phills-Mac-mini). Full transcript retained in the
source archive.
