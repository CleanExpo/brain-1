---
type: wiki
source: "How an amateur (me) learned to loop: w/ Matthew Berman — The Next New Thing (YouTube 1iIOGpJXSgQ, published 2026-06-23, 35:11)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Matthew Berman"
tags: [catalogue, ai-services, next-new-thing, agent-loops, claude-code, codex, automation, llm-as-judge]
service_ideas:
  - {name: "Verifiable-goal optimisation loop (e.g. page load under a target)", category: "website", how_they_sell: "Not sold; Berman describes running agents until every page loads under 50 ms", unite_group_fit: "Build stage of website redesign: agent loops on measurable targets (speed, Lighthouse, broken links) before handover"}
  - {name: "Generate-score-iterate creative loop (thumbnails scored against a rubric)", category: "design", how_they_sell: "Not sold; Nate Herk clip shows 10 concepts scored, top 3 refined", unite_group_fit: "Flashcards stage: generate style options, pre-score against a rubric, but the client ticks the final choice"}
  - {name: "Scheduled skill-discovery automation with sub-agent validation", category: "agents-ops", how_they_sell: "Not sold; Claire (How I AI) runs it Fridays 10:00", unite_group_fit: "Synthex internal ops: weekly review of merged work to propose and validate new skills"}
  - {name: "Loop library / reusable loop templates", category: "agents-ops", how_they_sell: "Free public library plus installable skill, per Berman", unite_group_fit: "low (reference source for Synthex loop templates)"}
tools: ["Claude Code /loop", "Claude Code /goal", "Claude Code routines", "OpenAI Codex automations", "Codex desktop app", "Cursor (cloud agents)", "VS Code", "Zapier MCP", "Hermes agent", "Matthew Berman loop library"]
updated: 2026-10-22
---
# How an amateur learned to loop, with Matthew Berman

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=1iIOGpJXSgQ |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Matthew Berman, AI YouTuber who runs a public "loop library" (as stated) |
| Published | 23/06/2026 |
| Length | 35:11 |
| Evidence tier | Tier 3 creator content. Sponsored by Zapier (both host and guest say they work with Zapier; host gives a referral pitch at 19:48). Guest promotes his own loop library. Much of the episode is reaction to other creators' clips. |

## What the video actually is
- Warner, a self-described amateur, plays clips from other creators about agent "loops" and Berman comments on them.
- Core teaching: a loop is a trigger plus a goal; verifiable goals beat model-judged goals.
- Ends with Warner's own two experiments: a slide-deck redesign loop (weak) and a backend drag-and-drop fix loop (worked, per Warner).
- No code walkthrough of depth; mostly concepts and anecdotes.

## Playbook / method as taught
1. Frame the loop as trigger plus goal (03:27). Triggers: manual, scheduled, or event-driven (e.g. a pull request opening).
2. Prefer a verifiable goal, a hard number or deterministic test, over "LLM as judge" (04:30). Example given: loop until the live thumbnail reaches 10% click-through, or until every page loads under 50 ms (05:07).
3. Model-judged loops (rubric scoring) are acceptable but output still needs human eyes (02:05 to 03:05).
4. Use scheduled automations for recurring work; Codex ships automation templates worth copying (06:09, 07:39).
5. Let the harness manage sub-agents rather than hand-managing them, unless you need parallel validation (09:00, 12:09).
6. In Claude Code, /loop is scheduling on an interval and /goal iterates until a goal is met; they can be combined (14:15).
7. Vague goals such as finishing an undefined feature fail; either write a full spec or accept model judgement (16:30).
8. Cap cost with a token budget, and route planning to a frontier model and execution to a cheaper model (18:18, 23:42).
9. Aesthetic-only loops add little per iteration because models lack taste; a better first prompt plus human feedback may beat iteration (27:09 to 29:17).
10. When the model keeps reporting a fix as done when it is not, a loop that tests its own result until it passes can break the cycle (32:33).

## Offers, pricing and numbers claimed
- Peter Steinberger's loop tweet reached roughly 5 to 6 million views: claimed by Warner and Berman.
- A Codex loop told to clone Excel to feature parity ran about 10 days on billions of tokens, partly gifted by labs: claimed by Berman.
- A 12-hour loop rewriting Hermes agent in Rust because it uses over 1 GB RAM: claimed in a clip by an unnamed creator.
- Berman says he often runs 10 to 15 Codex threads at once and cloud agents lag local by 3 to 5 months: claimed by Berman.
- Unused subscription quota is wasted paid inference: claimed in Theo clip and agreed by Berman (24:54).

## Tools, repos and links named
- Claude Code /loop, /goal and routines; OpenAI Codex automations and desktop app; Cursor cloud agents; VS Code; Hermes agent; Zapier MCP (zapier.com/mcp, stated verbally).
- Sponsor link in description: https://zapier.com/
- Featured videos listed in the description: Matthew Berman (https://www.youtube.com/watch?v=dMrm2jAyrKM, https://www.youtube.com/watch?v=F4a8aMLb678), Nate Herk (https://www.youtube.com/watch?v=EuzYhzB0vbI), How I AI (https://www.youtube.com/watch?v=JoXbk2fm7jM), Greg Isenberg (https://www.youtube.com/watch?v=7clJ8IH784Q), Theo t3.gg (https://www.youtube.com/watch?v=iJVJwmCKW9o).
- Berman's loop library and its skill: URL not in description; unclear in transcript.

## What to reuse for Unite-Group
- **Website-redesign intake:** none directly.
- **Site scan / brand persona:** our suggestion: run the scan as a loop with a deterministic stop (all pages crawled, colours/fonts extracted from N pages, confidence threshold met) rather than stopping when it subjectively looks right.
- **Initial review:** our suggestion: measure baseline numbers (load time, Core Web Vitals, broken links) that become the verifiable goals for the build loop and the before/after report.
- **Flashcards:** the generate-score-refine pattern fits generating style cards, but Berman's point stands: model scoring is not taste. Our suggestion: use rubric scoring only to cull weak options; the client's ticks are the real goal signal.
- **Build:** our suggestion: build loop with hard exit criteria (every page under a load target, zero console errors, accessibility checks pass, matches ticked flashcards) and a token budget per job.
- **AEO/SEO:** our suggestion: post-launch scheduled loop that checks real metrics (CTR, rankings) and proposes changes, mirroring the loop-until-10%-CTR idea.
- **Content / sales:** low.
- Synthex ops: Claire's weekly automation (review merged work, propose skills, validate each with a goal) is a direct template for Synthex's own skill maintenance (our suggestion).

## Cautions
- Sponsored episode; Zapier praise is advertising.
- Token-burn figures come from people with gifted or unlimited tokens; costs for a paying SME agency are unstated.
- Looping until a 10% CTR requires real traffic and publishing; for client sites that means live experiments, which needs client consent.
- Warner's successful drag-and-drop loop is a single anecdote, not evidence of reliability.
- Tool command names (/loop vs /goal) are described as at June 2026 and may change.

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[polsia-ben-cera-nextnewthing-2026-10-22-ingest]]
