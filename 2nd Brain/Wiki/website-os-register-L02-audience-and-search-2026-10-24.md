---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 02: Audience and search (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 79 pieces; known 15, partial 22, unknown 42; unknown on a customer path 37.

## Pieces

### L02-au-search-presence-probe: Australian search-presence probe for the brand and buyer phrases (HIGH, unknown, customer path)

- Lives at: Nowhere; proposed: a weekly read-only WebSearch run from an Australian location plus a Search Console query read
- Purpose: Tells us what an Australian buyer sees when they search the name or a buyer phrase; the register's searches returned US results only.
- State: Unknown on 24/10/2026. No probe exists; the index state of every selling page is unknown. where_looked: register L02-brand-name-collision (lead: US results), L02 unknowns 'Google index state of /grow, /cards, /cards/order and /auth/login', J3 step 1 gap.
- Evidence:
  - Grounded 2026-10-24: J3 step 1 gap says 'No Australian search check and no Search Console read; the sitemap omits /cards, /cards/order and /grow' and proposes 'L02 Australian search-presence probe' with no id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 1] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Another 'Unite Group' outranks us for our own name; /grow and /cards are not indexed at all; The login page is the only indexed result
- Customer sees on failure: Searches our name and finds a different company, or a staff login page.
- Fix or owner: Agent: build the weekly probe and store the result; Phill: open Search Console (console).
- Depends on: L02-gsc-domain-property, L02-sitemap-xml, L02-brand-name-collision; depended by: L11-gsc-search-and-gen-ai-readout, L11-search-landscape-refresh
- Note: added by the completeness critic

### L02-google-index-state-public-routes: Google index state of /grow, /cards, /cards/order and /auth/login (HIGH, unknown, customer path)

- Lives at: Search Console URL Inspection (Phill's console); no API path wired
- Purpose: Says whether the selling pages are in Google at all and whether the staff login page is.
- State: Unknown on 24/10/2026. Listed under L02 unknowns but carried by no entry. where_looked: register L02 unknowns list names it; L02-page-founder-login-indexing (known) covers the login page policy only; not looked: Search Console.
- Evidence:
  - Grounded 2026-10-24: L02 unknowns list holds 'Google index state of /grow, /cards, /cards/order and /auth/login' with where_looked 'site:unite-group.in through the WebSearch tool (US results...)' and no entry id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L02-audience-and-search.json unknowns (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Selling pages absent from the index; Login page indexed under the brand name
- Customer sees on failure: Searches and finds nothing, or finds the login.
- Fix or owner: Phill: open Search Console URL Inspection for the four URLs (console). Agent: record the four results in this entry.
- Depends on: L02-gsc-domain-property, L02-sitemap-xml, L02-robots-txt-file; depended by: L02-au-search-presence-probe, L11-gsc-search-and-gen-ai-readout
- Note: added by the completeness critic

### L02-public-route-sitemap-parity-test: Test that every public route is listed in sitemap.xml and described in llms.txt (HIGH, unknown, customer path)

- Lives at: Nowhere; proposed: apps/web/src/__tests__ reading PUBLIC_PATHS from proxy.ts against sitemap.ts and public/llms.txt
- Purpose: Stops a selling page shipping unlisted: today the sitemap lists /, /privacy-policy and /terms-of-service only.
- State: Unknown on 24/10/2026. No test ties the public allow-list to the sitemap or llms.txt. where_looked: register L02-sitemap-xml (known, lists 3 URLs), L02-llms-txt, L05-proxy-public-paths, L05-vitest-unit-tests; no entry names a parity test.
- Evidence:
  - Grounded 2026-10-24: live sitemap.xml lists only https://unite-group.in/, /privacy-policy and /terms-of-service — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json steps[1].check quoting curl -s https://unite-group.in/sitemap.xml (live 2026-10-24)
  - Grounded 2026-10-24: J3 step 1 gap proposes 'a test that fails when a public route is missing from the sitemap or llms.txt' with no id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 1] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A new public page is live but not in the sitemap; llms.txt tells assistants the page does not exist
- Customer sees on failure: Cannot find the page in search or through an AI assistant.
- Fix or owner: Agent: write the test and watch it fail on today's sitemap (which omits /grow); Phill merges.
- Depends on: L05-proxy-public-paths, L02-sitemap-xml, L02-llms-txt; depended by: L02-page-grow-packages, L02-subpillar-living-cards, L09-robots-build-gate
- Note: added by the completeness critic

### L02-crawler-bingbot: Bingbot (Bing Search) (P0, partial, customer path)

- Lives at: robots.txt `*` group (no Bingbot group)
- Purpose: Crawls pages for Bing search.
- State: Allowed on public pages through `*`, with the same rules as Googlebot.
- Evidence:
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
  - Grounded 2026-10-24: 'Only one group is valid for a particular crawler'; Google picks the most specific user-agent group, then the longest matching rule path — https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt (2026-10-23)
  - model knowledge, unverified: Bingbot is Bing's search crawler and Bing's index also serves Copilot answers; Bing's crawler page was not opened in this run
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the bingbot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when /grow is allowed and /founder/x is not. (watched failing: no, so not yet a control)
- Failure modes: A new group or Disallow line shuts it out
- Customer sees on failure: Our pages missing from Bing and the services built on its index.
- Fix or owner: Agent: keep it on `*` and add it to the per-crawler test. Phill: the Bing Webmaster import (see that entry).
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules, L02-bing-webmaster-import; depended by: L02-bing-webmaster-import
- Note: critic: Move the line out of evidence[] into state as an open question; status stays partial on the remaining Grounded lines.

### L02-crawler-googlebot: Googlebot (Google Search) (P0, known, customer path)

- Lives at: robots.txt `*` group (Googlebot has no group of its own)
- Purpose: Crawls for Google Search and also Images, Video mode, News and Discover; the main route by which buyers find the site.
- State: Allowed on public pages through `*`; /founder/, /api/ and /docs closed. It can reach /grow, /cards, /cards/order, privacy, terms and /auth/login; `/` gives it a redirect to login. Firewall treatment unknown (see cdn-bot-rules).
- Evidence:
  - Grounded 2026-10-24: 'Crawling preferences addressed to the Googlebot user agent affect Google Search' and also Images, Video mode, News and Discover — https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers (2026-10-15)
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
  - Grounded 2026-10-24: 'Only one group is valid for a particular crawler'; Google picks the most specific user-agent group, then the longest matching rule path — https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt (2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the Googlebot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when /grow is allowed and /founder/x is not. (watched failing: no, so not yet a control)
- Failure modes: A new group or Disallow line shuts it out; `/` keeps redirecting to login
- Customer sees on failure: Our pages missing from Google results.
- Fix or owner: Agent: keep it on `*` and add it to the per-crawler test. Phill: run URL Inspection in Search Console once the property is confirmed (console).
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules, L02-proxy-public-allowlist; depended by: L02-home-public-root, L02-subpillar-living-cards, L02-page-grow-packages

### L02-gbp-online-only: Google Business Profile for an online-only business (P0, partial, not on customer path)

- Lives at: Google Business Profile (console); whether a Unite Group profile exists is unknown
- Purpose: The founder rule of 24/10/2026 asks for a profile; Google's eligibility rule decides whether one may exist.
- State: Google says online-only businesses are not eligible, so Unite Group should have no profile; the entity work moves to the home page, markup, Search Console and Bing. Whether a profile exists is unknown.
- Evidence:
  - Grounded 2026-10-24: 'To qualify for a Business Profile, a business must make in-person contact with customers during its stated hours.' — https://support.google.com/business/answer/13763036 (date not shown, read 2026-10-24)
  - Grounded 2026-10-24: ineligible examples include 'Lead generation agents or companies.' and 'Brands, organizations, artists, and other online-only businesses.' — https://support.google.com/business/answer/13763036 (date not shown, read 2026-10-24)
  - Grounded 2026-10-24: Unite Group is described as an online-only business with no customer-facing address — design BRIEF.md section 1 (2026-10-24)
  - lead: the archived 20/05/2026 audit found GBP access for Unite-Group 'but no editable API locations were visible' (Wiki/_archive-may-2026/google-business-profile-portfolio-search-ops-2026-05-20.md line 44)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A profile created anyway and then suspended; The restoration business's profile pointed at unite-group.in
- Customer sees on failure: Nothing if none exists; a suspended or wrong listing if one is made.
- Fix or owner: Phill: confirm Unite Group never meets customers in person, record 'no Business Profile' as a standing rule, and check whether one exists (accounts). The founder rule and Google's rule conflict.
- Depends on: none recorded; depended by: L02-subpillar-local-search, L02-bing-places

### L02-gsc-domain-property: Google Search Console Domain property for unite-group.in (P0, partial, not on customer path)

- Lives at: Search Console (owner account unknown); the google-site-verification TXT record at the apex on Vercel DNS
- Purpose: Proves ownership, takes the sitemap and shows queries and index state; it also holds the generative AI report and the AI setting.
- State: A google-site-verification TXT record sits at the apex (value not copied), so some Google account verified this domain for something. Which account, whether it is a Search Console Domain property, and any sitemap submission are unknown. The repo's Search Console client lacks the scope it needs.
- Evidence:
  - Grounded 2026-10-24: the apex has one TXT record, a google-site-verification record, and its nameservers are ns1 and ns2.vercel-dns.com — dig TXT and NS unite-group.in (live 2026-10-24)
  - Grounded 2026-10-24: no google-site-verification or msvalidate string appears in apps/web; the same search found robots.txt in proxy.ts as a control — git grep in UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: the app's Google consent asks for Gmail, Calendar and Drive scopes plus openid, email and profile, with no Search Console scope — UG repo at 2bfd888ef, api/auth/google/authorize/route.ts lines 11-22 (commit 2026-10-23)
  - Grounded 2026-10-24: a Search Console client uses the app's Google token, but nothing in apps/web/src requests a webmasters scope, so it cannot read the property that way (inference) — UG repo at 2bfd888ef, lib/integrations/google-search-console.ts; git grep webmasters (commit 2026-10-23)
  - Grounded 2026-10-24: the connectors health route marks Search Console 'configured' when the GSC_PROPERTY_ID variable is present — UG repo at 2bfd888ef, api/health/connectors/route.ts lines 97-103 (commit 2026-10-23)
  - Grounded 2026-10-24: /api/health/connectors answers 401 without a session, so its Search Console flag was not read — curl -s https://unite-group.in/api/health/connectors (live 2026-10-24)
  - lead: the GBP page says DNS is the only way to verify a Domain property and a second owner can verify without removing the first token (webmasters answer 9008080, undated)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The property sits in an account Phill does not use; Removing the TXT record unverifies it; No sitemap submitted
- Customer sees on failure: Nothing directly; nobody sees indexing problems, queries or AI appearances.
- Fix or owner: Phill: find which Google account holds a unite-group.in Domain property; if none, add one and approve the DNS record (accounts and consoles), then submit the sitemap. Agent: a PR adding a read-only Search Console scope to the Google connect, for Phill to approve.
- Depends on: L02-sitemap-xml, L02-home-public-root; depended by: L02-gsc-search-generative-ai-control, L02-gsc-generative-ai-report, L02-bing-webmaster-import, L02-keyword-volume-source, L02-buyer-local-business, L02-subpillar-analytics

### L02-home-pos1-hero: Home position 1: Hero (P0, unknown, customer path)

- Lives at: Planned top of `/` (IA sitemap-and-wireframe.md section 4, position 1); not built
- Purpose: Search: the H1 and first sentence state plainly what the business is and who it serves, which site names and title links draw on. Reader: what this is and the one next step, in five seconds.
- State: Not built. Proposed H1 'Marketing done for you, so your business gets found and chosen.'; primary CTA 'See the living card' to /cards, the only shipped paid product.
- Evidence:
  - Grounded 2026-10-24: the IA proposes that H1 and CTA and says the free visibility check has no delivery path, so it cannot be the primary CTA — IA sitemap-and-wireframe.md section 4, position 1 (2026-10-24)
  - Grounded 2026-10-24: Google's site-name system 'takes into account content from a site's home page' — https://developers.google.com/search/docs/appearance/site-names (2025-12-10)
  - Grounded 2026-10-24: the home URL answers with a temporary redirect (307) to /auth/login?redirectTo=%2F, so no home section exists — curl -sI https://unite-group.in/ (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A 3D asset paints before or over the text; The hero promises a product that does not ship; 'AI' or an unmeasured number in the headline
- Customer sees on failure: A slow or unclear first screen that does not say what we sell or what to do next.
- Fix or owner: Agent: build position 1 in the public-home PR with text painted before any 3D asset, and run claim-verifier on the copy. Phill: approve the H1 and the public name.
- Depends on: L02-home-public-root, L02-home-position-map, L02-entity-record, L02-buyer-tradie-card, L02-brand-name-collision; depended by: L02-jsonld-website-sitename

### L02-home-pos2-pillars: Home position 2: The four pillars (internal-linking spine) (P0, unknown, customer path)

- Lives at: Planned on `/` (IA sitemap-and-wireframe.md section 4, position 2); not built
- Purpose: Search: the one home block that links every pillar and sub-pillar with descriptive anchor text, which Google reads for site structure. Reader: the whole map of what we do, with honest states.
- State: Not built. None of the four pillar pages or the twelve new sub-pillar pages exists; only /cards does, so these links would have nowhere to go today.
- Evidence:
  - Grounded 2026-10-24: position 2 is the only home block linking every pillar and sub-pillar, with 'coming' tags on candidates and one 'See the packages' link to /grow — IA sitemap-and-wireframe.md section 4, position 2 (2026-10-24)
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - lead: the IA quotes Google's sitelinks page, 'Our systems analyze the link structure of your site to find shortcuts' (10/12/2025); not opened in this run
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Links to pages that do not exist; Generic anchor text such as 'learn more'; Candidate services shown as sold
- Customer sees on failure: A grid of services whose links fail, or promise work nobody delivers yet.
- Fix or owner: Agent: build once the pillar pages exist, with anchor text equal to each page title and candidates tagged 'coming'. Phill: confirm which lines are sold (master spec section 6).
- Depends on: L02-home-public-root, L02-home-position-map, L02-pillar-visibility, L02-pillar-experience, L02-pillar-conversion, L02-pillar-intelligence, L02-page-grow-packages, L02-subpillar-seo, L02-subpillar-aeo, L02-subpillar-geo, L02-subpillar-local-search, L02-subpillar-ai-website, L02-subpillar-managed-updates, L02-subpillar-ai-content, L02-subpillar-website-crm, L02-subpillar-lead-capture, L02-subpillar-automation, L02-subpillar-analytics, L02-subpillar-ai-agents; depended by: none recorded

### L02-home-public-root: Public home page at / (P0, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/page.tsx; route https://unite-group.in/
- Purpose: The entity page: tells Google and buyers who Unite Group is and links every pillar; the site name, Organization and WebSite markup must sit here.
- State: Not public. `/` answers with a temporary redirect (307) to /auth/login, yet the sitemap lists `/` at priority 1.0. Unit and e2e tests enforce the redirect. A public `/` is the adopted default (D-root).
- Evidence:
  - Grounded 2026-10-24: page.tsx sends signed-in users to /founder/command-centre and everyone else to /auth/login — UG repo at 2bfd888ef, apps/web/src/app/page.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: the live home answers 307 with location /auth/login?redirectTo=%2F from the syd1 edge — curl -sI https://unite-group.in/ (live 2026-10-24)
  - Grounded 2026-10-24: page.test.ts asserts 'redirects unauthenticated users to /auth/login' and the e2e smoke test asserts 'visiting / redirects to /auth/login' — UG repo at 2bfd888ef, src/app/__tests__/page.test.ts, e2e/smoke.spec.ts (commit 2026-10-23)
  - Grounded 2026-10-24: question 12 records the default: `/` becomes the public landing page, /auth/login stays behind a small link, merge stays with Phill — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 (founder context 2026-10-24)
  - Grounded 2026-10-24: apps/web/CLAUDE.md line 44 still tells agents 'Private founder CRM for Phill McGurk. NOT a public SaaS. One user.' — UG repo at 2bfd888ef, apps/web/CLAUDE.md (commit 2026-10-23)
- Check: Live probe: curl -sI https://unite-group.in/; pass when it answers 200 with the public page, not a redirect to /auth/login. Today page.test.ts and e2e/smoke.spec.ts assert the redirect and must change with it. (watched failing: no, so not yet a control)
- Failure modes: Home stays a login redirect, so Google has no home page to read; Tests and repo instructions steer agents back to the private redirect
- Customer sees on failure: A login screen at unite-group.in, with no sign of what the business sells.
- Fix or owner: Agent: build the public home in one PR that changes page.tsx, the proxy list, both tests and the CLAUDE.md line. Phill: merge and production deploy.
- Depends on: L02-proxy-public-allowlist, L02-home-position-map, L02-root-metadata, L02-top-nav-pillar-dropdown, L02-crawler-googlebot, L02-canonical-host; depended by: L02-sitemap-xml, L02-jsonld-organization, L02-jsonld-website-sitename, L02-gsc-domain-property, L02-home-pos1-hero, L02-home-pos2-pillars, L02-home-pos3-living-cards-strip, L02-home-pos4-how-it-works, L02-home-pos5-proof, L02-home-pos6-answers, L02-home-pos7-contact-band, L02-home-pos8-footer, L02-gsc-generative-ai-report

### L02-llms-txt: llms.txt (P0, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/public/llms.txt; https://unite-group.in/llms.txt; test apps/web/src/__tests__/llms-txt.test.ts
- Purpose: A plain description of the business for AI systems that read the file. Google Search ignores it; other services may use it.
- State: Live file equals HEAD (63 lines). Calls the business 'Unite Hub', says there is no public landing page, contact form or pricing page, and names Synthex with synthex.social as a 'marketing automation SaaS'.
- Evidence:
  - Grounded 2026-10-24: line 35: 'There is no public marketing landing page, contact form, or pricing page on this domain', and public marketing 'lives on Synthex's marketing surface' — curl https://unite-group.in/llms.txt (live 2026-10-24)
  - Grounded 2026-10-24: line 53 lists 'https://synthex.social — marketing automation SaaS' — curl https://unite-group.in/llms.txt (live 2026-10-24)
  - Grounded 2026-10-24: the test checks only that the file is public and names https://unite-group.in, never unite-group.com.au — UG repo at 2bfd888ef, apps/web/src/__tests__/llms-txt.test.ts (commit 2026-10-15)
  - Grounded 2026-10-24: LLMS.txt files 'will neither harm nor help your site's visibility or rankings in Google Search, as Google Search ignores them' — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (2026-07-10)
- Check: apps/web/src/__tests__/llms-txt.test.ts: public path and live domain only. It passes while the file names Synthex and says there is no public landing page. (watched failing: no, so not yet a control)
- Failure modes: Names Synthex on the public site (house rule: never); Tells AI systems there is nothing to buy here; Stale route facts
- Customer sees on failure: An AI assistant tells the buyer there is no public site here, or sends them to synthex.social.
- Fix or owner: Agent: rewrite it from the entity record and the shipped catalogue, never naming Synthex, and make the test fail on 'Synthex' or 'no public'. Phill: merge and deploy.
- Depends on: L02-entity-record; depended by: L02-subpillar-aeo, L02-pillar-visibility

### L02-proxy-public-allowlist: Proxy public allow-list: what crawlers and visitors reach without a login (P0, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/proxy.ts (PUBLIC_PATHS, EXACT_PUBLIC_FILES); test apps/web/src/__tests__/proxy-matcher.test.ts
- Purpose: Decides which URLs answer without a session. Any page missing from it sends crawlers and buyers to /auth/login.
- State: Public today: /grow, /cards, /cards/order, /cards/media, privacy, terms, /auth, robots.txt, sitemap.xml, llms.txt and the manifest. Not public: `/` and every planned pillar, about, results, resources and contact path.
- Evidence:
  - Grounded 2026-10-24: EXACT_PUBLIC_FILES holds /llms.txt, /robots.txt, /sitemap.xml, /site.webmanifest, /founder-os-sw.js, /grow, /cards and /cards/order — UG repo at 2bfd888ef, apps/web/src/proxy.ts (commit 2026-10-23)
  - Grounded 2026-10-24: the matcher test lists '/' under 'protected paths are always gated' and lists /grow, /cards and /cards/order as public — UG repo at 2bfd888ef, apps/web/src/__tests__/proxy-matcher.test.ts (commit 2026-10-23)
  - Grounded 2026-10-24: /docs, /founder/command-centre and /test-media-upload.html each answer with a temporary redirect to the login page — curl -sI of each URL (live 2026-10-24)
- Check: apps/web/src/__tests__/proxy-matcher.test.ts: public and protected path lists, plus lookalike paths that must stay gated. (watched failing: no, so not yet a control)
- Failure modes: A new public page left off the list redirects to login; A loose prefix exposes a private path; The test still lists '/' as protected when the home goes public
- Customer sees on failure: The login page instead of the page they clicked or searched for.
- Fix or owner: Agent: add `/` and each new public route to the list and to the test in the same PR as the page. Phill: merge and deploy (production).
- Depends on: L02-crawler-user-fetchers; depended by: L02-home-public-root, L02-top-nav-pillar-dropdown, L02-page-contact, L02-page-about, L02-page-results, L02-page-resources-faq, L02-subpillar-living-cards, L02-page-cards-order, L02-page-grow-packages, L02-crawler-googlebot, L02-pillar-visibility, L02-pillar-experience, L02-pillar-conversion, L02-pillar-intelligence, L02-subpillar-seo, L02-subpillar-aeo, L02-subpillar-geo, L02-subpillar-local-search, L02-subpillar-ai-website, L02-subpillar-managed-updates, L02-subpillar-ai-content, L02-subpillar-website-crm, L02-subpillar-lead-capture, L02-subpillar-automation, L02-subpillar-analytics, L02-subpillar-ai-agents

### L02-robots-txt-file: robots.txt (crawler policy file) (P0, partial, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/public/robots.txt (static; no app/robots.ts route); https://unite-group.in/robots.txt
- Purpose: Tells each crawler what it may fetch: public pages open to search and user-fetch bots; /founder, /api and /docs closed; the training-bot choice stated.
- State: Live file equals HEAD (826 bytes). Header 'Unite-Group Nexus — private founder CRM'. `*`: Allow / then Disallow /founder/, /api/, /docs. Own groups shut GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web out of everything.
- Evidence:
  - Grounded 2026-10-24: the live robots.txt matches the repo file byte for byte (826 bytes) — curl https://unite-group.in/robots.txt compared with UG repo at 2bfd888ef apps/web/public/robots.txt (live 2026-10-24)
  - Grounded 2026-10-24: the groups for GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web each hold Disallow / under the comment 'Block AI training crawlers from private business data' — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
  - Grounded 2026-10-24: 'Only one group is valid for a particular crawler'; Google picks the most specific user-agent group, then the longest matching rule path — https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt (2026-10-23)
  - Grounded 2026-10-24: a first-match parser (Python robotparser) reads /founder/ and /docs as allowed for `*` because 'Allow: /' comes first; Google's longest-match rule does not — python3 urllib.robotparser on the live file (live 2026-10-24)
- Check: Live probe: curl the file, diff it with the repo copy, and build the per-crawler table under Google's rules; pass when the table matches the approved policy. proxy-matcher.test.ts covers reachability only. (watched failing: no, so not yet a control)
- Failure modes: The policy contradicts its own comment (ClaudeBot and Google-Extended open, ChatGPT-User shut); A first-match crawler reads private paths as allowed; The header still calls the site a private CRM
- Customer sees on failure: Nothing directly; AI assistants a buyer uses may be refused when they try to open our pages.
- Fix or owner: Agent: rewrite per the IA with Disallow lines before Allow, and add a test of the per-crawler table. Phill: the training-bot choice, then merge and deploy.
- Depends on: none recorded; depended by: L02-sitemap-xml, L02-page-founder-login-indexing, L02-subpillar-aeo, L02-crawler-googlebot, L02-crawler-bingbot, L02-crawler-oai-searchbot, L02-crawler-gptbot, L02-crawler-chatgpt-user, L02-crawler-claudebot, L02-crawler-claude-searchbot, L02-crawler-claude-user, L02-crawler-anthropic-legacy-tokens, L02-crawler-ccbot, L02-crawler-perplexitybot, L02-crawler-google-extended, L02-crawler-user-fetchers
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L02-root-metadata: Site-wide metadata: default title, description, share card and manifest (P0, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/layout.tsx (metadata), apps/web/public/site.webmanifest, src/app opengraph-image.png and twitter-image.png
- Purpose: The default title, description and share card for any page without its own; it feeds title links, the site name and how shared links look.
- State: Says 'Unite-Group Nexus' and 'Private founder CRM and operating cockpit'. No metadataBase, og:site_name or og:url. All six fetched pages share one image, /opengraph-image.png, whose alt text names 'Unite-Group Nexus'. The login page, where `/` lands, shows this default.
- Evidence:
  - Grounded 2026-10-24: layout.tsx sets title 'Unite-Group Nexus', description 'Private founder CRM and operating cockpit', manifest '/site.webmanifest', and no metadataBase, openGraph or twitter fields — UG repo at 2bfd888ef, apps/web/src/app/layout.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: site.webmanifest line 4 carries the same 'Private founder CRM and operating cockpit' description — UG repo at 2bfd888ef, apps/web/public/site.webmanifest (commit 2026-10-23)
  - Grounded 2026-10-24: /auth/login serves title 'Unite-Group Nexus' with that description; the four fetched pages carry og:image and twitter:card but no og:site_name or og:url — curl of /auth/login, /grow, /cards, /cards/order (live 2026-10-24)
  - Grounded 2026-10-24: /auth/login, /grow, /cards, /cards/order, privacy and terms all use /opengraph-image.png, alt 'Unite-Group Nexus — glowing orange U emblem on dark navy' — curl of the six pages; UG repo at 2bfd888ef, src/app/opengraph-image.alt.txt (live 2026-10-24)
  - Grounded 2026-10-24: site names draw on og:site_name, the title and headings, and WebSite markup must be on the home page — https://developers.google.com/search/docs/appearance/site-names (2025-12-10)
- Check: Live probe: curl -s https://unite-group.in/auth/login and read the title and meta description; pass when neither says 'Private founder CRM' and og:site_name carries the public name. (watched failing: no, so not yet a control)
- Failure modes: Search shows 'Private founder CRM' for the brand; Pages without their own title inherit the CRM wording
- Customer sees on failure: A search result or shared link that describes a private CRM, not a service they can buy.
- Fix or owner: Agent: rewrite the root title, description, metadataBase, og:site_name and the manifest description from the entity record, in the public-home PR. Phill: merge and deploy.
- Depends on: L02-entity-record; depended by: L02-home-public-root, L02-jsonld-website-sitename, L02-page-founder-login-indexing

### L02-sitemap-xml: sitemap.xml (P0, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/public/sitemap.xml (static; no app/sitemap.ts); https://unite-group.in/sitemap.xml, named in robots.txt
- Purpose: Lists every canonical public page Google and Bing should index, with accurate lastmod dates.
- State: Live file equals HEAD. Lists only /, /privacy-policy and /terms-of-service (lastmod 10/08/2026, / at priority 1.0) and calls the site 'a private console, not a marketing site'. Omits /grow, /cards and /cards/order; lists `/`, which redirects.
- Evidence:
  - Grounded 2026-10-24: the live sitemap's entries are https://unite-group.in/, /privacy-policy and /terms-of-service, and the file matches the repo copy byte for byte — curl https://unite-group.in/sitemap.xml compared with UG repo at 2bfd888ef apps/web/public/sitemap.xml (live 2026-10-24)
  - Grounded 2026-10-24: 'Include the URLs in your sitemap that you want to see in Google's search results', as canonical, fully qualified URLs, with lastmod only if accurate — https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap (2026-07-08)
  - Grounded 2026-10-24: the file's comment reads 'This is a private console, not a marketing site' — UG repo at 2bfd888ef, apps/web/public/sitemap.xml (commit 2026-10-23)
- Check: Live probe: curl the sitemap; pass when every listed URL answers 200 without a redirect and every indexable public page is listed. proxy-matcher.test.ts covers reachability only. (watched failing: no, so not yet a control)
- Failure modes: Lists a redirecting URL as the top page; Omits the shipped product pages; A hand-typed lastmod goes stale
- Customer sees on failure: Nothing directly; the card and package pages are found late or not at all.
- Fix or owner: Agent: replace it with app/sitemap.ts built from the page records, plus a test that every listed URL answers 200. Phill: merge and deploy, then submit it in Search Console.
- Depends on: L02-home-public-root, L02-robots-txt-file, L02-pillar-visibility, L02-pillar-experience, L02-pillar-conversion, L02-pillar-intelligence, L02-subpillar-seo, L02-subpillar-aeo, L02-subpillar-geo, L02-subpillar-local-search, L02-subpillar-ai-website, L02-subpillar-managed-updates, L02-subpillar-ai-content, L02-subpillar-website-crm, L02-subpillar-lead-capture, L02-subpillar-automation, L02-subpillar-analytics, L02-subpillar-ai-agents, L02-page-contact, L02-page-about, L02-page-results, L02-page-resources-faq, L02-page-legal; depended by: L02-gsc-domain-property, L02-bing-webmaster-import, L02-subpillar-living-cards, L02-indexnow

### L02-subpillar-living-cards: Sub-pillar page: Living business cards (/cards, live) (P0, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/cards/page.tsx; https://unite-group.in/cards; test src/app/cards/__tests__/cards.test.tsx
- Purpose: Showroom for the one shipped paid product; it must rank for card searches and pass buyers to /cards/order.
- State: Live: 200, title 'Living business cards | Unite Group', canonical set, index and follow, no JSON-LD. An orphan: not in the sitemap and linked only from /cards/order, because `/` redirects to login.
- Evidence:
  - Grounded 2026-10-24: cards/page.tsx sets title 'Living business cards | Unite Group', a canonical URL and robots index, follow, and carries no JSON-LD — UG repo at 2bfd888ef, apps/web/src/app/cards/page.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: /cards answers 200; of the fetched pages (/grow, /cards/order, /auth/login, privacy, terms) only /cards/order links to it — curl and link extraction of the live pages (live 2026-10-24)
  - Grounded 2026-10-24: the live sitemap lists only https://unite-group.in/, /privacy-policy and /terms-of-service — curl https://unite-group.in/sitemap.xml (live 2026-10-24)
  - Grounded 2026-10-24: 'Include the URLs in your sitemap that you want to see in Google's search results' — https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap (2026-07-08)
- Check: Live probe: curl the sitemap and the home page; pass when /cards is listed in the sitemap and linked from `/`. Unit: cards.test.tsx (showroom, AI labels, local media); proxy-matcher.test.ts (/cards public). (watched failing: no, so not yet a control)
- Failure modes: Orphan page that search engines find late or not at all; Card searches land on nothing of ours
- Customer sees on failure: Searching for a digital or video business card does not show our showroom.
- Fix or owner: Agent: add /cards and /cards/order to the sitemap, link /cards from the home strip and the Conversion pillar, and add a BreadcrumbList. Phill: merge and deploy.
- Depends on: L02-proxy-public-allowlist, L02-sitemap-xml, L02-buyer-tradie-card, L02-crawler-googlebot, L02-jsonld-breadcrumblist; depended by: L02-home-pos3-living-cards-strip, L02-pillar-conversion, L02-page-cards-order, L02-home-pos4-how-it-works, L02-top-nav-pillar-dropdown

### L02-ai-answer-prompt-set: AI-answer prompt set and monthly citation check for unite-group.in (P1, unknown, not on customer path)

- Lives at: Not built. Proposed in Wiki/seo-aeo-geo-state-of-play-2026-10-23.md; related internal code apps/web/src/lib/synthex/citation-tracker.ts
- Purpose: Measures whether ChatGPT, Perplexity and Google AI features name or link unite-group.in for the buyers' questions; the baseline proof for the Visibility pillar.
- State: No prompt set exists for unite-group.in. The internal citation tracker runs in mock mode without its key and only infers the Google signal.
- Evidence:
  - Grounded 2026-10-24: the citation tracker runs in mock mode when PERPLEXITY_API_KEY is absent, and its Google AI Overview signal is always inferred — Wiki/customer-capability-inventory-2026-10-23.md line 192 (2026-10-23)
  - Grounded 2026-10-24: the minimum measurement stack includes about 30 prompts run monthly — Wiki/seo-aeo-geo-state-of-play-2026-10-23.md (2026-10-23)
  - Grounded 2026-10-24: the AEO proof slot reads 'Our own AI-answer check for unite-group.in, dated: [PROOF TO COME]' — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Mock results read as real; No dated baseline, so no change can ever be shown
- Customer sees on failure: Nothing directly; AI-answer claims on the Visibility pages would have no measured basis.
- Fix or owner: Agent: write 30 buyer prompts from the autocomplete lists and run them by hand monthly, with dated results. Phill: where the Perplexity key lives (secret).
- Depends on: L02-search-phrases-autocomplete, L02-gsc-generative-ai-report; depended by: L02-subpillar-aeo, L02-subpillar-geo, L02-home-pos5-proof

### L02-bing-webmaster-import: Bing Webmaster Tools, imported from Search Console (P1, unknown, not on customer path)

- Lives at: Bing Webmaster Tools (console)
- Purpose: Brings the site into Bing's tools and reports; an import verifies automatically through Search Console.
- State: Unknown. No BingSiteAuth.xml in public/, no msvalidate tag in apps/web and no MS= TXT record. The import route needs none of these, so an imported site could still exist.
- Evidence:
  - Grounded 2026-10-24: apps/web/public holds no BingSiteAuth.xml and no IndexNow key file — ls of UG repo at 2bfd888ef apps/web/public (commit 2026-10-23)
  - Grounded 2026-10-24: imported sites are 'automatically verified', up to 100 at once; Bing re-checks ownership through Search Console from time to time — https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools (2019-09-13, updated June 2025)
  - Grounded 2026-10-24: the apex TXT records hold no MS= value — dig TXT unite-group.in (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Import made from an account that later loses Search Console access, so Bing drops the verification
- Customer sees on failure: Nothing directly; a weaker presence in Bing and the services built on it.
- Fix or owner: Phill: sign in to Bing Webmaster Tools and import from Search Console once the property is confirmed; keep any API key in the vault (accounts and secrets).
- Depends on: L02-gsc-domain-property, L02-sitemap-xml, L02-crawler-bingbot; depended by: L02-indexnow, L02-crawler-bingbot

### L02-brand-name-collision: Brand name in search: 'Unite Group' collides with other firms (P1, partial, customer path)

- Lives at: Search results for the brand; the public name is still open (ground truth question 8)
- Purpose: A buyer who searches the name must find this business and no other.
- State: A site:unite-group.in search returned no unite-group.in pages; all 9 results were about Unite Group PLC (UK student housing). A brand search showed Unita Group, Unite Experience and Uniting. Google AU results were not read.
- Evidence:
  - Grounded 2026-10-24: a site:unite-group.in search returned 9 results, none from unite-group.in, all about Unite Group PLC — WebSearch tool, query site:unite-group.in (results as read 2026-10-24)
  - Grounded 2026-10-24: question 8 leaves the public name open between 'Unite Group', 'Unite-Group' and 'Unite-Group Nexus' and recommends 'Unite Group' with the cracked U — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 (2026-10-23)
  - Grounded 2026-10-24: Google's site names take 'into account content from a site's home page and references to it that appear on the web' — https://developers.google.com/search/docs/appearance/site-names (2025-12-10)
  - lead: the search tool returns US results, so what a buyer in Australia sees for the name is not proven
- Check: Live probe: a site:unite-group.in search and a search for the confirmed public name; pass when unite-group.in pages are returned and lead the brand results. (watched failing: no, so not yet a control)
- Failure modes: Brand search shows another company; Mixed name spellings split the entity
- Customer sees on failure: Searching the name shows a UK student-housing company, so the buyer cannot find or check us.
- Fix or owner: Phill: confirm one public name (ground truth question 8). Agent: use it identically in title, H1, WebSite and Organization markup, footer and llms.txt, then re-run the probe.
- Depends on: L02-entity-record, L02-jsonld-organization; depended by: L02-jsonld-website-sitename, L02-jsonld-organization, L02-home-pos1-hero

### L02-buyer-local-business: Buyer 2: local business owner nobody can find (P1, partial, customer path)

- Lives at: Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.2
- Purpose: Says who /grow and the Visibility and Experience pillars sell to: a clinic, cafe or office-based firm with a tired site and a half-filled Google listing.
- State: Written 23/10/2026 and grounded on the live /grow audience line; the rest is inferred. No before and after, client site or sample report exists to show this buyer.
- Evidence:
  - Grounded 2026-10-24: buyer 3.2 rests on /grow's line 'FOR AUSTRALIAN AND NEW ZEALAND LOCAL BUSINESSES'; its day, search moment and fears are marked inferred — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.2 (2026-10-23)
  - Grounded 2026-10-24: the same section: 'No before and after, no client site and no sample report exist yet.' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.2 (2026-10-23)
  - Grounded 2026-10-24: /grow answers 200, is marked index, follow, and its JSON-LD sets areaServed to AU and NZ — curl https://unite-group.in/grow (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The free audit offered to this buyer has no delivery path; Inferred fears and phrases are never tested
- Customer sees on failure: A promise of being found on Google and in AI answers with no sample, report or result to check.
- Fix or owner: Agent: tie the profile to real query data once Search Console is verified. Phill: say who runs the free audit and how fast (ground truth question 7).
- Depends on: L02-search-phrases-autocomplete, L02-gsc-domain-property; depended by: L02-pillar-visibility, L02-pillar-experience, L02-page-grow-packages

### L02-buyer-tradie-card: Buyer 1: tradie or small shop owner who wants a card (P1, partial, customer path)

- Lives at: Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.1
- Purpose: Says who the living card is for, when they search and what proof they need; it drives the hero, the cards strip, the answers and the /cards copy.
- State: Written 23/10/2026. Who they are is grounded; their day, search moment and fears are marked inferred. No real buyer has been interviewed and no search data stands behind it.
- Evidence:
  - Grounded 2026-10-24: buyer 3.1 is the owner of a one-to-five-person trade or small shop, and its search phrases are marked 'Phrases to test, not facts' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.1 (2026-10-23)
  - Grounded 2026-10-24: the same section says none of the proof exists yet: no finished customer film, no testimonial, no payment receipt — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.1 (2026-10-23)
  - Grounded 2026-10-24: question 1 asks which lane leads and recommends the card, the only offer with live prices — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 9 (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The profile is inferred and never tested with a real buyer; Copy aimed at the wrong buyer puts the wrong offer first
- Customer sees on failure: A page that does not talk about their problem, so they leave without looking at the card.
- Fix or owner: Agent: test the profile against the first real card enquiries and the dated autocomplete lists. Phill: confirm which buyer leads (ground truth question 1).
- Depends on: L02-search-phrases-autocomplete; depended by: L02-home-pos1-hero, L02-home-pos3-living-cards-strip, L02-subpillar-living-cards, L02-home-pos6-answers

### L02-canonical-host: Canonical host and redirects (apex, www, http) (P1, partial, customer path)

- Lives at: Vercel domain settings for unite-group.in (console); canonical tags in page metadata
- Purpose: One host for every URL, so signals are not split between www and the apex, or http and https.
- State: The apex is canonical in page tags. www answers with a temporary 307 to the apex; http answers with a permanent 308 to https. The IA leaves the www question open.
- Evidence:
  - Grounded 2026-10-24: https://www.unite-group.in/ answers 307 to https://unite-group.in/, and http://unite-group.in/ answers 308 to https — curl -sI of both URLs (live 2026-10-24)
  - Grounded 2026-10-24: /grow, /cards and /cards/order declare canonical URLs on the apex — curl of the live pages (live 2026-10-24)
  - model knowledge, unverified: Google reads a 307 as temporary, so a permanent redirect is the clearer signal for www
- Check: Live probe: curl -sI https://www.unite-group.in/; pass when it answers 301 or 308 to https://unite-group.in/. (watched failing: no, so not yet a control)
- Failure modes: A temporary www redirect keeps www URLs in play; A page without a canonical tag
- Customer sees on failure: Nothing visible; split signals can weaken how pages rank.
- Fix or owner: Phill: set www to redirect permanently to the apex in the Vercel domain settings (production setting).
- Depends on: none recorded; depended by: L02-home-public-root
- Note: critic: Move the line out of evidence[] into state as an open question; status stays partial on the remaining Grounded lines.

### L02-cdn-bot-rules: Vercel firewall and bot rules in front of the site (P1, unknown, customer path)

- Lives at: Vercel project firewall settings for unite-group.in (console); not in the repo
- Purpose: A firewall or managed bot ruleset can challenge or block crawlers before robots.txt is ever read.
- State: Not read. Requests with bot user agents from an ordinary address got 200 on /grow, which does not show how verified crawler addresses are treated.
- Evidence:
  - Grounded 2026-10-24: requests to /grow with GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Googlebot, bingbot and Chrome user agents each got a 200 of about 40.5 KB — curl -A with each agent from the MacBook (live 2026-10-24)
  - lead: those requests came from a non-bot address, so a rule keyed on verified bot identity would not show
  - lead: the SEO/AEO/GEO page says Vercel's AI Bots managed ruleset is off by default (23/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A managed ruleset switched on later blocks search bots; Attack challenge mode blocks all bots
- Customer sees on failure: Pages drop out of search or AI answers with no change in the repo.
- Fix or owner: Phill: read the firewall settings in the Vercel console, or approve an agent to read them, and confirm search and user-fetch bots are not challenged (console).
- Depends on: none recorded; depended by: L02-crawler-googlebot, L02-crawler-bingbot, L02-crawler-oai-searchbot, L02-crawler-perplexitybot, L02-crawler-claude-searchbot, L02-crawler-claude-user, L02-crawler-chatgpt-user, L02-crawler-gptbot, L02-crawler-claudebot, L02-crawler-anthropic-legacy-tokens, L02-crawler-ccbot, L02-crawler-google-extended, L02-crawler-user-fetchers

### L02-crawler-chatgpt-user: ChatGPT-User (fetches when a ChatGPT user asks) (P1, known, customer path)

- Lives at: robots.txt group 'User-agent: ChatGPT-User'
- Purpose: Fetches a page when a person asks ChatGPT; OpenAI says it 'is not used to determine whether content may appear in Search' and that robots rules 'may not apply'.
- State: Shut out of every path under the 'Block AI training crawlers' comment, though OpenAI lists it as acting for users and names GPTBot as its training crawler. The IA plans to open the user-fetch bots.
- Evidence:
  - Grounded 2026-10-24: ChatGPT-User acts for users, 'robots.txt rules may not apply', and it 'is not used to determine whether content may appear in Search' — https://developers.openai.com/api/docs/bots (date not shown)
  - Grounded 2026-10-24: the groups for GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web each hold Disallow / under the comment 'Block AI training crawlers from private business data' — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
  - Grounded 2026-10-24: the robots rewrite opens public pages to 'the user-fetch and search bots' — IA sitemap-and-wireframe.md section 1 (2026-10-24)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the ChatGPT-User group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when /grow is allowed. (watched failing: no, so not yet a control)
- Failure modes: A buyer asks ChatGPT to open our page and the fetch is refused; The block sits under a training label by mistake
- Customer sees on failure: ChatGPT may tell the buyer it cannot open unite-group.in.
- Fix or owner: Agent: remove the ChatGPT-User group in the robots rewrite. Phill: merge and deploy.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: L02-subpillar-aeo

### L02-crawler-claude-searchbot: Claude-SearchBot (Claude search) (P1, known, customer path)

- Lives at: robots.txt `*` group (no group of its own)
- Purpose: Anthropic's search crawler, used to improve search result quality for Claude users.
- State: Allowed through `*`.
- Evidence:
  - Grounded 2026-10-24: Bots listed: ClaudeBot (training), Claude-User (user fetches), Claude-SearchBot (search); not anthropic-ai or Claude-Web — https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler (2026-04-07)
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the Claude-SearchBot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when /grow is allowed. (watched failing: no, so not yet a control)
- Failure modes: A training-bot edit shuts it out by mistake
- Customer sees on failure: Claude's search may not surface our pages.
- Fix or owner: Agent: name it with an explicit Allow in the rewrite.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: L02-subpillar-aeo

### L02-crawler-claude-user: Claude-User (fetches when a Claude user asks) (P1, known, customer path)

- Lives at: robots.txt `*` group (no group of its own)
- Purpose: Fetches a page when a person asks Claude about it.
- State: Allowed through `*`.
- Evidence:
  - Grounded 2026-10-24: Bots listed: ClaudeBot (training), Claude-User (user fetches), Claude-SearchBot (search); not anthropic-ai or Claude-Web — https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler (2026-04-07)
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the Claude-User group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when /grow is allowed. (watched failing: no, so not yet a control)
- Failure modes: A training-bot edit shuts it out by mistake
- Customer sees on failure: Claude may tell the buyer it cannot open unite-group.in.
- Fix or owner: Agent: name it with an explicit Allow in the rewrite.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: L02-subpillar-aeo

### L02-crawler-oai-searchbot: OAI-SearchBot (ChatGPT search) (P1, known, customer path)

- Lives at: robots.txt `*` group (no group of its own)
- Purpose: OpenAI's search crawler; a site that opts out 'will not be shown in ChatGPT search answers'.
- State: Allowed through `*`.
- Evidence:
  - Grounded 2026-10-24: OAI-SearchBot is for search; opting out means sites 'will not be shown in ChatGPT search answers'; changes take about 24 hours — https://developers.openai.com/api/docs/bots (date not shown)
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the OAI-SearchBot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when /grow is allowed. (watched failing: no, so not yet a control)
- Failure modes: A wildcard change or a training-bot edit shuts it out by mistake
- Customer sees on failure: We do not appear in ChatGPT search answers.
- Fix or owner: Agent: name it with an explicit Allow in the rewrite so a later `*` change cannot shut it out.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: L02-subpillar-aeo

### L02-crawler-perplexitybot: PerplexityBot (Perplexity search) (P1, known, customer path)

- Lives at: robots.txt `*` group (no group of its own)
- Purpose: 'designed to surface and link websites in search results on Perplexity'; 'not used to crawl content for AI foundation models'.
- State: Allowed through `*`.
- Evidence:
  - Grounded 2026-10-24: 'PerplexityBot is designed to surface and link websites in search results on Perplexity.' and 'It is not used to crawl content for AI foundation models.' — https://docs.perplexity.ai/guides/bots (date not shown)
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the PerplexityBot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when /grow is allowed. (watched failing: no, so not yet a control)
- Failure modes: A training-bot edit shuts it out by mistake
- Customer sees on failure: Perplexity answers do not link our pages.
- Fix or owner: Agent: name it with an explicit Allow in the rewrite.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: L02-subpillar-aeo

### L02-entity-record: Entity record: one name, legal name, URL, logo, contact and ABN (P1, partial, customer path)

- Lives at: Planned in IA sitemap-and-wireframe.md section 5.3; today the values are spread across layout.tsx, page metadata, footers, site.webmanifest and llms.txt
- Purpose: One set of business details repeated character for character on pages, markup and consoles, so Google and Bing tie them to one business.
- State: Not built as one record. The name differs by page: layout 'Unite-Group Nexus', /grow 'Unite Group', llms.txt 'Unite Hub', legal pages 'Unite-Group Application'. A 256 px logo is live. Phone, email and ABN are unset.
- Evidence:
  - Grounded 2026-10-24: root metadata sets title 'Unite-Group Nexus' and description 'Private founder CRM and operating cockpit' — UG repo at 2bfd888ef, apps/web/src/app/layout.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: llms.txt opens '# Unite Hub' and line 7 reads 'Brand Name: Unite Hub' — curl https://unite-group.in/llms.txt (live 2026-10-24)
  - Grounded 2026-10-24: the privacy and terms page titles end 'Unite-Group Application' — UG repo at 2bfd888ef, privacy-policy and terms-of-service page.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: /logos/unite-group-nexus-emblem-256.png serves a 256 by 256 PNG of the cracked U, though the IA table says no standalone file exists — curl https://unite-group.in/logos/unite-group-nexus-emblem-256.png (live 2026-10-24)
  - Grounded 2026-10-24: the entity table lists phone and email as 'none shown' and the ABN as 'ABN pending' — IA sitemap-and-wireframe.md section 5.3 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Different names on page, markup and consoles; An unconfirmed ABN or legal name put into markup
- Customer sees on failure: Several names for one business across pages and AI answers, which reads as untrustworthy.
- Fix or owner: Phill: confirm the public name, legal name, ABN and GST status, and one public email and phone (business truth). Agent: then hold them in one config read by pages, markup and llms.txt.
- Depends on: none recorded; depended by: L02-jsonld-organization, L02-jsonld-website-sitename, L02-root-metadata, L02-llms-txt, L02-home-pos7-contact-band, L02-home-pos8-footer, L02-brand-name-collision, L02-home-pos1-hero, L02-pillar-visibility, L02-pillar-experience, L02-pillar-conversion, L02-pillar-intelligence, L02-page-contact, L02-page-about, L02-page-legal, L02-jsonld-offercatalog-grow, L02-jsonld-product-offer-cards, L02-jsonld-breadcrumblist

### L02-gsc-search-generative-ai-control: Search Console setting: Search generative AI (Include or Exclude) (P1, unknown, not on customer path)

- Lives at: Search Console > Settings > Search generative AI (console)
- Purpose: Controls whether the site's links and content may appear in AI Overviews and AI Mode; Include is the default.
- State: Not read; it needs the property. The setting has been worldwide since 31/08/2026.
- Evidence:
  - Grounded 2026-10-24: the setting offers Include (default), Exclude or Inherit from parent; exclusion removes links and content from those features, is not a ranking signal and takes a few days — https://support.google.com/webmasters/answer/16908024 (worldwide as of 2026-08-31)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Someone sets Exclude and the site drops out of AI Overviews and AI Mode
- Customer sees on failure: We stop appearing in Google's AI answers.
- Fix or owner: Phill: once the property is found, confirm the setting is Include and leave it (console).
- Depends on: L02-gsc-domain-property; depended by: none recorded

### L02-home-pos3-living-cards-strip: Home position 3: Living cards product strip (P1, unknown, customer path)

- Lives at: Planned on `/` (IA sitemap-and-wireframe.md section 4, position 3); not built
- Purpose: Search: the product name, price and buyer words ('digital business card') as visible text, linking to /cards. Reader: the one thing you can buy today, what it costs and how it looks.
- State: Not built. To show: Ready-made $249 and Made for you $449, one-off, GST included, films labelled 'AI-generated'. Product and Offer markup belongs on /cards/order, not here.
- Evidence:
  - Grounded 2026-10-24: the strip carries 'Ready-made $249', 'Made for you $449', 'one-off, GST included', the 'AI-generated' label and one CTA to /cards — IA sitemap-and-wireframe.md section 4, position 3 (2026-10-24)
  - Grounded 2026-10-24: the IA bans a turnaround, 'saves to contacts' and any wallet or NFC claim, none tested or shipped — IA sitemap-and-wireframe.md section 4, position 3 (2026-10-24)
  - Grounded 2026-10-24: the home URL answers with a temporary redirect (307) to /auth/login?redirectTo=%2F, so no home section exists — curl -sI https://unite-group.in/ (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The strip's price differs from the checkout; A sample shown as a customer's; The AI-generated label missing
- Customer sees on failure: A price or promise that does not match what they pay for or receive.
- Fix or owner: Agent: build it from the same price source as /cards/order. Phill: confirm $249 and $449 are final (ground truth question 2).
- Depends on: L02-home-public-root, L02-home-position-map, L02-subpillar-living-cards, L02-search-phrases-autocomplete, L02-buyer-tradie-card; depended by: none recorded

### L02-home-pos5-proof: Home position 5: Proof (P1, unknown, customer path)

- Lives at: Planned on `/` (IA sitemap-and-wireframe.md section 4, position 5); not built
- Purpose: Search: first-hand evidence and an outbound link to an authoritative listing, with no review markup on our own words. Reader: evidence, not adjectives, with gaps shown as gaps.
- State: Not built. Real items today: the live card showroom and the RestoreAssist App Store listing (v1.0.5). Three slots stay '[PROOF TO COME]'. No testimonials exist.
- Evidence:
  - Grounded 2026-10-24: real items are the showroom and the RestoreAssist listing, plus three labelled [PROOF TO COME] slots; testimonials, client names and percentages are banned — IA sitemap-and-wireframe.md section 4, position 5 (2026-10-24)
  - Grounded 2026-10-24: no testimonials exist and the App Store listing is the only proof item for restoration buyers — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.3 (2026-10-23)
  - lead: the SEO/AEO/GEO page carries Google's rule that reviews a business marks up about itself earn no star results; not opened in this run
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A sample or composite shown as a client; Review or rating markup on our own words
- Customer sees on failure: Proof that turns out to be made up, which ends trust.
- Fix or owner: Agent: build with dated real items only. Phill: consent for any client item, and whether the page may name RestoreAssist (ground truth question 10).
- Depends on: L02-home-public-root, L02-home-position-map, L02-ai-answer-prompt-set; depended by: L02-page-results

### L02-home-pos6-answers: Home position 6: Answers (P1, unknown, customer path)

- Lives at: Planned on `/` (IA sitemap-and-wireframe.md section 4, position 6); not built
- Purpose: Search: visible question-and-answer text, quotable on its own; FAQ rich results no longer show, so FAQPage markup earns nothing visible. Reader: objections handled before the form.
- State: Not built. Five questions drafted from the live /cards 'Buyer questions'; the hosting length awaits the founder.
- Evidence:
  - Grounded 2026-10-24: five questions (what, how much, tier difference, what you need from me, subscription), one carrying '[hosting length: founder to confirm]' — IA sitemap-and-wireframe.md section 4, position 6 (2026-10-24)
  - Grounded 2026-10-24: the FAQ rich result 'will no longer appear in Google Search starting May 7, 2026' — https://developers.google.com/search/updates (entries 2026-05-08 and 2026-06-15)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An answer states a decision nobody has made; Answers drift from the order page
- Customer sees on failure: An answer that turns out wrong at checkout.
- Fix or owner: Agent: build from shipped facts only and link /resources/faq. Phill: hosting length and order terms (ground truth question 2).
- Depends on: L02-home-public-root, L02-home-position-map, L02-buyer-tradie-card; depended by: L02-page-resources-faq

### L02-home-pos7-contact-band: Home position 7: Contact band (P1, unknown, customer path)

- Lives at: Planned on `/` (IA sitemap-and-wireframe.md section 4, position 7); not built
- Purpose: Search: the contact details that Organization contactPoint repeats character for character. Reader: one way to reach a person.
- State: Not built. The form would post to the existing lead route; phone and email are placeholders; the only promise is 'We will email you. Nothing has been charged.'
- Evidence:
  - Grounded 2026-10-24: one form to the existing lead route, [PHONE] and [EMAIL] placeholders, and no response-time claim because nothing alerts anyone when an enquiry arrives — IA sitemap-and-wireframe.md section 4, position 7 (2026-10-24)
  - Grounded 2026-10-24: Organization markup recommends contactPoint, email and telephone among its properties — https://developers.google.com/search/docs/appearance/structured-data/organization (2026-09-08)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The form posts but nobody is told; Contact details differ from the markup; A second contact form elsewhere on the page
- Customer sees on failure: They send an enquiry and hear nothing.
- Fix or owner: Agent: build on the lead route with the alert path from the funnel layer. Phill: the public phone and email (business truth).
- Depends on: L02-home-public-root, L02-home-position-map, L02-entity-record; depended by: L02-jsonld-organization, L02-page-contact

### L02-home-pos8-footer: Home position 8: Footer (P1, unknown, customer path)

- Lives at: Planned on `/` (IA sitemap-and-wireframe.md sections 3.5 and 4, position 8); not built for `/`
- Purpose: Search: the legal name as visible text matching legalName in the markup, links to Privacy and Terms, and a small login link whose target is noindex. Reader: who you are dealing with.
- State: Not built for `/`. Live footers on other pages read 'Unite-Group Nexus Pty Ltd' and 'ABN pending'. The founder login link is planned small, in the footer only.
- Evidence:
  - Grounded 2026-10-24: /grow, /cards, /cards/order, privacy and terms each show 'Unite-Group Nexus Pty Ltd' and 'ABN pending'; /auth/login shows neither — curl of the six live pages (live 2026-10-24)
  - Grounded 2026-10-24: footer: legal name, 'ABN pending' placeholder, Privacy, Terms, the small 'Founder login' link, no social icons for accounts we cannot prove — design BRIEF.md section 1 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The footer's legal name differs from legalName in the markup; The login link gets indexed as a main page
- Customer sees on failure: No clear business name or ABN, so they doubt who they are paying.
- Fix or owner: Agent: build from the entity record. Phill: confirm the ABN (ground truth question 4).
- Depends on: L02-home-public-root, L02-home-position-map, L02-entity-record, L02-page-founder-login-indexing, L02-page-legal; depended by: L02-jsonld-organization

### L02-home-position-map: Home-page position map: which sections, in which order (P1, partial, customer path)

- Lives at: design BRIEF.md section order and IA sitemap-and-wireframe.md section 4 (eight positions); Wiki/google-business-profile-online-only-and-home-page-position-map-2026-10-24.md section 3.3 (top bar plus ten)
- Purpose: One agreed order of home sections, each with one job for search and one for the reader, so every design treatment and the build follow it.
- State: Two maps. BRIEF and IA: Hero, Four pillars, Living cards strip, How it works, Proof, Answers, Contact band, Footer. GBP page: top bar, Hero, one section per pillar, Proof, Answers, About, Contact, Footer.
- Evidence:
  - Grounded 2026-10-24: the brief fixes the order Hero, Four pillars, Living cards strip, How it works, Proof, Answers, Contact band, Footer; research 'may refine labels later' — design BRIEF.md section 1 (2026-10-24)
  - Grounded 2026-10-24: the GBP page maps a top bar plus positions 1 to 10, one section per pillar, About on its own, and no cards strip or how-it-works — Wiki/google-business-profile-online-only-and-home-page-position-map-2026-10-24.md section 3.3 (2026-10-24)
  - Grounded 2026-10-24: the IA gives each of its eight positions one job for search and one for the reader — IA sitemap-and-wireframe.md section 4 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Treatments and build follow different maps; A section with no stated job for search or for the reader
- Customer sees on failure: Nothing live yet; a home page whose order keeps changing between drafts.
- Fix or owner: Phill: choose one map. The brief lets the research refine labels, but the GBP page changes the sections themselves, so it needs your call (look and sequence are yours).
- Depends on: none recorded; depended by: L02-top-nav-pillar-dropdown, L02-home-public-root, L02-home-pos1-hero, L02-home-pos2-pillars, L02-home-pos3-living-cards-strip, L02-home-pos4-how-it-works, L02-home-pos5-proof, L02-home-pos6-answers, L02-home-pos7-contact-band, L02-home-pos8-footer

### L02-indexnow: IndexNow key file and publish ping (P1, unknown, not on customer path)

- Lives at: Not built. Would be a key file at https://unite-group.in/<key>.txt and a ping after each publish
- Purpose: Tells Bing and the other participating engines about new or changed URLs at once; Google does not take part.
- State: Absent: no key file in public/ and no 'indexnow' string in apps/web.
- Evidence:
  - Grounded 2026-10-24: a UTF-8 key file {key}.txt at the host root; up to 10,000 URLs per POST; a 202 reply means the URLs were received but the key is still being validated — https://www.indexnow.org/documentation (date not shown)
  - Grounded 2026-10-24: no IndexNow key file in apps/web/public and no 'indexnow' match in apps/web — ls and git grep in UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: the participating endpoints listed are Amazon, Bing, Naver, Seznam, Yandex and Yep, not Google — Wiki/website-connections-socials-consoles-2026-10-23.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A ping for a URL that redirects or is noindex; The key file removed while pings continue
- Customer sees on failure: Nothing directly; new pages reach Bing more slowly.
- Fix or owner: Agent: add the key file and a ping after each production publish, in a PR. Phill: merge and deploy (production).
- Depends on: L02-sitemap-xml, L02-bing-webmaster-import; depended by: none recorded

### L02-jsonld-offercatalog-grow: OfferCatalog structured data on /grow (the only JSON-LD live) (P1, partial, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/grow/page.tsx and packages.ts; tests grow.test.tsx and grow-jsonld.test.tsx
- Purpose: Describes the three /grow packages and their prices to search engines.
- State: Live and parses: provider Organization 'Unite-Group Nexus Pty Ltd', offers 495/397, 2495/497 and 3995/995 AUD (setup/monthly), VAT not included, areaServed AU and NZ. All three packages are candidates in the IA.
- Evidence:
  - Grounded 2026-10-24: /grow carries one ld+json block that parses: Local Growth 495 setup and 397 monthly, Website + Found 2495 and 497, Lead Machine 3995 and 995, AUD, valueAddedTaxIncluded false — curl https://unite-group.in/grow and a JSON parse (live 2026-10-24)
  - Grounded 2026-10-24: grow.test.tsx asserts it 'publishes an OfferCatalog with every package, prices marked ex GST'; grow-jsonld.test.tsx checks script-tag escaping — UG repo at 2bfd888ef, apps/web/src/app/grow/__tests__ (commit 2026-10-19)
  - Grounded 2026-10-24: Offer markup is only for shipped items whose marked-up price matches the visible price; the three packages are candidates — IA sitemap-and-wireframe.md sections 2.2 and 2.3 (2026-10-24)
- Check: grow.test.tsx (every package present, ex GST) and grow-jsonld.test.tsx (escaping). Neither checks that the offers are sold. (watched failing: no, so not yet a control)
- Failure modes: The markup advertises packages that are not delivered; The setup fee is the main price, which can mislead
- Customer sees on failure: Search features may show package prices for services not yet delivered.
- Fix or owner: Phill: confirm which packages are sold. Agent: then mark candidates per the IA display rules (no Offer) and update the test.
- Depends on: L02-page-grow-packages, L02-entity-record; depended by: none recorded
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L02-jsonld-organization: Organization (or OnlineBusiness) structured data on the home page (P1, unknown, customer path)

- Lives at: Not built. Planned on `/` (IA sitemap-and-wireframe.md section 5); apps/web/src/lib/content/geo-schema.ts makes Article and FAQ markup only
- Purpose: States the business's name, legal name, URL, logo and contact so Google can tell it apart from other firms called Unite Group.
- State: Absent: the only JSON-LD in apps/web is the /grow OfferCatalog. The IA says Organization; the GBP page recommends the OnlineBusiness subtype. LocalBusiness is wrong: it needs a physical address.
- Evidence:
  - Grounded 2026-10-24: only grow/page.tsx, packages.ts and the grow JSON-LD test contain ld+json in apps/web — git grep ld+json in UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: Organization markup: home page recommended, 'There are no required properties', and the logo 'must be 112x112px, at minimum' — https://developers.google.com/search/docs/appearance/structured-data/organization (2026-09-08)
  - Grounded 2026-10-24: LocalBusiness requires address, 'The physical location of the business.' — https://developers.google.com/search/docs/appearance/structured-data/local-business (2026-09-08)
  - Grounded 2026-10-24: OnlineBusiness is 'A particular online business, either standalone or the online part of a broader organization', under Organization — https://schema.org/OnlineBusiness (V30.1, 2026-09-16)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: LocalBusiness or an address added for an online-only business; Names differ from the visible page; An unconfirmed ABN in taxID
- Customer sees on failure: Search mixes us up with Unite Group PLC and others, or shows wrong business details.
- Fix or owner: Agent: add Organization (OnlineBusiness subtype if Phill agrees) to `/` from the entity record, with a test that it parses and matches the footer. Phill: confirm the values.
- Depends on: L02-entity-record, L02-home-public-root, L02-home-pos7-contact-band, L02-home-pos8-footer, L02-brand-name-collision; depended by: L02-brand-name-collision

### L02-jsonld-product-offer-cards: Product and Offer structured data for the living card (P1, unknown, customer path)

- Lives at: Not built. Planned on /cards/order (IA sitemap-and-wireframe.md sections 2.3 and 4)
- Purpose: Puts the card's name and its A$249 or A$449 price into search features, matching the visible prices.
- State: Absent: /cards and /cards/order carry no JSON-LD.
- Evidence:
  - Grounded 2026-10-24: no ld+json block on /cards or /cards/order — curl of both live pages (live 2026-10-24)
  - Grounded 2026-10-24: Product and Offer go on the selling page 'only where the marked-up price matches the visible price' — IA sitemap-and-wireframe.md section 2.3 (2026-10-24)
  - lead: Google's product and merchant listing pages were not opened in this run; required properties for a digital good are unverified
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The marked-up price differs from the checkout; Merchant listing rules not met for a digital product
- Customer sees on failure: Nothing until built; if wrong later, search shows a different price from checkout.
- Fix or owner: Agent: add it with a test that compares markup prices with the Stripe-linked tiers.
- Depends on: L02-page-cards-order, L02-entity-record; depended by: none recorded

### L02-jsonld-website-sitename: WebSite structured data and site name (P1, unknown, customer path)

- Lives at: Not built. Planned on `/` (IA sitemap-and-wireframe.md section 4)
- Purpose: Tells Google the preferred site name and any alternate name; it 'must be on the home page of the site'.
- State: Absent; `/` redirects. No page carries og:site_name. The planned name 'Unite Group' with alternate 'Unite-Group Nexus' waits on the public-name decision.
- Evidence:
  - Grounded 2026-10-24: WebSite structured data 'must be on the home page of the site', meaning the root URI, and the name should be used consistently — https://developers.google.com/search/docs/appearance/site-names (2025-12-10)
  - Grounded 2026-10-24: WebSite on `/` with name 'Unite Group', alternateName 'Unite-Group Nexus' and og:site_name 'Unite Group' — IA sitemap-and-wireframe.md section 4 (2026-10-24)
  - Grounded 2026-10-24: none of the four fetched live pages carries og:site_name — curl of /auth/login, /grow, /cards, /cards/order (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The site name shows as the bare domain or another firm's name
- Customer sees on failure: Search shows 'unite-group.in' or a confusing name above our results.
- Fix or owner: Agent: add it with the public home. Phill: the public name (ground truth question 8).
- Depends on: L02-home-public-root, L02-entity-record, L02-root-metadata, L02-brand-name-collision, L02-home-pos1-hero; depended by: none recorded

### L02-page-about: About page (/about) (P1, unknown, customer path)

- Lives at: Planned route /about (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Ties the brand to a named person and legal entity: Phill McGurk, the restoration business, software and sites for trades, Australia and NZ.
- State: Not built.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: row 22 reads 'Phill McGurk, the restoration business, software and sites for trades, Australia and NZ' — IA sitemap-and-wireframe.md section 1 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Nav item leads to a 404 or the login page; The page claims proof or details that do not exist
- Customer sees on failure: A broken link in the top bar, or a page that says less than the buyer needs.
- Fix or owner: Agent: build from facts Phill confirms, with no stock headshots or invented staff. Phill: what the page may say about the restoration business (ground truth question 6).
- Depends on: L02-proxy-public-allowlist, L02-entity-record, L02-buyer-restoration-firm; depended by: L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-page-cards-order: Order page: Get your own living card (/cards/order, live) (P1, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/cards/order/page.tsx; https://unite-group.in/cards/order
- Purpose: The selling page: two tiers with Stripe links and an enquiry form. Product and Offer markup belongs here.
- State: Live: 200, title 'Get your own living card | Unite Group', canonical, index and follow, no JSON-LD, linked only from /cards. Card payments use Stripe links whose merchant is CARSI Pty Ltd, settled by Phill.
- Evidence:
  - Grounded 2026-10-24: cards/order/page.tsx sets title 'Get your own living card | Unite Group', a canonical URL and index, follow, with no JSON-LD — UG repo at 2bfd888ef, apps/web/src/app/cards/order/page.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: /cards/order answers 200; of the fetched pages (/grow, /cards, /auth/login, privacy, terms) only /cards links to it — curl and link extraction of the live pages (live 2026-10-24)
  - Grounded 2026-10-24: cards.test.tsx checks each tier has its own price and Stripe link and refuses any link that is not an https Stripe Payment Link — UG repo at 2bfd888ef, apps/web/src/app/cards/__tests__/cards.test.tsx (commit 2026-10-23)
- Check: Live probe: curl the sitemap; pass when /cards/order is listed. Unit: cards.test.tsx (tiers, prices, Stripe link shape); proxy-matcher.test.ts (/cards/order public). Nothing checks its search markup. (watched failing: no, so not yet a control)
- Failure modes: Not in the sitemap; Product markup, once added, drifts from the visible price
- Customer sees on failure: The order page is hard to reach from search; if markup drifts, search shows a different price.
- Fix or owner: Agent: add it to the sitemap, and add Product and Offer markup that matches the visible prices. Phill: merge and deploy.
- Depends on: L02-subpillar-living-cards, L02-proxy-public-allowlist; depended by: L02-jsonld-product-offer-cards

### L02-page-contact: Contact page (/contact) (P1, unknown, customer path)

- Lives at: Planned route /contact (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Target of the one Contact item: one form, [PHONE] and [EMAIL], with details that match Organization contactPoint.
- State: Not built. Enquiry forms exist only on /grow and /cards/order, posting to the public /api/leads route.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: PUBLIC_PATHS includes /api/leads, the route the existing enquiry forms post to — UG repo at 2bfd888ef, apps/web/src/proxy.ts (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Nav item leads to a 404 or the login page; The page claims proof or details that do not exist
- Customer sees on failure: A broken link in the top bar, or a page that says less than the buyer needs.
- Fix or owner: Agent: build on the existing lead route with the alert path from the funnel layer. Phill: the public phone and email.
- Depends on: L02-proxy-public-allowlist, L02-entity-record, L02-home-pos7-contact-band; depended by: L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-page-founder-login-indexing: Founder login page in search (/auth/login) (P1, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/(auth)/auth/login; https://unite-group.in/auth/login
- Purpose: Phill's personal login (no customer login exists). It must stay reachable by a small footer link and out of search results.
- State: Indexable: answers 200 with title 'Unite-Group Nexus', the private CRM description, no robots meta and no canonical. robots.txt leaves /auth open. It is where `/` redirects, so it may stand in for the home in search.
- Evidence:
  - Grounded 2026-10-24: /auth/login answers 200 with title 'Unite-Group Nexus', description 'Private founder CRM and operating cockpit', no robots meta and no canonical — curl https://unite-group.in/auth/login (live 2026-10-24)
  - Grounded 2026-10-24: no file in the (auth) route group sets metadata, robots or noindex; the same search matched cards/page.tsx as a control — grep over UG repo at 2bfd888ef, apps/web/src/app/(auth) (commit 2026-10-23)
  - Grounded 2026-10-24: the `*` group disallows only /founder/, /api/ and /docs, so /auth is open to crawlers — curl https://unite-group.in/robots.txt (live 2026-10-24)
- Check: Live probe: curl -s https://unite-group.in/auth/login; pass when a robots noindex meta tag or X-Robots-Tag header is present and the sitemap omits it. (watched failing: no, so not yet a control)
- Failure modes: The login page shows in brand searches; The login page is treated as the site's home page
- Customer sees on failure: A search result that opens a login form for a 'private founder CRM'.
- Fix or owner: Agent: add noindex to the auth pages and keep them out of the sitemap, leaving /auth crawlable so the noindex can be read (model knowledge, unverified). Phill: merge and deploy.
- Depends on: L02-root-metadata, L02-robots-txt-file; depended by: L02-home-pos8-footer

### L02-page-grow-packages: Packages page: /grow (live) (P1, known, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/grow/page.tsx and packages.ts; https://unite-group.in/grow; tests src/app/grow/__tests__
- Purpose: The package and quotation path for the local-business buyer; the IA links it from every pillar page and the home pillar block.
- State: Live: 200, title 'Local business growth: websites, Google profile and AI search | Unite Group', canonical, index and follow, one OfferCatalog. An orphan: not in the sitemap, linked from nothing. The IA calls all three packages candidates.
- Evidence:
  - Grounded 2026-10-24: grow/page.tsx sets that title, canonical https://unite-group.in/grow and robots index, follow — UG repo at 2bfd888ef, apps/web/src/app/grow/page.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: /grow links only to /privacy-policy and /terms-of-service and is not in the live sitemap — curl and link extraction of https://unite-group.in/grow (live 2026-10-24)
  - Grounded 2026-10-24: Local Growth, Website + Found, Lead Machine and the free audit are candidates, and no code produces the audit report — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: Live probe: curl the sitemap and `/`; pass when /grow is listed and linked. Unit: grow.test.tsx (packages, ex-GST prices, OfferCatalog, no pay button without a link); proxy-matcher.test.ts (/grow public). (watched failing: no, so not yet a control)
- Failure modes: Orphan page; Candidate packages sold as if delivered; 'Free audit' call to action with no delivery path
- Customer sees on failure: Priced monthly packages, and a free audit that nothing yet produces.
- Fix or owner: Agent: add /grow to the sitemap and link it from home and the pillar pages; show candidates per the IA display rules. Phill: confirm which packages are sold and who runs the free audit.
- Depends on: L02-proxy-public-allowlist, L02-buyer-local-business, L02-crawler-googlebot; depended by: L02-home-pos2-pillars, L02-jsonld-offercatalog-grow

### L02-page-results: Results page (called Proof in the GBP page) (/results) (P1, unknown, customer path)

- Lives at: Planned route /results (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Real artefacts only, placeholders labelled; the deep version of home position 5.
- State: Not built. The IA names it 'Results'; the GBP page calls the item 'Proof' and adds it to the nav only once it holds one real item.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: row 21 reads 'Real artefacts only, placeholders labelled' — IA sitemap-and-wireframe.md section 1 (2026-10-24)
  - Grounded 2026-10-24: open question 5 recommends listing only items with a real page; Proof joins when it holds one real item — Wiki/google-business-profile-online-only-and-home-page-position-map-2026-10-24.md open questions (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Nav item leads to a 404 or the login page; The page claims proof or details that do not exist
- Customer sees on failure: A broken link in the top bar, or a page that says less than the buyer needs.
- Fix or owner: Phill: name it (Results or Proof) and approve any client item. Agent: build with dated real items only.
- Depends on: L02-proxy-public-allowlist, L02-home-pos5-proof; depended by: L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-pillar-conversion: Pillar page: Conversion (/conversion) (P1, unknown, customer path)

- Lives at: Planned route /conversion (IA sitemap-and-wireframe.md section 1); no apps/web/src/app/conversion folder at HEAD
- Purpose: Hub for turning a visit into a call: living cards (shipped), website CRM, lead capture and automation. It links /cards, each sub-pillar, /grow and /contact.
- State: Not built. The only shipped product in the catalogue sits here: living cards at /cards, URL kept as a declared exception. Website CRM is a candidate; lead capture and automation are partial.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: /cards and /cards/order stay as a declared exception under /conversion, beside /conversion/website-crm, /lead-capture and /automation — IA sitemap-and-wireframe.md section 1 (2026-10-24)
  - Grounded 2026-10-24: the living card is 'shipped (listing and checkout); completed payment unproven'; website CRM 'candidate'; lead capture and automation 'partial' — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: build with the card as the lead item and the rest per the display rules. Phill: confirm the sold lines (master spec section 6).
- Depends on: L02-proxy-public-allowlist, L02-entity-record, L02-subpillar-living-cards; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml, L02-subpillar-website-crm, L02-subpillar-lead-capture, L02-subpillar-automation

### L02-pillar-experience: Pillar page: Experience (/experience) (P1, unknown, customer path)

- Lives at: Planned route /experience (IA sitemap-and-wireframe.md section 1); no apps/web/src/app/experience folder at HEAD
- Purpose: Hub for a website that works: AI website generation and redesign, managed updates and AI content. It carries charter purchases 1 and 2 and links each sub-pillar, /grow and /contact.
- State: Not built. AI website is 'partial (engine) and candidate (offer)', managed updates 'candidate', AI content 'partial'. unite-group.in itself is not made by the website engine.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: the rows place /experience/ai-website, /experience/managed-updates and /experience/ai-content under /experience — IA sitemap-and-wireframe.md section 1 (2026-10-24)
  - Grounded 2026-10-24: AI website is 'partial (engine) and candidate (offer)', managed updates 'candidate' and AI content 'partial' — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: build once Phill confirms what is sold, showing candidates as 'coming'. Phill: confirm the new-website and update offers (price, scope, terms).
- Depends on: L02-proxy-public-allowlist, L02-entity-record, L02-buyer-local-business; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml, L02-subpillar-ai-website, L02-subpillar-managed-updates, L02-subpillar-ai-content

### L02-pillar-visibility: Pillar page: Visibility (/visibility) (P1, unknown, customer path)

- Lives at: Planned route /visibility (IA sitemap-and-wireframe.md section 1); no apps/web/src/app/visibility folder at HEAD
- Purpose: Hub for getting found: SEO, AI answers, generative engines and local search. It targets the broad need and links each sub-pillar, /grow and /contact once.
- State: Not built. All four sub-pillars are 'partial': some tooling runs, none is a shipped product, and our own robots.txt, sitemap and llms.txt contradict what this pillar would sell.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: the rows place /visibility/seo, /visibility/ai-answers, /visibility/generative-engines and /visibility/local-search under /visibility, all 'new' — IA sitemap-and-wireframe.md section 1 (2026-10-24)
  - Grounded 2026-10-24: SEO and technical search, AEO, GEO and Local search are each marked 'partial' — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: fix our own robots.txt, sitemap and llms.txt first, then build once Phill confirms what is sold, running claim-verifier on the copy. Phill: confirm the sold lines (master spec section 6).
- Depends on: L02-proxy-public-allowlist, L02-entity-record, L02-buyer-local-business, L02-search-phrases-autocomplete, L02-llms-txt; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml, L02-subpillar-seo, L02-subpillar-aeo, L02-subpillar-geo, L02-subpillar-local-search

### L02-search-phrases-autocomplete: What buyers type: dated autocomplete lists (P1, partial, customer path)

- Lives at: Wiki/competitors-nexus-websites-and-cards-2026-10-23.md; Wiki/living-business-cards-offer-2026-10-23.md section (d)
- Purpose: The words the pillar pages, headings and link text must use so each buyer reaches the right page.
- State: Lists exist for Google AU, Bing AU and YouTube, read 23/10/2026 and re-run 24/10/2026 with the same result. No volumes. 'Living business card' collides with unrelated meanings and is kept out of headlines.
- Evidence:
  - Grounded 2026-10-24: Google AU suggestions for 'digital business card' were australia, free, with qr code, iphone, app and apple wallet; the 24/10 re-run matched — Wiki/competitors-nexus-websites-and-cards-2026-10-23.md (2026-10-24)
  - Grounded 2026-10-24: suggestions for 'website for tradies' include australia, adelaide and melbourne; 'how much does a website cost australia' and 'ai website builder' are recorded — Wiki/competitors-nexus-websites-and-cards-2026-10-23.md (2026-10-24)
  - Grounded 2026-10-24: 'living business card' collides with forever living, young living and assisted living; volumes are marked UNVERIFIED — Wiki/living-business-cards-offer-2026-10-23.md section (d) (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Autocomplete shows what people type, not how many do; The lists go stale; each is a dated snapshot
- Customer sees on failure: Nothing directly; a page written around the wrong words is not found.
- Fix or owner: Agent: re-run the free autocomplete reads monthly and keep dated lists beside the pillar pages; add Search Console queries once the property is verified.
- Depends on: L02-keyword-volume-source; depended by: L02-buyer-tradie-card, L02-buyer-local-business, L02-ai-answer-prompt-set, L02-pillar-visibility, L02-home-pos3-living-cards-strip

### L02-subpillar-aeo: Sub-pillar page: AI answer visibility (/visibility/ai-answers) (P1, unknown, customer path)

- Lives at: Planned route /visibility/ai-answers (IA sitemap-and-wireframe.md section 1); not built
- Purpose: For buyers who ask ChatGPT or Google AI about local services; links up to Visibility and across to the GEO page.
- State: Not built. 'partial': the standard exists, but our own llms.txt, robots.txt and sitemap contradict it, and the AI-answer check runs in mock mode.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: copy is limited to the files we publish and the monthly check we run, 'never "you will be cited"' — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
  - Grounded 2026-10-24: 'Structured data isn't required for generative AI search, and there's no special schema.org markup you need to add.' — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (2026-07-10)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: fix our own robots.txt and llms.txt and start the dated prompt check before building. Phill: confirm it is sold.
- Depends on: L02-pillar-visibility, L02-proxy-public-allowlist, L02-llms-txt, L02-robots-txt-file, L02-ai-answer-prompt-set, L02-crawler-oai-searchbot, L02-crawler-chatgpt-user, L02-crawler-claude-searchbot, L02-crawler-claude-user, L02-crawler-perplexitybot; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-ai-website: Sub-pillar page: AI website generation and redesign (/experience/ai-website) (P1, unknown, customer path)

- Lives at: Planned route /experience/ai-website (IA sitemap-and-wireframe.md section 1); not built
- Purpose: The new-website purchase (charter purchase 1): a site built for the client and approved by them before it goes live.
- State: Not built. 'partial (engine) and candidate (offer)': only the generate stage runs in internal code; no client site exists; unite-group.in is not made by it.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: three purchases: a new website, an update to an existing website, and our own storefront — Wiki/website-operating-system-charter-2026-10-24.md section 0 (2026-10-24)
  - Grounded 2026-10-24: copy is limited to a site built for you that you approve before it goes live, with no 'in days', page count or speed score — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Phill: confirm the new-website offer (price, scope, turnaround). Agent: show it as 'coming' until then.
- Depends on: L02-pillar-experience, L02-proxy-public-allowlist; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-lead-capture: Sub-pillar page: Lead capture and pipelines (/conversion/lead-capture) (P1, unknown, customer path)

- Lives at: Planned route /conversion/lead-capture (IA sitemap-and-wireframe.md section 1); not built
- Purpose: A form on the client's site that lands in a pipeline; our own forms are the proof.
- State: Not built. 'partial': the public lead route exists in code and forms run on /grow and /cards/order, but submission is untested and nothing alerts anyone when an enquiry arrives.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: lead capture is 'partial': submission untested and no alert when an enquiry arrives — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: test our own form end to end with an alert first, then build. Phill: confirm it is sold.
- Depends on: L02-pillar-conversion, L02-proxy-public-allowlist; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-local-search: Sub-pillar page: Local search (/visibility/local-search) (P1, unknown, customer path)

- Lives at: Planned route /visibility/local-search (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Local search for clients who meet customers in person (trades, clinics); it never claims a Business Profile of our own.
- State: Not built. 'partial': profile checks and a posting calendar exist as skills; profile set-up and upkeep is a kit not yet built.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: row 6 reads 'Sub-pillar, for clients who meet customers in person', and the page says nothing about our own profile — IA sitemap-and-wireframe.md sections 1 and 2.2 (2026-10-24)
  - Grounded 2026-10-24: 'To qualify for a Business Profile, a business must make in-person contact with customers during its stated hours.' — https://support.google.com/business/answer/13763036 (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: build for in-person clients only, with no claim about our own profile. Phill: confirm it is sold.
- Depends on: L02-pillar-visibility, L02-proxy-public-allowlist, L02-gbp-online-only; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-managed-updates: Sub-pillar page: Managed website updates (/experience/managed-updates) (P1, unknown, customer path)

- Lives at: Planned route /experience/managed-updates (IA sitemap-and-wireframe.md section 1); not built
- Purpose: The update purchase (charter purchase 2): changes, new pages and fixes to an existing site.
- State: Not built. 'candidate' (kit K8, planned); the page may say 'coming' only.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: three purchases: a new website, an update to an existing website, and our own storefront — Wiki/website-operating-system-charter-2026-10-24.md section 0 (2026-10-24)
  - Grounded 2026-10-24: managed website updates are a 'candidate' whose copy is limited to 'coming' — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Phill: say when updates can be delivered and at what price (business truth). Agent: show it as 'coming' until then.
- Depends on: L02-pillar-experience, L02-proxy-public-allowlist; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-seo: Sub-pillar page: SEO and technical search (/visibility/seo) (P1, unknown, customer path)

- Lives at: Planned route /visibility/seo (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Ranks for technical SEO and site-check searches; says what we check by hand and links up to Visibility, across to AI answers, and to /contact.
- State: Not built. 'partial': seo-page runs with no paid tool; the audit, rankings and PDF skills need the DataForSEO credential; no dated check of our own site exists.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: copy is limited to 'One page checked by hand with a fix list; no score, no ranking promise' — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: check our own site first as the dated proof, then build once the line is confirmed as sold. Phill: confirm it is sold.
- Depends on: L02-pillar-visibility, L02-proxy-public-allowlist, L02-keyword-volume-source; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-top-nav-pillar-dropdown: Top navigation: pillar dropdown first, exactly one Contact, no Home (P1, unknown, customer path)

- Lives at: Not built. Planned in the design BRIEF.md and IA sitemap-and-wireframe.md section 3; would be one shared header in apps/web
- Purpose: Puts a crawlable link to every pillar and sub-pillar on every page and gets a buyer to any service in one click.
- State: No public header exists at HEAD: /grow and /cards each carry their own and link no pillar page. No pillar route exists. The IA and the 24/10 GBP page disagree on the dropdown label and the items after it.
- Evidence:
  - Grounded 2026-10-24: founder rules: no Home item, the first item is the pillar dropdown holding the sub-pillars, exactly one Contact, no duplicate items — design BRIEF.md section 1 (2026-10-24)
  - Grounded 2026-10-24: the IA labels the dropdown 'What we do', then Living cards, Results, About, Resources and one Contact button — IA sitemap-and-wireframe.md section 3.1 (2026-10-24)
  - Grounded 2026-10-24: the GBP page puts a 'Pillars' dropdown first, then What we do, Proof, About, Resources, Contact — Wiki/google-business-profile-online-only-and-home-page-position-map-2026-10-24.md section 3.2 (2026-10-24)
  - Grounded 2026-10-24: /grow links only to privacy and terms; /cards and /cards/order link to each other and to privacy and terms; privacy and terms link only to each other; no page carries a shared header — links extracted from the live pages with curl (live 2026-10-24)
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Menu links injected by script without real anchors; A second Contact or a Home item creeps in; Dropdown links to pages that do not exist or redirect to login
- Customer sees on failure: They cannot find the service they came for, or a menu link opens the login page.
- Fix or owner: Phill: pick one dropdown label and item list (the IA and the GBP page differ). Agent: build one header for every public page, with every link in the HTML while the menu is closed.
- Depends on: L02-home-position-map, L02-proxy-public-allowlist, L02-pillar-visibility, L02-pillar-experience, L02-pillar-conversion, L02-pillar-intelligence, L02-page-contact, L02-page-about, L02-page-results, L02-page-resources-faq, L02-subpillar-living-cards, L02-subpillar-seo, L02-subpillar-aeo, L02-subpillar-geo, L02-subpillar-local-search, L02-subpillar-ai-website, L02-subpillar-managed-updates, L02-subpillar-ai-content, L02-subpillar-website-crm, L02-subpillar-lead-capture, L02-subpillar-automation, L02-subpillar-analytics, L02-subpillar-ai-agents; depended by: L02-home-public-root

### L02-bing-places: Bing Places for Business listing (P2, partial, not on customer path)

- Lives at: Bing Places (console); none known for Unite Group
- Purpose: A local listing on Bing; the same question as the Google profile.
- State: Not eligible by inference: the GBP page quotes Bing requiring an address open to customers or a service area where staff travel. Bing's help page is script-rendered and gave no text to the fetch tool here.
- Evidence:
  - Grounded 2026-10-24: fetching the help page returned only the word 'Search', so its rules could not be read with this tool — https://www.bing.com/forbusiness/help (date not shown)
  - lead: the GBP page quotes Bing: listings 'must have a physical address open to customers OR provide an area of service where employees travel to visit the customer' (read in a browser 24/10/2026)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A listing created anyway with a mailing address, against Bing's rules
- Customer sees on failure: Nothing if none exists.
- Fix or owner: Phill: no Bing Places listing for Unite Group unless it starts meeting customers in person (accounts).
- Depends on: L02-gbp-online-only; depended by: none recorded

### L02-buyer-restoration-firm: Buyer 3: restoration firm owner (About story only on this site) (P2, partial, not on customer path)

- Lives at: Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.3
- Purpose: Phill's restoration background is the About story on unite-group.in; restoration buyers are served by RestoreAssist, NRPG and CARSI, not sold to here.
- State: Illustrative only: the example owner is a composite from the voice guide. The IA shows RestoreAssist on Results and About as proof, never as a catalogue item.
- Evidence:
  - Grounded 2026-10-24: buyer 3.3 cites the voice guide's 'Karen' example and says 'It is illustrative, not a customer.' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3.3 (2026-10-23)
  - Grounded 2026-10-24: the IA keeps RestoreAssist out of the catalogue and shows its App Store listing on Results and About only — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A composite person presented as a real customer
- Customer sees on failure: A made-up client, which a careful reader spots, and then stops trusting the site.
- Fix or owner: Agent: keep composites off public pages. Phill: say what the About page may say about the restoration business (ground truth question 6).
- Depends on: none recorded; depended by: L02-page-about

### L02-crawler-anthropic-legacy-tokens: anthropic-ai and Claude-Web groups (old tokens) (P2, partial, not on customer path)

- Lives at: robots.txt groups 'User-agent: anthropic-ai' and 'User-agent: Claude-Web'
- Purpose: Meant to keep Anthropic crawlers out; neither token appears on Anthropic's current crawler page.
- State: Both groups shut out everything but, by inference, match no current Anthropic crawler, so they do nothing while ClaudeBot stays open.
- Evidence:
  - Grounded 2026-10-24: Bots listed: ClaudeBot (training), Claude-User (user fetches), Claude-SearchBot (search); not anthropic-ai or Claude-Web — https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler (2026-04-07)
  - Grounded 2026-10-24: the groups for GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web each hold Disallow / under the comment 'Block AI training crawlers from private business data' — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl the file; pass when every named group matches a token on its owner's current crawler page. (watched failing: no, so not yet a control)
- Failure modes: Dead groups give a false sense of control
- Customer sees on failure: Nothing.
- Fix or owner: Agent: replace both groups with current names in the robots rewrite, per Phill's training choice.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: none recorded
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L02-crawler-ccbot: CCBot (Common Crawl) (P2, partial, not on customer path)

- Lives at: robots.txt group 'User-agent: CCBot'
- Purpose: Common Crawl's crawler; its page gives the robots.txt block but does not say what the data is used for.
- State: Shut out of every path under the training comment.
- Evidence:
  - Grounded 2026-10-24: its user agent is 'CCBot/2.0 (https://commoncrawl.org/faq/)', blocked by 'User-agent: CCBot' with 'Disallow: /'; uses of the data are not stated — https://commoncrawl.org/ccbot (date not shown, copyright 2026)
  - Grounded 2026-10-24: the groups for GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web each hold Disallow / under the comment 'Block AI training crawlers from private business data' — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
  - model knowledge, unverified: Common Crawl data is widely used to train language models
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the CCBot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when the result matches the training choice Phill records (none is recorded yet). (watched failing: no, so not yet a control)
- Failure modes: None for search
- Customer sees on failure: Nothing.
- Fix or owner: Phill: include it in the training choice. Agent: keep or remove the group to match.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: none recorded
- Note: critic: Move the line out of evidence[] into state as an open question; status stays partial on the remaining Grounded lines.

### L02-crawler-claudebot: ClaudeBot (Anthropic training) (P2, partial, not on customer path)

- Lives at: robots.txt `*` group (no ClaudeBot group)
- Purpose: Anthropic's training crawler.
- State: Allowed through `*`, although the file's comment says AI training crawlers are blocked.
- Evidence:
  - Grounded 2026-10-24: Bots listed: ClaudeBot (training), Claude-User (user fetches), Claude-SearchBot (search); not anthropic-ai or Claude-Web — https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler (2026-04-07)
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
  - Grounded 2026-10-24: the groups for GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web each hold Disallow / under the comment 'Block AI training crawlers from private business data' — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the ClaudeBot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when the result matches the training choice Phill records (none is recorded yet). (watched failing: no, so not yet a control)
- Failure modes: The file says training crawlers are blocked while this one is open
- Customer sees on failure: Nothing.
- Fix or owner: Phill: the training choice. Agent: then name ClaudeBot explicitly either way so the file matches its comment.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: none recorded

### L02-crawler-google-extended: Google-Extended (Gemini training token) (P2, partial, not on customer path)

- Lives at: robots.txt `*` group (no Google-Extended group)
- Purpose: Controls whether Google may use crawled content to train future Gemini models; it 'does not impact a site's inclusion in Google Search nor is it used as a ranking signal'.
- State: Allowed (no group), although the file's comment says AI training crawlers are blocked.
- Evidence:
  - Grounded 2026-10-24: Google-Extended manages use for 'training future generations of Gemini models' and 'does not impact a site's inclusion in Google Search nor is it used as a ranking signal' — https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers (2026-10-15)
  - Grounded 2026-10-24: there is no group for this crawler, so the `*` group applies: Allow / with Disallow /founder/, /api/ and /docs — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the Google-Extended group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when the result matches the training choice Phill records (none is recorded yet). (watched failing: no, so not yet a control)
- Failure modes: The file says training crawlers are blocked while this token is open
- Customer sees on failure: Nothing.
- Fix or owner: Phill: include it in the training choice. Agent: then set the group to match.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: none recorded

### L02-crawler-gptbot: GPTBot (OpenAI training) (P2, partial, not on customer path)

- Lives at: robots.txt group 'User-agent: GPTBot'
- Purpose: OpenAI's training crawler; OpenAI says 'Each setting is independent of the others', so blocking it does not affect ChatGPT search.
- State: Shut out of every path by its own group.
- Evidence:
  - Grounded 2026-10-24: GPTBot is used for training, and 'Each setting is independent of the others' — https://developers.openai.com/api/docs/bots (date not shown)
  - Grounded 2026-10-24: the groups for GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web each hold Disallow / under the comment 'Block AI training crawlers from private business data' — UG repo at 2bfd888ef, apps/web/public/robots.txt (commit 2026-10-23)
- Check: Live probe: curl -s https://unite-group.in/robots.txt, take the GPTBot group (else `*`) and apply Google's longest-match rule to /grow and /founder/x; pass when the result matches the training choice Phill records (none is recorded yet). (watched failing: no, so not yet a control)
- Failure modes: None for search; the block only withholds training use
- Customer sees on failure: Nothing.
- Fix or owner: Phill: decide whether the public pages may be used for model training (a separate business choice); the current block fits a 'no'.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: none recorded

### L02-crawler-user-fetchers: User-triggered fetchers that may ignore robots.txt (P2, partial, customer path)

- Lives at: robots.txt `*` group and the ChatGPT-User group; the real control is the proxy.ts login gate
- Purpose: Fetch a page because a person asked an assistant; robots.txt is not a reliable control for them.
- State: Perplexity-User and Claude-User are allowed through `*`; ChatGPT-User is shut out by name. Private paths are protected by the login gate, not by robots.txt, as the file's own comment says.
- Evidence:
  - Grounded 2026-10-24: 'Since a user requested the fetch, this fetcher generally ignores robots.txt rules.' (Perplexity-User) — https://docs.perplexity.ai/guides/bots (date not shown)
  - Grounded 2026-10-24: for ChatGPT-User 'robots.txt rules may not apply' — https://developers.openai.com/api/docs/bots (date not shown)
  - lead: the SEO/AEO/GEO page also lists Google-Agent as a user-triggered fetcher; Google's page for it was not opened in this run
- Check: Live probe: curl -sI a /founder and an /api path with each fetcher's user agent; pass when each answers with the login redirect or 401, never content. (watched failing: no, so not yet a control)
- Failure modes: Treating robots.txt as access control
- Customer sees on failure: Nothing, while private paths stay behind the login gate.
- Fix or owner: Agent: keep private data behind proxy.ts and never rely on robots.txt for it.
- Depends on: L02-robots-txt-file, L02-cdn-bot-rules; depended by: L02-proxy-public-allowlist

### L02-gsc-generative-ai-report: Search Console Generative AI performance report (P2, unknown, not on customer path)

- Lives at: Search Console > Performance > Generative AI (console)
- Purpose: Counts impressions in AI Overviews and AI Mode by page, country, date and device; the measured proof for the Visibility pillar.
- State: Not read; it needs the property, and the report may not appear with too few impressions.
- Evidence:
  - Grounded 2026-10-24: the report covers AI Overviews and AI Mode, impressions only, by final URL, country, date (Pacific Time) and device, and may not appear with too few impressions — https://support.google.com/webmasters/answer/16984139 (date not shown)
  - Grounded 2026-10-24: 'As of August 31, 2026, we've rolled out these insights to all websites worldwide.' — https://support.google.com/webmasters/answer/16984139 (2026-08-31)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Read as clicks or traffic when it counts impressions only; An empty report read as zero when the property is not verified
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: open it once the property is verified, or grant an agent read access (console). Agent: record a dated monthly reading.
- Depends on: L02-gsc-domain-property, L02-home-public-root; depended by: L02-ai-answer-prompt-set

### L02-home-pos4-how-it-works: Home position 4: How it works (P2, unknown, customer path)

- Lives at: Planned on `/` (IA sitemap-and-wireframe.md section 4, position 4); not built
- Purpose: Search: a plain process an answer engine can quote with no special markup. Reader: what happens after I pay.
- State: Not built. Three steps that match /cards: pick an opener, send details by reply (no upload exists), approve a private proof before anything goes live.
- Evidence:
  - Grounded 2026-10-24: the three steps, and a ban on deadlines, revision counts and refund lines until the founder sets them — IA sitemap-and-wireframe.md section 4, position 4 (2026-10-24)
  - Grounded 2026-10-24: 'Structured data isn't required for generative AI search, and there's no special schema.org markup you need to add.' — https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (2026-07-10)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A step promises an upload or turnaround that does not exist; The steps drift from what /cards says
- Customer sees on failure: A process that does not happen as described after they pay.
- Fix or owner: Agent: write the steps from the live /cards wording and re-check after any order-flow change. Phill: set turnaround, revisions and refund terms (ground truth question 2).
- Depends on: L02-home-public-root, L02-home-position-map, L02-subpillar-living-cards; depended by: none recorded

### L02-jsonld-breadcrumblist: BreadcrumbList on inner pages (P2, unknown, customer path)

- Lives at: Not built. Planned on every page below home (IA sitemap-and-wireframe.md section 4, internal-linking rule 4)
- Purpose: Shows each page's place (Unite Group, pillar, page) to readers and Google; /cards declares its place under Conversion.
- State: Absent. The IA sets the root label 'Unite Group'; the GBP page recommends 'Home' as the first crumb. Unresolved.
- Evidence:
  - Grounded 2026-10-24: the breadcrumb root label is 'Unite Group', not 'Home', so the word Home appears nowhere in navigation — IA sitemap-and-wireframe.md section 1 (2026-10-24)
  - Grounded 2026-10-24: open question 2 recommends Home as the first breadcrumb on every inner page, citing NN/g — Wiki/google-business-profile-online-only-and-home-page-position-map-2026-10-24.md open questions (2026-10-24)
  - lead: Google's breadcrumb page (08/09/2026) is cited by the GBP page; not opened in this run
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Crumbs that do not match the visible path; The root label breaks the no-Home rule, or confuses readers
- Customer sees on failure: Nothing until built; then a confusing trail back to the start.
- Fix or owner: Phill: choose the root label ('Unite Group' or 'Home'). Agent: add visible crumbs and markup with each inner page.
- Depends on: L02-entity-record; depended by: L02-subpillar-living-cards

### L02-keyword-volume-source: Search volume source (P2, partial, not on customer path)

- Lives at: DataForSEO inside the seo* skills; where its credential lives is unknown (Mac Mini or PC, inventory question 6)
- Purpose: Ranks the autocomplete phrases by how often they are searched, so pages target real demand.
- State: Not available on the MacBook: the SEO skills' read-only credential check stopped as not configured on 23/10/2026. Mac Mini and PC not checked. Paid lookups were out of scope for this run.
- Evidence:
  - Grounded 2026-10-24: the SEO skills' read-only credential check printed the DataForSEO setup notice and stopped with code 2 (not configured) on the MacBook — Wiki/customer-capability-inventory-2026-10-23.md line 310 (2026-10-23)
  - Grounded 2026-10-24: question 6 asks whether the credential is on the Mac Mini or the PC or needs buying; a memory note says it was never credentialed — Wiki/customer-capability-inventory-2026-10-23.md line 532 (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Pages built on phrases with no measured demand; Spend on a tool when Search Console query data would do
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: say where the DataForSEO credential lives, or whether to buy one (money and secrets, inventory question 6). Until then use free autocomplete, then Search Console queries.
- Depends on: L02-gsc-domain-property; depended by: L02-search-phrases-autocomplete, L02-subpillar-seo

### L02-page-legal: Privacy and Terms pages in search (P2, partial, customer path)

- Lives at: UG repo at 2bfd888ef, apps/web/src/app/privacy-policy and terms-of-service; https://unite-group.in/privacy-policy and /terms-of-service
- Purpose: Footer legal pages; their titles and wording repeat the entity name and must match the public business.
- State: Live and indexable, listed in the sitemap, titled with 'Unite-Group Application'. The terms are said to describe a private platform; their full text was not read in this run.
- Evidence:
  - Grounded 2026-10-24: the titles are 'Privacy Policy — Unite-Group Application' and 'Terms of Service — Unite-Group Application', with robots index, follow — UG repo at 2bfd888ef, privacy-policy and terms-of-service page.tsx (commit 2026-10-23)
  - Grounded 2026-10-24: they are two of the three URLs in the live sitemap — curl https://unite-group.in/sitemap.xml (live 2026-10-24)
  - lead: the IA says the live terms page describes a private platform and needs a public rewrite (carried from the vault, 24/10/2026)
- Check: Live probe: curl both pages; pass when each title uses the confirmed public name. (watched failing: no, so not yet a control)
- Failure modes: Legal pages name a different business from the home page; Terms describe a private app to a paying buyer
- Customer sees on failure: Legal pages for a different-sounding business, which unsettles a buyer at checkout.
- Fix or owner: Phill: approve the public terms wording (legal). Agent: retitle both pages from the entity record.
- Depends on: L02-entity-record; depended by: L02-home-pos8-footer, L02-sitemap-xml

### L02-page-resources-faq: Resources hub and FAQ (/resources and /resources/faq) (P2, unknown, customer path)

- Lives at: Planned route /resources and /resources/faq (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Guides and every real buyer question as visible text; the deep version of home position 6.
- State: Not built. No guide is written; the IA ships no guide page until a guide exists.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: rows 23 to 25: Resources hub, FAQ with 'Every real buyer question, visible text', and guides only 'when one exists' — IA sitemap-and-wireframe.md section 1 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Nav item leads to a 404 or the login page; The page claims proof or details that do not exist
- Customer sees on failure: A broken link in the top bar, or a page that says less than the buyer needs.
- Fix or owner: Agent: build the FAQ from shipped facts and add guides only when one is written.
- Depends on: L02-proxy-public-allowlist, L02-home-pos6-answers; depended by: L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-pillar-intelligence: Pillar page: Intelligence (/intelligence) (P2, unknown, customer path)

- Lives at: Planned route /intelligence (IA sitemap-and-wireframe.md section 1); no apps/web/src/app/intelligence folder at HEAD
- Purpose: Hub for knowing what is working: analytics and reporting, and AI marketing agents. It links each sub-pillar and /contact.
- State: Not built. Analytics is a 'candidate' (needs the Google connection, F2); AI agents is 'partial' (the public chat agent is built but on no public page, F9).
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: the rows place /intelligence/analytics and /intelligence/ai-agents under /intelligence — IA sitemap-and-wireframe.md section 1 (2026-10-24)
  - Grounded 2026-10-24: analytics is 'candidate' (F2 open 109 days at 23/10) and AI agents 'partial' (needs a minted site key, F9) — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: build as 'coming' until one item can be shown working on unite-group.in itself. Phill: confirm the sold lines.
- Depends on: L02-proxy-public-allowlist, L02-entity-record; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml, L02-subpillar-analytics, L02-subpillar-ai-agents

### L02-subpillar-ai-agents: Sub-pillar page: AI marketing agents (/intelligence/ai-agents) (P2, unknown, customer path)

- Lives at: Planned route /intelligence/ai-agents (IA sitemap-and-wireframe.md section 1); not built
- Purpose: A chat agent on the client's site that answers from their own pages.
- State: Not built. 'partial': the public chat agent is built but loaded by no public page; it needs a minted site key (F9), and voice needs F11.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: AI agents are 'partial': built, on no public page, need a minted site key (F9) — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: run the agent on unite-group.in first as the proof. Phill: mint the site key (F9, secret).
- Depends on: L02-pillar-intelligence, L02-proxy-public-allowlist; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-ai-content: Sub-pillar page: AI content (/experience/ai-content) (P2, unknown, customer path)

- Lives at: Planned route /experience/ai-content (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Drafts written for the client and approved by them before anything is published.
- State: Not built. 'partial': the content engine exists in code, founder only, and production use is not verified.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: AI content is 'partial' with copy limited to drafts written for you and approved by you — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: build once one published piece for a consenting client exists. Phill: confirm it is sold.
- Depends on: L02-pillar-experience, L02-proxy-public-allowlist; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-analytics: Sub-pillar page: Analytics and reporting (/intelligence/analytics) (P2, unknown, customer path)

- Lives at: Planned route /intelligence/analytics (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Monthly reporting for the client; our own sample report is the proof.
- State: Not built. 'candidate': needs the Google connection (F2), no sample monthly report exists, and our own site runs Vercel Analytics only.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: analytics is a 'candidate': F2 open, no sample report, Vercel Analytics only — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: build a sample report from our own data first. Phill: the Google connection (F2, accounts).
- Depends on: L02-pillar-intelligence, L02-proxy-public-allowlist, L02-gsc-domain-property; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-automation: Sub-pillar page: Marketing automation (/conversion/automation) (P2, unknown, customer path)

- Lives at: Planned route /conversion/automation (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Consent-gated follow-up emails for the client's leads.
- State: Not built. 'partial': a drip processor and a 30-minute cron exist, sending only when a flag is exactly true; F10 is open.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: automation is 'partial': drip processor and cron exist, F10 open — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Agent: build once one approved test drip has run. Phill: confirm it is sold.
- Depends on: L02-pillar-conversion, L02-proxy-public-allowlist; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-geo: Sub-pillar page: Generative engine visibility (/visibility/generative-engines) (P2, unknown, customer path)

- Lives at: Planned route /visibility/generative-engines (IA sitemap-and-wireframe.md section 1); not built
- Purpose: Generative engine visibility; the IA leaves merging it with the AI answers page as an open question.
- State: Not built. 'partial': same code and skills as the AI answers page; row 5 reads 'merge with 4 is an open question'.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: row 5 reads 'Sub-pillar (merge with 4 is an open question)' — IA sitemap-and-wireframe.md section 1 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Phill: decide whether GEO and AEO are one page (IA open question). Agent: if one, keep one URL and no duplicate copy.
- Depends on: L02-pillar-visibility, L02-proxy-public-allowlist, L02-ai-answer-prompt-set; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

### L02-subpillar-website-crm: Sub-pillar page: Website CRM (/conversion/website-crm) (P2, unknown, customer path)

- Lives at: Planned route /conversion/website-crm (IA sitemap-and-wireframe.md section 1); not built
- Purpose: A customer-facing CRM offer; today only a 'coming' placeholder.
- State: Not built. 'candidate': the CRM is a single-user founder product, and a customer CRM would be a different build.
- Evidence:
  - Grounded 2026-10-24: no route folder for visibility, experience, conversion, intelligence, results, about, resources or contact exists at HEAD; the control folder grow does — git cat-file -e on the Mini, UG repo at 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: website CRM is a 'candidate' because the CRM is a single-user founder product — IA sitemap-and-wireframe.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sells a partial or candidate service as if delivered (advertise only what has shipped); Route left off the proxy public list, so crawlers and buyers get the login page; Not linked from its pillar page and the home pillar block, so it is an orphan
- Customer sees on failure: The login page or a 404 where the service page should be, or a page promising work nobody delivers yet.
- Fix or owner: Phill: decide whether a customer CRM is offered. Agent: show 'coming' only.
- Depends on: L02-pillar-conversion, L02-proxy-public-allowlist; depended by: L02-home-pos2-pillars, L02-top-nav-pillar-dropdown, L02-sitemap-xml

## Pieces that should exist but were not found

- Which Google account holds the unite-group.in verification, and whether a Search Console Domain property exists: Ownership is needed to submit the sitemap, read index state and the generative AI report, and keep the AI setting on Include. (looked: dig TXT unite-group.in (record present, account not shown); git grep for verification strings in apps/web (none); /api/health/connectors (401 without a session); the consoles were not opened.)
- Google index state of /grow, /cards, /cards/order and /auth/login: Shows whether the orphan product pages are found and whether the login page stands in for the home. (looked: site:unite-group.in through the WebSearch tool (US results, no unite-group.in pages returned); no URL Inspection without Search Console.)
- Whether any Google Business Profile exists for Unite Group: Google says an online-only business is not eligible, so any profile found needs Phill's decision. (looked: archived 20/05/2026 audit (lead); the 24/10/2026 GBP page; the Business Profile console was not opened.)
- Bing Webmaster Tools status for unite-group.in: The day-one wiring order imports the site into Bing after Search Console. (looked: apps/web/public listing, git grep for msvalidate, DNS TXT records; the Bing console was not opened.)
- Vercel firewall and bot rules for the project: A managed bot ruleset or challenge mode can block search bots before robots.txt is read. (looked: user-agent probes from an ordinary address; the console was not read, because firewall rules can hold header values.)
- Search volumes for the buyer phrases: Pillar pages should target the phrases people search most. (looked: competitors and cards wiki pages (autocomplete only); DataForSEO not configured on the MacBook; paid lookups out of scope.)
- Founder's training-bot choice (GPTBot, ClaudeBot, CCBot, Google-Extended): The robots rewrite needs a stated policy; today the file blocks some training bots and leaves others open. (looked: robots.txt at HEAD; the SEO/AEO/GEO page calls it a separate business choice; no ruling found in the BRIEF, IA or doctrine.)
- Pages for master-spec items that have no page in the IA: 'Search ranking strategies' (catalogue item 5), landing pages, AI-assisted discovery, decision support: The founder brief lists them under the catalogue and the four dimensions. (looked: IA section 1 sitemap rows and section 2.2 catalogue; master spec sections 3 and 4.)
- Baseline of AI answers that name or link unite-group.in: The Visibility pillar's own proof slot needs a dated reading. (looked: capability inventory (tracker in mock mode); no prompt set found in the wiki or repo.)
- Which domain apps/empire serves, and whether its SchemaMarkup.tsx publishes markup about Unite Group: A second app emitting entity markup could contradict the home page. (looked: git grep ld+json at 2bfd888ef found apps/empire SchemaMarkup.tsx and validate-jsonld.ts; its deployment target was not checked.)
- A knowledge panel for the business: The GBP page's founder step 8 says to claim it from the Search Console owner account once one shows. (looked: not searched; the GBP page lists it as not verified.)

## Not looked at by this pass

- Google Search Console, Google Business Profile and Bing Webmaster Tools consoles (Phill's accounts)
- Vercel project, domain and firewall settings (console; firewall rules can hold header values, so not read)
- Google AU search results and real index state: the search tool returns US results, and URL Inspection needs Search Console
- DataForSEO on the Mac Mini and the PC; paid search-volume lookups (out of scope for this run)
- Bing Places and Bing Webmaster help pages (script-rendered; the fetch tool returned no text)
- Google pages on links, sitelinks, breadcrumbs, review snippets, product markup and user-triggered fetchers (Google-Agent): carried from the IA and the GBP page as leads
- Full live text of the privacy and terms pages
- apps/empire and the domain it serves
- Real crawler traffic in Vercel logs, which would show whether bots are challenged
- GA4, Clarity and Vercel Analytics (layers 7 and 11)
- Wiki/landing-page-frontend-references-2026-10-23.md and the website-build frontier pages (design layer)

## Sources opened

- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md (24/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-os.md (24/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md (23/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/customer-capability-inventory-2026-10-23.md (23/10/2026, updated 24/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md (23/10/2026, founder context 24/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/seo-aeo-geo-state-of-play-2026-10-23.md (23/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/competitors-nexus-websites-and-cards-2026-10-23.md (24/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/living-business-cards-offer-2026-10-23.md (23/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/website-connections-socials-consoles-2026-10-23.md (24/10/2026)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/google-business-profile-online-only-and-home-page-position-map-2026-10-24.md (24/10/2026, written by a research agent during this run; its own quotes are leads here unless re-opened)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/_archive-may-2026/google-business-profile-portfolio-search-ops-2026-05-20.md (20/05/2026, archived, lead only)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md (24/10/2026)
- design BRIEF.md = /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (24/10/2026)
- IA sitemap-and-wireframe.md = /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md (24/10/2026)
- UG repo at 2bfd888ef = unite-mac-mini:/Volumes/Mini Mini 2T Storage/code/Unite-Group, main = origin/main, commit 23/10/2026
- UG repo files read: apps/web/public/robots.txt, sitemap.xml, llms.txt, site.webmanifest and the public folder listing; apps/web/CLAUDE.md line 44
- UG repo files read: apps/web/src/app/layout.tsx, page.tsx, grow/page.tsx, grow/packages.ts, cards/page.tsx, cards/order/page.tsx, privacy-policy and terms-of-service pages, the (auth) route group
- UG repo files read: apps/web/src/proxy.ts, api/health/connectors/route.ts, api/auth/google/authorize/route.ts, lib/integrations/google-search-console.ts (header and callers), lib/content/geo-schema.ts, public/logos
- UG repo tests read: src/__tests__/llms-txt.test.ts, src/__tests__/proxy-matcher.test.ts, src/app/__tests__/page.test.ts, src/app/grow/__tests__/grow.test.tsx and grow-jsonld.test.tsx, src/app/cards/__tests__/cards.test.tsx, e2e/smoke.spec.ts (test names)
- Live, 24/10/2026 (server time 23/10/2026 14:46 GMT): https://unite-group.in/ headers, www and http variants, /robots.txt, /sitemap.xml, /llms.txt, /auth/login, /grow, /cards, /cards/order, /docs, /founder/command-centre, /test-media-upload.html, /logos/unite-group-nexus-emblem-256.png
- DNS, 24/10/2026: dig NS and TXT unite-group.in (TXT value not copied)
- https://support.google.com/business/answer/13763036 (date not shown, read 24/10/2026)
- https://developers.google.com/search/docs/appearance/structured-data/organization (08/09/2026)
- https://developers.google.com/search/docs/appearance/site-names (10/12/2025)
- https://developers.google.com/search/docs/appearance/structured-data/local-business (08/09/2026)
- https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt (23/10/2026)
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap (08/07/2026)
- https://support.google.com/webmasters/answer/16984139 (date not shown; rollout 31/08/2026)
- https://support.google.com/webmasters/answer/16908024 (date not shown; worldwide 31/08/2026)
- https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools (13/09/2019, updated June 2025)
- https://www.indexnow.org/documentation (date not shown)
- https://developers.openai.com/api/docs/bots (date not shown)
- https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler (07/04/2026)
- https://developers.google.com/search/updates (entries 08/05/2026 and 15/06/2026; first 100,000 characters read)
- https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers (15/10/2026)
- https://docs.perplexity.ai/guides/bots (date not shown)
- https://commoncrawl.org/ccbot (date not shown, copyright 2026)
- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (10/07/2026)
- https://schema.org/OnlineBusiness (V30.1, 16/09/2026)
- https://www.bing.com/forbusiness/help (script-rendered; no text returned to the fetch tool)
- WebSearch, 24/10/2026 (US results): site:unite-group.in; the brand-name query; Bing Places eligibility wording
