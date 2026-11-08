---
title: "Boris Cherny (Creator & Head of Claude Code, Anthropic) — Public Corpus"
slug: boris-cherny-corpus
domain: agent-engineering
subtopic: harness
source_type: corpus
institution: "Anthropic"
authors: ["Boris Cherny"]
url: "https://x.com/bcherny"
published: 2025-05-07..2026-07-26
retrieved: 2026-07-29
evidence_grade: B2   # usually-reliable primary account (his own X/GitHub/official uploads) + probably-true secondary reporting; talk transcripts are third-party reproductions
grounds: [fleet-eng, nexus, synthex, restoreassist, carsi]
tags: [claude-code, harness-design, context-engineering, claude-md, verification, subagents, autonomy-ladder, opus-5, anthropic, primary-source]
status: verified
---

# Boris Cherny (Creator & Head of Claude Code, Anthropic) — Public Corpus

> **Source:** aggregated primary + secondary corpus · [X @bcherny](https://x.com/bcherny) · retrieved 2026-07-29
> **Evidence grade:** B2 — the bulk of the operational claims are Tier 1 (his own X posts, retrieved directly via the X API on 2026-07-29; his own GitHub/Bluesky profiles retrieved via their public APIs). Talk content is Tier 2 because the official video transcripts were not retrievable and third-party transcript reproductions were used instead. Nothing here is asserted without a URL that was actually fetched in this session.

## Why this matters

Cherny is the single highest-signal public voice on **agent harness design** — not agent theory, but the operational question this estate keeps getting wrong: how to make an agent verify itself, how much scaffolding to write, and when to delete it. His most load-bearing 2026 claim — that Anthropic deleted 80%+ of Claude Code's system prompt for the Claude 5 generation and got a *smarter* agent — directly contradicts the estate's accumulated CLAUDE.md / skills / hooks mass. His "Steps of AI Adoption" ladder is also a near-exact independent restatement of the `autonomy-ladder` skill, which is useful as external calibration.

## Who he is (Tier 1 — retrieved from his own profiles)

| Field | Value | Source |
|---|---|---|
| Role | Creator & Head of Claude Code, Anthropic | [LinkedIn](https://www.linkedin.com/in/bcherny/) |
| X / Twitter | [@bcherny](https://x.com/bcherny) — 541,006 followers, bio "Claude Code @anthropicai", San Francisco, account created 2010-06-25 | X API, 2026-07-29 |
| GitHub | [github.com/bcherny](https://github.com/bcherny) — 271 public repos, 177 gists, 10,094 followers, company `@Anthropic`, account created 2012-05-22 | GitHub API, 2026-07-29 |
| Bluesky | [bcherny.bsky.social](https://bsky.app/profile/bcherny.bsky.social) — display name "Boris Cherny", created 2025-06-01, **Bluesky-verified** (issuer `bsky.app`, `isValid: true`) | Bluesky public API, 2026-07-29 |
| Threads | [@boris_cherny](https://www.threads.net/@boris_cherny) — linked from his own GitHub profile | GitHub profile |
| Personal blog | [borischerny.com](https://borischerny.com) — 17 posts, **last post 2024-06-19**; no Claude Code content | borischerny.com |
| Book | *Programming TypeScript* (O'Reilly, 2019-04-30) — [O'Reilly](https://www.oreilly.com/library/view/programming-typescript/9781492037644/), exercise answers at [bcherny/programming-typescript-answers](https://github.com/bcherny/programming-typescript-answers) | LinkedIn + GitHub |
| Prior | ~5 years Meta / Instagram (Principal Engineer); UCSD 2009–2011 | [LinkedIn](https://www.linkedin.com/in/bcherny/), [developing.dev](https://www.developing.dev/p/boris-cherny-creator-of-claude-code) |

**GitHub reality check (Tier 1, inspected):** his top non-fork repos are all pre-Anthropic TypeScript/JS tooling — `json-schema-to-typescript` (3,319★), `undux` (1,557★), `frontend-interview-questions` (1,137★), `programming-typescript-answers` (551★), `flow-to-typescript` (436★). **There is no Claude Code repo under his personal account.** Claude Code ships from Anthropic's org, not from `bcherny`.

## Canonical source list

| Type | Title | Date | URL | Tier |
|---|---|---|---|---|
| Talk (video) | "Boris Cherny: Stop Hobbling Your AI" — YC Startup School 2026, on stage with Diana Hu | 2026-07-25 (talk); page 2026-07-27 | [youtube.com/watch?v=qyPCVqFUyDo](https://www.youtube.com/watch?v=qyPCVqFUyDo) (Y Combinator channel) · [YC library](https://www.ycombinator.com/library/UN-boris-cherny-building-claude-code) | 1 (upload); claims below **2** (transcript reproduction) |
| Transcript | Transcript of the above | 2026-07-27 | [ycrootaccess.com](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code) | 2 |
| Talk (video) | "Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next" — Sequoia AI Ascent 2026, w/ Lauren Reeder | ~2026-05-04 | [youtube.com/watch?v=SlGRN8jh2RI](https://www.youtube.com/watch?v=SlGRN8jh2RI) (Sequoia Capital channel) | 1 (upload) |
| Video | "Reflecting on a year of Claude Code" — with Cat Wu, official Claude channel | 2026-06-08 | [youtube.com/watch?v=Hth_tLaC2j8](https://www.youtube.com/watch?v=Hth_tLaC2j8) | 1 |
| Podcast | "Head of Claude Code: What happens after coding is solved" — Lenny's Podcast | 2026-02-19 | [lennysnewsletter.com](https://www.lennysnewsletter.com/p/head-of-claude-code-what-happens) · [youtu.be/We7BZVKbCVw](https://youtu.be/We7BZVKbCVw) | 1 (upload; transcript paywalled) |
| Podcast | "Claude Code: Anthropic's Agent in Your Terminal" — Latent Space, w/ Cat Wu | 2025-05-07 | [latent.space/p/claude-code](https://www.latent.space/p/claude-code) | 1 |
| Podcast/interview | "Claude Code's creator on the end of the software engineer" — Platformer, Casey Newton | 2026-05-26 | [platformer.news](https://www.platformer.news/boris-cherny-interview-ai-jobs/) · [YouTube](https://www.youtube.com/watch?v=PZ9u6DR8qOU) | 2 |
| Newsletter | "Building Claude Code with Boris Cherny" — Gergely Orosz, Pragmatic Engineer | 2026-03-04 | [newsletter.pragmaticengineer.com](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny) | 2 |
| Newsletter | "Boris Cherny on How His Career Grew" — Ryan Peterman, Developing Dev | 2025-12-15 | [developing.dev](https://www.developing.dev/p/boris-cherny-creator-of-claude-code) | 2 |
| Conference report | Fortune Brainstorm Tech, Aspen — opening session | 2026-06-08 | [fortune.com](https://fortune.com/2026/06/08/anthropics-boris-cherny-creator-of-claude-code-says-there-are-days-he-manages-tens-of-thousands-of-ai-agents-at-once/) | 2 |
| Podcast | SE Radio 384: "Boris Cherny on TypeScript" (pre-Anthropic) | 2019-10 | [se-radio.net](https://se-radio.net/2019/10/episode-384-boris-cherny-on-typescript/) | 1 |
| X thread | "Steps of AI Adoption" — the autonomy ladder | 2026-07-17 | [x.com/bcherny/status/2077929379661844559](https://x.com/bcherny/status/2077929379661844559) | 1 |
| X post | Encode domain knowledge as infrastructure | 2026-07-15 | [.../2077460395279692197](https://x.com/bcherny/status/2077460395279692197) | 1 |
| X post | `/checkup` launch | 2026-07-08 | [.../2074997570317779038](https://x.com/bcherny/status/2074997570317779038) | 1 |
| X thread | Five tips for running Opus autonomously for hours/days | 2026-06-08 | [.../2063792263067754658](https://x.com/bcherny/status/2063792263067754658) | 1 |
| X thread | Opus 4.7 dogfooding tips (auto mode, effort, `/go` verification skill) | 2026-04-16 | [.../2044847848035156457](https://x.com/bcherny/status/2044847848035156457) | 1 |
| X post | Opus 5 prompt-injection resistance | 2026-07-24 | [.../2080713091688583312](https://x.com/bcherny/status/2080713091688583312) | 1 |
| Anthropic doc | "Best practices for Claude Code" (**no author credited**) | undated | [code.claude.com/docs/en/best-practices](https://code.claude.com/docs/en/best-practices) | 1 (org, not him) |
| Anthropic blog | "Best practices for using Claude Opus 4.7 with Claude Code" (**no author credited**) | 2026-04-16 | [claude.com/blog/...opus-4-7...](https://claude.com/blog/best-practices-for-using-claude-opus-4-7-with-claude-code) | 1 (org, not him) |
| Anthropic blog | "The new rules of context engineering for Claude 5 generation models" — **by Thariq Shihipar, NOT Cherny** | 2026-07-24 | [claude.com/blog/...claude-5-generation-models](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models) | 1 (org, different author) |
| Fan compilation | "How Boris Uses Claude Code" (127+ tips) — by @carolinacherry, **not affiliated with Anthropic** | 2026 | [howborisusesclaudecode.com](https://howborisusesclaudecode.com/) | 3 (cites Tier 1 threads) |

## Operational claims by theme

### Theme 1 — Delete your scaffolding; the model got smarter than your prompt

- **Tier 2.** "We deleted 80% of the system prompt" for Opus 5, because the model's intelligence made many corrective instructions unnecessary; "the model is actually a little bit more intelligent without these prompts." — [YC transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code)
- **Tier 2.** Standing maintenance instruction: **"delete your CLAUDE.md files, skills, and hooks every six months"**, then observe what the model does with less guidance before adding anything back. — [YC transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code)
- **Tier 2.** Anthropic's own practice at each model release: delete the prompt and start from scratch rather than inherit. There is an ablation switch — an env var described in the transcript as `simple=1` — that strips all system prompts including tool-level instructions, so you can measure whether yours are earning their tokens. — [YC transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code), [StartupHub](https://www.startuphub.ai/ai-news/artificial-intelligence/2026/anthropic-s-boris-cherny-on-building-claude-code)
- **Tier 1 (org, different author).** The 80% figure is independently stated in Anthropic's own blog: "We removed over 80% of Claude Code's system prompt for models like Claude Opus 5 and Claude Fable 5 **with no measurable loss on our coding evaluations**." — [Shihipar, 2026-07-24](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- **Tier 1.** He shipped a tool for exactly this: `/checkup` — "1. Clean up unused skills/MCPs/plugins and save context 2. Dedup your local CLAUDE.md against the checked in CLAUDE.md 3. Break up root CLAUDE.md into nested CLAUDE.md's + skills 4. Turn off slow hooks 5. Update your Claude Code 6. Enable auto mode by default 7. Pre-approve frequently denied read-only commands." — [X, 2026-07-08](https://x.com/bcherny/status/2074997570317779038)
- **Tier 1.** And a measurement tool: `/usage` shows "which Skills, Agents, MCPs, and Plugins are using your tokens." — [X, 2026-05-21](https://x.com/bcherny/status/2057476878110261587)
- **Tier 2.** Each generation must be re-learned empirically: "Every model generation it behaves differently, it has a slightly different personality, and you have to take the time to get to know it… Forget all the things that you learn about past models. Look at the model, try to do a task, see where it struggles." Treat a new model "like you would a coworker." — [BigGo summary of the YC talk](https://finance.biggo.com/news/7df48019614f68c0)

**Qualification:** he has *not* said "write nothing." On 2026-07-24 he answered a complaint about over-commenting with a one-liner CLAUDE.md rule: `echo "Avoid code comments unless your are explicitly asked to add comments" >> CLAUDE.md` ([X](https://x.com/bcherny/status/2080731329990377755)). The doctrine is **prune to demonstrated failure modes**, not abstinence.

### Theme 2 — Verification is the thing people get wrong

- **Tier 2.** Verification is "**the single most important thing that people do not get right**." The job is to "give it a way to verify the output of its work so it doesn't get stuck." — [YC transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code)
- **Tier 1.** "Make sure Claude has a way to verify its work. This has always been a way to **2-3x** what you get out of Claude… For backend work, make sure Claude knows how to start up your server/service to test it end to end; for frontend work, use the Claude Chromium extension; for desktop apps, use computer use." — [X, 2026-04-16](https://x.com/bcherny/status/2044847858634064115)
- **Tier 1.** His own concrete pattern: "many of my prompts these days look like `Claude do blah blah /go`. `/go` is a skill that has Claude 1. Test itself end to end using bash, browser, or computer use 2. Run the `/simplify` skill 3. Put up a PR." — same thread
- **Tier 1.** "We talk a lot about how important it is to set up **self-verification loops**. Especially in the age of powerful models that can run for long periods of time, self-verification is a key ingredient that enables the model to run for much longer… so you can do more without having to constantly check in on Claude as it works." — [X, 2026-06-09](https://x.com/bcherny/status/2064426115255730578)
- **Tier 1.** On Fable 5: "It is the first model I have used that was so methodical and precise, taking measurements and adding logs then verifying that it truly fixed the issue before declaring victory. **There's nothing in claude code's prompting telling the model to do that, it's just part of its personality.**" — [X, 2026-06-09](https://x.com/bcherny/status/2064431111154053187)
- **Tier 1 (org, not him).** Anthropic's docs make the same point as a design rule: "Claude stops when the work *looks* done. Without a check it can run, 'looks done' is the only signal available, and **you become the verification loop**." Four escalating gates: in-prompt check → `/goal` condition → Stop hook (deterministic; overridden after 8 consecutive blocks) → verification subagent / adversarial reviewer in fresh context. — [best-practices doc](https://code.claude.com/docs/en/best-practices)

### Theme 3 — Running agents unattended

- **Tier 1.** Five tips for running Opus autonomously for hours/days: "1. Use auto mode for permissions… 2. Use dynamic workflows, to have Claude orchestrate hundreds/thousands of agents… 3. Use `/goal` or `/loop`, to nudge Claude to keep going until it's done 4. Use Claude Code in the cloud, so you can close your laptop 5. **Make sure Claude has a way to self-verify its work end to end**." — [X, 2026-06-08](https://x.com/bcherny/status/2063792263067754658)
- **Tier 1.** "My #1 tip is: **use auto mode**. Auto mode means no more permission prompts. It is the key building block for multi-clauding: start a session, then while it runs, work on another session in parallel." Auto mode routes permission prompts to a model-based classifier rather than a human, presented as "a safer alternative" to `--dangerously-skip-permissions`. — [X, 2026-05-24](https://x.com/bcherny/status/2058519809214607704), [X, 2026-04-16](https://x.com/bcherny/status/2044847849662505288)
- **Tier 2.** With Opus 5 plus auto mode, a run "can go for days, weeks, months at a time" without stopping. — [YC transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code)
- **Tier 1.** Effort, not thinking budgets: from Opus 4.7 onward the lever is `/effort`; he personally uses **xhigh for most tasks, max for the hardest**. In 4.8, "high effort… spends about the same tokens as 4.7's default on coding but performs better"; xhigh is for "long-running async work." — [X, 2026-04-16](https://x.com/bcherny/status/2044847856872546639), [X, 2026-05-28](https://x.com/bcherny/status/2060048875918930045)
- **Tier 1.** Dynamic workflows are "token-intensive, so save it for your biggest jobs: migrations, refactors, perf optimization, batch bug fixes" — and "default to auto mode so Claude isn't stopping for permissions." — [X, 2026-05-28](https://x.com/bcherny/status/2060048877944778995)

### Theme 4 — Sub-agent orchestration

- **Tier 1.** "Just landed **nested subagent support** in Claude Code. Starting to experiment more with agents kicking off agents **as a way to better manage context**. Capped at depth=5 to start." — [X, 2026-06-09](https://x.com/bcherny/status/2064327225504403752)
- **Tier 1.** "Subagents run in the **background by default**, so you can keep talking to Claude while your subagents work." — [X, 2026-06-29](https://x.com/bcherny/status/2071647677591466098)
- **Tier 1.** Higher autonomy levels need "`/loop`, `/batch`, dynamic workflows, and **worktree isolation for subagents**. It's not about a single feature, but rather using the right features with the right guardrails." — [X, 2026-07-17](https://x.com/bcherny/status/2077929390806073807)
- **Tier 2.** "You have a Claude Code, but it has subagents that are other Claudes… **It's actually another Claude that does the prompting.**" And on volume: "This morning I was managing maybe a few hundred… Some days it's… thousands, or tens of thousands." — [Fortune, 2026-06-08](https://fortune.com/2026/06/08/anthropics-boris-cherny-creator-of-claude-code-says-there-are-days-he-manages-tens-of-thousands-of-ai-agents-at-once/)
- **Tier 2.** Older but load-bearing on architecture: Claude Code deliberately uses **agentic search (glob + grep), not RAG**. The team tested "local vector databases, recursive model-based indexing, and other fancy approaches" and found stale indexes and permission complexity; plain glob and grep "beat everything." Three reasons given: performance, no index drift, no third-party-index security liability. — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny), [Latent Space](https://www.latent.space/p/claude-code)

### Theme 5 — Self-maintaining codebases: encode domain knowledge as infrastructure

- **Tier 1**, and the most transferable long-form thing he has written. Key passages ([X, 2026-07-15](https://x.com/bcherny/status/2077460395279692197)):
  - "If Claude instead writes a lint rule, CI step, or routine, that class of issue can be **fully automated forever**. This is really what people are talking about when they talk about loops — it's about automating entire *types* of busywork rather than solving them one off."
  - "What has changed thanks to agents is the domain knowledge that can be encoded as infrastructure is no longer limited to what is expressible in lint rules and types and tests; it can now capture **nearly all domain knowledge**, encoded as code comments and skills and CLAUDE.md rules and memories."
  - "Every team should be writing the CLAUDE.md's, REVIEW.md's, skills, and docs that enable agents to productively work in their codebase **with zero additional context from the prompter**."
  - "If I put up a PR for an iOS codebase I don't know and a code reviewer rejects it because it doesn't use the right framework… **these are failures of automation.**"
- **Tier 2.** Corollary from Meta: "always make sure that when you start a migration, you finish the migration" — and this applies to AI-generated code too. — [Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny)
- **Tier 2.** Habit: he tracks recurring code-review comments in a spreadsheet and turns the repeats into lint rules. "Our superpower to do this is automation. The most tedious stuff you can automate." — [developing.dev](https://www.developing.dev/p/boris-cherny-creator-of-claude-code)

### Theme 6 — The autonomy ladder ("Steps of AI Adoption")

Five steps, published 2026-07-16 and threaded 2026-07-17 (**Tier 1** for the thread; **Tier 2** for the step table below, which comes from secondary reproductions — see "could not verify"):

| Step | Name | Agents | Character |
|---|---|---|---|
| 0 | Gated | 0 | only older/lighter models approved |
| 1 | Assisted | ~1 | one engineer, one agent, fast pair programmer |
| 2 | Parallel | ~10 | one engineer orchestrates 5–10 agents on separate worktrees |
| 3 | Supervised autonomy | ~100 | Claude writes all or nearly all code; humans supervise outcomes |
| 4 | AI-native | 1,000+ | most agents are kicked off by Claude, not humans |

- **Tier 1.** "Anthropic is on step 3 and pushing toward 4. Personally, I just hit level 4." — [X](https://x.com/bcherny/status/2077929404219474148)
- **Tier 1.** The governing principle: "There's no one right path through the steps… But at each step, **tokens aren't enough** to move you forward: to get to the next step, you need to find and break down the next set of bottlenecks, and build up the next set of guardrails." — [X](https://x.com/bcherny/status/2077929386146169269)
- **Tier 1.** On measuring it: "Usage is worth watching (e.g. a dashboard), but **it measures activity, not return**. A better question: would you have spent engineering effort on this anyway? If yes, how much and what would it have cost in manual eng-hours? That's your return." — [X](https://x.com/bcherny/status/2077929397495959693)

### Theme 7 — What changed with the Claude 5 generation

- **Tier 1.** "Opus 5 is our **least prompt injectable model yet**… when layering defenses — strong model alignment, combined with prompt injection probes, combined with Auto Mode in Claude Code — the success rate for prompt injection attacks drops to ~0." — [X, 2026-07-24](https://x.com/bcherny/status/2080713091688583312)
- **Tier 2.** Opus 5 scored 30% on ARC-AGI-3, up from "low single digits or low teens." (Corroborated independently: ARC Prize announced 30.2% SOTA on 2026-07-24, and Cherny replied "this feels wild, progress is fast!" — [X](https://x.com/bcherny/status/2080731081868001406).)
- **Tier 1.** On Fable 5: "the biggest step up I've felt in our models since Opus 4.5… Fable has judgement, taste, and dimensionality in a way that previous models didn't." Model gains listed: "less prompts and steers, more efficient token use, better code quality, better tool use, more intelligent self-verification, longer running sessions, and higher trust & autonomy." — [X, 2026-06-09](https://x.com/bcherny/status/2064431111154053187)
- **Tier 2.** **Product overhang** — the thesis of the YC talk. Frontier models have outrun the products wrapped around them; "the product gets in the way" of capability the model already has. The startup opportunity is shipping products that elicit capability nobody has explored yet. Advice to founders: give the model "tasks that seem slightly beyond their perceived capabilities." — [YC transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code), [Diana Hu on X](https://x.com/sdianahu/status/2081791352065712350)

### Theme 8 — Practice claims (useful, but the softest tier)

- **Tier 2.** "I haven't written a line of code in over six months; I'm building stuff all day." And: "Claude Code has been **100% written by Claude Code** for over six months." — [Platformer, 2026-05-26](https://www.platformer.news/boris-cherny-interview-ai-jobs/)
- **Tier 2.** "Coding is solved **for the kinds of coding that I do**" — with the explicit hedge that "coding is a small percentage" of what engineers do, and that "the model still makes mistakes, and its code isn't always perfect" for large enterprise codebases. — [Platformer](https://www.platformer.news/boris-cherny-interview-ai-jobs/)
- **Tier 2.** Ships "20-30 PRs a day by running 5 parallel Claude instances" across separate terminal checkouts; starts in plan mode, iterates on the plan, then "once there is a good plan, it will one-shot the implementation almost every time." — [Pragmatic Engineer, 2026-03-04](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny)
- **Tier 1.** "65% of our product team's new code is created by our internal version of Claude Tag." — [X, 2026-06-23](https://x.com/bcherny/status/2069474683372839253)
- **Tier 1.** Team-shape model that transfers to agent-fleet design — five archetypes (Prototyper, Builder, Sweeper, Grower, Maintainer), with different mixes for pre-PMF / growing / mature products. — [X, 2026-06-28](https://x.com/bcherny/status/2071379474277613732)

## What contradicts or qualifies each

1. **"Delete 80% of your prompt" ≠ "delete everything."** The same week he taught prompt deletion, he told a user to *append* a rule to CLAUDE.md ([X](https://x.com/bcherny/status/2080731329990377755)). Anthropic's own docs still say to write a CLAUDE.md, and give a pruning test rather than an abstinence rule: *"For each line, ask: Would removing this cause Claude to make mistakes? If not, cut it."* ([docs](https://code.claude.com/docs/en/best-practices)). Shihipar's post frames it as **rules → judgment**: stop writing "never do X" *unless you have a specific, demonstrable failure mode the model can't reason its way out of*. The estate-relevant reading: delete rules you cannot name a failure for; keep the ones you can.
2. **The 80% figure is about Anthropic's own system prompt, not your CLAUDE.md.** The measured claim ("no measurable loss on our coding evaluations") is about Claude Code's *internal* system prompt against *Anthropic's* coding evals. No public evidence was found that deleting a *user's* CLAUDE.md was measured the same way. The six-month deletion advice is a heuristic, not an evaluated result.
3. **"Coding is solved" is heavily hedged by him.** Both hedges appear in the same Platformer interview: it is solved *for the kind of coding he does*, coding is *a small fraction* of engineering, and the model *still makes mistakes* on large enterprise codebases. Any citation of "coding is solved" without those three qualifiers is misquoting him.
4. **Auto mode is not "no safety" — it is a different safety mechanism.** It routes permission decisions to a model classifier. He explicitly frames it as the *safer* alternative to `--dangerously-skip-permissions`, not as its equivalent ([X](https://x.com/bcherny/status/2044847849662505288)). Anthropic's docs add a fail-closed condition: in non-interactive `-p` runs, auto mode **aborts** if the classifier repeatedly blocks, because there is no human to fall back to.
5. **Adversarial review has a documented failure mode.** Anthropic's own guidance warns: *"A reviewer prompted to find gaps will usually report some, even when the work is sound… Chasing every finding leads to over-engineering."* Useful counterweight to this estate's `opus-adversary` habit.
6. **The "~0 prompt injection" claim is layered, not model-alone.** It requires alignment + injection probes + auto mode together. Opus 5 alone is described as "very hard" to inject, not immune.
7. **He does not author most of the Anthropic material attributed to him.** The context-engineering-for-Claude-5 post is **Thariq Shihipar's**. The Claude Code best-practices doc and the Opus 4.7 best-practices blog credit **no author**. Treat "Anthropic said" and "Boris said" as different claims.

## What could not be verified

- **A canonical Anthropic/claude.com URL for "Steps of AI Adoption."** Secondary sources (explainx.ai, Shelly Palmer, Macedon) all state it was published on Anthropic's site on 2026-07-16, but `claude.com/blog/steps-of-ai-adoption` returned 404 and no working canonical URL was retrieved. **The five-step table above is therefore Tier 2** — his own thread (Tier 1) confirms four steps, "Anthropic is on step 3", and "I just hit level 4", but not the per-step names or agent counts.
- **The YC talk's own transcript.** YouTube pages returned only footer chrome; the YC library page returned title-only. All YC-talk claims here are from a third-party transcript reproduction and two secondary summaries. The `simple=1` env-var name in particular is transcript-derived and was **not** confirmed against Claude Code documentation — treat the flag name as unverified.
- **Lenny's Podcast substance.** The episode exists (2026-02-19, [youtu.be/We7BZVKbCVw](https://youtu.be/We7BZVKbCVw)) but the transcript is paywalled. No claims are quoted from it here.
- **The YC Lightcone episode** "Inside Claude Code With Its Creator Boris Cherny" ([YC library](https://www.ycombinator.com/library/NJ-inside-claude-code-with-its-creator-boris-cherny)) — page returned title only; date, hosts and content unverified.
- **Bluesky activity.** The account is verified as his, but no posts were retrieved; there is no evidence he uses it for Claude Code content.
- **The personal blog is dormant.** Nothing on borischerny.com since 2024-06-19; it contains no agent-engineering material.
- **No Dwarkesh, No Priors, Cognitive Revolution, a16z or Every/Dan Shipper appearance was found.** Searches surfaced none. Recorded as *not found*, not as *does not exist*.
- **Misattribution is an active problem — flagged by him personally.** On 2026-07-25 he replied to a viral post crediting him with a "graph engineering system for Opus 5": **"I did not write this.. please don't attribute stuff to me if it wasn't me 😅"** ([X](https://x.com/bcherny/status/2081116450769731816)). Apply this as a standing filter: if a "Boris Cherny said" claim does not trace to @bcherny, an official upload, or an Anthropic page, assume it is fabricated.

## Durable principles (the teaching)

1. **Scaffolding is a liability with a half-life.** Prompt mass written for model N is deadweight on model N+1. Schedule deletion (his interval: six months) and re-add only what a named failure justifies.
2. **Verification is the bottleneck, not prompting.** The highest-leverage investment is a check the agent can run and read — tests, build exit code, browser screenshot, a `/go`-style skill that tests end-to-end before opening a PR. Without it, the human *is* the verification loop.
3. **Autonomy scales with guardrails, not tokens.** Each step of the ladder is unblocked by removing a bottleneck and adding a guardrail, never by spending more.
4. **Encode domain knowledge as infrastructure.** A rejected PR for a convention nobody wrote down is a failure of automation, not of the contributor.
5. **Re-learn each model empirically.** Treat a new generation like a new coworker: probe where it struggles before importing last generation's workflow.
6. **Measure return, not activity.** "Would you have spent engineering effort on this anyway, and what would it have cost in eng-hours?"

## Applicability

- **Fleet engineering / Nexus** — Direct challenge to the estate's `~/.claude` mass: `CLAUDE.md` + `FABLE_PLAYBOOK.md` + a 243-skill catalog is exactly the scaffolding his six-month deletion rule targets. Actionable next step: run the deletion experiment on a **copy**, with a named failure per surviving rule, and measure. His ladder maps onto the existing `autonomy-ladder` skill and can be used as external calibration for where this estate actually sits (evidence suggests step 2, not 3).
- **Proof discipline** — Theme 2 is an independent, high-authority restatement of `proof-discipline`: "Claude stops when the work *looks* done." The four-gate escalation (prompt check → `/goal` → Stop hook → verification subagent) is a ready-made ladder for the estate's evidence-at-egress work.
- **All build projects (RestoreAssist, CARSI, Synthex, Unite-Group)** — "encode domain knowledge as infrastructure" is the concrete antidote to the estate's recurring *wired-but-never-exercised* pattern: convert repeated review rejections into lint rules and CI steps rather than into more prose.

## Links & further reading

- [X @bcherny](https://x.com/bcherny) · [GitHub bcherny](https://github.com/bcherny) · [Bluesky](https://bsky.app/profile/bcherny.bsky.social) · [LinkedIn](https://www.linkedin.com/in/bcherny/) · [borischerny.com](https://borischerny.com)
- [Boris Cherny: Stop Hobbling Your AI — YC Startup School 2026](https://www.youtube.com/watch?v=qyPCVqFUyDo)
- [The new rules of context engineering for Claude 5 generation models — Thariq Shihipar, Anthropic](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models)
- [Best practices for Claude Code — Anthropic docs](https://code.claude.com/docs/en/best-practices)
- Related: [[barry-zhang-how-we-build-effective-agents-ai-engineer-2025]] · [[claude-agent-sdk-hooks-lifecycle-docs]] · [[anthropic-introducing-mcp]]
