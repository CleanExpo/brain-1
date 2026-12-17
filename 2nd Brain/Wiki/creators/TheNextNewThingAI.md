---
type: creator-intel
handle: TheNextNewThingAI
name: The Next New Thing
channel_id: UCNZEktrsM5oJZ-MK4jKPMOQ
youtube: https://www.youtube.com/@TheNextNewThingAI
x: "not found on channel page (no candidate)"
read: 2026-12-15
videos_read: 5
---

# The Next New Thing (@TheNextNewThingAI)

**Who:** Interview and demo channel about AI tools and AI businesses; the host runs a podcast and uses agents in his own business (from the videos; details UNVERIFIED). Two videos open with "Presented by Zapier" (sponsored); in the Firecrawl interview he says Firecrawl is not a sponsor and that he is sponsored by a competitor (UNVERIFIED).
**Focus:** Agent tooling, AI-native service businesses, agent prompting and data enrichment.
**Useful for Synthex:** Medium to High. The Firecrawl interview has the best agent-management advice (altitude, context over instructions, daily "what is the most important thing" agent); the investor video is useful for ICP discipline in outreach.

## Videos read
All three crawled at 60,000 chars; full transcripts obtained.
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12 (not captured) | CLI-Anything: Turn Any Software Into a CLI Your AI Agent Can Use | https://www.youtube.com/watch?v=Va7quaLm9PI | Exa crawl, full transcript (short clip) |
| 2026-12 (not captured) | Meet the man funding AI | https://www.youtube.com/watch?v=Ja0FNDuiv_Y | Exa crawl, full transcript (about 25 min) |
| 2026-12 (not captured) | Your agent can scrape the web | https://www.youtube.com/watch?v=6-5ps7sh9wc | Exa crawl, full transcript (about 25 min) |
| 2026-12-08 | Atlas: Find Out Which AI Agent Broke Your Code | https://www.youtube.com/watch?v=NPpauGVSdVg | Exa crawl at 60000-char limit, full narration of a short (about 1k chars) |
| 2026-12-14 | SecurityAudit - Cloudflare's AI Security Audit Only Flags Real Risks | https://www.youtube.com/watch?v=EoM5UX9KQ_c | Exa crawl 2026-12-15, full transcript of a 50-second short (about 2k chars incl. description); the full video it points to (pnZh5PAF3VE) was not read |

## Practices worth copying
Timestamps rough, by position in the transcript (no time codes in the crawl).
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Wrap a desktop app in a command-line interface so any agent can drive it, instead of waiting for an MCP; a hub of prebuilt wrappers exists, or an agent can build one. | Va7quaLm9PI, whole clip | Business-card films (editing tools), Synthex |
| 2 | Prompt "altitude": do not script the steps. State a higher-level goal ("I need sponsors; propose a plan using Firecrawl, the web and my email"), review the plan, correct the last 10 percent with missing context. Raise the altitude one level at a time as trust grows. | 6-5ps7sh9wc, ~9:00-14:00 | Synthex (agent briefs), Unite-Group |
| 3 | Give agents more context up front, not less; cheaper/faster models made more mistakes and cost more time overall, a smarter model with full context finished faster (guest's claim from building his own agent). | 6-5ps7sh9wc, ~10:00-12:00 | Synthex (model choice for agents) |
| 4 | Daily "number one priority" agent: it asks what you think matters most, then you tell it to ignore your answer and give its own, to expose blind spots; accept roughly half the time. | 6-5ps7sh9wc, ~15:00-17:00 | Unite-Group (founder daily brief) |
| 5 | Bottleneck check: ask the agent to analyse your pipeline (counts and conversion per stage), find where you are the bottleneck, and propose how to remove yourself. | 6-5ps7sh9wc, ~17:00-19:00 | Unite-Group, Synthex |
| 6 | Daily competitor comparison bot: finds related tools and produces a side-by-side each day. | 6-5ps7sh9wc, ~20:00-21:00 | Synthex (competitor watch for our brands) |
| 7 | Pre-meeting brief: agent researches the person and their company (profile, public filings) before each call. | 6-5ps7sh9wc, ~3:00-5:00 | Unite-Group, CARSI sales calls |
| 8 | Sponsor/lead enrichment: agent builds a database of who sponsors similar channels, who decides, and contact details; free tier for personal use, paid only when run at volume. Use only publicly sourced business contacts. | 6-5ps7sh9wc, ~1:00-2:00 and ~6:00-8:00 | Synthex (outreach), after privacy review |
| 9 | Test the AI-native content-service idea against real buyers before building: a social-writing tool for CEOs churned in six months, so they asked who has high willingness to pay and low content-quality friction; plaintiff attorneys said yes and financial advisers refused on compliance grounds. | Ja0FNDuiv_Y, ~8:00-11:00 | Unite-Group (vertical choice for marketing services) |
| 10 | Build a lead engine around three explicit ICPs, then triage meetings by ICP; conversion rose from about 5 percent of meetings to 50 percent in a month (investor's own numbers). | Ja0FNDuiv_Y, ~22:00-25:00 | Synthex (ICP discipline), Unite-Group |
| 11 | Agent-first social posting: a posting tool built so an agent writes and schedules it; open-sourced so people try it free then pay for hosting. | Ja0FNDuiv_Y, ~15:00-16:00 | Synthex (internal posting pipeline; model only) |
| 12 | Agents as customers: sell infrastructure (APIs, MCPs for corporate sites) that agents pay per use; websites may become brochures while agents transact. | Ja0FNDuiv_Y, ~13:00-15:00 and ~18:00-19:00 | Unite-Group (watch item: agent-readable sites for our clients' content) |
| 13 | Record each agent session and link it to the commits it produced, so a break can be traced to the instruction that caused it (git blame one level up); a short promo for a tool called Atlas | NPpauGVSdVg, whole short | Unite-Group (agent audit trail), Synthex |
| 14 | Security review by impact, not by volume: use an agent security-audit skill that states the real risk and what a breach would allow (for example unlimited searches against a database), skips noise about intentionally public content, and outputs independently checked, machine-readable findings the agent can act on; still review critical changes yourself | EoM5UX9KQ_c, whole short | Synthex, RestoreAssist, Unite-Group |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Firecrawl | Web scraping and data enrichment for agents | VERIFIED exists with a free tier of 1,000 credits a month, no card needed (https://www.firecrawl.dev/pricing). Claims it returns phone numbers, government or deed data, and its 206,000 stars and 75 million raise: UNVERIFIED |
| CLI-Anything | Turn desktop software into agent-usable CLIs | VERIFIED repo exists with many "agent-harness" folders including blender, gimp, audacity, comfyui, drawio (https://github.com/HKUDS/CLI-Anything) |
| ContactOut, RocketReach | Contact data sources behind Firecrawl | UNVERIFIED |
| Grokbot, Hark, Muse, "Neon", Fable, Opus | Agent environments and models the speakers use | UNVERIFIED |
| Orgo (computers for agents), boat.dev | Agent infrastructure examples | Orgo VERIFIED as "cloud computers for AI agents" (https://www.orgo.ai); the million-dollar-ARR claim UNVERIFIED |
| narrate.social | AI social-writing harness the host's fund tried | UNVERIFIED |
| Zapier | Video sponsor | UNVERIFIED |
| Atlas | Records coding-agent sessions (Claude Code, Codex) and links them to commits | UNVERIFIED (creator statement; promo short) |
| Cloudflare security-audit-skill (github.com/cloudflare/security-audit-skill) | Free open-source multi-phase security audit skill for coding agents | UNVERIFIED (creator statement; repo not opened) |
| Resource Vault (thenextnewthing.ai/Resources) | Creator's own download page | UNVERIFIED, own-promotion link only |

## Claims to check
- Fund raised 50 million in five months; standard deal 500k on a SAFE for 10 percent plus 500k at milestones: UNVERIFIED.
- Product founder at half a million a month revenue in November: UNVERIFIED.
- Abstract API about 100 million revenue and 50 million profit: UNVERIFIED (rumour, stated as such).
- Okta valued at 20 or 36 billion: UNVERIFIED.
- Firecrawl is a 42-person company at 206,000 stars: UNVERIFIED.
- Services spend is six times software spend (quoted from a VC): UNVERIFIED.
- Atlas records sessions from Claude Code and Codex and links each to its commits, shown as a downloadable tool: UNVERIFIED, promo short, no pricing or source given.
- EoM5UX9KQ_c: the skill is from Cloudflare, free and open source, runs multi-phase audits, findings independently verified and machine-readable, and is less verbose than other tools: all UNVERIFIED creator statements. Security review does not guarantee secure code (the creator says so himself).

## Not adopted
- Installing the Cloudflare skill without opening the repo and reading its permissions first: the short gives no evidence; treat as a candidate to evaluate, not a recommendation.
- Scraping personal mobile numbers: privacy and legal risk (Australian Privacy Act), not a practice for Unite-Group.
- Selling an agent suite per industry as a product: conflicts with Synthex being internal only.
- Investment structures, hedge-fund and trading talk: not relevant.
- Immigration law firm and property tax examples: outside our businesses.
- Atlas itself: not adopted yet; a one-minute promo with no evidence. The idea (session-to-commit trace) is logged as practice 13.
