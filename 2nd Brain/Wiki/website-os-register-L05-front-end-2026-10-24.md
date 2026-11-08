---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 05: Front end (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 44 pieces; known 26, partial 12, unknown 6; unknown on a customer path 4.

## Pieces

### L05-cross-browser-device-checks: Safari, iOS, Android and Firefox checks of the public pages (HIGH, unknown, customer path)

- Lives at: apps/web/playwright.config.ts (chromium only)
- Purpose: Most small-business buyers open links on a phone; nothing has checked Safari or a real phone.
- State: Unknown on 24/10/2026. Chromium only. where_looked: register L05-browser-support (partial), L05 unknowns 'Safari, iOS and Firefox checks of the public pages', L03 not_looked_at 'Real iOS or Android phones'.
- Evidence:
  - Grounded 2026-10-24: L05 unknowns list holds 'Safari, iOS and Firefox checks of the public pages' with where_looked 'apps/web/playwright.config.ts projects (chromium only)' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L05-front-end.json unknowns (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Film tiles do not play on iOS; Pay button hidden below the fold on a 390 px screen
- Customer sees on failure: A page that does not work on their phone.
- Fix or owner: Agent: add webkit and a mobile project to Playwright and run on a real phone once; Phill merges.
- Depends on: L05-e2e-playwright, L03-mobile-plan, L05-page-weight-media; depended by: L05-browser-check-real-page, L10-done-contract-website-build
- Note: added by the completeness critic

### L05-e2e-public-funnel-walk: Committed browser test walking / to /cards to /cards/order up to the Stripe link, with the edition carried (HIGH, unknown, customer path)

- Lives at: apps/web/e2e (25 specs exist; none walks the public funnel end to end)
- Purpose: The only proof the funnel holds together across deploys.
- State: Unknown on 24/10/2026. No committed test walks the funnel; the register's own walk was manual. where_looked: register L05-e2e-playwright (known), L05-browser-check-real-page (partial), L06-opener-pick-not-carried-to-payment (known), J3 steps 6 and 7 gaps.
- Evidence:
  - Grounded 2026-10-24: J3 step 6 gap says 'no committed browser check walks the live funnel' and step 7 'The edition handover is not in a committed browser test' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[steps 6, 7] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Edition parameter breaks and no test catches it; A deploy removes a pay button
- Customer sees on failure: A card chosen on /cards is not the one on the order page.
- Fix or owner: Agent: write the walk with a planted broken parameter as its red control; Phill merges.
- Depends on: L05-e2e-playwright, L06-cards-showroom-ctas, L06-cards-order-tier-block; depended by: L09-post-promote-smoke-check, L10-done-contract-website-build
- Note: added by the completeness critic

### L05-home-position-components: One component and browser check per home-page position (1 to 8), including the living-cards strip (HIGH, unknown, customer path)

- Lives at: apps/web/src/app/page.tsx (a redirect today) and a components folder that does not exist
- Purpose: The public home is the storefront; each position has a job (L02-home-pos1 to pos8) and needs a component and a check.
- State: Unknown on 24/10/2026. No component exists for any position. where_looked: register L05-landing-page-route (unknown), L05-public-components (partial), L02-home-pos1-hero to L02-home-pos8-footer (all unknown), J3 steps 4 and 5 gaps.
- Evidence:
  - Grounded 2026-10-24: J3 step 5 gap proposes 'L05 cards-strip component that imports CARD_TIERS for its prices, with a parity test against /cards/order' with no id; step 4 proposes 'one L05 component and browser check per position' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[steps 4, 5] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Strip prices drift from /cards/order; A position ships without its browser check
- Customer sees on failure: A home page whose prices differ from the order page, or no home page.
- Fix or owner: Phill: choose the home-page map (decision card). Agent: build one component per position with a parity test for the strip.
- Depends on: L02-home-position-map, L03-approved-design-baseline, L05-landing-page-route; depended by: L02-home-pos3-living-cards-strip, L06-public-front-door
- Note: added by the completeness critic

### L05-browser-check-real-page: Browser check on the real page (P0, partial, not on customer path)

- Lives at: playwright-cli 0.1.21 on the MacBook (~/.local/bin); scratchpad website-os/l05-metrics.js and l05-measure.sh; Reticle not configured for Unite-Group
- Purpose: Proves each public page works and meets its targets on the live site after every deploy.
- State: Observed 24/10/2026: done once, by hand, for this register (six page loads and six loads of /). No standing or post-deploy browser check of unite-group.in exists, and Reticle is not set up for this repo.
- Evidence:
  - Grounded 2026-10-24: playwright-cli is installed at ~/.local/bin and printed a notice that its skill copy does not match the tool version, with 0.1.22 available — playwright-cli --help on the MacBook (2026-10-24)
  - Grounded 2026-10-24: Unite-Group has no .reticle.json at the root or in apps/web, and reticle-verify only runs in repos that have one — ls in UG; ~/.claude/skills/reticle-verify/SKILL.md (updated 2026-09-17)
  - Grounded 2026-10-24: no workflow or script loads the public pages; deploy.sh only prints a reminder to spot-check https://unite-group.in/api/health — git grep unite-group.in in UG workflows and scripts; apps/web/scripts/deploy.sh line 54 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the shared Playwright MCP browser had another session's page open (a Bing help page) — mcp__playwright__browser_resize result (2026-10-24)
  - Grounded 2026-10-24: this register's check ran one cold in-memory session per page and recorded status, LCP, CLS, bytes, JS, landmarks and console errors — scratchpad website-os/l05-measure.sh and l05-metrics.js (2026-10-24)
- Check: bash <scratchpad>/website-os/l05-measure.sh: a cold session per public page printing LCP, CLS, JS bytes, landmarks and console errors. Not durable: the scratchpad is cleared on restart. (watched failing: no, so not yet a control)
- Failure modes: A deploy breaks a public page and nobody looks; The shared Playwright MCP browser is in use by other sessions; The playwright-cli skill and tool versions differ
- Customer sees on failure: Whatever broke, for as long as it takes someone to notice.
- Fix or owner: agent fix: commit the check to the repo (an e2e spec against the production URL) and run it after each deploy with a red control. Phill: merge, and any schedule that costs money.
- Depends on: L05-e2e-playwright, L09 deploy notifications; depended by: L05-cwv-targets-vs-heron, L05-route-grow, L05-route-cards, L05-route-cards-order, L05-landing-page-route

### L05-framework-version-security-patch: Next.js, React and the 14/10/2026 security patch (P0, known, customer path)

- Lives at: UG apps/web/package.json (next ^16.2.11, react ^19.2.7, sharp override); apps/web/pnpm-lock.yaml; the production build at unite-group.in
- Purpose: The framework every public page renders on. It must sit at or above the patched release so nobody can take over or knock out the site.
- State: Observed 24/10/2026: the lockfile resolves next 16.4.2 and react 19.3.1; the live pages report Next 16.4.2; the fixes shipped in 16.4.1, so they are in. v16.4.3 (23/10/2026, backported bug fixes, one for proxy.ts) is not taken yet.
- Evidence:
  - Grounded 2026-10-24: the apps/web importer resolves next to 16.4.2 and react and react-dom to 19.3.1 — UG:apps/web/pnpm-lock.yaml lines 208-219 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: next 16.4.2 entered the lockfile in 456e96f00, Dependabot minor-and-patch group #1213 — git log -S next@16.4.2 on apps/web/pnpm-lock.yaml (2026-10-22)
  - Grounded 2026-10-24: window.next.version returned 16.4.2 on live /cards, /grow, /cards/order and /auth/login — playwright-cli eval on https://unite-group.in (date not shown)
  - Grounded 2026-10-24: the update fixes GHSA-673q-mjm6-r5xr, CVE-2026-96889 and GHSA-p3m5-59mp-jv5r in v16.4.1 and v15.5.28; sharp 0.35.5 or later is the SVG workaround — https://nextjs.org/blog/nextjs-security-update-october-14-2026 (2026-10-14)
  - Grounded 2026-10-24: the advisory database lists next >= 16.0.0, <= 16.4.0 as vulnerable and 16.4.1 as first patched for GHSA-673q-mjm6-r5xr (critical) and GHSA-p3m5-59mp-jv5r (high) — gh api /advisories/<id> (published 2026-10-22)
  - Grounded 2026-10-24: pnpm overrides pin sharp to 0.35.5 — UG:apps/web/package.json line 203 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: v16.4.3 says it backports bug fixes, among them 'Don't load the app-page runtime in proxy.ts (#100423)' — gh api repos/vercel/next.js/releases/tags/v16.4.3 (2026-10-23)
  - Grounded 2026-10-24: Next.js security posts appeared on 20/07, 25/08, 22/09, 30/09 and 14/10/2026 and none after 14/10 — https://nextjs.org/blog (index, fetched 2026-10-24)
- Check: Both reads must show 16.4.1 or later: on the Mini, /usr/bin/grep -n -A2 '^      next:$' apps/web/pnpm-lock.yaml; on the live site, playwright-cli eval 'window.next.version'. The CI dependency-audit job must also be green. (watched failing: no, so not yet a control)
- Failure modes: A new advisory lands (one arrived every month from July to October 2026) and the lockfile lags; The Dependabot bump PR sits unmerged; E2E never runs on Dependabot PRs; Production is built from an older commit than main; The ^16.2.11 range lets a manual lockfile edit fall back below 16.4.1
- Customer sees on failure: Nothing until someone exploits it; then the site goes down, is defaced or leaks data.
- Fix or owner: agent fix: take 16.4.3 and each later patch through the Dependabot group PR, and re-read window.next.version after each deploy. Phill: merge and production deploy.
- Depends on: L05-dependency-audit-gate, L05-production-build, L09 deploy and promotion; depended by: L05-route-grow, L05-route-cards, L05-route-cards-order, L05-root-route-redirect, L05-landing-page-route

### L05-landing-page-route: Public landing page at / (planned) (P0, unknown, customer path)

- Lives at: Not built. Planned in UG apps/web/src/app (root route) under the D-root default
- Purpose: The storefront that sells new websites and website updates; it must pass every rule it sells.
- State: Observed 24/10/2026: does not exist. src/app/page.tsx only redirects; there is no landing component, loading or error file, metadata or test for it. The landing-page spec is step 3 of the charter's build order.
- Evidence:
  - Grounded 2026-10-24: page.tsx holds only the two redirects — UG:apps/web/src/app/page.tsx lines 1-15 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: build order step 3 is the landing-page spec and the website-factory plan under /spm — Wiki/website-operating-system-charter-2026-10-24.md section 6 (2026-10-24)
- Check: NONE yet. Planned: Done contract criteria plus the live browser check against the ratified Heron AI bar. (watched failing: no, so not yet a control)
- Failure modes: Built in the Tailwind look Phill rejects; Built without loading.tsx and error.tsx, like the other public routes; Ships over the JS budget or with claims the business cannot back
- Customer sees on failure: The login page (today).
- Fix or owner: agent fix: build under /spm with a locked Done contract. Phill: approve the design, merge and production deploy.
- Depends on: L05-root-route-redirect, L05-styling-rule-conflict, L05-landing-done-contract, L03 design, L04 content; depended by: L06 funnel, L02 home-page positions

### L05-proxy-public-paths: Public-path allow-list in the proxy (P0, known, customer path)

- Lives at: UG apps/web/src/proxy.ts PUBLIC_PATHS (lines 53-66), EXACT_PUBLIC_FILES (lines 71-80), isPublicPath (lines 82-95)
- Purpose: Decides which addresses a stranger may open; everything else is sent to the founder login.
- State: Observed 24/10/2026: public prefixes are /auth, /forgot-password, the legal pages, six /api groups, /widget and /cards/media; exact files are llms.txt, robots.txt, sitemap.xml, site.webmanifest, founder-os-sw.js, /grow, /cards and /cards/order. '/' is not public.
- Evidence:
  - Grounded 2026-10-24: PUBLIC_PATHS and EXACT_PUBLIC_FILES as listed in the state — UG:apps/web/src/proxy.ts lines 53-80 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: status 200 for /grow, /cards, /cards/order, /privacy-policy, /terms-of-service, /auth/login and /forgot-password; 307 to /auth/login for /, /docs and /GROW — curl sweep of https://unite-group.in (date not shown)
  - Grounded 2026-10-24: tests assert /grow, /cards, /cards/order and a /cards/media clip are public while /growth, /grow-admin, /grow/private, /cards/orders and others stay gated, with a discrimination check — UG:apps/web/src/__tests__/proxy-matcher.test.ts lines 107-178 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the Wave 1 Done contract runs pnpm exec vitest run src/__tests__/proxy-matcher.test.ts — UG:.claude/done/wave1-revenue-readiness.md line 32 (2bfd888ef, 2026-10-23)
- Check: pnpm exec vitest run src/__tests__/proxy-matcher.test.ts in apps/web, then the live curl sweep: public pages 200; /docs and an unknown path 307 to /auth/login. (watched failing: no, so not yet a control)
- Failure modes: A new public page ships without an allow-list entry, so every visitor is bounced to login; Exact matching is case-sensitive: /GROW goes to login; A loose prefix entry would leak public access to sibling routes (tests guard this)
- Customer sees on failure: The founder login form instead of the offer page.
- Fix or owner: agent fix: add exact '/' (D-root) and every new public route, with tests, in the same PR. Phill: merge.
- Depends on: L05-proxy-matcher-analytics-script, L05-node-runtime; depended by: L05-route-grow, L05-route-cards, L05-route-cards-order, L05-root-route-redirect, L05-public-static-files

### L05-root-route-redirect: The / route and its redirect today (P0, known, customer path)

- Lives at: UG apps/web/src/app/page.tsx; apps/web/src/proxy.ts lines 165-170
- Purpose: The front door: what anyone typing unite-group.in sees first.
- State: Observed 24/10/2026: a signed-out visitor to / gets 307 to /auth/login?redirectTo=%2F from the proxy, before page.tsx runs; page.tsx (force-dynamic) sends a signed-in user to /founder/command-centre. Spec default D-root: / becomes the public landing page.
- Evidence:
  - Grounded 2026-10-24: / returned 307 to https://unite-group.in/auth/login?redirectTo=%2F — curl https://unite-group.in/ (date not shown)
  - Grounded 2026-10-24: only the proxy adds redirectTo, for non-public paths without a user, so it answers before page.tsx runs — UG:apps/web/src/proxy.ts lines 165-170 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: page.tsx is force-dynamic and redirects a signed-in user to /founder/command-centre, otherwise to /auth/login — UG:apps/web/src/app/page.tsx lines 5 and 10-14 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: spec default D-root: / becomes the public landing page for signed-out visitors and a signed-in Phill still lands on the command centre — Wiki/customer-capability-inventory-2026-10-23.md open questions, item 1 (2026-10-24)
- Check: curl -s -o /dev/null -w '%{http_code} %{redirect_url}' https://unite-group.in/ (today 307 to /auth/login?redirectTo=%2F; after D-root, 200 for a signed-out visitor). (watched failing: no, so not yet a control)
- Failure modes: Changing page.tsx alone does nothing: the proxy redirects first; Adding '/' to PUBLIC_PATHS as a prefix would make every path public; it must be exact; The signed-in redirect is lost when the landing page ships
- Customer sees on failure: Today: a login form for a private CRM, with nothing to buy.
- Fix or owner: agent fix: exact '/' in EXACT_PUBLIC_FILES, a signed-out landing render and the signed-in redirect kept, with tests. Phill: merge and production.
- Depends on: L05-proxy-public-paths, L05-landing-page-route; depended by: L02 home-page positions, L06 every funnel path, L05-not-found-behaviour

### L05-route-cards: /cards living-card showroom (P0, known, customer path)

- Lives at: UG apps/web/src/app/cards/ (page.tsx, edition-tile.tsx client component, editions.ts, __tests__); apps/web/public/cards/media
- Purpose: The showroom for the 11 card films, the first-money offer.
- State: Observed 24/10/2026: live 200, rendered per request. One cold run: LCP 736 ms on the h1 (1440) and 480 ms on the reveal poster (390), CLS 0, 28 requests, 1,057.7 KB, 147.2 KB JS compressed, 11 video elements, no reduced-motion CSS.
- Evidence:
  - Grounded 2026-10-24: /cards at 1440: LCP 736 ms (h1), CLS 0, 28 requests, 1,057.7 KB, 147.2 KB JS compressed (488 KB raw), 11 video, 0 reduced-motion rules; at 390: LCP 480 ms on unite-nexus-u-reveal-poster.jpg — playwright-cli cold run (date not shown)
  - Grounded 2026-10-24: edition-tile.tsx is 'use client' and renders a <video> (line 42); page.tsx imports EditionTile, EDITIONS and the shared company name and ABN label — UG:apps/web/src/app/cards/ (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: describes '/cards showroom' and 'resolveEdition / cleanRef' exist, and CI passed all 768 test files on 2bfd888ef — UG:apps/web/src/app/cards/__tests__/cards.test.tsx lines 21 and 140; CI log (2026-10-23)
- Check: pnpm exec vitest run src/app/cards, plus the live browser check: status 200, one h1, one main, 11 video tiles, LCP and CLS within the bar. (watched failing: no, so not yet a control)
- Failure modes: A missing clip or poster returns 404 inside the grid; Clips play on hover with no reduced-motion rule; Visits go uncounted (analytics script blocked)
- Customer sees on failure: Blank tiles, the generic error page or the login page.
- Fix or owner: agent fix: add loading.tsx, error.tsx and a reduced-motion rule. Phill: merge.
- Depends on: L05-proxy-public-paths, L05-page-weight-media, L04 card films; depended by: L06 card order path, L05-route-cards-order

### L05-route-cards-order: /cards/order order page (P0, known, customer path)

- Lives at: UG apps/web/src/app/cards/order/ (page.tsx, order-view.tsx, enquiry-form.tsx client component)
- Purpose: Takes the $249 and $449 card orders through Stripe Payment Links, or an enquiry when no link is set.
- State: Observed 24/10/2026: live 200, rendered per request. One cold run: LCP 460 ms (h1, 1440) and 464 ms (p, 390), CLS 0, 28 requests, 984.4 KB, 148.1 KB JS, 11 img. proxy.ts line 79 still says 'no payment' (stale). The CARSI Pty Ltd merchant on the card links is settled by Phill.
- Evidence:
  - Grounded 2026-10-24: /cards/order at 1440: LCP 460 ms (h1), CLS 0, 28 requests, 984.4 KB, 148.1 KB JS compressed, 11 img, 1 h1, 1 main; at 390: LCP 464 ms (p) — playwright-cli cold run (date not shown)
  - Grounded 2026-10-24: a tier (249 or 449 AUD) is listed only when STRIPE_PAYMENT_LINK_CARD_READY or _CARD_CUSTOM yields a link; with none, a 'NOT ONLINE YET' enquiry block shows — UG:apps/web/src/app/cards/order/order-view.tsx lines 10-33 and 71-79 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the allow-list comment reads 'Public card enquiry page; no payment' — UG:apps/web/src/proxy.ts line 79 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: describes '/cards/order' and 'buildCardEnquiryBody' exist, and CI passed all 768 test files on 2bfd888ef — UG:apps/web/src/app/cards/__tests__/cards.test.tsx lines 51 and 160; CI log (2026-10-23)
  - Grounded 2026-10-24: both card links open Stripe Checkouts whose merchant is CARSI Pty Ltd, and Phill confirmed this is deliberate — Wiki/customer-capability-inventory-2026-10-23.md open questions, item 2 (2026-10-24)
- Check: pnpm exec vitest run src/app/cards, plus the live browser check: status 200, one h1, one main, both tiers rendered. (watched failing: no, so not yet a control)
- Failure modes: A tier disappears when its STRIPE_PAYMENT_LINK_CARD_* variable is unset (L06); A render error falls to the global error page (no route error.tsx); The stale 'no payment' comment misleads a future allow-list edit
- Customer sees on failure: A missing tier or the 'NOT ONLINE YET' enquiry block, the generic error page, or the login page.
- Fix or owner: agent fix: add loading.tsx and error.tsx, correct the comment. Phill: merge.
- Depends on: L05-proxy-public-paths, L05-route-cards, L06 Stripe links; depended by: L06 card purchase journey

### L05-route-grow: /grow offer page (P0, known, customer path)

- Lives at: UG apps/web/src/app/grow/ (page.tsx, lead-form.tsx client component, packages.ts, __tests__)
- Purpose: Sells the three monthly packages and takes the free-audit lead.
- State: Observed 24/10/2026: live 200, rendered per request. One cold run: LCP 608 ms (1440) and 432 ms (390) on the h1, CLS 0, 17 requests, 434 KB, 147.5 KB JS compressed; one h1, one main; JSON-LD at page.tsx line 49; Tailwind classes only.
- Evidence:
  - Grounded 2026-10-24: /grow at 1440: LCP 608 ms (h1), CLS 0, 17 requests, 434 KB, 10 JS files 147.5 KB compressed, 1 h1, 1 main; at 390: LCP 432 ms — playwright-cli cold run with l05-metrics.js (date not shown)
  - Grounded 2026-10-24: page.tsx exports metadata (line 10) and writes JSON-LD (line 49); lead-form.tsx is 'use client'; 43 className uses and no module.css import — UG:apps/web/src/app/grow/ (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the packages name STRIPE_PAYMENT_LINK_LOCAL_GROWTH, _WEBSITE_FOUND and _LEAD_MACHINE, and paymentLinkFor reads them from the environment — UG:apps/web/src/app/grow/packages.ts lines 28, 42, 57 and 76 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: describes '/grow offer page', '/grow JSON-LD', 'serializeJsonLd', 'paymentLinkFor' and 'buildLeadBody' exist, and CI passed all 768 test files on 2bfd888ef — UG:apps/web/src/app/grow/__tests__; CI log of job 120241997962 (2026-10-23)
- Check: pnpm exec vitest run src/app/grow in apps/web, plus the live browser check: status 200, one h1, one main, LCP and CLS within the bar. (watched failing: no, so not yet a control)
- Failure modes: Removed from EXACT_PUBLIC_FILES, so every visitor sees login; A render error falls to the global error page (no route error.tsx); Pay buttons disappear when a STRIPE_PAYMENT_LINK_* variable is unset (L06)
- Customer sees on failure: The login page, the generic 'Something went wrong!' page, or an enquiry-only page.
- Fix or owner: agent fix: add loading.tsx and error.tsx; move to the house style with the landing page. Phill: merge.
- Depends on: L05-proxy-public-paths, L05-root-layout-metadata, L05-dynamic-rendering-nonce-csp; depended by: L06 free-audit lead path, L02 /grow search position

### L05-accessibility-checks: Accessibility of public pages and its checks (P1, partial, customer path)

- Lives at: The live public pages; UG apps/web/.lighthouseagenticrc.json (not wired); no axe dependency
- Purpose: Proves keyboard use, contrast, landmarks and labels meet WCAG 2.2 AA before a page ships.
- State: Observed 24/10/2026: no automated accessibility check runs. The Lighthouse config (desktop, 1 run, mostly warn-only, uploads to temporary public storage) is used by no script or workflow. Live: offer pages have one h1 and one main; login has no main.
- Evidence:
  - Grounded 2026-10-24: config: preset desktop, numberOfRuns 1, accessibility, performance and best-practices asserts at 'warn', CLS 'error' at 0.1, upload target temporary-public-storage — UG:apps/web/.lighthouseagenticrc.json (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: no workflow, script or package.json mentions lighthouseagenticrc, lhci or axe-core — git grep over UG .github, scripts, apps/web/scripts and both package.json files (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: /grow, /cards and /cards/order each have 1 h1 and 1 main; /auth/login has 1 h1 and 0 main — playwright-cli DOM counts (date not shown)
- Check: NONE automated. By hand: the DOM counts in the live browser check. (watched failing: no, so not yet a control)
- Failure modes: A keyboard trap or low-contrast text ships unseen; Wiring the Lighthouse config as it stands would only warn, and would upload reports to public storage
- Customer sees on failure: Someone on a keyboard or screen reader cannot finish the form.
- Fix or owner: agent fix: add an axe run through Playwright (or Lighthouse CI with error-level assertions and private storage) on the public routes. Phill: merge.
- Depends on: L05-e2e-playwright, L05-browser-check-real-page; depended by: L03 accessibility, L05-landing-page-route

### L05-cache-components: Cache Components adoption (P1, known, customer path)

- Lives at: UG apps/web/next.config.mjs experimental block (lines 32-48); route segment configs under apps/web/src/app
- Purpose: Next.js 16.4's recommended way to serve a fast static shell with small dynamic parts such as a form or chat.
- State: Observed 24/10/2026: not adopted. No cacheComponents flag, no 'use cache' in src, and 357 files under src/app export const dynamic (root page.tsx is force-dynamic); those must change before it can be turned on.
- Evidence:
  - Grounded 2026-10-24: experimental holds only optimizeCss and optimizePackageImports; no cacheComponents key — UG:apps/web/next.config.mjs lines 32-48 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: 357 files under src/app contain 'export const dynamic', src/app/page.tsx among them; no file starts a 'use cache' directive (the same regex finds 266 'use client' files) — git grep in UG apps/web (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the frontier page records Next.js 16.4 calling Cache Components 'the best choice for every Next.js app', and that it supersedes the dynamic, revalidate and fetchCache segment configs — Wiki/website-build-frontier-2026-10-23.md section 1 (2026-10-23)
- Check: /usr/bin/grep -n cacheComponents apps/web/next.config.mjs (empty today) and git grep -l -F 'use cache' -- apps/web/src (no directive today). (watched failing: no, so not yet a control)
- Failure modes: Turning it on breaks the 357 files that export dynamic; The root layout reads headers() for the CSP nonce, which keeps every page dynamic regardless; 'use cache' carried a critical remote-code flaw until 16.4.1
- Customer sees on failure: Nothing today; the cost shows as uncached, slower pages (see L05-dynamic-rendering-nonce-csp).
- Fix or owner: agent fix: settle in the landing-page spec whether the public routes get a static shell. Phill: merge.
- Depends on: L05-dynamic-rendering-nonce-csp, L05-framework-version-security-patch; depended by: L05-landing-page-route, L05-cwv-targets-vs-heron

### L05-cwv-targets-vs-heron: Core Web Vitals targets versus the Heron AI bar (P1, partial, customer path)

- Lives at: Wiki/landing-page-frontend-references-2026-10-23.md 'Beat criteria' (proposed); the live public pages
- Purpose: Stated, measured page targets that the charter says Phill must approve.
- State: Observed 24/10/2026: targets are proposed, not approved. On one cold lab run each, our pages beat Heron on LCP and CLS but carry 147-148 KB of JS against Heron's 121 KB. INP is unmeasured, and Heron was not re-measured today.
- Evidence:
  - Grounded 2026-10-24: the references page records Heron AI at 1440: LCP 968 ms (1,272 ms on an earlier run), CLS 0.024, 121 KB JS, 1,320 KB; at 390, second load: LCP 224 ms, CLS 0.001 — Wiki/landing-page-frontend-references-2026-10-23.md Heron AI section (2026-10-23)
  - Grounded 2026-10-24: its beat criteria are 'proposed for the coordinator to ratify' and ask for 3 runs, median, same day — Wiki/landing-page-frontend-references-2026-10-23.md 'Beat criteria' (2026-10-23)
  - Grounded 2026-10-24: our single cold runs: LCP 460-736 ms at 1440 and 432-480 ms at 390; CLS 0; JS 147.2-148.1 KB compressed — playwright-cli with l05-metrics.js (date not shown)
  - Grounded 2026-10-24: the charter requires stated, measured targets 'that Phill approved' — Wiki/website-operating-system-charter-2026-10-24.md section 3 (2026-10-24)
- Check: Same day, 3 runs each, median: Heron AI and every public page through l05-metrics.js, compared with the ratified table. (watched failing: no, so not yet a control)
- Failure modes: Targets never ratified, so 'fast enough' stays an opinion; Fast desktop lab runs hide the mobile reality; Heron changes or goes offline before judging
- Customer sees on failure: A slower or jumpier page than the one we say we beat.
- Fix or owner: agent fix: run the 3-run same-day comparison and draft the table. Phill: approve the targets (the charter requires his approval).
- Depends on: L05-first-load-js-budget, L05-function-region, L05-browser-check-real-page; depended by: L05-landing-page-route, L11 measurement

### L05-dependency-audit-gate: CI high-severity dependency audit (P1, partial, not on customer path)

- Lives at: UG .github/workflows/ci.yml job dependency-audit (lines 301-329); scripts/audit-active-lockfiles.mjs
- Purpose: Turns a known high-severity flaw in any tracked lockfile, the Next.js one included, into a red CI check before merge.
- State: Observed 24/10/2026: the job concluded success on HEAD 2bfd888ef (run 39900901841, 23/10/2026). It audits with pnpm 11 because npm retired the classic audit endpoint on 15/07/2026. The script and its results file were not opened.
- Evidence:
  - Grounded 2026-10-24: the job runs node scripts/audit-active-lockfiles.mjs --output dependency-audit-results.json and uploads that file as an artefact kept 14 days — UG:.github/workflows/ci.yml lines 320-329 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: its comment says pnpm 9 audit fails on every run since npm retired the classic endpoint on 15/07/2026, so it uses pnpm 11, which then resolved the full apps/web tree (1485 deps) — UG:.github/workflows/ci.yml lines 312-319 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: 'Active lockfiles — high-severity dependency audit' concluded success for 2bfd888ef — gh run view 39900901841 --json jobs (run 2026-10-23)
- Check: gh run view <run id> --json jobs on the exact SHA: the dependency-audit job must conclude success, and its results file must list the apps/web lockfile as audited with a non-empty dependency count. (watched failing: no, so not yet a control)
- Failure modes: The advisory is not yet in the database the audit reads; An endpoint change makes the audit read nothing (it happened on 15/07/2026); Moderate-severity flaws pass a high-severity bar
- Customer sees on failure: Nothing directly; a vulnerable release could reach the live site.
- Fix or owner: agent fix: open the results artefact once to confirm apps/web is in scope and the read is non-empty; keep the script's own test current.
- Depends on: scripts/audit-active-lockfiles.mjs, pnpm 11 bulk advisory endpoint; depended by: L05-framework-version-security-patch

### L05-dynamic-rendering-nonce-csp: Per-request rendering forced by the nonce CSP (P1, known, customer path)

- Lives at: UG apps/web/src/app/layout.tsx lines 23-27 (headers()); apps/web/src/proxy.ts nonce and CSP (lines 17-48 and 140-160)
- Purpose: A fresh nonce per request lets a strict CSP allow only our own scripts; the price is that no page can be served as cached HTML.
- State: Observed 24/10/2026: every public page renders on demand. The CI route table marks /grow, /cards, /cards/order, the legal pages and login dynamic; live HTML comes back cache-control private, no-store with x-vercel-cache MISS.
- Evidence:
  - Grounded 2026-10-24: RootLayout awaits headers() to read x-nonce and sets it on <body> — UG:apps/web/src/app/layout.tsx lines 23-27 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the proxy makes a 16-byte nonce per request, forwards it as x-nonce and sets the CSP header with it — UG:apps/web/src/proxy.ts lines 17-21, 140-142 and 160 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: every request except route-authenticated POSTs runs updateSession, which calls supabase.auth.getUser() — UG:apps/web/src/proxy.ts lines 143-149; apps/web/src/lib/supabase/middleware.ts lines 114-117 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the route table shows 'ƒ /grow', 'ƒ /cards', 'ƒ /cards/order', 'ƒ /privacy-policy', 'ƒ /terms-of-service' and 'ƒ /auth/login' (ƒ = server-rendered on demand) — CI log of job 120241997962 (2026-10-23)
  - Grounded 2026-10-24: /cards and /grow returned 'cache-control: private, no-cache, no-store, max-age=0, must-revalidate' and 'x-vercel-cache: MISS' — curl -D - https://unite-group.in (date not shown)
  - Grounded 2026-10-24: MISS means 'the response wasn't in the cache and was generated from your function or origin' — https://vercel.com/docs/headers/response-headers (last updated 2026-08-11)
- Check: curl -sI https://unite-group.in/cards: cache-control and x-vercel-cache show whether HTML is cached; the CI build log marks each route as dynamic (ƒ) or static. (watched failing: no, so not yet a control)
- Failure modes: Each view is a function run in iad1, so cost and latency grow with traffic; A slow or failed function leaves no cached copy to fall back on; Each view waits for the proxy's session check before rendering (inferred; not measured for visitors without a session cookie); Cache Components cannot give a static shell while the root layout reads headers()
- Customer sees on failure: Slower pages under load; during a function outage, error pages instead of a cached copy.
- Fix or owner: agent fix: compare a static public shell (hash-based CSP or a separate public layout) in the landing-page spec. Phill: approve the security trade-off and merge.
- Depends on: L05-security-headers-csp, L05-root-layout-metadata; depended by: L05-function-region, L05-cache-components, L05-cwv-targets-vs-heron

### L05-e2e-playwright: End-to-end tests (Playwright) (P1, known, not on customer path)

- Lives at: UG apps/web/playwright.config.ts; apps/web/e2e (25 specs); .github/workflows/ci.yml job e2e (line 636)
- Purpose: Drives the app in a real browser through key journeys.
- State: Observed 24/10/2026: on 2bfd888ef 52 passed and 13 skipped. The job is opt-in, skipped for Dependabot, Chromium only, and runs against the Turbopack dev server, not the production build. No spec opens a public page.
- Evidence:
  - Grounded 2026-10-24: CI 'Run Playwright tests' succeeded on 2bfd888ef with '13 skipped' and '52 passed (1.7m)' — log of job 120243674362, run 39900901841 (2026-10-23)
  - Grounded 2026-10-24: the job runs only if vars.E2E_ENABLED == 'true' and the actor is not dependabot[bot] — UG:.github/workflows/ci.yml line 648 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: testDir ./e2e, one chromium project, webServer 'pnpm dev --port 3003' — UG:apps/web/playwright.config.ts lines 21 and 42-54 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: none of the 25 specs mentions /grow, /cards, /privacy-policy, /terms-of-service or unite-group.in — git grep over apps/web/e2e/*.spec.ts in UG (2bfd888ef, 2026-10-23)
- Check: pnpm exec playwright test (CI job 'apps/web — Playwright E2E' on the exact SHA). (watched failing: no, so not yet a control)
- Failure modes: The public funnel pages have no browser test; The dev server differs from the webpack production build; Framework bumps from Dependabot merge without E2E
- Customer sees on failure: A broken public page that every test passed.
- Fix or owner: agent fix: add a public-pages spec (status, h1, main, form renders) and run it against a production build or the preview URL.
- Depends on: L05-production-build, L07 E2E Supabase branch; depended by: L05-browser-check-real-page, L05-accessibility-checks

### L05-first-load-js-budget: 250 KB First Load JS budget and how it is measured (P1, partial, customer path)

- Lives at: UG apps/web/.claude/rules/frontend/nextjs.md line 69; @next/bundle-analyzer in apps/web/package.json line 51 (not wired)
- Purpose: Caps the JavaScript a phone must download before a page works.
- State: Observed 24/10/2026: the rule exists but nothing enforces it: the build log shows no sizes and the analyser is not wired. Live public pages carry 147-148 KB of compressed JS; the login page 233.5 KB (93% of the budget).
- Evidence:
  - Grounded 2026-10-24: 'Bundle budget: First Load JS < 250KB per route. Dynamic import heavy components.' — UG:apps/web/.claude/rules/frontend/nextjs.md line 69 (last changed 2026-06-30)
  - Grounded 2026-10-24: the CI build route table prints route markers and paths with no size or First Load JS column — CI log of job 120241997962, run 39900901841 (2026-10-23)
  - Grounded 2026-10-24: only package.json and pnpm-lock.yaml in apps/web mention bundle-analyzer, so the analyser is not wired into the build — git grep -l in UG apps/web; package.json line 51 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: compressed JS per cold load: /cards 147.2 KB, /grow 147.5 KB, /cards/order 148.1 KB, /auth/login 233.5 KB — playwright-cli resource timing (date not shown)
- Check: NONE in CI. By hand: the live browser check sums JS encodedBodySize per route (scratchpad website-os/l05-metrics.js). (watched failing: no, so not yet a control)
- Failure modes: A heavy import (framer-motion, recharts) reaches a public page and nobody sees the jump; The login page is already near the limit
- Customer sees on failure: Slower interaction on phones; no error.
- Fix or owner: agent fix: add a CI size check (bundle analyser or a post-build script over .next) and watch it go red on purpose once. Phill: merge.
- Depends on: L05-production-build; depended by: L05-cwv-targets-vs-heron, L05-landing-page-route

### L05-function-region: Function region for page rendering (P1, known, customer path)

- Lives at: UG apps/web/vercel.json (no regions key); Vercel project settings
- Purpose: Sets how far each page render travels. The buyers are in Australia and New Zealand.
- State: Observed 24/10/2026: live /cards and /grow carry x-vercel-id syd1::iad1, so the Sydney edge forwards each render to a function in iad1 (US East). vercel.json sets no regions.
- Evidence:
  - Grounded 2026-10-24: /cards and /grow returned x-vercel-id beginning syd1::iad1 and x-vercel-cache MISS — curl -D - https://unite-group.in/cards and /grow (date not shown)
  - Grounded 2026-10-24: x-vercel-id lists the regions a request hit and the region the function ran in — https://vercel.com/docs/headers/response-headers (last updated 2026-08-11)
  - Grounded 2026-10-24: vercel.json holds framework, buildCommand, outputDirectory, installCommand, ignoreCommand, crons and functions, and no regions key — UG:apps/web/vercel.json (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: curl time to first byte was 0.34-0.37 s for the dynamic public pages and 0.09-0.11 s for static files, from the MacBook — curl -w time_starttransfer on https://unite-group.in (date not shown)
- Check: curl -sI https://unite-group.in/grow | /usr/bin/grep -i x-vercel-id: the second segment is the function region. Compare it with the database region (L07) before any change. (watched failing: no, so not yet a control)
- Failure modes: Every uncached render crosses the Pacific and back; Moving functions away from the database region slows data reads instead; A console region setting drifts from what the repo says
- Customer sees on failure: Slower first paint on every page view; no error.
- Fix or owner: Phill: the production region is a Vercel project setting (or a vercel.json regions change he merges). agent fix: measure each option once the database region is known.
- Depends on: L07 Supabase project region, L05-dynamic-rendering-nonce-csp; depended by: L05-cwv-targets-vs-heron, L05-route-grow, L05-route-cards, L05-route-cards-order

### L05-global-error-page: Global error page (P1, partial, customer path)

- Lives at: UG apps/web/src/app/global-error.tsx
- Purpose: Last-resort screen when a page throws and no route error boundary catches it, which is the case on every public route.
- State: Observed 24/10/2026: an unbranded, inline-styled page with a red 'Something went wrong!' and a reload button. It says 'Our team has been notified', but reporting goes to the console only. <html> has no lang. Not seen live.
- Evidence:
  - Grounded 2026-10-24: global-error.tsx reports through captureClientError with the comment 'Report to the console → Vercel Logs / Observability (no Sentry)' — UG:apps/web/src/app/global-error.tsx lines 18-25 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: it renders 'Something went wrong!' in #ef4444 on #111827 (inline styles), says 'Our team has been notified and will look into it.', offers 'Reload Page'; <html> has no lang — UG:apps/web/src/app/global-error.tsx lines 27-81 (2bfd888ef, 2026-10-23)
- Check: NONE (no test renders it, and no error was forced, by rule). (watched failing: no, so not yet a control)
- Failure modes: It promises a notification nobody receives (unbacked claim); An off-brand look on the storefront; No lang attribute for screen readers
- Customer sees on failure: 'Something went wrong!' and a reload button, with no way to reach a person.
- Fix or owner: agent fix: branded, honest copy with a contact route, lang set and a render test; alerting is L09. Phill: merge.
- Depends on: L09 log alerting; depended by: L05-route-grow, L05-route-cards, L05-route-cards-order, L05-route-legal-pages

### L05-landing-done-contract: Done contract checks for the landing-page build (P1, unknown, not on customer path)

- Lives at: UG .claude/done/ (tracked: wave1-revenue-readiness.md and bin/run2_criteria.py; ACTIVE.json is gitignored)
- Purpose: Locks the checks (type-check, vitest, build, live browser check, approved targets) before the landing page is built, so Done means proven.
- State: Observed 24/10/2026: no landing-page contract exists. The tracked contract is Wave 1 (14/10/2026), whose whole-change gate is npm run verify:web plus named vitest runs.
- Evidence:
  - Grounded 2026-10-24: the tracked done files are .claude/done/bin/run2_criteria.py and .claude/done/wave1-revenue-readiness.md; ACTIVE.json is ignored by .gitignore line 136 — git ls-files and git check-ignore in UG (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the Wave 1 contract rests on the founder 'go' of 14/10/2026 and names npm run verify:web and pnpm exec vitest run paths — UG:.claude/done/wave1-revenue-readiness.md lines 3, 20, 32 and 73 (2bfd888ef, 2026-10-23)
- Check: NONE yet. (watched failing: no, so not yet a control)
- Failure modes: The landing page is called done on screenshots instead of locked checks; Checks written after the build, fitted to it
- Customer sees on failure: Nothing directly; unproven pages reach customers.
- Fix or owner: agent fix: write and lock the contract under /spm before the build (charter build order step 3).
- Depends on: L05-type-check, L05-vitest-unit-tests, L05-browser-check-real-page, L05-cwv-targets-vs-heron; depended by: L05-landing-page-route, L10 Done gate

### L05-loading-error-public-routes: loading.tsx and error.tsx on public routes (P1, known, customer path)

- Lives at: Missing under UG apps/web/src/app/grow, cards, cards/order, privacy-policy, terms-of-service and the root
- Purpose: Repo rule: every route segment shows a skeleton while streaming and a branded error instead of a blank or generic screen.
- State: Observed 24/10/2026: 57 loading.tsx and 58 error.tsx files exist, all under (auth) and (founder); none under any public route. Public errors fall through to global-error.tsx.
- Evidence:
  - Grounded 2026-10-24: 57 loading.tsx and 58 error.tsx files, every one under (auth) or (founder); 0 under grow, cards, privacy-policy or terms-of-service — git ls-files in UG apps/web/src/app (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: 'Every route segment directory MUST contain' page.tsx, loading.tsx and error.tsx, which 'are not optional' — UG:apps/web/.claude/rules/frontend/nextjs.md lines 71-81 (last changed 2026-06-30)
  - Grounded 2026-10-24: the root has global-error.tsx and not-found.tsx but no error.tsx — git ls-files apps/web/src/app in UG (2bfd888ef, 2026-10-23)
- Check: git ls-files apps/web/src/app/grow apps/web/src/app/cards apps/web/src/app/privacy-policy apps/web/src/app/terms-of-service | /usr/bin/grep -c -E '/(loading|error)\.tsx$' must print 10 or more; on 24/10/2026 it printed 0. (watched failing: yes)
- Failure modes: A slow data or environment read shows a blank page; A render error replaces the whole page with the unbranded global error
- Customer sees on failure: A blank screen, or 'Something went wrong!' on a grey page.
- Fix or owner: agent fix: add both files to each public segment in the house style, with tests. Phill: merge.
- Depends on: L05-styling-rule-conflict; depended by: L05-route-grow, L05-route-cards, L05-route-cards-order, L05-route-legal-pages, L05-landing-page-route

### L05-motion-reduced-motion: Motion and reduced-motion handling (P1, known, customer path)

- Lives at: UG apps/web/src/app/cards/edition-tile.tsx (video tiles); live CSS bundles; framer-motion in apps/web/package.json
- Purpose: Motion that respects people who ask for less, and a pause control for anything that moves for more than 5 s (WCAG 2.2.2).
- State: Observed 24/10/2026: no reduced-motion CSS on any public page. The card clips play only on hover or tap and stop on mouse leave, on a second tap or at a set time, with a poster at rest. framer-motion is installed; GSAP, Lenis and Three are not.
- Evidence:
  - Grounded 2026-10-24: 0 CSS rules mention prefers-reduced-motion on /cards, /grow and /cards/order, and both live CSS bundles contain the string 0 times — playwright-cli eval; curl of 68778e10cdbdb4de.css and d837732c988d280e.css (date not shown)
  - Grounded 2026-10-24: the references page records Heron AI with 2 reduced-motion CSS blocks and proposes a reduced-motion path per animation plus a pause control over 5 s — Wiki/landing-page-frontend-references-2026-10-23.md beat criteria (2026-10-23)
  - Grounded 2026-10-24: each clip is a muted, playsInline video with a poster and preload none, played on mouse enter or tap and stopped on mouse leave or at its stop time — UG:apps/web/src/app/cards/edition-tile.tsx lines 32-57 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: framer-motion resolves to 12.43.0 and package.json lists no gsap, lenis, three or @react-three/fiber — UG:apps/web/pnpm-lock.yaml line 186; apps/web/package.json (2bfd888ef, 2026-10-23)
- Check: Count CSSMediaRule entries matching prefers-reduced-motion in the live browser check; at least one path per animation (proposed). On 24/10/2026: 0. (watched failing: yes)
- Failure modes: Hover-started clips still play for visitors who asked for reduced motion; The landing page's hero motion ships without a reduced-motion path; Motion longer than 5 s without a pause control fails WCAG 2.2.2
- Customer sees on failure: Motion that can make some visitors unwell, with no way to stop it.
- Fix or owner: agent fix: add reduced-motion rules and a pause control to every moving element, with a DOM test. Phill: approve any new motion library (repo rule: no new dependencies).
- Depends on: L03 motion design; depended by: L05-accessibility-checks, L05-landing-page-route

### L05-node-runtime: Runtime: Node.js functions, no Edge (P1, partial, customer path)

- Lives at: UG apps/web/package.json engines; apps/web/src/proxy.ts; six API routes that pin runtime nodejs; Vercel project settings
- Purpose: Runs every page, the proxy and the APIs on the runtime Vercel recommends, on the Node major the repo pins.
- State: Observed 24/10/2026: no route exports an Edge runtime; six API routes pin 'nodejs' and the rest default to Node; engines require Node >=24.14.1 <25 and CI uses Node 24. The Vercel project's Node setting was not read.
- Evidence:
  - Grounded 2026-10-24: six files export runtime 'nodejs' (frontdesk chat, idea-evidence, onepassword grant, front-desk, github and stripe webhooks); none export 'edge' — git grep -F 'export const runtime' in UG apps/web/src (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: engines node '>=24.14.1 <25' and pnpm '>=9.0.0' — UG:apps/web/package.json lines 211-213 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: CI sets NODE_VERSION '24' for every job — UG:.github/workflows/ci.yml line 25 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the CI build route table lists 'ƒ Proxy (Middleware)' — CI log of job 120241997962, run 39900901841 (2026-10-23)
  - Grounded 2026-10-24: the frontier page records Vercel's advice 'We recommend migrating from edge to Node.js' and that from Next.js 16.3 runtime 'edge' is unsupported — Wiki/website-build-frontier-2026-10-23.md section 1 (2026-10-23)
- Check: git grep -n -F 'export const runtime' -- apps/web/src must show only 'nodejs' (control: the same search finds 6 files today); the Vercel project settings must show a Node 24 runtime. (watched failing: no, so not yet a control)
- Failure modes: The Vercel project Node version drifts from the engines range; A route copied from an old example adds runtime 'edge', which 16.3 and later no longer support; Node 24 reaches end of life before the pin moves
- Customer sees on failure: A failed build or runtime error, so pages error or the deploy is refused.
- Fix or owner: Phill: read the Node.js version in the Vercel project settings (console on his account). agent fix: keep engines and CI aligned.
- Depends on: L05-package-manager-engines, L09 Vercel project settings; depended by: L05-production-build, L05-dynamic-rendering-nonce-csp

### L05-not-found-behaviour: 404 handling for visitors (P1, known, customer path)

- Lives at: UG apps/web/src/app/not-found.tsx; apps/web/src/proxy.ts auth guard (lines 165-170)
- Purpose: A mistyped or old link should show a helpful 'not found' page that leads back to the offer.
- State: Observed 24/10/2026: strangers never see the 404 page for unknown paths: /this-page-does-not-exist-2026 and /GROW both 307 to /auth/login. The 404 page shows only inside public subtrees, titled 'Unite-Group Nexus', and its 'Back to Home' link goes to / (login).
- Evidence:
  - Grounded 2026-10-24: /this-page-does-not-exist-2026 and /GROW returned 307 to /auth/login; /cards/media/does-not-exist-2026.mp4 returned 404 with 'Page Not Found', 'Back to Home' and title 'Unite-Group Nexus' — curl (date not shown)
  - Grounded 2026-10-24: not-found.tsx links 'Back to Home' to '/' and uses Tailwind on cream with a green button — UG:apps/web/src/app/not-found.tsx lines 5-19 (2bfd888ef, 2026-10-23)
- Check: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/this-page-does-not-exist-2026 should print 404; on 24/10/2026 it printed 307. (watched failing: yes)
- Failure modes: Old or mistyped links land on the founder login; The 404 page's 'Back to Home' button also leads to the login; Case-sensitive public paths turn /GROW into a login page
- Customer sees on failure: A login form for a private CRM instead of 'page not found' and a way back to the offer.
- Fix or owner: agent fix: once '/' is public, return the 404 page to strangers for unknown paths and point 'Back to Home' at the landing page. Phill: merge.
- Depends on: L05-proxy-public-paths, L05-root-route-redirect; depended by: L02 broken-link handling

### L05-production-build: Production build (next build --webpack) (P1, known, not on customer path)

- Lives at: UG apps/web/package.json scripts build (line 12) and prebuild (line 11); scripts/verify-web-ci-build.mjs; apps/web/vercel.json buildCommand
- Purpose: Produces the deployable site; a red build stops a broken page from shipping.
- State: Observed 24/10/2026: build is next build --webpack after four prebuild scripts (three registry syncs and validate-env --ci). The CI build of 2bfd888ef compiled in 49 s with 377 dynamic and 4 static routes. Dev and E2E use the Turbopack dev server instead.
- Evidence:
  - Grounded 2026-10-24: 'build': 'next build --webpack'; prebuild runs sync-portfolio-registry, sync-founder-queue, sync-capability-registry and validate-env --ci — UG:apps/web/package.json lines 11-12 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: 'Compiled successfully in 49s'; the route table holds 377 dynamic (ƒ) entries and 4 static ones — CI log of job 120241997962, run 39900901841 (2026-10-23)
  - Grounded 2026-10-24: CI builds through scripts/verify-web-ci-build.mjs, whose step comment says it supplies fixed placeholders and cannot compile against live service or provider credentials — UG:.github/workflows/ci.yml lines 158-162 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the E2E webServer runs 'pnpm dev --port 3003' — UG:apps/web/playwright.config.ts lines 49-54 (2bfd888ef, 2026-10-23)
- Check: CI job 'apps/web — lint, type-check, test, build', step Build, on the exact SHA; locally, npm run verify:web at the repo root. (watched failing: no, so not yet a control)
- Failure modes: A prebuild script fails on missing data or environment; The webpack production bundle differs from the Turbopack dev server that E2E tests; Placeholder values hide a production-only environment fault
- Customer sees on failure: The deploy fails and the previous version stays live; a bad build that ships shows error pages.
- Fix or owner: agent fix: keep it green and point the public-page browser check at the built output. Phill: merge.
- Depends on: L05-package-manager-engines, L05-node-runtime; depended by: L05-framework-version-security-patch, L09 deploy

### L05-proxy-matcher-analytics-script: Proxy matcher and the blocked analytics script (P1, known, customer path)

- Lives at: UG apps/web/src/proxy.ts config.matcher (line 233); apps/web/src/app/layout.tsx (<Analytics />, lines 7 and 29)
- Purpose: The matcher picks which requests pass the auth proxy; the analytics script must load for every visitor so the funnel can be counted.
- State: Observed 24/10/2026: the matcher skips only _next/static, _next/image, favicon and image or font files, so /_vercel/insights/script.js is redirected to /auth/login. Every public page logs 'Refused to execute script'; analytics cannot run there (inferred).
- Evidence:
  - Grounded 2026-10-24: the matcher skips _next/static, _next/image, favicon.ico and svg, png, jpg, jpeg, gif, webp, ico, woff, woff2, ttf, eot files outside api/ and founder/; nothing for /_vercel — UG:apps/web/src/proxy.ts line 233 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: /_vercel/insights/script.js returned 307 to /auth/login?redirectTo=%2F_vercel%2Finsights%2Fscript.js — curl https://unite-group.in (date not shown)
  - Grounded 2026-10-24: console error 'Refused to execute script from .../auth/login?redirectTo=%2F_vercel%2Finsights%2Fscript.js because its MIME type (text/html) is not executable' on /cards, /grow, /cards/order — playwright-cli console (date not shown)
  - Grounded 2026-10-24: the layout imports Analytics from @vercel/analytics/react and renders it on every page — UG:apps/web/src/app/layout.tsx lines 7 and 29 (2bfd888ef, 2026-10-23)
- Check: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/_vercel/insights/script.js must print 200 with a JavaScript body. On 24/10/2026 it printed 307. (watched failing: yes)
- Failure modes: The analytics script is redirected to the login page (now); Any later /_vercel/* script, such as Speed Insights, meets the same trap; .mp4 and .js files under public/ pay a proxy run per request
- Customer sees on failure: Nothing visible; every visit and conversion goes uncounted.
- Fix or owner: agent fix: exclude _vercel/ in the matcher (or add '/_vercel' to PUBLIC_PATHS) with a proxy-matcher test. Phill: merge.
- Depends on: L05-proxy-public-paths; depended by: L05-real-user-vitals, L11 measurement, L07 analytics connection

### L05-public-static-files: Public static files: llms.txt, robots.txt, sitemap.xml, site.webmanifest (P1, known, customer path)

- Lives at: UG apps/web/public/; apps/web/src/proxy.ts EXACT_PUBLIC_FILES (lines 71-80)
- Purpose: What crawlers and AI assistants read about the site; the content is owned by L02 and L04.
- State: Observed 24/10/2026: all four answer 200 live, but the content still describes a private CRM: robots.txt blocks five AI crawlers, the sitemap omits /grow and /cards, and llms.txt names an internal brand. L02 and L04 own the content.
- Evidence:
  - Grounded 2026-10-24: /llms.txt 200 (3,709 bytes), /robots.txt 200 (826), /sitemap.xml 200 (2,015), /site.webmanifest 200 (607) — curl https://unite-group.in (date not shown)
  - Grounded 2026-10-24: all four plus /founder-os-sw.js are exact public files — UG:apps/web/src/proxy.ts lines 71-80 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: robots.txt disallows / for GPTBot, ChatGPT-User, CCBot, anthropic-ai and Claude-Web; sitemap.xml lists only /, /privacy-policy and /terms-of-service — curl https://unite-group.in/robots.txt and /sitemap.xml (date not shown)
  - Grounded 2026-10-24: llms.txt gives the brand as 'Unite Hub', says the domain has no public landing page, contact form or pricing page, and sends agents to an internal brand's domain — curl https://unite-group.in/llms.txt lines 7 and 35 (date not shown)
- Check: curl status 200 for each file; content tests (src/__tests__/llms-txt.test.ts) and content rules sit in L02 and L04. (watched failing: no, so not yet a control)
- Failure modes: The content tells crawlers and AI assistants the opposite of the offer; The public llms.txt names an internal brand, against the founder rule; A file dropped from EXACT_PUBLIC_FILES redirects crawlers to login
- Customer sees on failure: Nothing directly; search engines and assistants get the wrong picture.
- Fix or owner: agent fix: rewrite with L02 and L04 in one PR, removing the internal brand from llms.txt. Phill: the AI-crawler policy decision and merge.
- Depends on: L05-proxy-public-paths; depended by: L02 crawler policy, L02 sitemap, L04 llms.txt

### L05-real-user-vitals: Real-visitor speed data (field Core Web Vitals) (P1, unknown, not on customer path)

- Lives at: Not installed: no @vercel/speed-insights in UG apps/web/package.json; Vercel Analytics blocked by the proxy
- Purpose: Shows how real phones experience the pages: LCP, INP and CLS at the 75th percentile.
- State: Observed 24/10/2026: none exists. Speed Insights is not a dependency and the analytics script is redirected to login, so there is no field data for any public page. INP has never been measured.
- Evidence:
  - Grounded 2026-10-24: dependencies include @vercel/analytics ^2.0.1 (line 137) and no @vercel/speed-insights — UG:apps/web/package.json (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: git grep for speed-insights (any case) and SpeedInsights in apps/web found nothing, while the same search for bundle-analyzer found package.json — git grep -l in UG apps/web (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the frontier page records Speed Insights as free on Hobby, Pro and Enterprise, and Speed Insights Plus at $10 per project per month on Pro — Wiki/website-build-frontier-2026-10-23.md section 1 (2026-10-23)
- Check: NONE. (watched failing: no, so not yet a control)
- Failure modes: Regressions on real devices go unseen; Any speed claim on the site cannot be backed
- Customer sees on failure: Nothing directly.
- Fix or owner: agent fix: unblock /_vercel/* first. Phill: approve adding @vercel/speed-insights (repo rule: no new dependencies) and switch it on in the Vercel project (console); the Plus tier is a spend decision.
- Depends on: L05-proxy-matcher-analytics-script; depended by: L05-cwv-targets-vs-heron, L11 measurement

### L05-root-layout-metadata: Root layout, default metadata and brand files (P1, known, customer path)

- Lives at: UG apps/web/src/app/layout.tsx; app/icon.png, apple-icon.png, opengraph-image.png, twitter-image.png; src/components/layout/ThemeProvider.tsx
- Purpose: Wraps every page: fonts, theme, analytics, the default title and the share images.
- State: Observed 24/10/2026: pages without their own metadata inherit 'Unite-Group Nexus' and 'Private founder CRM and operating cockpit' (seen live on login and 404); html lang is 'en' though the locale is en-AU; a client theme store wraps public pages; brand images build static.
- Evidence:
  - Grounded 2026-10-24: default metadata title 'Unite-Group Nexus', description 'Private founder CRM and operating cockpit', manifest /site.webmanifest — UG:apps/web/src/app/layout.tsx lines 9-16 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: <html lang="en"> with Geist font variables and class 'light'; the body wraps ThemeProvider and Analytics — UG:apps/web/src/app/layout.tsx lines 26-30 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: ThemeProvider is a client component that reads a zustand UI store to toggle the light class — UG:apps/web/src/components/layout/ThemeProvider.tsx (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: icon.png and opengraph-image.png build as static routes — CI log of job 120241997962 (2026-10-23)
  - Grounded 2026-10-24: the login and 404 pages show the title 'Unite-Group Nexus' — playwright-cli and curl on https://unite-group.in (date not shown)
- Check: Read the title and description of a page without its own metadata (/auth/login) and confirm the brand images build as static routes in the CI log. (watched failing: no, so not yet a control)
- Failure modes: Pages without their own metadata describe a private CRM in search results and shares; lang 'en' instead of 'en-AU'; Founder theme store JavaScript ships to every public page
- Customer sees on failure: A share card or search result that calls the site a private CRM.
- Fix or owner: agent fix: public-facing default metadata, lang en-AU, and a separate public layout if the spec wants one. Phill: merge.
- Depends on: L04 metadata copy, L03 brand files; depended by: L05-route-auth-login, L05-not-found-behaviour, L05-dynamic-rendering-nonce-csp

### L05-route-auth-login: /auth/login and /forgot-password (where / lands today) (P1, known, customer path)

- Lives at: UG apps/web/src/app/(auth)/ (auth/login, auth/reset-password, forgot-password, layout.tsx, loading.tsx, error.tsx)
- Purpose: Phill's own sign-in. Until D-root ships it is the page every visitor to unite-group.in lands on.
- State: Observed 24/10/2026: live 200; title 'Unite-Group Nexus'; no main landmark; LCP 488-724 ms on a paragraph; 25 requests; 792 KB; 16 JS files, 233.5 KB compressed (783.6 KB raw), 93% of the 250 KB budget. It has loading.tsx and error.tsx.
- Evidence:
  - Grounded 2026-10-24: six cold loads of / (redirected to /auth/login) at 1280x720: LCP 488-724 ms (p), CLS 0.0002, 25 requests, 792.1 KB, 16 JS files 233.5 KB compressed, 1 h1, 0 main, title 'Unite-Group Nexus' — playwright-cli (date not shown)
  - Grounded 2026-10-24: (auth) holds auth/login, auth/reset-password, forgot-password, layout.tsx, loading.tsx and error.tsx — git ls-files in UG apps/web (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: Phill says the login is his personal login and 'nobody else can' log in — Wiki/customer-capability-inventory-2026-10-23.md open questions, item 1 (2026-10-24)
- Check: Live browser check of https://unite-group.in/ after the redirect: status 200, JS under 250 KB compressed, one main landmark. (watched failing: yes)
- Failure modes: A stranger meets a private login with nothing to buy; JS passes 250 KB unnoticed (no CI size check); The page inherits the 'Private founder CRM' description
- Customer sees on failure: A login form.
- Fix or owner: agent fix: after D-root, keep the login behind a small link and add a main landmark. Phill: merge.
- Depends on: L05-root-route-redirect, L05-root-layout-metadata; depended by: L10 founder access

### L05-route-legal-pages: /privacy-policy and /terms-of-service (P1, known, customer path)

- Lives at: UG apps/web/src/app/privacy-policy/page.tsx; apps/web/src/app/terms-of-service/page.tsx
- Purpose: The legal pages every offer page and form links to.
- State: Observed 24/10/2026: both live 200 (48,178 and 43,377 bytes), rendered per request, with their own metadata and no loading or error file. The privacy page reads 'ABN pending' and the Terms call the app a private single-operator platform (L01 and L04 work).
- Evidence:
  - Grounded 2026-10-24: /privacy-policy 200 (48,178 bytes) and /terms-of-service 200 (43,377 bytes) — curl https://unite-group.in (date not shown)
  - Grounded 2026-10-24: both page.tsx files export metadata at line 4 — UG:apps/web/src/app/privacy-policy/page.tsx and terms-of-service/page.tsx (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the route table marks both ƒ (dynamic) — CI log of job 120241997962 (2026-10-23)
  - Grounded 2026-10-24: the Terms page calls the app 'a private, single-operator business management platform' — UG:apps/web/src/app/terms-of-service/page.tsx line 71 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the live privacy page text includes 'ABN pending' — curl https://unite-group.in/privacy-policy (date not shown)
- Check: Live curl 200 for both; pnpm exec vitest run src/lib/legal (named in the Wave 1 Done contract) for the ABN line. (watched failing: no, so not yet a control)
- Failure modes: Legal copy contradicts the public offer; A render error falls to the global error page
- Customer sees on failure: Out-of-date or contradictory terms, or the generic error page.
- Fix or owner: agent fix: add loading and error files; rewrite the copy with L04. Phill: sign off the legal wording and the ABN, and merge.
- Depends on: L05-proxy-public-paths, L01 entity and ABN; depended by: L06 forms and consent, L05-route-grow, L05-route-cards-order

### L05-security-headers-csp: Security headers and Content-Security-Policy (P1, known, customer path)

- Lives at: UG apps/web/next.config.mjs headers() (lines 128-206); apps/web/src/proxy.ts buildCSP (lines 23-48)
- Purpose: Blocks script injection, framing and downgrade attacks on every page, the public offer pages included.
- State: Observed 24/10/2026: live pages send a nonce CSP with strict-dynamic, HSTS with preload, X-Frame-Options DENY and nosniff. They also send x-powered-by: Next.js and x-unite-hub-private: allow-list (a retired name). Line 202 still says the CSP lives in middleware.ts.
- Evidence:
  - Grounded 2026-10-24: live /cards and /grow send content-security-policy with a nonce and strict-dynamic, HSTS preload, x-frame-options DENY, x-powered-by Next.js and x-unite-hub-private allow-list — curl -D - (date not shown)
  - Grounded 2026-10-24: connect-src allows only self, https and wss *.supabase.co, api.anthropic.com, accounts.google.com and va.vercel-scripts.com — UG:apps/web/src/proxy.ts line 40 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: a comment says the CSP 'is set dynamically in middleware.ts'; the file is proxy.ts and no middleware.ts exists — UG:apps/web/next.config.mjs line 202; ls apps/web/src/middleware.ts (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the proxy sets X-Unite-Hub-Private when the allow-list is configured — UG:apps/web/src/proxy.ts lines 196-198 (2bfd888ef, 2026-10-23)
- Check: curl -sD - -o /dev/null https://unite-group.in/grow | /usr/bin/grep -i -E 'content-security-policy|strict-transport|x-frame-options' must list all three. (watched failing: no, so not yet a control)
- Failure modes: A new third-party script or call (chat voice, GA4, Stripe.js, BotID) is silently blocked by script-src or connect-src; Response headers expose the framework and the retired 'Unite Hub' name; Stale comments mislead the next editor
- Customer sees on failure: A widget or tag that silently does nothing; errors show only in the browser console.
- Fix or owner: agent fix: extend the CSP per integration with a test, set poweredByHeader false, rename the private header. Phill: merge.
- Depends on: L05-proxy-public-paths; depended by: L05-dynamic-rendering-nonce-csp, L07 chat widget and analytics connections

### L05-styling-rule-conflict: Styling system and the rule-file conflict (P1, known, customer path)

- Lives at: UG apps/web/.claude/rules/frontend/nextjs.md lines 10-11; apps/web/.claude/rules/core.md line 90; apps/web/src/app/globals.css; the public page components
- Purpose: One agreed way to style public pages, so agents build the house look and not the Tailwind default.
- State: Observed 24/10/2026: Tailwind 4.3.3 is installed and every public page uses Tailwind classes, no CSS Modules. nextjs.md says shadcn/ui with Tailwind v3, core.md allows Tailwind v4, and the doctrine names bespoke CSS Modules as the house style.
- Evidence:
  - Grounded 2026-10-24: 'UI Library: React 19, shadcn/ui (new-york style)'; 'Styling: Tailwind CSS v3, CSS Variables' — UG:apps/web/.claude/rules/frontend/nextjs.md lines 10-11 (last changed 2026-06-30)
  - Grounded 2026-10-24: the allowed-stack table lists 'Tailwind CSS v4' — UG:apps/web/.claude/rules/core.md line 90 (last changed 2026-06-12)
  - Grounded 2026-10-24: tailwindcss resolves to 4.3.3 and globals.css has @import 'tailwindcss' at line 3 — UG:apps/web/pnpm-lock.yaml lines 383-385; apps/web/src/app/globals.css (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the six public page files carry 10 to 43 className uses each and import no .module.css; 16 module.css files exist in src — git grep and git ls-files in UG apps/web (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the doctrine lists 'The Tailwind/shadcn default look' among anti-patterns and says 'The bespoke CSS-Modules command deck is the house style' — Wiki/nexus-doctrine.md section 3 (2026-10-23)
- Check: Read nextjs.md lines 10-11, core.md line 90 and nexus-doctrine section 3: they must name one styling rule. On 24/10/2026 they named three. (watched failing: yes)
- Failure modes: An agent follows nextjs.md and ships the Tailwind/shadcn look Phill rejects; The rule says v3 while v4 is installed, so generated config is wrong; Two styling systems on one public site
- Customer sees on failure: A generic template look on the storefront.
- Fix or owner: agent fix: align nextjs.md and core.md with the doctrine in a PR. Phill: confirm the rule (CSS Modules for public pages) and merge.
- Depends on: L03 design tokens, Wiki/nexus-doctrine.md; depended by: L05-landing-page-route, L05-route-grow, L05-route-cards, L05-public-components

### L05-type-check: Type-check (tsc --noEmit) (P1, known, not on customer path)

- Lives at: UG apps/web/package.json line 17; CI web job step Type-check; root package.json verify:web
- Purpose: Stops type errors before the build; one of the Done contract's whole-change gates.
- State: Observed 24/10/2026: tsc --noEmit on TypeScript 5.9.3; the CI web job that runs it passed on 2bfd888ef; the repo-root verify:web gate runs it before lint, test and build.
- Evidence:
  - Grounded 2026-10-24: 'type-check': 'tsc --noEmit' — UG:apps/web/package.json line 17 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the web job, which runs the Type-check step, concluded success on 2bfd888ef — gh run view 39900901841 --json jobs (2026-10-23)
  - Grounded 2026-10-24: root verify:web runs install, verify:idea-evidence, type-check, lint, test and the CI build; the Wave 1 Done contract requires exit 0 — UG:package.json line 8; .claude/done/wave1-revenue-readiness.md line 73 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: typescript resolves to 5.9.3 — UG:apps/web/pnpm-lock.yaml lines 389-391 (2bfd888ef, 2026-10-23)
- Check: pnpm run type-check in apps/web, or npm run verify:web at the repo root; exit 0. (watched failing: no, so not yet a control)
- Failure modes: Type errors in a public page block the build; Loose types (any) pass the check and fail at runtime
- Customer sees on failure: Nothing; it stops broken code before deploy.
- Fix or owner: agent fix: keep it green on every PR.
- Depends on: L05-package-manager-engines; depended by: L05-production-build, L05-landing-done-contract

### L05-vitest-unit-tests: Unit and component tests (Vitest) (P1, known, not on customer path)

- Lives at: UG apps/web/vitest.config.mts; apps/web/vitest.setup.ts; 768 test files under apps/web/src; command pnpm run test (vitest run)
- Purpose: Fast checks that page rendering, JSON-LD, proxy rules and form payloads behave; the Done contract calls them.
- State: Observed 24/10/2026: CI on 2bfd888ef passed 768 test files and 6,560 tests. Public pages have cards, grow, grow-jsonld and proxy-matcher tests. Coverage thresholds apply only to test:coverage, which no workflow runs, and leave the public page folders out.
- Evidence:
  - Grounded 2026-10-24: CI on 2bfd888ef: 'Test Files 768 passed (768)' and 'Tests 6560 passed (6560)' — log of job 120241997962, run 39900901841 (2026-10-23)
  - Grounded 2026-10-24: 'test': 'vitest run' and 'test:coverage': 'vitest run --coverage' — UG:apps/web/package.json lines 19 and 21 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the web job's Test step runs pnpm run test, and no workflow file mentions test:coverage or --coverage — UG:.github/workflows/ci.yml lines 155-156; grep over .github/workflows (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: two projects (node for *.test.ts, jsdom for *.test.tsx); coverage thresholds 80/80/75/80 over src/lib, src/app/api, src/components/ui and src/hooks only — UG:apps/web/vitest.config.mts lines 17-35 and 51-74 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: 772 tracked .test. files in apps/web, 768 under src — git ls-files | /usr/bin/grep -c in UG apps/web (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: @vitest/coverage-v8 resolves to 4.1.10 against vitest 3.2.7 — UG:apps/web/pnpm-lock.yaml lines 308-310 (2bfd888ef, 2026-10-23)
- Check: pnpm run test in apps/web (CI step Test); Done contracts run pnpm exec vitest run <path> and expect exit 0. (watched failing: no, so not yet a control)
- Failure modes: jsdom tests pass while a real browser fails (no public-page E2E); coverage-v8 4.x with vitest 3.2.7 may break test:coverage (not run); The coverage gate is never enforced
- Customer sees on failure: Nothing directly; a regression can reach a public page.
- Fix or owner: agent fix: add render tests for each new public route and align coverage-v8 with vitest.
- Depends on: L05-package-manager-engines; depended by: L05-landing-done-contract, L05-route-grow, L05-route-cards, L05-route-cards-order, L05-proxy-public-paths

### L05-browser-support: Browser support targets (P2, partial, customer path)

- Lives at: UG apps/web/package.json browserslist (lines 224-234); apps/web/playwright.config.ts projects
- Purpose: Says which browsers must render the public pages correctly.
- State: Observed 24/10/2026: the build targets Chrome, Firefox and Edge 95+ and Safari 15+, but every automated and manual check (CI E2E and this register's live run) uses Chromium only.
- Evidence:
  - Grounded 2026-10-24: browserslist production: chrome >= 95, firefox >= 95, safari >= 15, edge >= 95 — UG:apps/web/package.json lines 224-234 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: Playwright has one project, chromium, using Desktop Chrome — UG:apps/web/playwright.config.ts lines 15-18 and 42-47 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the references page records CSS scroll-driven animation as Baseline 'Limited availability' — Wiki/landing-page-frontend-references-2026-10-23.md technique menu (2026-10-23)
- Check: NONE for Safari, iOS or Firefox. (watched failing: no, so not yet a control)
- Failure modes: A layout or video quirk on iPhone Safari goes unseen; Newer CSS (scroll-driven animation) needs a fallback for older Safari
- Customer sees on failure: A broken or static layout on some phones.
- Fix or owner: agent fix: add a WebKit project to the public-pages browser check.
- Depends on: L05-browser-check-real-page; depended by: L05-motion-reduced-motion, L05-landing-page-route

### L05-fonts: Fonts and their loading (P2, partial, customer path)

- Lives at: UG apps/web/src/app/layout.tsx lines 2-3 (geist package); live /_next/static/css/d837732c988d280e.css
- Purpose: Type that paints fast and does not shift the layout.
- State: Observed 24/10/2026: Geist Sans and Mono load on every public page. One font file downloads twice per cold visit: the HTML preloads it under the current deployment id while the CDN-cached font CSS points at an older one.
- Evidence:
  - Grounded 2026-10-24: each cold load fetched acc1c922d613a50a.p.woff2 once and dbccb4a9e22cbf0d-s.p.woff2 twice, under dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU and dpl_9AUcf7hiXdooM1vp8gNtd5iqJudH — playwright-cli resource timing (date not shown)
  - Grounded 2026-10-24: /cards HTML names only dpl_E6hv... (25 times); the font CSS d837732c988d280e.css (CDN HIT, age 36,342 s) points both woff2 URLs at dpl_9AUc... — curl of the HTML and the CSS (date not shown)
  - Grounded 2026-10-24: the layout loads GeistSans and GeistMono from the geist package — UG:apps/web/src/app/layout.tsx lines 2-3 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the references page records that Syne and JetBrains Mono are scoped to the founder route — Wiki/landing-page-frontend-references-2026-10-23.md 'Current register' (2026-10-23)
- Check: Count woff2 requests per page in the live browser check: each font file once. On 24/10/2026 one file loaded twice. (watched failing: yes)
- Failure modes: Duplicate font bytes on each first visit (cause inferred: content-hashed CSS cached from an earlier deployment); The landing page has no plan for its display type
- Customer sees on failure: A slightly slower first load; nothing visible.
- Fix or owner: agent fix: confirm the cause against Vercel skew-protection docs, then fix it in the build or headers. Phill: any Vercel project setting.
- Depends on: L05-root-layout-metadata, L09 deploy and CDN; depended by: L05-cwv-targets-vs-heron, L03 type tokens

### L05-gated-utility-routes: /docs and /preview/knowledge-console (P2, known, not on customer path)

- Lives at: UG apps/web/src/app/docs/page.tsx; apps/web/src/app/(preview)/preview/knowledge-console/page.tsx; apps/web/src/proxy.ts line 85
- Purpose: Internal pages that must stay off the public site.
- State: Observed 24/10/2026: both return 307 to /auth/login for a stranger, so /docs is not public (this settles the inventory's open point) and the preview flag is not '1' in production.
- Evidence:
  - Grounded 2026-10-24: /docs and /preview/knowledge-console each returned 307 to /auth/login?redirectTo=... — curl https://unite-group.in (date not shown)
  - Grounded 2026-10-24: the preview path is public only when KNOWLEDGE_CONSOLE_PREVIEW === '1' — UG:apps/web/src/proxy.ts line 85 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the inventory records that comments call /docs public while the allow-lists omit it, so its reachability was unproven — Wiki/customer-capability-inventory-2026-10-23.md section 1.2 (2026-10-23)
- Check: curl -s -o /dev/null -w '%{http_code}' for /docs and /preview/knowledge-console must print 307 for a stranger. (watched failing: no, so not yet a control)
- Failure modes: The preview flag set to 1 in production exposes an internal console; A comment calling /docs public leads someone to add it to the allow-list
- Customer sees on failure: Nothing, unless exposed; then internal tooling is public.
- Fix or owner: Phill: KNOWLEDGE_CONSOLE_PREVIEW is a Vercel environment variable (console). agent fix: keep both paths in the live curl sweep and correct the /docs comments.
- Depends on: L05-proxy-public-paths; depended by: L10 governance

### L05-lint: Lint (eslint src/) (P2, known, not on customer path)

- Lives at: UG apps/web/package.json line 15; apps/web/eslint.config.cjs and apps/web/.eslintrc.json
- Purpose: Catches risky patterns (hooks, unused code) before review.
- State: Observed 24/10/2026: the CI web job that runs eslint src/ passed on 2bfd888ef. Two config files sit side by side: flat eslint.config.cjs and legacy .eslintrc.json, under ESLint 9.39.3.
- Evidence:
  - Grounded 2026-10-24: 'lint': 'eslint src/' (line 15) and eslint ^9.39.3 (line 76), resolved to 9.39.3 — UG:apps/web/package.json; apps/web/pnpm-lock.yaml lines 332-334 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: both eslint.config.cjs and .eslintrc.json exist in apps/web — ls -a in UG apps/web (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the web job, which runs the Lint step, concluded success on 2bfd888ef — gh run view 39900901841 --json jobs (2026-10-23)
- Check: pnpm run lint in apps/web (CI step Lint); exit 0. (watched failing: no, so not yet a control)
- Failure modes: Edits to the legacy .eslintrc.json may have no effect under ESLint 9 flat config (model knowledge, unverified); Rules that matter for public pages, such as accessibility rules, may be off
- Customer sees on failure: Nothing directly.
- Fix or owner: agent fix: confirm which config ESLint 9 reads and remove the other.
- Depends on: L05-package-manager-engines; depended by: L05-production-build

### L05-package-manager-engines: Package manager and install pins (P2, known, not on customer path)

- Lives at: UG apps/web/package.json packageManager; apps/web/pnpm-lock.yaml; apps/web/vercel.json install and build commands; ci.yml web job
- Purpose: Makes local, CI and Vercel installs resolve the same dependency tree.
- State: Observed 24/10/2026: pnpm 9.15.0 in package.json, CI and the Vercel corepack commands; lockfile format 9.0; CI installs with --frozen-lockfile. A pnpm install was running on the Mini; node_modules was not read.
- Evidence:
  - Grounded 2026-10-24: packageManager 'pnpm@9.15.0' — UG:apps/web/package.json line 173 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: buildCommand 'corepack pnpm@9.15.0 build' and installCommand 'corepack enable && corepack pnpm@9.15.0 install' — UG:apps/web/vercel.json lines 3 and 5 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the web job sets pnpm 9.15.0 and runs pnpm install --frozen-lockfile — UG:.github/workflows/ci.yml lines 132-144 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: lockfileVersion '9.0' — UG:apps/web/pnpm-lock.yaml line 1 (2bfd888ef, 2026-10-23)
- Check: The CI web job's 'Install dependencies' step (pnpm install --frozen-lockfile) must pass on the exact SHA; it passed on 2bfd888ef (run 39900901841). (watched failing: no, so not yet a control)
- Failure modes: The lockfile falls out of step with package.json, so the frozen install fails; Vercel's install resolves a different tree from CI's frozen install
- Customer sees on failure: Nothing unless a different tree ships; then pages may break.
- Fix or owner: agent fix: keep the three pins in step in one PR whenever pnpm moves.
- Depends on: apps/web/pnpm-lock.yaml; depended by: L05-production-build, L05-framework-version-security-patch

### L05-page-weight-media: Page weight, film clips and images (P2, partial, customer path)

- Lives at: UG apps/web/public/cards/media (11 mp4 clips, 12 jpg images); apps/web/next.config.mjs images (lines 80-98); the public pages
- Purpose: Keeps the bytes before first scroll under the proposed 1.3 MB bar on a phone.
- State: Observed 24/10/2026 (one cold run each): /cards 1,057.7 KB, /cards/order 984.4 KB, /grow 434 KB, all under 1.3 MB. Clips come from the CDN, but each .mp4 request still runs the proxy. Public pages use plain img and video, not next/image.
- Evidence:
  - Grounded 2026-10-24: cold loads: /cards 1,057.7 KB (media 668.8 KB in 12 files), /cards/order 984.4 KB (media 595.8 KB), /grow 434 KB — playwright-cli resource timing with l05-metrics.js (date not shown)
  - Grounded 2026-10-24: the reveal clip and poster are CDN hits (age about 10 h, cache-control public, max-age=0, must-revalidate); the .mp4 reply carries the proxy's CSP header and the .jpg does not — curl -I (date not shown)
  - Grounded 2026-10-24: no public route file imports next/image (the same search finds it in 3 other files); images allow images.unsplash.com and the Supabase project host — git grep in UG apps/web/src; next.config.mjs lines 80-98 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the references page proposes 1.3 MB or less before first scroll against Heron AI's 1.2 to 1.3 MB — Wiki/landing-page-frontend-references-2026-10-23.md beat criteria (2026-10-23)
- Check: The live browser check sums transferred bytes per page; each must stay at or under 1.3 MB (proposed). (watched failing: no, so not yet a control)
- Failure modes: A new film or poster pushes a page past 1.3 MB on mobile data; Images without set dimensions shift the layout (CLS is 0 today); Every clip request pays a proxy run
- Customer sees on failure: Slow loading on a phone; no error.
- Fix or owner: agent fix: consider adding mp4 to the matcher's asset list (with the /cards/media test), keep posters sized, add a byte check to the live sweep. Phill: merge.
- Depends on: L05-proxy-matcher-analytics-script, L04 card films; depended by: L05-cwv-targets-vs-heron, L05-route-cards

### L05-proxy-rate-limiter: Rate limiter inside the proxy (P2, partial, customer path)

- Lives at: UG apps/web/src/lib/middleware/rate-limit.ts (store at line 58); called from apps/web/src/proxy.ts line 116
- Purpose: Throws back abusive traffic with a 429 before auth runs, including on the public lead and chat endpoints.
- State: Observed 24/10/2026: a sliding window kept in an in-memory Map per function instance, with a separate 'ai' bucket for /api/agent; E2E can switch it off outside production. Not exercised live.
- Evidence:
  - Grounded 2026-10-24: rate-limit state lives in 'const store = new Map<string, SlidingWindowEntry>()' — UG:apps/web/src/lib/middleware/rate-limit.ts line 58 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: /api/agent gets its own 'ai' bucket; E2E_DISABLE_RATE_LIMIT works only outside production — UG:apps/web/src/lib/middleware/rate-limit.ts lines 100 and 154 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the proxy calls checkRateLimit first and returns a 429 JSON reply with Retry-After when it is exceeded — UG:apps/web/src/proxy.ts lines 116-133 (2bfd888ef, 2026-10-23)
- Check: NONE for production behaviour (tests for rate-limit.ts were not identified in this read). (watched failing: no, so not yet a control)
- Failure modes: The window is per function instance, so a spread-out flood is barely slowed (inferred); Many visitors behind one office IP could hit the limit on the lead form (inferred)
- Customer sees on failure: A bare JSON 'Too many requests' reply instead of the page or the form result.
- Fix or owner: agent fix: decide with L06 and L09 whether a shared store or Vercel Firewall rate rules replace it.
- Depends on: L05-node-runtime; depended by: L06 lead form, L05-route-grow, L05-route-cards-order

### L05-public-components: Public page components (P2, partial, customer path)

- Lives at: UG apps/web/src/app/cards/edition-tile.tsx, grow/lead-form.tsx, cards/order/enquiry-form.tsx, cards/order/order-view.tsx; apps/web/src/components (280 files, 33 in ui)
- Purpose: The building blocks of the offer pages: film tiles, lead and enquiry forms, the order view.
- State: Observed 24/10/2026: the offer pages are built from route-local pieces (film tile, lead form, enquiry form, order view), three of them client components, plus the shared company name and ABN label. No shared public header, footer or call-to-action component is imported.
- Evidence:
  - Grounded 2026-10-24: the offer pages import no @/components module; beyond route-local pieces they import only COMPANY_NAME and companyAbnLabel from @/lib/legal/company — import lines in UG apps/web/src/app/grow and cards (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: order-view.tsx reuses formatAud and stripePaymentLink from ../../grow/packages and builds its own header inline — UG:apps/web/src/app/cards/order/order-view.tsx lines 3 and 36-43 (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: edition-tile.tsx, lead-form.tsx and enquiry-form.tsx start with 'use client' — UG:apps/web/src/app (2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: 280 files under src/components, 33 in src/components/ui; 266 files carry 'use client' — git ls-files and git grep in UG apps/web (2bfd888ef, 2026-10-23)
- Check: The vitest describes '/cards showroom', '/cards/order', '/grow offer page', 'buildLeadBody' and 'buildCardEnquiryBody' pass (CI passed all 768 files on 2bfd888ef). (watched failing: no, so not yet a control)
- Failure modes: No shared public header or footer, so navigation can drift between pages (inferred from imports; the ABN line is already shared); Client components add JavaScript to every view
- Customer sees on failure: Navigation or a header that differs from page to page.
- Fix or owner: agent fix: build a shared public shell (navigation, footer, call to action) with the landing page.
- Depends on: L05-styling-rule-conflict; depended by: L05-route-grow, L05-route-cards, L05-route-cards-order, L05-landing-page-route

## Pieces that should exist but were not found

- Public landing page at /: Charter section 6 names the unite-group.in landing page as the first product, and the spec default D-root makes / the public home. (looked: UG apps/web/src/app/page.tsx and proxy.ts at 2bfd888ef; live https://unite-group.in/ (307 to login))
- Done contract for the landing-page build: Charter: 'the Done contract for the build is the checks'; the build order puts the spec and contract before the build. (looked: UG .claude/done/ on the Mini (only the Wave 1 contract is tracked))
- Field Core Web Vitals (Speed Insights or other real-user data): Charter section 3: every page meets stated, measured targets; INP can only be judged from real visits. (looked: UG apps/web/package.json; git grep for speed-insights; live /_vercel/insights/script.js (307 to login))
- CI check for the 250 KB First Load JS budget: The repo rule in nextjs.md line 69 sets the budget; a rule nothing measures cannot fail. (looked: .github/workflows/ci.yml; apps/web/package.json scripts; git grep for bundle-analyzer; CI build log of run 39900901841)
- Standing post-deploy browser check of the public pages: Charter section 3: every funnel step walked on the real site, and every check goes red when something breaks. (looked: UG .github/workflows, scripts and apps/web/scripts (git grep unite-group.in); .reticle.json at root and apps/web)
- Automated accessibility check on public routes: Charter section 3 lists contrast and keyboard among the measured targets. (looked: ci.yml job list; apps/web/package.json; git grep for axe-core, lhci and lighthouseagenticrc)
- Phill-approved performance and accessibility targets: Charter section 3 requires targets 'that Phill approved'. (looked: Wiki/landing-page-frontend-references-2026-10-23.md (beat criteria marked proposed); the charter; nexus-os)
- Vercel project runtime settings (Node.js version, function region, skew protection) and the commit behind the live deployment: The runtime piece is only fully known when the platform settings match the repo; the live deployment id is dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU. (looked: apps/web/vercel.json and live response headers only; the Vercel console was not opened (Phill's account))
- Alerting behind 'Our team has been notified' on the global error page: The page promises a notification; without one the copy is an unbacked claim. (looked: UG apps/web/src/app/global-error.tsx comment (console reporting, no Sentry); lib/error-reporting not opened)
- Safari, iOS and Firefox checks of the public pages: browserslist targets Safari 15+ and Firefox 95+. (looked: apps/web/playwright.config.ts projects (chromium only); this register's live run (Chromium only))
- INP and throttled mobile measurements, and a same-day Heron AI re-measure: The beat criteria ask for 3 runs, median, same day, and Core Web Vitals include INP. (looked: Wiki/landing-page-frontend-references-2026-10-23.md (INP not measured); this register's single unthrottled lab runs)

## Not looked at by this pass

- Vercel project settings (Node.js version, regions, skew protection, Speed Insights) and the commit behind deployment dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU: console, Phill's account
- Supabase project region, needed before any function-region change (L07)
- node_modules on the Mini (a pnpm install was running; house rule)
- Safari, iOS and Firefox rendering; INP; throttled mobile runs; three-run medians; a same-day Heron AI re-measure
- Contents of the 25 E2E specs beyond the public-path search; names of the 13 skipped tests
- scripts/audit-active-lockfiles.mjs and its results artefact; scripts/vercel-ignore-build.mjs
- lib/error-reporting and any log drain or alert on client errors (L09)
- The founder pages and their components beyond file names; the 16 CSS module files and design tokens (L03)
- The login page source and the (auth) layout
- Full content of llms.txt, robots.txt and sitemap.xml beyond the lines quoted (L02 and L04)
- A local production build or Lighthouse run (not run: read-only rule)

## Sources opened

- UG prefix = /Volumes/Mini Mini 2T Storage/code/Unite-Group on unite-mac-mini over ssh, branch main, HEAD 2bfd888ef3717546d0e0780c2463ef371e31b97c (committed 2026-10-23 14:32 AEST), clean tree, read 24/10/2026
- Wiki/website-operating-system-charter-2026-10-24.md, nexus-os.md, nexus-doctrine.md, customer-capability-inventory-2026-10-23.md, unite-group-nexus-ground-truth-2026-10-23.md
- Wiki/website-build-frontier-2026-10-23.md (section 1 and method limits); Wiki/landing-page-frontend-references-2026-10-23.md (Heron AI, beat criteria, technique menu, current register, open questions)
- UG apps/web: package.json, pnpm-lock.yaml (header and importer entries), next.config.mjs, vercel.json, vitest.config.mts, vitest.config.api.ts, playwright.config.ts, .lighthouseagenticrc.json, CLAUDE.md
- UG apps/web/src: proxy.ts, app/page.tsx, layout.tsx, global-error.tsx, not-found.tsx, ThemeProvider.tsx, lib/middleware/rate-limit.ts, lib/supabase/middleware.ts (getUser lines), grow and cards page files, edition-tile.tsx, order-view.tsx, tests
- UG apps/web/.claude/rules/frontend/nextjs.md and core.md lines 84-96; UG .github/workflows/ci.yml (web, e2e and dependency-audit jobs); scripts/verify-web-ci-build.mjs; root package.json; .claude/done files; .gitignore lines 134-138
- Live https://unite-group.in: curl sweep of 21 paths, headers of /cards and /grow, robots.txt, sitemap.xml, llms.txt, two CSS bundles, the reveal clip and poster; playwright-cli cold runs of /cards, /grow, /cards/order (1440 and 390) and six loads of /
- https://nextjs.org/blog/nextjs-security-update-october-14-2026; https://nextjs.org/blog (index); https://vercel.com/docs/headers/response-headers
- GitHub API: advisories GHSA-673q-mjm6-r5xr and GHSA-p3m5-59mp-jv5r; vercel/next.js releases v16.4.2 and v16.4.3; CleanExpo/Unite-Group run 39900901841 jobs and the web and E2E job logs
- Local: playwright-cli --help (0.1.21); ~/.claude/skills/playwright-cli/SKILL.md and reticle-verify/SKILL.md; the scratchpad register audit script; this session's earlier tool output for the font fetch lists
