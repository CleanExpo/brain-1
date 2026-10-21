---
type: wiki
source: "First look: How agents manage WordPress — The Next New Thing (YouTube U4k67VOKaEU, published 2026-10-18, 16:21)"
integrated: 2026-10-22
creator: The Next New Thing
guest: "John Turner"
tags: [catalogue, ai-services, next-new-thing, website, wordpress, mcp, landing-pages, membership]
service_ideas:
  - {name: "Agent-managed WordPress builds and edits (WPVibe)", category: "website", how_they_sell: "Listed in the Claude and ChatGPT connector directories; free plan of 100 tool calls a day, paid plans for heavier use", unite_group_fit: "Strong: build and maintenance path for redesign clients already on WordPress, without re-platforming (our suggestion)"}
  - {name: "Conversion landing pages with countdown and exit pop-ups", category: "website", how_they_sell: "Shown as one-prompt features; Andrew notes whole agencies once sold exit pop-ups", unite_group_fit: "Medium: add-on to redesign or campaign pages; pop-up leads sent to email tools via Zapier webhooks (our suggestion)"}
  - {name: "Membership / course sites on WordPress plugins", category: "website", how_they_sell: "Agent installs LifterLMS and drafts a course outline and modules", unite_group_fit: "Medium: possible fit for CARSI-style course pages (our suggestion)"}
  - {name: "Ongoing AI website maintenance subscription", category: "website", how_they_sell: "A website keeps changing after launch, so customers come back for SEO, blogs and edits", unite_group_fit: "Medium-high: post-build care plan (our suggestion)"}
tools: ["WPVibe", "Vibe AI WordPress plugin", "WordPress", "Claude (browser)", "ChatGPT", "MCP", "LifterLMS", "WP Code", "Google Analytics MCP", "Google Search Console MCP", "Zapier webhooks", "Mailchimp"]
updated: 2026-10-22
---
# WPVibe: letting Claude or ChatGPT build and manage a WordPress site (John Turner)

| Field | Value |
|---|---|
| URL | https://www.youtube.com/watch?v=U4k67VOKaEU |
| Channel | The Next New Thing (host Andrew Warner) |
| Guest | John Turner, founder of WPVibe |
| Published | 18/10/2026 |
| Length | 16:21 |
| Evidence tier | Tier 3 creator content. Presented by Zapier. The founder is demoing his own product and offers a 15% discount for a year. Andrew says WPVibe is not a sponsor. |

## What the video actually is
- A live demo of WPVibe, an MCP connector that lets chat agents edit a WordPress site.
- In the demo it swaps a header image for video, builds a landing page, adds a countdown and exit pop-up, and builds a membership course.
- It covers why you would stay on WordPress instead of vibe-coding a new site, plus the ownership and cancellation question.
- The landing page initially rendered with empty sections and took another prompt to fix.

## Playbook / method as taught
1. **00:54** One prompt in browser Claude turned a static header into a video background. He prefers the browser because most users find the terminal intimidating (01:05).
2. **01:39** Connect it from the official Claude or ChatGPT directory, sign up free and connect the site. For other agents, give them the MCP URL from the docs (02:10).
3. **02:39** Short prompts make the AI improvise. Expect to iterate.
4. **04:16** The tool takes its own screenshots, so the agent can spot layout gaps, such as an unclosed tag that left space empty.
5. **04:57** For a "true" landing page, remove the header and navigation and add a countdown for urgency.
6. **06:00** Add an exit-intent pop-up with a 10% code. For a lead magnet, post the captured leads to Mailchimp through Zapier webhooks (06:45).
7. **07:12** Membership: the agent checks for a membership plugin (LifterLMS was already installed), drafts an outline and builds the modules. Test gating in an incognito window. Write an outline first and supply real content, because otherwise the content is guessed (08:30).
8. **11:36** Reuse vetted plugins instead of rebuilding them, especially for paid membership. Custom tweaks go through WP Code snippets, which can be turned off and are error-checked.
9. **12:39** For analytics-driven changes, run a GA or Search Console MCP alongside WPVibe. One agent reads the data and the other changes the page.
10. **13:41** Ownership framing: WPVibe does the work, your agent does the thinking, and the site is a house that stays built. Changes stay if you cancel.

## Offers, pricing and numbers claimed
- WordPress runs about 40% of websites. Claimed by Andrew Warner and John Turner.
- Free plan: 100 tool calls a day with no features blocked. Paid plans for heavier use, prices not stated. Claimed by John Turner.
- 15% off any paid plan for a year for viewers. Claimed by John Turner.
- A user in South Africa built a site in 2 hours. An anecdote from John Turner.
- Exit pop-up builds were once expensive, agency-level work. Andrew Warner's view.

## Tools, repos and links named
- WPVibe: https://wpvibe.ai (from the description)
- Vibe AI WordPress plugin: https://wordpress.org/plugins/vibe-ai/ (from the description)
- Zapier: https://zapier.com/ (sponsor)
- Named in the transcript: LifterLMS, WP Code, Google Analytics and Search Console MCPs, Mailchimp, Lovable, Cloudflare (as alternatives), Claude, ChatGPT, Grok-based bot, Hermes.

## What to reuse for Unite-Group
- **Website-redesign intake:** record the current CMS and whether the client wants to keep it. Clients already on WordPress can get a redesign without migration risk (our suggestion).
- **Site scan / brand persona:** not covered.
- **Initial review:** the agent's self-screenshot loop is a cheap visual QA step to reuse in our build checks (our suggestion).
- **Flashcards:** not covered.
- **Build:** for WordPress clients, Synthex could drive changes through an MCP like this and keep vetted plugins for bookings, membership and forms, instead of rebuilding them (our suggestion). Strip navigation from campaign landing pages.
- **AEO/SEO:** pair an analytics MCP with a site-editing MCP so changes follow measured behaviour (our suggestion; WPVibe does not do this natively).
- **Content:** blogs and SEO edits as ongoing maintenance.
- **Sales:** the hands-and-house framing answers the "am I locked in?" objection for a care plan (our suggestion).

## Cautions
- This is a founder demo. Generated course content and copy were guesses, and the client must supply real content.
- Exit pop-ups and countdowns: Australian Consumer Law prohibits false urgency and misleading discounts. A countdown must be tied to a real deadline (our caution).
- Connecting third-party MCPs to a client's live site means handling credentials and access. Use client-owned accounts and least privilege.
- Lead capture to Mailchimp must meet the Spam Act 2003 consent rules and the Privacy Act collection notice.
- Quote (John Turner, 13:41): "we are the hands, your agent is the brains".

Related: [[website-revamp-with-claude-tjin-2026-10-19-ingest]], [[ai-service-ideas-catalogue]], [[impeccable-paul-bakaus-nextnewthing-2026-10-22-ingest]], [[omnisend-mcp-email-agent-nextnewthing-2026-10-22-ingest]]
