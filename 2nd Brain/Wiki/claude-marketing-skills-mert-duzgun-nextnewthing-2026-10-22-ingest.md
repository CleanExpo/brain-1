---
type: wiki
source: "How Claude Lands Customers — The Next New Thing (YouTube 0wH47SyZ2oQ, published 2026-05-05, 29:59)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "Mert Duzgun"
tags: [catalogue, ai-services, next-new-thing, claude-skills, aeo, llms-txt, structured-data, comparison-pages, domain-research, frontend-design]
service_ideas:
  - {name: "AI-SEO / answer-engine audit and fix (llms.txt, llms-full.txt, robots.txt AI crawler check, pricing.md, HowTo schema, visible last-updated)", category: "seo-aeo", how_they_sell: "Free Claude skill on his marketplace; output is a tiered ROI plan then implementation", unite_group_fit: "High: standard AEO pack inside every website redesign build and as a standalone AEO audit"}
  - {name: "Competitor alternatives / comparison pages", category: "seo-aeo", how_they_sell: "Claude skill that finds competitors and drafts us-versus-them pages", unite_group_fit: "Content add-on after redesign: comparison pages for each client's top competitors"}
  - {name: "Frontend redesign with Anthropic's frontend-design skill", category: "website", how_they_sell: "Free Anthropic skill; demoed by redesigning a Craigslist page", unite_group_fit: "Build stage: use as a base skill, but feed it the client's extracted brand persona to avoid generic output"}
  - {name: "Domain name research (trends, SEO data, availability check)", category: "other", how_they_sell: "Guest's own skill, not yet public at recording", unite_group_fit: "low to medium: add-on for clients launching a new brand or sub-brand"}
  - {name: "Turn a finished chat into a reusable skill (skill-creator)", category: "agents-ops", how_they_sell: "Anthropic skill-creator; then test fresh and fix", unite_group_fit: "Synthex ops: capture each successful redesign job as a skill"}
tools: ["Claude Code", "Claude Code Marketplaces (claudemarketplaces.com)", "ai-seo skill", "Anthropic frontend-design skill", "competitor-alternatives skill", "domain-research skill", "Anthropic skill-creator", "implement skill (git worktrees, guest's own)", "Vercel agent-browser", "Google Trends", "Ahrefs", "whois", "Claude Opus 4.7 1M context", "Idea Browser"]
updated: 2026-10-22
---
# How Claude lands customers: five marketing skills, with Mert Duzgun

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=0wH47SyZ2oQ |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | Mert Duzgun, runs Claude Code Marketplaces, a directory of Claude skills and plugins (as stated) |
| Published | 05/05/2026 |
| Length | 29:59 |
| Evidence tier | Tier 3 creator content. Sponsored by Zapier; Idea Browser mentioned as the guest's sponsor (20:33). Guest demos on his own marketplace site and promotes his own skills. Skills download link is a channel lead-magnet page. |

## What the video actually is
- Live demo of five Claude Code skills on the guest's own site.
- The AI-SEO segment (00:21 to 10:48) is the most concrete and shows real file output.
- Frontend design, comparison pages and domain research are shown more briefly; comparison pages stop at markdown drafts.

## Playbook / method as taught
1. Invoke the skill explicitly by slash command rather than relying on auto-pickup (01:01).
2. Use the highest-effort model setting for audits where quality beats speed (02:02).
3. AI-SEO audit returns tiers: Tier 1 quick wins (pricing.md, HowTo structured data on step pages, visible last-updated dates), Tier 2 structural rewrites (comparison and definition pages), Tier 3 off-site presence (Wikipedia, Reddit) (02:02 to 05:06).
4. Implement Tier 1 in a separate git worktree so the main site stays clean; test on a different local port (06:06 to 07:07).
5. Verify outputs: llms.txt, llms-full.txt, pricing.md and HowTo JSON-LD on the pages (08:08 to 10:09).
6. Frontend-design skill avoids generic gradient-heavy output, but needs design direction and feedback (e.g. keep density, drop the default colour) (10:48 to 16:28).
7. Comparison pages: skill finds direct competitors, proposes angles, recommends one, drafts markdown, then builds pages (16:57 to 20:33).
8. Domain research: choose a direction, then run trends, SEO data and availability checks to a short list (21:00 to 24:49).
9. At the end of any successful long chat, ask skill-creator to turn it into a skill; then run it fresh, find mistakes, fix (25:39 to 28:52).

## Offers, pricing and numbers claimed
- Adding statistics and cited sources boosts answer-engine visibility by 30 to 40%, attributed to "Princeton research": claimed by Warner reading the skill page (00:01).
- Claude's time estimates should be divided by about 20: claimed by Duzgun (05:06).
- A competitor charges about $1,500/month for ads versus his about $1,100/month: claimed by Duzgun.
- Recency is heavily weighted by Perplexity and AI Overviews: claimed in the skill's output.

## Tools, repos and links named
- Skills bundle (channel page): https://thenextnewthing.ai/l/claude-skills-marketplace
- Claude Code Marketplaces: https://claudemarketplaces.com/skills
- Guest on X: https://x.com/mertduzgun
- Sponsor: https://zapier.com/
- Named verbally: Anthropic frontend-design and skill-creator skills, Vercel agent-browser, Google Trends, Ahrefs, whois, Opus 4.7 with 1M context, Idea Browser, competitors Playbooks, Cursor Directory, Skills.sh and TrustMRR.

## What to reuse for Unite-Group
- **Website-redesign intake:** our suggestion: add one intake question, "Do you publish prices?", since pricing.md depends on it.
- **Site scan / brand persona:** our suggestion: the automatic scan should also check robots.txt for blocked AI crawlers, presence of llms.txt, structured data and visible update dates, and record them for the review.
- **Initial review:** reuse the three-tier format (quick wins, structural, off-site) as the shape of our initial review report; it is easy for an SME to read.
- **Flashcards:** the frontend-design demo shows the model drifts to its own house colours. Our suggestion: pass the ticked flashcards and extracted palette as hard constraints to the design step.
- **Build:** ship llms.txt, llms-full.txt, pricing.md (where prices are public), HowTo/FAQ/LocalBusiness JSON-LD and visible last-updated dates as a standard AEO pack in every build. Use worktree-style isolation per change.
- **AEO/SEO:** comparison pages as a follow-on content offer.
- **Content:** add stats and cited sources to service pages (our suggestion, conditional on the claim above being checked).
- **Sales:** low.
- Synthex ops: turn each completed redesign into a skill via skill-creator, then rerun fresh to debug (our suggestion).

## Cautions
- The 30 to 40% figure was read off a skill page with a vague Princeton attribution; not checked.
- Whether pricing.md actually affects AI agent rankings was not shown; the guest himself was surprised by it.
- Comparison pages naming competitors: in AU they must be accurate and not misleading under the Australian Consumer Law; claims about rivals need evidence.
- Two of the skills (implement, domain research) were not public at recording.
- Demos ran on the guest's own well-structured site; results on a messy SME site are untested.

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[agent-loops-matthew-berman-nextnewthing-2026-10-22-ingest]]
