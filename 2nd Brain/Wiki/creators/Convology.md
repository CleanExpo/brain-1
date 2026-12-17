---
type: creator-intel
handle: Convology
name: Convology
channel_id: UCVrbG75SpMfvIo0P0wkk8jw
youtube: https://www.youtube.com/@Convology
x: "not found on channel page"
read: 2026-12-15
videos_read: 5
---

# Convology (@Convology)

**Who:** Says he runs an agency managing over 100 client websites plus the Convology channel (his words); the 6x revenue claim is his.
**Focus:** Replacing SaaS tools (course platform, CRM, email, websites) with Claude Code builds.
**Useful for Synthex:** Medium. Static-site-via-repo workflow and human sign-off rule.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-11 (exact date not in extract) | How to Build Your Own Course Platform with AI | https://www.youtube.com/watch?v=D-ONnMlmWNI | Exa crawl at 60000-char limit, full transcript (about 25k chars) read |
| 2026-11 (exact date not in extract) | How I Built a Custom CRM & Email Marketing Platform | https://www.youtube.com/watch?v=CL2mxJ3_SSw | Exa crawl at 60000-char limit, full transcript (about 46k chars) read |
| 2026-11-30 (channel latest) | I Answered Your Angriest Comments About Building Websites With AI | https://www.youtube.com/watch?v=oRHroxGM5hc | Exa crawl at 60000-char limit, full transcript (about 33k chars) read |
| 2026-12-03 | How I Do SEO With AI (SEO, AEO & GEO for 2027 for AI-Built Sites) | https://www.youtube.com/watch?v=8C3bggde2xY | Exa crawl at 60000-char limit, full transcript (about 31k chars) |
| 2026-12-14 | Leave WordPress: Rebuild Any Site with AI (Step by Step) | https://www.youtube.com/watch?v=c9vxmsXuhNI | Exa crawl 2026-12-15, full transcript (about 29k chars) |

## Practices worth copying
| # | Practice | Video (URL + rough section) | Fits |
|---|---|---|---|
| 1 | Describe product features to Claude Code, iterate for hours, preview on localhost, push to the repo host, connect repo to a Cloudflare Worker, assign a domain | D-ONnMlmWNI, "how I built it" section | Synthex, CARSI (course platform) |
| 2 | Decide what "CRM" means for your business first, then give the AI that feature list; connect data sources so tools share one contact record | CL2mxJ3_SSw, opening third | Unite-Group |
| 3 | Keep client sites static, managed by the builder through the repo, instead of adding admin back ends (fewer logins, less attack surface) | oRHroxGM5hc, client editing question | Synthex |
| 4 | Human sign-off: nothing reaches a client without his approval | oRHroxGM5hc, intro | all |
| 5 | Low-cost stack: videos on a pay-per-use video host, files in Cloudflare R2, mail through Amazon SES (his figure: 10 cents per 1,000 emails), Worker on the $5 paid plan for rollback history | D-ONnMlmWNI, tech section; CL2mxJ3_SSw, costs section (late) | Synthex, CARSI |
| 6 | Email segments built from tags, last-open, source and revenue rules, plus tags that trigger automations | CL2mxJ3_SSw, email section (middle) | Synthex |
| 7 | Clients send content, Claude publishes it on their behalf instead of a headless CMS; clients come from the YouTube channel via a 15-20 minute call with a quote on the call | oRHroxGM5hc, client editing and clients Q&A | Unite-Group |
| 8 | Use search data pulled by API with Claude to improve site SEO (he mentions a workshop; method not shown) | oRHroxGM5hc, SEO Q&A (late) | Synthex |
| 9 | Have Claude audit titles, meta descriptions, heading order (one H1 per page), 301 redirects and internal links, especially when migrating a site; ask it to rate 10 pages at a time and propose better titles | 8C3bggde2xY, on-page section (about 15-25% in) | Synthex, CARSI |
| 10 | Ask Claude to add complete schema markup to every page (FAQ and others) instead of the generic schema that SEO plugins insert | 8C3bggde2xY, schema section (about 30%) | Synthex, CARSI |
| 11 | One comprehensive hub page per topic (video, tables, calculators, internal navigation) with satellite pages for long-tail queries linking into it; have Claude propose the hub when content is scattered | 8C3bggde2xY, hub and spoke section (about 40-50%) | Synthex, CARSI |
| 12 | Right after the H1 and intro, add a short direct paragraph that sums up the page for answer engines | 8C3bggde2xY, AEO/GEO section (about 65%) | Synthex |
| 13 | Competitive SEO/AEO/GEO analysis by connecting Claude to a pay-per-call SEO data API (keywords, backlinks, on-page, reviews, local business data, AI-optimisation data), key stored in a secure file; compare your site with competitors and list the gaps | 8C3bggde2xY, data section (about 70-85%) | Synthex (spend needs Phill's approval) |
| 14 | Have Claude run a Lighthouse pass for speed fixes (lazy loading, deferred code); allow AI crawlers in the CDN settings; he says no llms.txt file is needed | 8C3bggde2xY, closing section (about 90%) | Synthex, CARSI |
| 15 | Migrate a site by having the AI write scripts that crawl the sitemap and pull plain page text, images and styling, instead of giving it admin or app-password access to the old CMS (admin access made it copy the old junk code) | c9vxmsXuhNI, about 10-20% in | Synthex, CARSI (site moves) |
| 16 | Rule for migrations: content must be copied word for word, no invented filler; improve copy only in a later pass | c9vxmsXuhNI, about 20% | Synthex, CARSI |
| 17 | One parent folder holding every site, so the agent reuses components from earlier sites; per-site "incoming" folder for new photos, new copy and page screenshots | c9vxmsXuhNI, about 30-35% | Synthex, CARSI |
| 18 | Build the homepage first and give the agent full-page screenshots to confirm it sees the page as a visitor does; then offer a light refresh (menu, polish) without changing the content | c9vxmsXuhNI, about 25-45% | Synthex |
| 19 | Send form submissions to the CRM by webhook and keep the webhook address as a secret variable in the host, not in the code (avoids spam and leaks) | c9vxmsXuhNI, about 55-60% | Synthex, Unite-Group |
| 20 | Before launch have the AI list old versus new titles and descriptions in a table for review, then run an accessibility check; client change requests arrive by email, the AI drafts the edit, he previews and approves before it is pushed | c9vxmsXuhNI, about 80-95% | Synthex, CARSI |

Repeats #14 (Lighthouse speed pass before launch) and #9 (title and description audit); item 20 adds the old/new table and accessibility check. Client edits by email relate to #7.

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| Claude Code | Builds everything | UNVERIFIED |
| Cloudflare Workers with repo connection | Hosting from repo | VERIFIED this task: https://developers.cloudflare.com/workers/ci-cd/builds/ (Git integration connects a Worker to a GitHub or GitLab repo, builds and deploys on push) |
| DataForSEO APIs (search, keyword, backlinks, on-page, reviews, business data, AI optimisation) | Pay-per-call SEO and AI-search data pulled by Claude | UNVERIFIED (creator statement; he links an affiliate-style signup) |
| Astro framework, Cloudflare, Lighthouse | Site build, hosting and speed check | UNVERIFIED (creator statement) |
| Google Business Profile / Google Maps listing | Local ranking and AI answer source | UNVERIFIED (creator statement) |
| Convology Plus community, CXL Institute Plus migration skill | His coaching and course offers | UNVERIFIED (sales pitch) |
| Astro, GitHub, Cloudflare Workers with a Git connection | Static site, repo, free hosting that rebuilds on each push | UNVERIFIED (creator statement; Cloudflare Git connection already VERIFIED above) |
| WordPress app password, Yoast and Rank Math sitemaps | Access method he warns against; sitemap source | UNVERIFIED (creator statement) |
| HighLevel (webhook automation) | CRM that receives form data | UNVERIFIED (creator statement) |
| Lighthouse, WCAG checks | Speed and accessibility checks | UNVERIFIED (creator statement) |
| Convology Plus membership and starter kits | His paid community | UNVERIFIED, sponsor claim (affiliate links disclosed in the description) |

## Claims to check
- AI let him 6x agency revenue in a short time: self-reported, UNVERIFIED.
- A course platform from a few hours of prompting: demo only, UNVERIFIED.
- Search traffic across many sites is down 20 to 40 percent because of AI answers: UNVERIFIED, his estimate.
- More than nine in ten of his clients lacked real schema; Claude "does not make mistakes" on migrations: UNVERIFIED, overstated.
- A full data-API analysis costs about $5 to $10; he buys credits about $50 at a time: UNVERIFIED.
- AI answers mostly cite first-page results and strong Google Maps businesses; an llms.txt file and robots.txt tweaks are unnecessary: UNVERIFIED, his theory.
- Has run an agency about 15 years with hundreds of clients: UNVERIFIED.
- Migrated more than 80 sites; first sites took 5 to 8 hours, later ones under 30 minutes; a 20-page site takes 10 to 15 minutes to pull: UNVERIFIED, self-reported.
- Cloudflare and GitHub hosting cost nothing for his model: UNVERIFIED (check current plan terms).
- Sites reach 95 or more on Lighthouse, faster than 99.9 percent of WordPress sites: UNVERIFIED.
- A client editing interface took the AI about two minutes to build: UNVERIFIED (demo).

## Not adopted
- Building own CRM/email to replace SaaS: Unite-Group has existing systems; a rewrite is out of scope.
- Convology Plus coaching pitch and paid migration skill: his own sales.
- Giving clients a login and editing interface (he himself manages edits): adds a back end and a login system; Synthex is internal and has no clients to hand a site to.
- WordPress migration as a service: Unite-Group is not running a WordPress agency; method kept only as a reference for CARSI or site moves.
