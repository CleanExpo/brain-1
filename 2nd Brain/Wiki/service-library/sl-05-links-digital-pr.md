---
title: "SL-05 — Links and digital PR"
type: service
service: "links-digital-pr"
captured: "2026-10-22"
tags: [service-library, links-digital-pr]
---

# SL-05 — Links and digital PR

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-03-local-seo-gbp]] · [[sl-06-geo-aeo-ai-search]] · [[sl-07-eeat]] · [[sl-08-content-marketing]] · [[sl-12-email-sms]] · [[sl-15-reputation-reviews]]
Links and digital PR earn other credible websites (industry bodies, Australian news and trade media, insurers, councils, suppliers, partners) to mention and link to a group business because it published something worth citing: original data from real jobs, a useful tool, an expert comment. Google still uses links to find pages and judge relevance, and independent mentions are part of how both Google's raters and AI answer engines judge reputation. The work is earned, never bought: buying links, private blog networks and paid guest posts that pass ranking credit are link spam. Candidate client metrics: referral and organic sessions to CARSI course pages (paid enrolments), RestoreAssist trial sign-ups from trade-media coverage, phone calls to DR/NRPG members from directory and council listings.

## What good looks like
- Google defines link spam as "creating links to or from a site primarily for the purpose of manipulating search rankings". Any tactic whose main purpose is ranking credit is out — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Google's named link-spam examples include "Exchanging money for links, or posts that contain links", "Exchanging goods or services for links", sending a product in exchange for a linked write-up, "Excessive link exchanges", and "Using automated programs or services to create links to your site". Synthex never runs any of these — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Also named: advertorials "where payment is received for articles that include links that pass ranking credit", "Low-quality directory or bookmark site links", widget/footer links and optimised forum-comment links. Private blog networks are the same practice at scale (links created for ranking, not readers) — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Paid placements are legitimate only when qualified: Google says buying and selling links "is a normal part of the economy of the web for advertising and sponsorship purposes" and is allowed when links carry `rel="nofollow"` or `rel="sponsored"` — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Qualify outbound links correctly on the group's own sites: `sponsored` for ads and paid placements ("nofollow ... is still an acceptable way to flag them, though sponsored is preferred"), `ugc` for comments and forum posts, `nofollow` otherwise — https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links [VERIFIED]
- Links must be crawlable HTML anchors with descriptive anchor text; Google explains how to "improve your anchor text so that it's easier for people and Google to make sense of your content". Requested anchors should be natural (brand or topic), never exact-match stuffed — https://developers.google.com/search/docs/crawling-indexing/links-crawlable [VERIFIED]
- Disavow is a repair tool, not routine hygiene: Google ties it to having "a manual action against your site for unnatural links" or expecting one, and says first "try to remove the links from the other site" — https://support.google.com/webmasters/answer/2648487 [VERIFIED]
- Sponsored content on a trusted host to borrow its ranking is site reputation abuse. Google's 28/08/2026 update keeps full manual-action effect for users outside the EEA (Australia included): "a manual action regarding our site reputation policy will directly affect search results for the portion of the site affected" — https://developers.google.com/search/blog/2026/08/update-site-reputation-policy [VERIFIED]
- Spam policies now explicitly cover AI answers: Google added that the policies apply to "attempting to manipulate generative AI responses in Google Search". Fake mentions seeded to sway AI Overviews are spam, not PR — https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- What independent coverage is worth: Google's raters are told to look for "independent reviews, references, news articles, and other sources of credible information" about a site or creator. Earned media is reputation evidence for [[sl-07-eeat]], not only a link — https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf [VERIFIED] (read from the 11/09/2025 PDF; the automated phrase check cannot read PDFs)
- Bing names link manipulation as abuse (link buying, link spamming, private networks) in guidelines that cover Bing search and Copilot. Bing's guidelines page is JavaScript-rendered and was not readable this run — https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a [UNCONFIRMED]
- Australian journalist call-outs: SourceBottle connects "journalists, reporters, bloggers and writers with expert sources" and is free for sources at the basic level; it is the main local alternative to HARO-style services for CARSI/RestoreAssist expert comment — https://www.sourcebottle.com/ [VERIFIED]
- Linkable assets that fit the group: annual restoration-claims data from RestoreAssist jobs (anonymised), CARSI training-outcome statistics, IICRC-aligned how-to guides with real job photos, free calculators. Pattern from the GEO paper and Google's non-commodity guidance: original statistics and quotable expert content get cited (see [[sl-06-geo-aeo-ai-search]]) [INFERENCE]

## How Synthex produces it
1. **Inputs** from [[cj-04-access-connections]] and [[cj-05-analysis-initial-review]]: Search Console Links report export, the client's brand names and spokespeople, real job data (RestoreAssist jobs, CARSI enrolment/outcome data, DR/NRPG job records), approved facts.
2. **Audit the link profile.** `seo-backlinks` skill/agent (DataForSEO Backlinks API; preflight first) plus `lib/backlinks/backlink-analyzer.ts`, `domain-scorer.ts` and `lib/bayesian/surfaces/backlink-scoring.ts`: referring domains, anchor mix, toxic patterns, competitor link gap (`seo-competitors`).
3. **Find opportunities.** `lib/backlinks/opportunity-finder.ts` for link-gap and unlinked-mention targets; `lib/awards/directory-database.ts` and `award-database.ts` for Australian directories, associations and awards; `lib/awards/nomination-writer.ts` drafts award entries.
4. **Build the asset.** Content agents ([[sl-08-content-marketing]]) turn real job data into a study or tool; `source-ingest` captures Tier 1/2 citations; images only from the owned library (real-images-only rule).
5. **Pitch.** `pr-communications-lead` skill sets angle and spokesperson; `lib/pr/beat-classifier.ts` matches journalists to beats, `lib/pr/pitch-drafter.ts` and `press-release-builder.ts` draft, `lib/pr/export-gate.ts` holds release. `lib/backlinks/outreach-templates.ts` covers unlinked-mention requests ("you mentioned us, would you link the source?").
6. **Track.** `lib/pr/coverage-linker.ts` logs coverage to the campaign; DataForSEO new/lost backlinks weekly; `lib/scoring/computeAuthorityScore.ts` trend.
7. **Review.** Every outbound pitch and every claim in it passes `nexus-copywriter` and a human send approval before it goes out in the client's name.

## Automation and agents
- **Unattended:** link-profile audit, competitor gap, unlinked-mention discovery, directory/award shortlist, asset research and drafting, journalist call-out matching (SourceBottle digest reading), coverage tracking.
- **Human:** sending any pitch or outreach email in the client's name (Spam Act and reputation), quotes attributed to a named spokesperson (they must approve their words), paid directory or award entry fees (spend gate), any disavow file submission.
- **Cadence:** profile audit at onboarding and quarterly; mention and backlink monitoring weekly; one data-led asset per business per quarter; call-out matching daily.

## Tools and APIs
- **DataForSEO Backlinks API** — "a continuously crawled index of roughly 2 trillion live backlinks" with referring domains, anchors and link history back to 2019; login/password auth via `bin/find-cred`/the seo skill `.env`; pay-as-you-go (current per-request price not read this run) — https://dataforseo.com/apis/backlinks-api [VERIFIED]
- **Ahrefs API v3 and Content Explorer** — backlinks, rankings and brand visibility; Content Explorer is described as "Track your web mentions & find link prospects" (unlinked mentions); full API requires an Enterprise plan, with free test queries — https://ahrefs.com/api · https://ahrefs.com/brand-radar [VERIFIED]
- **Semrush Analytics API, Backlinks** — `backlinks_overview` and related reports, billed in API units against a subscription key — https://developer.semrush.com/api/v3/analytics/backlinks/ [VERIFIED] (unit prices not read this run)
- **Google Search Console Links report** — top linking sites and anchors for the client's own property; free; OAuth — https://support.google.com/webmasters/answer/2648487 [INFERENCE] (the disavow help page references Search Console link tools; the Links report page was not fetched)
- **SourceBottle** — Australian journalist call-out service, free basic access for sources — https://www.sourcebottle.com/ [VERIFIED]
- **Australian directories and associations** (True Local, Yellow Pages, Hotfrog, hipages; IICRC certified-firm listings; state industry associations) — citation and referral sources for DR/NRPG/RestoreAssist; not fetched this run, quality varies and low-quality directories are named as link spam [UNCONFIRMED]
- **GDELT Project** — open news-monitoring database that "monitors the world's broadcast, print, and web news", usable for free mention discovery — https://www.gdeltproject.org/ [VERIFIED]

## Open-source candidates
- **dgtlmoon/changedetection.io** — "website change detection, web page monitoring" to watch partner/resource pages and coverage for added or removed links — Apache-2.0, 35,185 stars, last push 19/10/2026 — https://github.com/dgtlmoon/changedetection.io [VERIFIED]
- **searxng/searxng** — self-hosted "free internet metasearch engine" for brand-mention discovery without a paid API — AGPL-3.0 (network-use copyleft: keep it internal), 38,706 stars, last push 19/10/2026 — https://github.com/searxng/searxng [VERIFIED]
- **commoncrawl/cc-webgraph** — tools for Common Crawl's open host- and domain-level link graphs; free large-scale referring-domain research — Apache-2.0, 118 stars, last push 21/10/2026 — https://github.com/commoncrawl/cc-webgraph [INFERENCE] (repo description not quoted; the web-graphs page confirms "host- and domain-level graphs" at https://commoncrawl.org/web-graphs)
- **linkchecker/linkchecker** — crawls a site for broken links (own-site hygiene and broken-link outreach targets) — GPL-2.0, 1,076 stars, last push 22/09/2026 — https://github.com/linkchecker/linkchecker [INFERENCE] (licence and stats from gh api; description not quoted)

## What we have
- `lib/backlinks/backlink-analyzer.ts` (file exists) with opportunity finder and outreach templates behind `/api/backlinks/*`. [VERIFIED] (file)
- PR tooling: press-release builder, pitch drafter, journalist enrichment (Hunter). Models `BacklinkProspect`, `JournalistContact`, `PressRelease`. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Backlink and PR tools exist; missing is a policy guard that blocks link schemes, and reporting that ties links to the client metric. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- New referring domains from editorial (non-directory, non-sponsored) sources per quarter (DataForSEO new backlinks, filtered), monthly.
- Earned coverage pieces and unlinked mentions converted to links (coverage-linker log), monthly.
- Referral sessions and conversions from earned links (GA4, see [[sl-14-analytics-attribution]]): CARSI enrolments, RestoreAssist trial sign-ups, calls.
- Anchor mix: share of exact-match commercial anchors in new links, quarterly.

**Automated QA checks (pass/fail)**
1. No paid link without qualification: every placement with a payment, product or fee attached has `rel="sponsored"` or `nofollow` on the live URL (crawl the placement). Fail on any followed paid link. Source: spam policies.
2. No banned vendors: outreach target list contains zero domains flagged as link sellers, PBN footprints (shared IP/theme/thin content clusters) or "guest posts for sale" pages. Fail on any match. Source: spam policies.
3. Anchor stuffing: exact-match commercial anchors are under 10% of new links requested in a campaign (Synthex threshold, not a Google number). Source: links-crawlable anchor guidance [INFERENCE].
4. Own-site outbound links: 100% of sponsored/affiliate links carry `sponsored` and UGC areas carry `ugc`. Source: qualify-outbound-links.
5. Pitch facts: every statistic in a pitch or release traces to a recorded source or a dated internal dataset. Fail on any untraced number. Source: `nexus-copywriter` standard.
6. Consent: every outreach recipient is a publicly listed business/media contact for that role, every email identifies the sender and includes an unsubscribe. Source: ACMA Spam Act guidance.
7. Disavow gate: a disavow file is never submitted without a recorded manual action or explicit human decision. Source: disavow help page.

## Where it plugs into the journey
- [[cj-05-analysis-initial-review]] produces the link-profile and competitor-gap snapshot and flags any toxic or bought-looking links.
- [[cj-06-proposal-scope-agreement]] scopes earned links only and states nothing is bought.
- [[cj-09-production]] builds the asset and drafts pitches and directory/award entries.
- [[cj-10-quality-assurance]] runs checks 1–7.
- [[cj-11-client-review-revisions]] gets spokesperson approval of quotes and pitch text.
- [[cj-12-delivery-publishing]] sends approved outreach and publishes the asset.
- [[cj-13-reporting-retention]] reports coverage, referring domains and the conversions they drove.
- [[cj-x4-privacy-consent-cost]] holds Spam Act consent records and spend caps for paid entries.

## Compliance and risks
- **Google link spam and site reputation abuse** — bought links, PBNs, paid guest posts and parasite placements risk manual actions and demotion: https://developers.google.com/search/docs/essentials/spam-policies · https://developers.google.com/search/blog/2026/08/update-site-reputation-policy.
- **Spam Act 2003 (Australia)** — outreach emails are commercial electronic messages: ACMA says "The Spam Act 2003 and the Spam Regulations set out your responsibilities under Australian law" (consent, identify the sender, easy unsubscribe). `lib/pr/hunter-enricher.ts` enriches contacts; enrichment does not create consent — https://www.acma.gov.au/avoid-sending-spam.
- **Australian Consumer Law** — testimonials, awards and "as seen in" claims must be true and current; paid sponsorships must be disclosed. ACCC pages blocked automated fetch this run [UNCONFIRMED]; see [[sl-15-reputation-reviews]].
- **Spokesperson risk** — quotes attributed to Phill, Rana or a client must be approved by that person; AI-written quotes presented as a person's words are deception (see [[sl-07-eeat]]).
- **Prior lead (Tier 3)** — [[seo-google-june-spam-2026-06]] reports the June 2026 spam update hitting manipulated-link and AI-Overview manipulation tactics; directional only.

## Sources
1. https://developers.google.com/search/docs/essentials/spam-policies
2. https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
3. https://developers.google.com/search/docs/crawling-indexing/links-crawlable
4. https://support.google.com/webmasters/answer/2648487
5. https://developers.google.com/search/blog/2026/08/update-site-reputation-policy
6. https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf
7. https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a
8. https://www.sourcebottle.com/
9. https://dataforseo.com/apis/backlinks-api
10. https://ahrefs.com/api
11. https://ahrefs.com/brand-radar
12. https://developer.semrush.com/api/v3/analytics/backlinks/
13. https://www.gdeltproject.org/
14. https://commoncrawl.org/web-graphs
15. https://www.acma.gov.au/avoid-sending-spam
16. https://github.com/dgtlmoon/changedetection.io
17. https://github.com/searxng/searxng
18. https://github.com/commoncrawl/cc-webgraph
19. https://github.com/linkchecker/linkchecker
