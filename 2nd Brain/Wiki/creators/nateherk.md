---
type: creator-intel
handle: nateherk
name: Nate Herk | AI Automation
channel_id: UC2ojq-nuP8ceeHqiroeKhBA
youtube: https://www.youtube.com/@nateherk
x: nateherk (candidate, UNVERIFIED; matches creator name, found on channel page)
read: 2026-12-15
videos_read: 4
---

# Nate Herk | AI Automation (@nateherk)

**Who:** AI automation educator; builds business tools with Claude Code and Codex (from the videos). Anything further UNVERIFIED.
**Focus:** Claude Code usage limits, model choice, agent-built business software.
**Useful for Synthex:** High. Usage-limit and model-routing habits apply to running many internal agents cheaply.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12-02 (channel latest) | Get ChatGPT and Codex on your desktop (partner ad) | https://www.youtube.com/watch?v=_gnKuGCk850 | Exa crawl, full transcript (short) |
| not captured | Unfortunately, Never Hitting Your Claude Limit is Too Easy | https://www.youtube.com/watch?v=H2nWsau3ItE | Exa crawl at maxCharacters 60000, full transcript (all 5 tips) |
| not captured | (third target) | https://www.youtube.com/watch?v=A_bVS6B_Ll8 | Exa crawl FAILED twice ("unknown error": default-limit crawl, then the 60000 re-crawl). No transcript, no description. |
| 2026-12-09 | Claude's New Rules of How to ACTUALLY Prompt it | https://www.youtube.com/watch?v=epWzsTTrEBQ | Exa crawl at 60000-char limit, description only (about 2.3k chars) |
| 2026-12-14 | Instant Outbound Campaigns That Actually Work (Here's Why...) | https://www.youtube.com/watch?v=jkyNtE7BXlc | Exa crawl 2026-12-15, full transcript (40-second sponsored short, about 1.2k chars) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Run /usage first to see what eats the limit (skills, subagents, MCP servers) and apply its suggested fixes; flip day/week view to tell a bad day from a trend | H2nWsau3ItE, tip 1 | Synthex |
| 2 | Do not run the biggest model on routine work; use a plan-with-big-model, execute-with-small-model mode; choose the model at session start (switching mid-chat loses the cache); effort level is safe to change mid-session | H2nWsau3ItE, tip 2 | Synthex |
| 3 | Keep subagents one-task-then-finish rather than idle; idle subagent caches expire sooner than main-chat caches, so parallel idle workers re-pay context | H2nWsau3ItE, tip 3 | Synthex agent fleet |
| 5 | Set a default subagent model (Sonnet or Haiku for simple work) instead of inheriting the main chat's expensive one; creator found subagents were 47% of his usage | H2nWsau3ItE, tip 3 | Synthex agent fleet |
| 6 | Keep loops and /goal runs bounded: they fire on a schedule or between prompts and resend full context, so give each a specific stop condition and a check-in interval, especially overnight | H2nWsau3ItE, tip 3 | Synthex scheduled agents |
| 7 | Keep conversations small: set auto-compact earlier (he cites 400k tokens versus about 967k default), /clear or hand off when the next prompt would make sense in a fresh session, and expect the main-chat cache to expire after about an hour idle | H2nWsau3ItE, tip 4 | Synthex |
| 8 | Skip viral token savers without testing: he cites a terminal-output compressor tested as making tasks about 7.6% more expensive, and a "caveman" style skill saving little beyond one instruction to answer concisely; turn off unused MCP servers and keep routing maps accurate | H2nWsau3ItE, tip 5 | Synthex |
| 9 | Check settings/usage for free limit resets before they expire (max/ultra plans, he says) | H2nWsau3ItE, tip 5 | Unite-Group |
| 4 | Single-goal build loop: give the agent one goal (research options, plan, build, self-test), then add human feedback on what feels wrong and re-run | _gnKuGCk850, whole video | RestoreAssist (own tooling), Unite-Group |
| 10 | Give a clear finish line plus your taste, then check once at the end, not after every step | epWzsTTrEBQ, point 1 | Synthex, Unite-Group |
| 11 | When output looks shallow, raise the effort setting before adding more instructions | epWzsTTrEBQ, point 2 | Synthex |
| 12 | Prompt with goal, why it matters and what done looks like; keep fixed steps only where order truly matters | epWzsTTrEBQ, point 3 | Synthex, CARSI, RestoreAssist |
| 13 | State a time or token limit in the task so the model can delegate to subagents | epWzsTTrEBQ, point 4 | Synthex |
| 14 | One-sentence campaign brief: the agent builds the outbound sequence while a data tool finds the real decision maker, verifies the email and pulls a current business signal (for example a fresh job advert) to open the message, instead of a generic scraped inbox | jkyNtE7BXlc, opening to middle | Synthex (own outreach only, see Not adopted) |
| 15 | Turn the finished campaign into a reusable skill with industry and city as inputs, so the same system reruns for any niche in minutes | jkyNtE7BXlc, end | Synthex, Unite-Group |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| /usage command | Per-device breakdown of usage by skills, subagents, MCP | VERIFIED: https://code.claude.com/docs/en/costs (page documents /usage and its session/plan usage view) |
| opusplan mode | Big model in plan mode, small model for execution | VERIFIED: https://code.claude.com/docs/en/model-config (table lists opusplan as opus during plan mode then sonnet for execution) |
| Codex in ChatGPT desktop app | Scheduling-tool build (paid partner video) | UNVERIFIED |
| "GPT 62 Astra" | Model Codex ran on | UNVERIFIED |
| Opus (subagent delegation, token awareness) | Aware of its own token and time use | (creator statement) UNVERIFIED |
| Clay | Finds business owner, verifies email, surfaces business signals | UNVERIFIED, sponsor claim |
| Free prompt-audit skill from Anthropic | Scans a setup for costly anti-patterns | (creator statement) UNVERIFIED |

## Claims to check
- 96% of 2.37B tokens were cache reads, but only 40% of API-priced cost: UNVERIFIED, self-measured.
- Fable request about 3.5x an Opus request; Opus about 2.5x Sonnet: UNVERIFIED, self-measured.
- Default Pro-plan model changed from Sonnet to Opus in September: UNVERIFIED.
- Main-chat cache lasts an hour, subagent cache 5 minutes, adjustable by a TTL setting: UNVERIFIED (docs page crawled did not show it in the excerpt read).
- One developer burned 76% of a weekly limit in under a day: UNVERIFIED, social-post anecdote.
- Telling Claude to double-check made each task 23% more expensive; a reviewer on every step 89% more, no accuracy gain - UNVERIFIED.
- Anthropic published guidance and a free skill for these anti-patterns (not opened) - UNVERIFIED.
- Claude Code emailed 50 business owners from one sentence, and the data tool made emails relevant (Miami med spas, Denver plumbers, Austin tattoo shops named): UNVERIFIED, sponsor claim; no reply or conversion numbers given.

## Not adopted
- Partner ad for Codex desktop app: paid promotion.
- His own paid-community tools (session handoff skill, "Cache Keeper" mod) are pitched via his community: not adopted, UNVERIFIED.
- Background subagent status-line cost fixed in an update dated 4 November 2026 (about 99% cheaper), and RTK / JetBrains / Questma test results: UNVERIFIED claims.
- Comment-for-skill lead magnet: not needed; use the vendor's own page if wanted.
- Clay-sponsored cold outbound to scraped business owners: paid sponsor product (no new spend) and unsolicited commercial email carries legal risk in Australia; not adopted without Phill's decision.
