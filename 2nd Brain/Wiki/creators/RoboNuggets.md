---
type: creator-intel
handle: RoboNuggets
name: Jay E | RoboNuggets
channel_id: UCgscS8mBsQZ5sFRkJIFWD7Q
youtube: https://www.youtube.com/@RoboNuggets
x: "robonuggets (candidate, UNVERIFIED; matches channel name). trq212 is likely a guest or referenced engineer, UNVERIFIED."
read: 2026-12-15
videos_read: 5
---

# Jay E | RoboNuggets (@RoboNuggets)

**Who:** Creator who says he spent over a decade with brands and has a data-science master's, and leads an AI business community (his statements, UNVERIFIED); sells the Robonuggets community and a tool called Rubric.
**Focus:** Claude Code for non-technical business owners: agents, skills, safe autonomy.
**Useful for Synthex:** High. The five-category setup upgrade, deny-list reversibility test, verification prompt and six skill levels are directly reusable for our agent operating rules.

Coverage: all three crawled at 60,000 characters and read in full (about 7k, 14k, 20k characters). Auto-captions garble names ("Entropic" is Anthropic, "Barry Jean" is Barry Zhang).

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| not in crawl | Build your FIRST AI Agent with Claude (in 5 mins) | https://www.youtube.com/watch?v=7cX9Jqgi7_I | Exa crawl, full transcript |
| not in crawl | Anthropic Just Revealed the NEW Rules of Claude Code | https://www.youtube.com/watch?v=nT_oMAIZ3P4 | Exa crawl, full transcript |
| not in crawl | Anthropic's Engineers Stopped Building AI Agents | https://www.youtube.com/watch?v=IMSYKloMFrE | Exa crawl, full transcript |
| 2026-12-08 | People are Doing Crazy Things with Claude (12 Examples) | https://www.youtube.com/watch?v=XGyc4Q7wAVE | Exa crawl at 60000-char limit, full transcript (about 12k chars) |
| 2026-12-09 | Anthropic Just Launched Claude EXPLORE (All You Need to Know in 3 Mins) | https://www.youtube.com/watch?v=W3vSpFSgNcA | Exa crawl 2026-12-15, full transcript (3:47 video) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | One folder is the agent's home with a CLAUDE.md handbook; brain-dump by voice and let Claude interview you until it knows how to work; connect existing apps by telling the agent to connect rather than configuring by hand. | 7cX9Jqgi7_I, 8-55% | Unite-Group |
| 2 | After a productive session, say "turn this into a reusable skill" so corrections persist; expect heavy feedback at first like training a new hire. | 7cX9Jqgi7_I, 88-100% | Synthex |
| 3 | Steering: use the latest model at medium effort; strip all-caps IMPORTANT and NEVER from CLAUDE.md and skills (can constrain output); run a prompt audit to find what the new model no longer needs. | nT_oMAIZ3P4, 12-30% | Unite-Group |
| 4 | Approvals: use auto mode (classifier approves safe steps) instead of approve-everything or skip-permissions; it is a judgment call, about 1 in 10 dangerous commands still got through in the cited test. | nT_oMAIZ3P4, 30-50% | Unite-Group |
| 5 | Disapproving: deny rules in settings block an action outright and never reach the classifier; reversibility test: if the agent gets it wrong once, can you take it back? If not, add it to the deny list. Have Claude interview you to set the layers. | nT_oMAIZ3P4, 50-68% | Unite-Group |
| 6 | Verifying: for big tasks require a plain-words definition of done, a check per sub-task and the actual output of each check; use a separate reviewer agent (fresh session that did not write the work); review by risk (typos to an agent, user-facing to a person, financial or legal to multiple reviewers). | nT_oMAIZ3P4, 68-85% | Synthex, Unite-Group |
| 7 | Starting sessions: talk to one orchestrator session that starts and reads other sessions and sends unfinished work back; a stronger model as coordinator, cheaper models on threads; an advisor model consulted before committing, when stuck, and before calling done. | nT_oMAIZ3P4, 85-100% | Synthex, Unite-Group |
| 8 | Fewer agents, more skills: one workspace folder, one general agent loaded with well-honed skills, rather than many agent folders. | IMSYKloMFrE, 6-35% | Synthex |
| 9 | Skill ladder: use Anthropic's skill-creator (level 1); do the task once, then "skillify" the session with your corrections (level 2); record your screen while narrating to make a skill for sites with no connector (level 3); skill types beyond step lists: data, artifact/design-system, one-line definition skills (level 4); vet other people's skills with the agent before installing (level 5); occasionally A/B a task with and without a skill to catch instructions that hobble the model (level 6). | IMSYKloMFrE, 35-100% | Synthex, CARSI |
| 10 | Example skill: call notes or transcripts into a one-page proposal, with best past proposals included so layout and tone match. | IMSYKloMFrE, 35-50% | Unite-Group |
| 11 | Before an agent changes settings on a device or system (his router example), have it back up every current setting first, so any change can be undone. | XGyc4Q7wAVE, example 3 (about 60 percent) | Synthex (security-guardrails), Unite-Group |
| 12 | Hand an agent a bulk personal or business data export and ask a narrow question (his example: the Meta "download your information" zip, asking which outside companies report activity to Meta). Idea for a privacy and tracking audit of our own sites and ad accounts. | XGyc4Q7wAVE, example 1 (end) | Synthex, Unite-Group |
| 13 | Let the agent run long in the background on public data (a seven-hour build from many public sources) and review the finished artifact, rather than steering step by step. | XGyc4Q7wAVE, example 9 (about 35 percent) | Synthex (scheduled-agents) |
| 14 | Video walkthrough plus a link as input, and the agent builds a 3D walkthrough of a space (house-move example). Idea only for room documentation. | XGyc4Q7wAVE, example 5 (about 50 percent) | RestoreAssist (idea) |
| 15 | Share useful internal artifacts or dashboards to a company-wide page (Explore) by switching on the show-on-explore option, so staff find tools in one place; only on Team or Enterprise plans per his statement | W3vSpFSgNcA, middle (about 15-30 percent) | Unite-Group, Synthex reporting |
| 16 | Copy a published artifact as a template into your own Claude and adapt it (his examples: onboarding trail map for the first 90 days, a team kudos tracker) | W3vSpFSgNcA, examples (about 50-75 percent) | Unite-Group, CARSI (staff or learner onboarding idea) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Agent Skills (SKILL.md folders; name and description matched against requests) | Core subject of video 3 | VERIFIED https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview |
| Claude Code permission modes: auto mode (classifier reviews actions) | Approvals category | VERIFIED https://code.claude.com/docs/en/permission-modes (page opened this task) |
| Deny rules block in every mode including bypassPermissions | Disapproving category | VERIFIED https://code.claude.com/docs/en/permission-modes (same page) |
| skill-creator, record-a-skill, /doctor prompt audit, /advisor | Skill and setup tooling | UNVERIFIED |
| skills.sh (Vercel), Anthropic marketplace (Notion, Figma, Atlassian) | Finding third-party skills | UNVERIFIED |
| Rubric (his licensed tools), Robonuggets community | Product pitch | UNVERIFIED |
| Opus 5.5, Sonnet, Haiku, "Fable" | Models | UNVERIFIED |
| GrillMe skill by Matt Pocock | One-line interview skill | UNVERIFIED |
| God's Eye View (open-source 3D globe of real planes, ships, satellites), Angio View, Zillow | Example projects built with Claude | UNVERIFIED (creator statement) |
| "Fable 5.2" | Model one creator used for a game | UNVERIFIED (creator statement) |
| Claude Explore (page in Claude sidebar), Claude profiles with usernames | Share artifacts and apps | UNVERIFIED (creator statement; he links https://claude.com/resources/articles/explore-artifacts, not opened this run) |
| Blotato, n8n, Make, ElevenLabs, Apify, Rendo, Rubric | Affiliate and own-product links in the description | UNVERIFIED, sponsor claim |

## Claims to check
- Anthropic went from 2,500 to over 30,000 code changes a day after applying these five updates; "building complete SaaS replacements in days". UNVERIFIED.
- Auto mode blocked a dangerous command at a stated rate (caption reads "189%", garbled) versus 14% caught by humans; about 1 in 10 still passed. UNVERIFIED.
- Over 70 AI platforms adopted the skills open standard; skills launched October of last year. UNVERIFIED.
- Boris Cherny says to delete CLAUDE.md, skills and hooks every six months and see what the model does; Claude Code system prompt cut by 80%. UNVERIFIED.
- His workspace holds about 600,000 files. UNVERIFIED.
- God's Eye View is at about 68,000 GitHub stars and reached number one on trending: UNVERIFIED.
- The Kindle jailbreak post had over 800,000 views; the Roblox-alternative post over 9 million: UNVERIFIED.
- Karpathy filled a map from 31 public sources in about seven hours and now works at Anthropic: UNVERIFIED.
- The Meta data export showed 340 companies reporting activity; Wi-Fi was fixed in about five minutes: UNVERIFIED, anecdotes.
- Explore launched on 2026-12-09 and is unavailable in the EU for now; business plans (Team, Enterprise) get a company page: UNVERIFIED.
- Profiles with usernames are only on the Ultra plan; verification asks for an X or GitHub link: UNVERIFIED.
- Only Anthropic-published items are public so far; he predicts a public app store in the next year: UNVERIFIED, forecast.

## Not adopted
- Jailbreaking a Kindle, replacing a TV's operating system, Bluetooth phone finder, router tinkering: personal gadget hacks, no fit.
- Reverse-engineering Roblox for a child's game and the games examples: outside scope and rights risk.
- 3D heart-scan viewer and Arduino learning app: unrelated domains.
- Downloadable PDF of prompts as a lead magnet: sponsor-style funnel.
- Deleting CLAUDE.md, skills or hooks wholesale: he himself recommends A/B instead; our rules are controlled files.
- Rubric, community and masterclass upsells: sponsor-style product pitches.
- Phone remote control and keeping a computer awake for to-do agents: not an agency need.
- Claiming a public username and publishing to a global Explore page: needs the Ultra plan and is public content; no fit for an internal agency without founder sign-off.
- Skool PDF guide and community, plus affiliate partner links: sponsor-style funnel.
