---
type: creator-intel
handle: jonocatliff
name: Jono Catliff
channel_id: UCnzxPyNnn8jk4bHFk3JUBhA
youtube: https://www.youtube.com/@jonocatliff
x: "none found (no x_candidates on channel page)"
read: 2026-12-15
videos_read: 5
---

# Jono Catliff (@jonocatliff)

**Who:** Creator of short AI-for-business tips (all three captures are YouTube Shorts-length, each under 1,000 characters); mentions a self-built tool called "personas".
**Focus:** Short tactical AI tips: image prompts, social research, synthetic market research.
**Useful for Synthex:** Medium. Short, concrete marketing tactics (competitor hook mining, synthetic buyer panels) usable for an internal agency.

Coverage: the three transcripts are complete (they are short; the crawl at 60,000 characters returned the same text as before).

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| not in crawl | AI profile picture: 3 ChatGPT steps so it looks like you | https://www.youtube.com/watch?v=1nW0IaUfB5k | Exa crawl, full short transcript |
| not in crawl | Find viral hooks and outliers on autopilot with Claude and Apify | https://www.youtube.com/watch?v=J0inPudhXJ0 | Exa crawl, full short transcript |
| not in crawl | This free GitHub repo predicts if people will buy | https://www.youtube.com/watch?v=CcT0rHSO-a4 | Exa crawl, full short transcript |
| 2026-12-08 | 5 brand-new GitHub repos that are blowing up right now | https://www.youtube.com/watch?v=VNZTvV2rfG4 | Exa crawl at 60000-char limit, description only (about 0.7k chars; the extract is the intro list of five repos) |
| 2026-12-13 | 8 Claude Code Business Use Cases, Ranked Worst To Best | https://www.youtube.com/watch?v=flj2-nNsN4w | Exa crawl 2026-12-15, full transcript (14:12 video, about 20k chars including description) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Competitor hook mining: connect a scraping platform to Claude, list competitor accounts, let Claude pull their content and surface outliers (hooks and transcripts) instead of paying for a separate tool. | J0inPudhXJ0, whole short | Synthex (content research) |
| 2 | Synthetic buyer panel: have AI personas react in words first ("I would grab this" or "too expensive"), then score the reactions on a 1 to 5 scale, instead of asking a model for a rating directly; his own version shows seven buyer types reacting to landing pages, products and emails before launch. | CcT0rHSO-a4, whole short | Synthex (pre-test copy and landing pages) |
| 3 | Image identity prompt: give two photos (straight and side angle), ask for window lighting not studio lighting, and re-upload the original photo on every retry rather than editing the last output (avoids copy-of-copy degradation). | 1nW0IaUfB5k, whole short | Synthex, Unite-Group (founder portraits; note real-images-only rule, only for real photos of the person) |
| 4 | "Skill to Skill" idea (as described): turn one strong Claude session into steps a free or cheaper model repeats reliably. Worth testing for routine marketing jobs once a Claude session has proven the steps. Only the one-line pitch was read, so the method is not known. | VNZTvV2rfG4, repo 3 of 5 (intro list) | Synthex (cost-and-limits) |
| 6 | Draft-only ad account changes: let the agent build campaigns, ad groups, keywords, ads and assets, but every change lands paused as a draft until a person approves it, so nothing spends money by surprise. | flj2-nNsN4w, Google Ads section (about 63-72%) | Synthex (any paid-media work; matches our approval gates) |
| 7 | Real keyword data first: pull keywords from a research tool (he names Semrush) and import them into the agent, instead of asking the model to guess keywords; then build service pages and posts from the chosen terms. | flj2-nNsN4w, SEO section (about 72-90%) | Synthex (local SEO for client sites), CARSI |
| 8 | Competitor floor: study competitors' best ads and set the bar that your weakest ad must beat their best. | flj2-nNsN4w, dashboards section (about 40-55%) | Synthex (ad and content review) |
| 9 | Dashboards that act: a custom dashboard whose buttons trigger a saved agent skill (for example a message drafter) and show the result in place. | flj2-nNsN4w, dashboards section (about 40-55%) | Synthex (marketing ops dashboards) |
| 10 | Audit an old ad account for wasted spend (his example: a six-year-old account at about $3,000 a month, leaks found). | flj2-nNsN4w, Google Ads section (about 65-70%) | Synthex |
| 11 | Competitor local-SEO teardown: pages, keywords, links, business profile categories, directory listings and who AI answers cite, then copy the strongest pattern and improve it. | flj2-nNsN4w, SEO section (about 85-92%) | Synthex (local SEO and AI search visibility) |
| 5 | Shot-by-shot video breakdown tool (as described): analyse a competitor or reference video scene by scene before making our own. Description only. | VNZTvV2rfG4, repo 5 of 5 | Synthex (content research) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Semrush | Keyword research imported into Claude (his affiliate link, trial offered) | UNVERIFIED, sponsor claim |
| Claude in Chrome | Several parallel chats driving a CRM in the browser where no API exists | UNVERIFIED (creator statement) |
| Google Ads connection for Claude Code | Draft campaigns, audits | UNVERIFIED (creator statement) |
| Instantly, GoHighLevel, Apollo, n8n, Make, Zapier, Vapi, ManyChat, ClickUp, Airtable, Skool | Listed affiliate links in the description | UNVERIFIED, sponsor claim |
| Higgsfield, Venice | AI video for a site background and a trailer example | UNVERIFIED (creator statement) |
| Nova Mira (as spoken) | Bridge between Claude and WordPress | UNVERIFIED (name may be garbled) |
| Apify | Scraping competitor social content through Claude | VERIFIED https://apify.com/pricing (Free plan $0 with $5 included usage per month; MCP server available on every plan) |
| semantic-similarity-rating (pymc-labs) | Turns LLM text reactions into rating distributions | VERIFIED https://github.com/pymc-labs/semantic-similarity-rating (repo exists, Apache 2.0, implements the SSR method from the paper; the 90% figure is not on that page) |
| ChatGPT | Profile image generation | UNVERIFIED |
| Scrape Creators (as transcribed) | The $47 tool he says to avoid | UNVERIFIED |
| "personas" (his own tool) | Seven-buyer reaction panel | UNVERIFIED |
| Neon Clipping, Mobile Agent Testers, Skill to Skill, Mouse MCP, Ria Video (names as transcribed; GitHub repos) | Clip maker, multi-device app tester, session-to-skill converter, Windows mouse control, video breakdown | UNVERIFIED (creator statement; names may be garbled, repos not opened) |

## Claims to check
- Colgate tested the method against a real survey of 9,300 people and reached 90% accuracy. UNVERIFIED.
- Apify's $5 free monthly usage "is enough to scrape 10,000 pieces of content". Apify's pricing page lists one example Actor at $2.30 per 1,000 results, which would make $5 about 2,170 results for that Actor, so the 10,000 figure is not supported by the page for that example (inference; depends on the Actor).
- The $47 price of the paid alternative. UNVERIFIED.
- Upwork earnings of $60,000 ($30k on the platform and $30k off it): UNVERIFIED.
- Google Ads: about $150,000 to $160,000 spend returned $730,000 in his sold business; SEO there drove 50,000 clicks a month and over $500,000 revenue: UNVERIFIED, self-reported and he says tracking began years late.
- Nuremberg AI trailer with 32 million views made in an app called Venice, over 130,000 likes: UNVERIFIED.
- Claims that almost all SEO and Google Ads work can be fully automated, and that one person can outrank whole teams: UNVERIFIED, headline claims.
- Paid community with a seven-day trial, 1:1 consulting and an automation agency are pitched throughout: UNVERIFIED, sponsor claim.
- All five repos are "blowing up" and he uses repo five daily (note: his list numbers it "Ria Video"): UNVERIFIED, repos not opened.
- Clips of YouTube or Twitch links made in about two minutes; testing across about 20 devices: UNVERIFIED.

## Not adopted
- Mouse MCP (AI controls a Windows mouse and keyboard): broad machine control, conflicts with our guardrails; not for use without a security review.
- Auto-clipping other people's YouTube or Twitch streams: rights and brand fit unclear for an internal agency.
- AI-generated profile pictures: Unite-Group's real-images-only rule applies to Synthex visuals; keep to real photo references.
- Cold email at scale from scraped lists (Instantly, Google Maps and LinkedIn data): spam and privacy risk, outbound sending is a gated action for us.
- Upwork freelancing, selling to freelancers and the community upsell: not Unite-Group's model.
- Claude in Chrome running six chats inside a live CRM: broad logged-in browser control; needs a security review first.
- AI-generated video for site backgrounds (Higgsfield example) and AI video editing of social posts: AI-made visuals conflict with the real-images-only rule.
- Treating synthetic purchase-intent scores as proof of demand: use as a blind-spot check only; the accuracy claim is unverified.
