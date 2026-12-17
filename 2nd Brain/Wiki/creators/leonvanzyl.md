---
type: creator-intel
handle: leonvanzyl
name: Leon van Zyl
channel_id: UCtevzRsHEKhs-RK8pAqwSyQ
youtube: https://www.youtube.com/@leonvanzyl
x: "not found on channel page"
read: 2026-12-15
videos_read: 5
---

# Leon van Zyl (@leonvanzyl)

**Who:** Says he has used Hermes Agent since early versions (his words); rest UNVERIFIED.
**Focus:** Hermes Agent setup, memory, skills, bot teams.
**Useful for Synthex:** Medium. A self-owned agent that saves corrected workflows as skills and runs scheduled jobs is relevant to internal marketing routines.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12 (exact date not in extract) | The Hermes Agent Mistake Almost Everyone Makes | https://www.youtube.com/watch?v=S2eIsoLJcRY | Exa crawl, short |
| 2026-12 (exact date not in extract) | The Hidden Truth Inside Hermes Agent: Just 3 Things | https://www.youtube.com/watch?v=Tthmq26ndVU | Exa crawl, short |
| 2026-12 (exact date not in extract) | Hermes Agent: Everything You Need to Know (Full Guide) | https://www.youtube.com/watch?v=SkMIF2PeIGI | Exa crawl at 60000-char limit, full transcript (about 26k chars) read |
| 2026-12-08 | The Secret File That Gives Claude Code a Memory | https://www.youtube.com/watch?v=9-aJLUIfKdc | Exa crawl at 60000-char limit, description only (about 0.5k chars) |
| 2026-12-11 | Qwen 4 Built an App That Runs on Qwen 4. For Free. | https://www.youtube.com/watch?v=WkbLwKPKqV0 | Exa crawl 2026-12-15, full transcript (38-second short, about 1k chars) |

## Practices worth copying
| # | Practice | Video (URL + rough section) | Fits |
|---|---|---|---|
| 1 | Agent = swappable model + plain-text memory/skill files + a running program; files are human-readable and editable | Tthmq26ndVU, whole video; SkMIF2PeIGI, "under the hood" | Synthex |
| 2 | Correct the agent on first run; it saves the corrected workflow as a skill and updates it on later corrections | SkMIF2PeIGI, restaurant booking example (about 2 min in) | Synthex |
| 3 | Turn a learned workflow into a scheduled job (his example: Monday 7am summary) | SkMIF2PeIGI, same section | Synthex |
| 4 | Do not use it as a chat toy; switch on memory, skills and schedules | S2eIsoLJcRY, whole video | Synthex |
| 5 | Isolation and approval: run the agent on a rented server in a container so memories and keys stay off the personal PC; it asks approval before risky steps; logins go through a password manager so the agent never sees the password | SkMIF2PeIGI, security section (about a quarter in) | Synthex |
| 6 | Memory as plain files (USER.md for the person, SOUL.md for behaviour rules such as "be direct, never send an email, message or invite without asking"); download/back them up to a repo; edit or reset them | SkMIF2PeIGI, memory section (middle) | Synthex |
| 7 | Safe inbox routine: ask it to draft replies without sending, find a free hour and book it; run the "learn" command to convert that conversation into a reusable skill, then schedule it every morning | SkMIF2PeIGI, workflow demo (late middle) | Synthex, Unite-Group |
| 8 | Messaging gateway (Telegram etc.) as the front door; second instance on a free local model for zero-cost tasks (goes down when the machine is off) | SkMIF2PeIGI, final section | Synthex |
| 9 | Keep a plain agents.md file as the agent's cross-session memory; add one rule at a time and test it with a trivial rule to see it applied | 9-aJLUIfKdc, whole video (description summary) | Synthex, CARSI, RestoreAssist, Unite-Group |
| 10 | Have a local coding model build a small internal app whose own AI step (reading a photo of a document and flagging a mismatch) calls a free local model through Ollama, so the finished tool has no per-use inference cost | WkbLwKPKqV0, whole short | Unite-Group (small internal checking tools); none for Synthex content work |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Hermes Agent (Nous Research) | Self-hosted agent | VERIFIED this task: https://github.com/NousResearch/hermes-agent (self-improving agent, creates skills from experience, MIT licence) |
| agents.md / CLAUDE.md memory file | Persistent instructions across sessions | (creator statement) UNVERIFIED |
| Qwen 4 (run locally) | Both the coding model and the in-app vision model | UNVERIFIED (creator statement) |
| Ollama | Serves the local model to the app | UNVERIFIED (creator statement) |
| Smol Coder | Coding agent that ran Qwen 4 | UNVERIFIED (creator statement) |

## Claims to check
- Running cost is the host machine plus model inference only: UNVERIFIED.
- Hermes desktop app is about 4.4 GB, a free local model works as a second agent, sponsored by a hosting company (Hostinger): all UNVERIFIED, sponsor video.
- Invoice app built with no inference cost and it caught a $90 mismatch: UNVERIFIED, one demo in a 38-second clip; ignores hardware and power cost.

## Not adopted
- Restaurant booking example: not our business.
- Restaurant invoice checker itself: not our business; only the local-model pattern is noted.
