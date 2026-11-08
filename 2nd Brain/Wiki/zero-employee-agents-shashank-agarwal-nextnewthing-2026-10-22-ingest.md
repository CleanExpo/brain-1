---
type: wiki
source: "How to Build a $100K/Year AI Business With No Employees — The Next New Thing (YouTube F8hJUVh0jME, published 2026-06-22, 28:28)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Shashank Agarwal"
tags: [catalogue, ai-services, next-new-thing, agents-ops, openclaw, outreach, linkedin, pr, ai-cfo, markdown-crm]
service_ideas:
  - {name: "PR / podcast-booking agent", category: "sales-outreach", how_they_sell: "Internal use: a named agent with its own inbox finds relevant hosts and pitches them; he approves replies", unite_group_fit: "Medium: Synthex PR outreach for client founders, human-approved (our suggestion)"}
  - {name: "LinkedIn engagement agent (comment drafting on ICP posts)", category: "content", how_they_sell: "Internal use: trained on years of his posts and a profile file; proposes about five posts to comment on each day", unite_group_fit: "Medium: Synthex social service for client founders, with a human posting or approving (our suggestion)"}
  - {name: "Autonomous cold-email seller acquisition", category: "sales-outreach", how_they_sell: "Internal use: Apollo for leads, Instantly for warm-up and sequences, ramping from 5 to 50 emails a day", unite_group_fit: "Low for AU without consent controls (our suggestion)"}
  - {name: "AI CFO / forecasting agent", category: "agents-ops", how_they_sell: "Internal use: reads Stripe and the product database, forecasts churn and revenue, drafts founder emails to rising sellers", unite_group_fit: "Medium: internal Unite-Group/Synthex reporting (our suggestion)"}
  - {name: "AI hiring screener", category: "agents-ops", how_they_sell: "Internal use: checks applicants' GitHub and LinkedIn and ranks them", unite_group_fit: "Low (Privacy Act and discrimination risk)"}
tools: ["OpenClaw", "Cursor", "Claude Code", "Discord", "Telegram", "gog CLI (Gmail, Calendar, Drive; name unclear in transcript)", "Google Workspace", "Unipile", "API.market", "Apollo", "Instantly", "Stripe", "Hetzner VM", "Trello", "Wispr Flow", "Granola", "Zapier MCP"]
updated: 2026-10-22
---
# Running a USD 100k/year business with OpenClaw agents (Shashank Agarwal, API.market)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=F8hJUVh0jME |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Shashank Agarwal, founder of API.market (a marketplace for AI models and APIs) and linked to Noveum.ai, per the description |
| Published | 22/06/2026 |
| Length | 28:28 |
| Evidence tier | Tier 3 creator content. Presented by Zapier, with a mid-roll Zapier MCP advert from the host. The guest promotes his own marketplace, and the description links a tools page on the channel's site. Revenue was shown briefly on a Stripe dashboard but not independently verified. |

## What the video actually is
- A screen-share tour of the guest's Discord server, which acts as the agents' base, and the named agents that do PR, LinkedIn, seller outreach, finance, hiring and coordination.
- This is how he runs his own business, not a service he sells. The ideas reach clients only by analogy.
- It is light on exact prompts and set-up, and heavy on architecture and attitude (high autonomy, accept occasional mistakes).
- Host and guest talk over each other a lot. Some tool names are garbled in the captions.

## Playbook / method as taught
1. **01:54** The PR agent finds relevant people (podcast hosts, investors) through web search, then emails them from its own Google Workspace account through a Gmail CLI, avoiding browser logins and robot checks.
2. **03:09** Set up each agent by describing its goal to Cursor or Claude Code, which writes its memory and configuration and gives it the tool access it needs.
3. **04:12** Two memory layers: a shared long-term memory for all agents plus each agent's own memory.
4. **05:12** Each agent has a persona name and its own address. Replies are flagged to him and he says yes or no. Low-stakes outreach is not checked before sending.
5. **06:13** No CRM software. Each agent keeps markdown files (contacts, last touch, re-engage date, pipeline) and checks them on every run to decide follow-ups.
6. **08:04** One Discord server with a channel per agent, so he can talk to each separately and they can talk to each other.
7. **09:03** LinkedIn agent: he fed it thousands of his past posts, his book and a dictated profile file. It finds ICP posts and drafts comments, then he approves them by voice and it posts them. It alerts him when a senior ICP person engages.
8. **12:30** He keeps LinkedIn activity low: roughly five comments and 20–30 connection requests a day.
9. **13:41** Seller outreach agent: Apollo for lead data, Instantly for warm-up and sequences, drafts with follow-ups, and replies answered with docs. He says it is fully autonomous.
10. **17:15** CFO agent: connected to Stripe and the product database, taught forecasting skills by Claude, and spots churn risk and rising sellers. Emails to important people are left as drafts for him.
11. **17:41** Agents run on a cheap VPS. His editor connects to it over SSH so he can fix or extend agents from the desktop.
12. **22:42** Hiring agent: checks candidates' links (GitHub repos, LinkedIn) and produces a ranked recommendation.
13. **23:48** Chief-of-staff agent: logs every agent's tasks and files into Trello. Agents can only move cards to Review, and only he moves them to Done (24:59).
14. **26:45** Use one API gateway so agents can reach many APIs through one subscription (his own marketplace).

## Offers, pricing and numbers claimed
- Almost USD 9,000 last month, over USD 100,000/year, and about two years of trading. Claimed by Shashank Agarwal (Stripe dashboard shown briefly).
- More than 13,000 users. Claimed by Shashank Agarwal and in the description.
- A Hetzner VM at about USD 5/month. Claimed by Shashank Agarwal.
- Email ramp from 5 to about 50 a day. Claimed by Shashank Agarwal.
- He runs agents on a Claude Code plan rather than an API key. Claimed by Shashank Agarwal.
- The business is entirely run by agents. Claimed by Shashank Agarwal, though he still approves replies, comments and important emails.

## Tools, repos and links named
From the description:
- Tools list: https://thenextnewthing.ai/l/shashank-agarwal-tools
- Shashank on X: https://x.com/itsshashank
- Companies: https://noveum.ai/en and https://api.market/
- Zapier: https://zapier.com/ (sponsor)

Named in the transcript: OpenClaw, Cursor, Claude Code, Discord, Telegram, a Google CLI for Gmail, Calendar and Drive (name unclear in transcript), Unipile and a cheaper LinkedIn API (name unclear in transcript), Apollo, Instantly, Stripe, Hetzner (Linode and DigitalOcean as alternatives), Trello, Wispr Flow, Granola, HARO, and Zapier MCP (from the advert).

## What to reuse for Unite-Group
- **Website-redesign intake:** his dictated profile file is a good model for capturing the business owner's story and voice at intake. Record a short voice interview and turn it into a persona file (our suggestion).
- **Site scan / brand persona:** add the owner's past posts and writing to the persona sources, alongside visual style (our suggestion).
- **Initial review:** not covered.
- **Flashcards:** not covered.
- **Build and operations:** the Trello rule that agents can only move work to Review and a human moves it to Done fits Synthex's evidence and done-gate culture. Use it on the client-facing delivery board (our suggestion). Per-agent markdown state is a lightweight pipeline tracker.
- **AEO/SEO:** PR and podcast mentions build the third-party citations that AI answers draw on (our suggestion; not claimed in the video).
- **Content:** a LinkedIn comment-drafting agent for client founders, with a human approving every post (our suggestion).
- **Sales:** low-volume, human-approved outreach to high-value contacts. Keep his rule that messages to important people stay drafts.

## Cautions
- This is his own internal set-up, not a sold service. Results for a client business are unproven.
- Autonomous cold email and DMs: in Australia the Spam Act 2003 needs consent (or inferred consent), sender identification and an unsubscribe in every message. His fully autonomous seller outreach would need redesign before any Unite-Group use.
- LinkedIn automation through third-party APIs may breach LinkedIn's user agreement. He mentions a partner's account being banned.
- Hiring screens by AI: Australian Privacy Act collection rules and anti-discrimination law apply. Keep a human decision and tell candidates.
- Agents emailing under persona names may mislead recipients about who is writing. Disclose the AI sender.
- Quote (Shashank Agarwal, 24:59): agents "can never move anything to the done column".

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[first-index-josh-pigford-nextnewthing-2026-10-22-ingest]], [[agent-retainer-nick-vasilescu-nextnewthing-2026-10-22-ingest]], [[ecc-affaan-mustafa-nextnewthing-2026-10-22-ingest]]
