---
type: creator-intel
handle: austin.marchese
name: Austin Marchese
channel_id: UCFeFVytEkT8kaqPCJZGFswg
youtube: https://www.youtube.com/@austin.marchese
x: not found on channel page
read: 2026-12-15
videos_read: 5
---

# Austin Marchese (@austin.marchese)

**Who:** Says he ran engineering teams at JP Morgan and that A16Z invested in his last startup (his statements, UNVERIFIED).
**Focus:** Practical Claude skills, AI security hygiene, personal-agent comparisons.
**Useful for Synthex:** High. The skill-design rules (code for facts, AI for creativity, sub-agents for fan-out) and the prompt-injection checklist apply directly.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| n/a (not in crawl) | Your Claude Setup Has A Security Problem (And How to Fix It) | https://www.youtube.com/watch?v=KPaI1IpyZOk | Exa crawl, transcript excerpt (~5k chars) |
| n/a | 7 Claude Skills, But They Get Increasingly More Powerful | https://www.youtube.com/watch?v=qUApfGl0Xgk | Exa crawl, transcript excerpt (skills 1-3 of 7 only) |
| n/a | Claude Duet vs Grok Bot: Which Should You ACTUALLY Use? | https://www.youtube.com/watch?v=7697mRwbgk0 | Exa crawl, transcript excerpt |
| 2026-12-09 | Everything You Know About Claude Plugins Is OUTDATED | https://www.youtube.com/watch?v=ErWXbg3ac-Q | Exa crawl at 60000-char limit, full transcript (about 19k chars); mid-roll sponsor segment is an advert |
| 2026-12-11 | Stop Watching Tutorials - Build These 5 Projects to 10x Your Claude Setup | https://www.youtube.com/watch?v=OopVmTQMh_s | Exa crawl 2026-12-15, full transcript (about 17 minutes, not cut); Anthropic-sponsored segment is an advert |

Re-crawled at 60,000 chars: full text returned for all three; the middle of the security video (product attack vector) and skills 5-7 were skimmed only. Sponsor segments (Bird, a payments platform, a hosting platform) are adverts.

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Skill-design rule: use AI for creative problems with many good answers, use code for questions with one right answer. Example: a domain-search skill that runs a script to confirm availability because the model will wrongly say a domain is free. | https://www.youtube.com/watch?v=qUApfGl0Xgk (skill 1, opening) | Synthex, Unite-Group |
| 2 | Add "launch sub agents" in a skill to split a big list across parallel Claude instances (e.g. 1,000 domains over 10 agents for roughly 10x speed). | same, skill 1 | Synthex (bulk keyword/competitor/page checks) |
| 3 | "Research person" skill: combine external research (LinkedIn, Twitter, Instagram via a research toolset) with internal context (email, Slack, call transcripts) and output a visual breakdown, not a text wall, so the user can verify. | same, skill 2 | Unite-Group (meeting prep), CARSI |
| 4 | "Competitor research" skill built on the same research tools, aimed at how a whole company operates. | same, skill 3 | Synthex |
| 5 | Prompt-injection hygiene for an AI workspace: audit every connector, memory and plugin; treat anything that reads stranger content (email) and can send data out as the risk. Also unique passwords, 2FA on email, and a family safe word against voice clones. | https://www.youtube.com/watch?v=KPaI1IpyZOk (attack vectors 1-2) | Unite-Group |
| 5b | "Lethal trifecta" check (attributed to Simon Willison in the video): private data plus untrusted content plus a way to send things out. Gmail connected to an AI workspace ticks all three. Rule he uses: protect what is business critical, build the rest for speed. | https://www.youtube.com/watch?v=KPaI1IpyZOk (attack vector 1) | Unite-Group |
| 5c | Verify by a trusted route before big moves (type the real address, use verified channels, insist on a verified-domain email); apply least privilege across tools. Case: Binance wallet team compromised via a malicious paid ad and a fake job interview, per the video. | same (attack vector 2) | Unite-Group |
| 5d | Optional deep audit: run an uncensored model on an air-gapped isolated machine, only on your own code, have it write a findings report, and fix on the normal machine. He says the basics get you about 95% of the way. | same (end) | none (see Not adopted) |
| 4b | KB-answer skill: raw folder plus wiki folder (table of contents) as a knowledge base, and a skill that answers only from it and flags gaps; can be scoped to one source. Team admin tool cites sources. | https://www.youtube.com/watch?v=qUApfGl0Xgk (skill 4) | Synthex, CARSI |
| 4c | Further skills in the set: verify-resource (check AI output), sync-external-data (keep data current), and improve-system (reviews past corrections and suggests skills or context, flags contradictions in the knowledge base, with real-time suggestions approved or denied by the user). Treat the system as maintenance debt. | same (skills 5-7, partly skimmed) | Unite-Group |
| 4d | Competitor research via screenshots and annotation of competitor pages rather than AI summaries, producing a visual microsite with concrete actions. | same (skill 3) | Synthex |
| 6b | Switching rule: use the "undeniable test" (is the new tool clearly better enough to justify switching?); otherwise stay with the tool you already use. Agents with their own storage and email versus threaded contexts is the key design difference. | https://www.youtube.com/watch?v=7697mRwbgk0 (end) | Unite-Group |
| 8 | Audit connectors every so often: judge value per tool, not total tools; switch off what you do not use, and name the connector in each skill so the model does not guess. Source: he cites Anthropic data that loading only needed tools raised accuracy of a large model from 49 to 74 percent. | https://www.youtube.com/watch?v=ErWXbg3ac-Q (about 5-20 percent) | Unite-Group, Synthex (MCP estate) |
| 9 | Avoid routing big documents through the model twice (fetch, read, write back). Prefer file passing between services, or have the model write a script that moves the data outside the model. | same (about 40-55 percent) | Synthex (data pulls), Unite-Group |
| 10 | Four-question plugin test: how many tools does a task need, are descriptions distinct, does it return only what is needed, and is someone paid to maintain it. | same (about 60-75 percent) | Unite-Group (choosing connectors) |
| 11 | Design a plugin around a complete job rather than one button per endpoint; write tool descriptions like a brief to a new hire; return only what matters; make error messages say what to do next; use your own plugin daily. Example given: one vendor's two-tool design cut about 1.17 million tokens of tool definitions to about a thousand. | same (about 80-100 percent) | Unite-Group (internal plugins), Synthex |
| 6 | Pick a personal agent by product interface and by guardrails, not hype; interface feel affects what you try. | https://www.youtube.com/watch?v=7697mRwbgk0 (category 1-2) | none |
| 12 | Curated creator feed: pick a short list of high-signal creators across platforms and build one scrollable feed of their output instead of using social apps. | https://www.youtube.com/watch?v=OopVmTQMh_s (opening, ~0-8%) | Unite-Group (this creator-intel wiki is a version of it) |
| 13 | Scoped expertise skills: a board-of-advisors skill built from saved public material, with three levels (ask the whole board, ask one person, ask one book with exact quotes). Narrower context beats more context; the source is checkable. | OopVmTQMh_s (~8-30%) | Unite-Group, CARSI (course source grounding) |
| 14 | Access map for a shared knowledge base: one file lists which folders are public; everything unlisted is private, enforced at folder level rather than by a "do not share" instruction. Add a search page and an export button, then tell people to search before asking you. | OopVmTQMh_s (~32-50%) | Unite-Group, CARSI, RestoreAssist (staff Q&A) |
| 15 | Staff question-answer bot in team chat that answers only from approved material, says "I don't know" otherwise, and logs every question and answer so an admin can audit it. | OopVmTQMh_s (~50-68%) | Unite-Group |
| 16 | Chief-of-staff layer: a scheduled skill reads agent sessions, chat, call transcripts and goals; lists high and low priority items, keeps a running log, drafts plans for review, and starts work only after approval. Start minimal; drop it if it does not help. Email deliberately left out as noise. | OopVmTQMh_s (~68-95%) | Unite-Group, Synthex |
| 17 | One agent thread per area of work (marketing, product) kept pinned, with a parent thread above them that hands tasks down. | OopVmTQMh_s (~70-80%) | Unite-Group, Synthex |

Repeats #4b (knowledge base with raw and wiki folders) and #4c (improve-system) in part.

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| BuildPartner.ai | Research toolset/plugin for Claude Code | VERIFIED as to existence and function: site says its plugin reads saved Claude conversations, spots corrections, suggests skills or rules, and changes nothing without approval (https://buildpartner.ai, opened this task). His specific claim that it supplies LinkedIn/Twitter/Instagram research tools: UNVERIFIED (not on the page excerpt read). |
| Claude Duet, Grokbot, Meta Muse, ChatGPT Dots | Personal agents compared | UNVERIFIED |
| 1Password, haveibeenpwned.com | Password manager and breach check | UNVERIFIED |
| Claude plugins (connectors, skills, sub-agents), MCP connectors, MCP file-upload enhancement | Subject of the video | UNVERIFIED (creator statement) |
| Blotato | Social posting and Instagram comment-to-DM automation, used from Claude (sponsor) | UNVERIFIED, sponsor claim |
| Cloudflare two-tool MCP design | Example of compact tool design | UNVERIFIED |
| BuildPartner.ai (his own plugin, claims 6,000+ users) | Used by him for web and content research | UNVERIFIED for the user count; see earlier row for the site check |
| Opus 5.5 | Model rated best for 80-90% of uses | UNVERIFIED |
| Claude desktop app with Code tab (parallel sessions, live preview), Claude artifacts, Claude Tag (Slack), Claude scheduled tasks | Build environment for the five projects | UNVERIFIED, sponsor claim (Anthropic-sponsored segment) |
| BuildPartner.ai chief-of-staff template and feed | His own product, templated setups | UNVERIFIED, own promotion |

## Claims to check
- Microsoft outage over 24 hours; Binance $6.3 billion stolen; US air travel halted by a cyber attack - UNVERIFIED, treat with caution.
- Elon Musk said Grokbot is not as good as Opus 5.5 - UNVERIFIED.
- A16Z report says AI agents are now the main users of the internet - UNVERIFIED.
- Accuracy rose from 49 to 74 percent when only needed tools were loaded: UNVERIFIED (his citation of Anthropic).
- Connector instructions now load as short summaries instead of in full: UNVERIFIED.
- MCP file uploads let services pass files without going through the model context: UNVERIFIED, described as new and not yet universal.
- A two-hour transcript could add about 50,000 tokens when passed twice: UNVERIFIED, illustrative.
- One popular plugin cost 65 times more tokens than an equivalent; Cloudflare's API has over 2,500 endpoints (about 1.17 million tokens if exposed one by one): UNVERIFIED.
- Blotato Instagram DM setup gained over 50 followers and leads in under 7 days; discount code offered: UNVERIFIED, sponsor claim.
- Stanford research finds models struggle with information buried in the middle of long context: UNVERIFIED, cited without a link.
- Coinbase CEO posted about a chief-of-staff agent setup on 7 November: UNVERIFIED.
- Claude desktop app works with any paid Claude plan from Pro: UNVERIFIED, sponsor claim.
- BuildPartner has over 5,000 users and the creator built a $30M+ startup: UNVERIFIED, self-reported.

## Not adopted
- Public Claude artifact for sharing a knowledge base: our private data must not go on a public link; use only for material already cleared for the public.
- Chief of staff starting work automatically after one approval: ours stays inside release gates and human merge.
- Uncensored model analysis of own setup (mentioned at end of security video): conflicts with Unite-Group safety rules.
- Image-generation advantage of Grokbot for party posters: Synthex visuals must go through the grounded real-images pipeline.
- Automated Instagram comment-to-DM funnels with email capture (Blotato sponsor segment): a sponsored social tool and outbound automation; needs founder approval and a privacy review before any use.
- Giveaway, executive program and paid-tool promotion in the video: not relevant.
