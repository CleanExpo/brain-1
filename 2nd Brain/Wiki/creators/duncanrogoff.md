---
type: creator-intel
handle: duncanrogoff
name: Duncan Rogoff | Learn Claude Code
channel_id: UC37JpWP5PxLSma2lh79HU9A
youtube: https://www.youtube.com/@duncanrogoff
x: none found (no candidate on channel page)
read: 2026-12-15
videos_read: 5
---

# Duncan Rogoff | Learn Claude Code (@duncanrogoff)

**Who:** Says in the video he is a former art director (brands he names include Apple, PlayStation, Nissan) who now runs a Claude Code learning community. Self-description only: UNVERIFIED.
**Focus:** Claude Code workflows, agent types, planning before building, web design.
**Useful for Synthex:** Medium. The "ramble then plan mode" intake and the agent-type taxonomy map to how Synthex briefs and routes agent work; the rest is beginner-level.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-11-30 (channel latest) | 7 Types of AI Agents You Can Build in Claude | https://www.youtube.com/watch?v=EvE-V_hPsa8 | Exa crawl, full transcript (short) |
| not captured | Claude Now Joins Your Google Meet Calls | https://www.youtube.com/watch?v=sN8vHTaUYos | Exa crawl, full transcript (short) |
| not captured | The Most Valuable Claude Code Training You'll Ever Watch | https://www.youtube.com/watch?v=7fQU-3e7zh0 | Exa crawl at maxCharacters 60000, full transcript |
| 2026-12-06 | What Anthropic's Engineers Do That You Don't | https://www.youtube.com/watch?v=Gzwe5lgFwMw | Exa crawl at 60000-char limit, full transcript (about 18k chars) |
| 2026-12-14 | I Tested Fable 5.2 vs GPT-6.3 Astra on 7 Creative Use Cases | https://www.youtube.com/watch?v=qdVZLppBw9w | Exa crawl 2026-12-15, full transcript (about 24k chars, 20:43 video) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | "Ramble" intake: speak the idea aloud into Claude for 10-15 minutes, then force four answers: desired outcome, what the output looks like, what counts as done, what is good enough. Narrow scope with "if it could only do one thing well, what is it?" | 7fQU-3e7zh0, opening section | Synthex, Unite-Group |
| 2 | Start every build in plan mode so the plan is reviewed as text before tokens are spent building | 7fQU-3e7zh0, setup section | All |
| 3 | Use the strongest model for the creative/planning step and a cheaper one for execution (creator says Opus is the cheaper alternative to his pick) | 7fQU-3e7zh0, setup section | Synthex |
| 4 | Have Claude research the audience's own language (competitor/category sites) and repeat it back in copy; then add visual references (e.g. Pinterest) before design | 7fQU-3e7zh0, research and references sections | Synthex, business-card films |
| 5 | Seven-agent taxonomy: router (triage inbound), tool agent (one MCP action, e.g. log to Notion), skills agent (repeatable workflow), parallel agents (research side by side), sequential chain (design then polish), human-in-the-loop (hold final send for approval), orchestrator above all | EvE-V_hPsa8, whole video (~1 min) | Synthex, Unite-Group |
| 7 | Reference folder: save 5 or so screenshots of styles you like into a references/ folder, then have a subagent analyse them and bake the look into the plan and an HTML design system (colours, fonts, motion, spacing) saved in the working folder for reuse across all marketing assets | 7fQU-3e7zh0, middle | Synthex, business-card films |
| 8 | Review the plan as text, leave comments on individual items, add a "push yourself, find creative interaction" note, then accept with auto mode; plan includes audience research (ages, pains, dream outcomes, doubts) | 7fQU-3e7zh0, middle | Synthex |
| 9 | Ship a minimum viable version and gather feedback; before that, review as a first-time visitor (is the headline clear, where is the call to action, does every visual point to it) and fix in 5-15 minutes of follow-up prompts | 7fQU-3e7zh0, late | Synthex, CARSI |
| 10 | Placeholders first, then ask Claude to use available third-party image/video services (it asks before spending); he budgets roughly 5-10 dollars of generation per site | 7fQU-3e7zh0, middle | Synthex (must route via our owned-reference image pipeline, not direct providers) |
| 11 | Publish via a private GitHub repo linked to Vercel so every change auto-updates the live site | 7fQU-3e7zh0, late | Synthex (we already do this; deploys remain behind our release gates) |
| 12 | Package a process you are happy with into a reusable skill ("launch site": research product and audience, design, build, GitHub, Vercel) by describing it by voice | 7fQU-3e7zh0, end | Synthex, all |
| 6 | Meeting-to-proposal flow: live notes, task list with owners, proposal drafted and queued after a call (beta product he describes) | sN8vHTaUYos, whole video | Unite-Group (sales ops), UNVERIFIED availability |
| 7 | Run agents on a hosted container, not the laptop, so nightly loops (for example "bucket yesterday's feedback, fix the high-confidence ones") keep going when the lid is shut | Gzwe5lgFwMw, first section | Synthex, Unite-Group |
| 8 | Reach the agent through a channel that shows only the messages it chooses to send (Slack, email, phone alert) rather than the full transcript; he runs an alert job that pings only on big Claude/OpenAI releases | Gzwe5lgFwMw, about a quarter in | Synthex |
| 9 | Skills in three layers: a specific description, step instructions, and saved scripts. Have the agent write a script once, keep it in the skill folder, run it each time; keep skills small and composable | Gzwe5lgFwMw, middle | Synthex, CARSI, RestoreAssist |
| 10 | After any output that needs a fix, ask whether it is a one-off or should go into the skill forever; if forever, update the skill so the next run starts better | Gzwe5lgFwMw, middle | Synthex |
| 11 | Run the built-in health check weekly; keep CLAUDE.md a short index that points to skills (lazy loading) instead of a long rule list | Gzwe5lgFwMw, about two thirds in | Synthex, all projects |
| 12 | Review harness written as code: a plain loop fans out over every item, three sub-agents judge each from different angles, only items all three agree on reach the human (his example: 94 transcripts to 11 moments) | Gzwe5lgFwMw, final section | Synthex (content QA), RestoreAssist |
| 13 | Blind model bake-off: give two models the identical brief at the same effort setting, hide which output is which, judge, then reveal and record wall time, tokens and dollar cost next to the quality verdict. Cost and time decide as much as quality | qdVZLppBw9w, opening and throughout | Synthex, Unite-Group (model routing choices) |
| 14 | Test creativity with open, odd briefs (one-run games, simulations, a short film in code) rather than routine tasks, since both models already handle routine work | qdVZLppBw9w, opening | none (benchmark style only) |
| 15 | Have the agent screen-record the final run of each test so results can be reviewed and shown without re-running | qdVZLppBw9w, middle | Synthex (proof for demos) |

qdVZLppBw9w also repeats the plan-then-build theme of #2 only in passing; nothing else new.

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Claude Code (desktop app, plan mode) | Building sites/apps | UNVERIFIED (not opened) |
| Subagents | Delegated work in own context window, returns summary only | VERIFIED: https://code.claude.com/docs/en/sub-agents (page states this and that subagent requests count toward usage limits) |
| Notion via MCP | Logging client records (example) | UNVERIFIED |
| "Claude Meetings" (Google Meet) | Live drafting during calls | UNVERIFIED |
| "Fable 5.2" model, Opus, Sonnet | Creative planning model choice | UNVERIFIED |
| Claude Code on the web (hosted containers) | Keeps agents running when the laptop is closed | UNVERIFIED (creator statement) |
| Claude Tag (Slack) | Hand tasks to Claude from Slack and see only its chosen messages | UNVERIFIED (creator statement) |
| Doctor health-check command in Claude Code | Reviews install, settings, unused skills and MCPs, CLAUDE.md bloat | UNVERIFIED (creator statement) |
| GPT-6.3 Astra (OpenAI) | Faster and cheaper creative builds than Fable 5.2 in his tests | UNVERIFIED (creator statement) |
| Claude Fable 5.2 | Compared head to head; he previously called it the most creative model | UNVERIFIED (creator statement) |
| Nano Banana 3 with Claude Code | Mentioned at the end as a way to build a brand | UNVERIFIED (end-card promotion, not discussed) |

## Claims to check
- Claude Meetings exists, is in beta and is limited to team and enterprise plans: UNVERIFIED.
- Karpathy habitually talks to Claude Code by microphone for 10-15 minutes: UNVERIFIED (second-hand).
- "Fable 5.2 is the most creative model": UNVERIFIED opinion.
- Site build time "under an hour" versus two weeks by hand: UNVERIFIED, self-reported.
- Anthropic removed over 80% of Claude Code's built-in instructions in July and still passed its coding tests (attributed to an Anthropic engineer's blog post): UNVERIFIED.
- Claims about how Anthropic engineers work (cloud boxes, Slack, 70 to 80% of work outside the terminal) come from a round table he summarises: UNVERIFIED second-hand.
- Prices of the two models are "about equal" on input and output; cached input is about half the price for Fable: UNVERIFIED.
- Astra vs Fable timings and costs on the same briefs (for example 11.5 minutes and about 2.21 dollars against 3 hours and 28 dollars for the drone game; 14 against 68 minutes for the city; 14 minutes and 2 dollars against 38 minutes and 14 dollars for the genre game; 16 against 55 minutes and 2 against 20 dollars for the civilisation test; about 1.27 against 11.90 dollars for the short film): all UNVERIFIED, single runs, self-reported.
- Overall result Astra three wins, two ties, no Fable wins, judged by his personal taste with the model shown after viewing: UNVERIFIED, subjective.
- Doctor command checks nine things and runs read-only first: UNVERIFIED. His free templates sit behind a description link (lead capture).

## Not adopted
- Performance-bracelet website demo: consumer hardware concept, no fit.
- Community/course funnel (Claude Code Club) and a video-editing system pitch: his own sales pitch.
- Google Meet and image-service tools named: Higgsfield, Pinterest, GitHub and Vercel plugins (UNVERIFIED, not opened).
- qdVZLppBw9w games, 3D city and mini operating system builds: demos of model capability, not marketing-agency work; no practice taken beyond the bake-off method. His 9-dollar community offer and mention of using Nano Banana 3 for brand images: promotion, and AI-made brand images are not adopted.
- Auto-commenting across 13 other communities three times a day to climb a leaderboard: not adopted; it is attention farming and risks looking like spam.
