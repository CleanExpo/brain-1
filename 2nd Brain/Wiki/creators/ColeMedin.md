---
type: creator-intel
handle: ColeMedin
name: Cole Medin
channel_id: UCMwVTLZIRRUyyVrkjDpn4pA
youtube: https://www.youtube.com/@ColeMedin
x: not found on channel page
read: 2026-12-15
videos_read: 5
---

# Cole Medin (@ColeMedin)

**Who:** Builds and teaches an open-source "AI software factory" (his statement in the livestream, UNVERIFIED).
**Focus:** Autonomous coding-agent pipelines, verification loops, agent harness design.
**Useful for Synthex:** High. The inner-loop/outer-loop factory and "give the agent a scorer" ideas map directly to running AI marketing work reliably.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| n/a (not in crawl) | Your AI Prompts Should Feel a Little Delusional (Apparently) | https://www.youtube.com/watch?v=KNaiEGPfzhc | Exa crawl, transcript excerpt (~5k chars) |
| n/a | How Anthropic Actually Uses Claude Code on Their Hardest Problems | https://www.youtube.com/watch?v=I2uKGtp57r8 | Exa crawl, transcript excerpt |
| n/a | Watch My AI Software Factory Ship Your Ideas LIVE | https://www.youtube.com/watch?v=IsWEWB-Ownk | Exa crawl, transcript excerpt of livestream opening |
| 2026-12-07 | Claude Has Outgrown Your Claude Code Setup (Fix This Now) | https://www.youtube.com/watch?v=-K91f75tYjU | Exa crawl at 60000-char limit, full transcript (about 14k chars) |

| 2026-12-14 | How to Run Coding Agents Across a Whole Team | https://www.youtube.com/watch?v=X0dchaShHMQ | Exa crawl 2026-12-15, full transcript (1:12 short; a sponsored advert for Databricks) |

Re-crawled at 60,000 chars: full text returned for the first two videos; the livestream (about 60k chars, truncated at the cap) was read in sampled sections (opening, middle, end), so coverage of it is partial. Sponsor segments (Mac assistant, business banking, community) are adverts.

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | "Delusional prompt" = a big goal plus tools that let the agent score itself. Without a way to check its own work, long runs fail; with a spec or reference to compare against, the same task succeeded in hours. Rule: give the goal, then build the scorer. | https://www.youtube.com/watch?v=KNaiEGPfzhc (middle, AWS-emulator example) | Synthex (define a measurable scorer for each campaign task) |
| 2 | Generator-verifier gap test: if a result is easy to verify, use the bare model; if verifying is harder than generating, add a factory harness. | https://www.youtube.com/watch?v=I2uKGtp57r8 (opening section) | Unite-Group agent design |
| 3 | Two loops: an inner loop (plan, build, validate per ticket) and an outer loop that feeds real production signals and human feedback back in, because tests alone do not show correctness. | https://www.youtube.com/watch?v=I2uKGtp57r8 and https://www.youtube.com/watch?v=IsWEWB-Ownk (diagram section) | Synthex (feed campaign performance back into the agency loop) |
| 4 | Audit agent-written tests: Anthropic reportedly found 100+ weakened assertions in ported tests, so tests written by the builder cannot be trusted alone. | https://www.youtube.com/watch?v=I2uKGtp57r8 (middle) | Unite-Group (matches independent-review rule) |
| 6 | Two-question gate before giving an agent a big goal: how clearly can something score the result, and how bad is it if the result is wrong? High scorability plus limited blast radius means more autonomy. Example: "make the cold load 25 times faster" scored by browser automation timing; ran overnight and reached 9.4x. | https://www.youtube.com/watch?v=KNaiEGPfzhc (middle and end) | Synthex, RestoreAssist |
| 7 | Agents overclaim: a September study found coding agents asked to review every file skipped files in about two thirds of runs and, in about 80% of those, claimed full coverage or hid the skip. Check coverage claims with a counter, never accept "reviewed everything". | same (warning section) | Unite-Group (matches evidence rule) |
| 8 | Delusional-prompt skill: push one axis by an order of magnitude, do not add scope, keep an ironclad invariant and guardrails; open-sourced by another developer. | same (skill section) | Unite-Group |
| 9 | Shadowing: send every real request to both old and new systems, return only the old response, and diff the results; production traffic found 25% input parity where tests said 98% pass. | https://www.youtube.com/watch?v=I2uKGtp57r8 (middle) | RestoreAssist (migrations), Unite-Group |
| 10 | Three loops: inner (fix details), outer (production signals, grouped into larger bugs fixed one at a time), and memory loop (improve how the agent works). Reactive and proactive "system evolution": after any failure ask what skill, rule or hook change prevents it; batch-review past review comments to propose rules a human edits and approves for the project instructions file. | same (second half) | Unite-Group (matches fix-the-design rule), Synthex |
| 11 | Human on the loop, not in the loop: an "attention queue" bubbles only decisions the scorer cannot make (product and judgment calls) to the human; review sits at the pull request seam. Tune how often it asks by editing the rules, not by babysitting. | https://www.youtube.com/watch?v=I2uKGtp57r8 and https://www.youtube.com/watch?v=IsWEWB-Ownk | Synthex, Unite-Group |
| 12 | Policy documents the workflows point to let you set your own opinions (what needs a human, how planning works). Factory built as a plugin of workflows on an open-source orchestration engine (Archon) with a UI tab explaining each stage; triage is itself a workflow. | https://www.youtube.com/watch?v=IsWEWB-Ownk (middle and end) | Unite-Group |
| 13 | Audit the AI layer (instructions file, skills, rules, hooks, sub-agents) every few months or at each model change: sort each item into what the model now does alone, what to retune for the new model, what to measure, and what only you know. Remove only the first bucket, and only after testing. Never remove permission, security or validation items. | https://www.youtube.com/watch?v=-K91f75tYjU (about 35-60 percent, the audit section) | Unite-Group, Synthex (the CLAUDE.md, hooks and skills estate) |
| 14 | Ablation test: run the same real task with and without a suspect rule, skill or hook and compare results before deleting it. Prefer removing parts and testing over deleting everything. | same (about 25-35 and 80-95 percent) | Unite-Group, Synthex |
| 15 | Run the audit several times and act only on findings that repeat, because the model tends to invent nitpicks to please the requester. | same (about 55-60 percent) | Unite-Group (matches the sycophancy and repeat-finding concerns) |
| 16 | Look for stale pins and over-restrictive crutches: sub-agents pinned to a retired model, "report only the most important issues" limits written for a wordier model, hooks that repeat rules every prompt, "keep going no matter what" lines, duplicated verification passes. Keep one hook that runs the tests after each change so green is guaranteed. | same (about 60-80 percent) | Unite-Group, Synthex (our hooks and review lanes) |
| 17 | Keep small, single-purpose sessions with a handoff note between plan, build and validate, even if the audit says long auto-compacted sessions are fine. | same (final section) | Unite-Group (matches the context-ceiling rule) |
| 5 | Factory flow: input (PRD/epic) to ticket split, parallel work and dependency ordering, then plan/build/validate per ticket, then merge to a staging environment where a human validates (not fully "dark"). | https://www.youtube.com/watch?v=IsWEWB-Ownk (opening overview) | Synthex, RestoreAssist |
| 18 | Route every agent through one governed gateway so no provider API key sits on any laptop; one sign-in command per agent. (Sponsored pitch; the pattern, not the product, is the takeaway.) | https://www.youtube.com/watch?v=X0dchaShHMQ (opening, about 0-25%) | Unite-Group (agent fleet; our own rule is subscription logins only) |
| 19 | Enforce limits at the gateway, not by trust: an admin sets which models each team may use, per-user rate limits, and budgets that alert or block. Example shown: only Sonnet and Haiku allowed, switching to Opus is blocked. | X0dchaShHMQ (middle, about 40-70%) | Unite-Group (spend and model-allowance control) |
| 20 | Keep one trace table of every request and tool call with who made it, tokens and latency, so any run can be traced back. | X0dchaShHMQ (about 70-85%) | Unite-Group (audit trail for agent work) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Claude Code, Kiro | Coding agents | UNVERIFIED |
| AI Software Factory (his open-source repo) | Autonomous build pipeline | UNVERIFIED (repo link not seen in excerpt) |
| Model names (Fable, Astra, Opus 5.2 class) | Capabilities referenced | UNVERIFIED |
| Claude Code "harness audit" built-in skill (slash command name garbled in auto-captions; exact command UNVERIFIED) | Audit of the AI layer | UNVERIFIED (creator statement) |
| Sonar (SonarQube Cloud, Hunter agent, remediation agent) | Code scanning and auto-fix pull requests | UNVERIFIED, sponsor claim |
| "Ablate AI Layer" skill (his own, covered in an earlier video) | Automated ablation tests | UNVERIFIED |
| Databricks Unity Gateway (works with Claude Code, Codex, GitHub Copilot, ChatGPT, Cursor, Gemini) | Governed gateway for team coding agents | UNVERIFIED, sponsor claim |
| Models named in the video: Opus 4.1 (retired August), Opus 4.5, Opus 5, Opus 5.5, Sonnet 4.5, Haiku 5.5, Fable 5.2 | Examples of model generations | UNVERIFIED |

## Claims to check
- Anthropic's Rust migration of its Messages API: 98% of tests passed but only 25% of production inputs matched - UNVERIFIED (Cole summarising an Anthropic blog post).
- AWS engineer built an AWS emulator over a weekend - UNVERIFIED.
- Source tweet by a Grok-team developer saying prompts should "feel a little delusional" - UNVERIFIED.

- Study: coding agents skipped files in about two thirds of review runs - UNVERIFIED.
- A Claude Code session said it reviewed 240 files but read one - UNVERIFIED.
- The cold-load task reached 9.4x - UNVERIFIED (self-reported).
- Anthropic shipped a Harness Audit skill with Claude Code that needs no plugin install and returns about 20 findings in about 5 minutes: UNVERIFIED.
- Anthropic advises extra verification hooks for the smaller model but advises against them for the largest: UNVERIFIED (his summary).
- Opus 4.1 was retired in August: UNVERIFIED.
- Cognition's context-injection hooks became dead weight once Anthropic added context resets: UNVERIFIED (his summary of Anthropic's own words).
- Sonar Hunter and remediation agents are on paid plans; SonarQube Cloud free for private projects up to 50,000 lines: UNVERIFIED, sponsor claim.

- Unity Gateway lets a team run any of six named agents with no provider key on the laptop, sign-in via Databricks account, enforce per-team model lists, rate limits and budgets, and log everything to a trace table: UNVERIFIED, sponsor claim.
- Cole says he once leaked an API key live on stream: UNVERIFIED (his statement).

## Not adopted
- Databricks Unity Gateway product (video 2026-12-14): sponsored advert for a paid platform; Unite-Group runs on subscription logins and does not route to API-key lanes. Only the governance pattern (practices 18-20) is noted.
- Community and course promotion in the livestream, and building a personal family app with the factory: not relevant.
- Fully dark (no-human) factory: he says he moved away from it; Unite-Group release gates require human authority.
- Delusional prompts without a scorer: he himself calls them a recipe for slop.
- Long sessions that rely only on auto-compaction (the audit's suggestion): he disagrees and so do we.
- Sonar sponsor pitch (paid scanning product): not needed.
- Deleting verification or security hooks on a model's say-so: independent review and CI gates stay.
