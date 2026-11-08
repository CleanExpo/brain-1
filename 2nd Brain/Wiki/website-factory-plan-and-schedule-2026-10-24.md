---
type: wiki
updated: 2026-10-24
---

# Website factory: plan, schedule and harness for customer sites (2026-10-24)

The build plan the [[website-operating-system-charter-2026-10-24]] asks for in its build order (step 3): how a customer who buys a new website or an update gets exactly what was sold. It turns the two customer journeys ([[website-os-journey-J1-customer-buys-new-website-2026-10-24]] and [[website-os-journey-J2-customer-buys-website-update-2026-10-24]]) into stages with a gate, an owner, a check and the register pieces behind each. State page: facts here are REPLACED when they change (dated). The first site through the factory is our own: unite-group.in (dogfood rule, Phill 24/10/2026), specified in the /spm spec `2026-10-23-nexus-landing-page`.

## 1. The rule

A stage with no check is not a stage; a check nobody has watched fail is not a control; a stage whose piece is unknown in the [[website-os-piece-register-2026-10-24]] is shown to the customer as coming, not sold. Nothing is sold until stage 0 holds for that product.

## 2. The pipeline (new site; the update path reuses stages 1, 2, 3, 5, 7, 8, 9 and 11)

| Stage | What happens | Gate to pass | Owner | Check | Register pieces | State 24/10/2026 |
|---|---|---|---|---|---|---|
| 0 Offer and terms | Price, scope, turnaround, revisions, refund, hosting term and ownership exist in writing; a claims ledger row backs every promise | A price and terms page exist and claim-verifier passes | Phill (price, terms); agent (page, ledger) | `claim-verifier` on the offer page; register entry known | L01-offer-new-website-standalone, L01-offer-website-update, L01-grow-contract-terms, L04-claims-ledger | unknown: no website-only price, scope or terms; the only website offer sits inside Website + Found at $2,495 plus $497 a month ex GST |
| 1 Enquiry and alert | Form posts to the leads route, the row is stored, a named person is alerted, the first reply goes within the stated time | One TEST submission stores one row and raises one alert; reply template exists | agent (alert, template); Phill (channel, who replies) | `leads-alert.test.ts` with its red run; smoke on the preview | L06-grow-audit-form, L06-founder-new-lead-alert, L06-follow-up-email-to-lead, L06-sending-domain-auth | partial: form and table exist; no alert, no reply, no SPF record |
| 2 Brief and discovery | The buyer fills a brief without an account (goals, pages, content, domains, hosting, approver); access to domain, DNS, hosting and consoles is granted by delegation, recorded by location | A brief row and an access checklist exist for the client | agent (form, checklist); Phill (custody rule) | a test brief link stores a row; checklist file present | L08-project-brief-capture, L08-client-access-grants, L10-client-account-access-custody | unknown: the discovery URL opens the login page; no custody rule |
| 3 Scope, quote, SOW, signature, deposit | SOW drafted from the brief with the provider line (Unite-Group Nexus Pty Ltd, ABN 95 691 477 844, GST registered), Phill sets the fees, the client signs, the deposit link is sent, the payment event reaches the webhook and starts onboarding | Signed SOW stored by location; deposit event in stripe_events; onboarding queued | Phill (fees, send); agent (draft, link); client (sign, pay) | the provisioner accepts the SOW; one test-mode deposit event | L08-scope-and-quote-sow, L08-esign-method, L07-stripe-webhook-ledger, L08-lead-to-client-conversion | partial: the sow-draft skill writes to a folder that does not exist and copies a page that does not exist; no signing method; conversion held for the P9 sign-off |
| 4 Design against a named reference | Story first, three concepts, blind pick; art direction; three treatments on a design canvas; the client approves the exact artboards | Client approval recorded against the artboard version | agent (design); client (approve) | the Design canvas holds the approved version id | L03-public-light-token-set, L03 treatments entries, doctrine 3.1 to 3.10 | partial: the method ran once for unite-group.in (three treatments, nine judge passes, 24/10/2026); no client-site kit |
| 5 Build on a branch with a locked Done contract | CSS Modules house style, copy gates (claims, humanizer, AU English, no emoji), accessibility 4.5:1, performance budget, structured data, sitemap, robots, llms.txt | Every criterion in the contract passes on a preview at the exact commit | agent | `donectl verify`; `engineering_gate.py --spec`; the §13 commands of the spec | L05-landing-page-route, L10-done-contract-website-build, L02-sitemap-xml, L02-robots-txt-file | unknown: no contract covers a website build; the first contract is the landing-page spec's |
| 6 Connections | Domain, DNS and TLS; Search Console Domain property; Bing Webmaster import and IndexNow; GA4 with consent defaults and lead events; email SPF, DKIM and DMARC; Business Profile only for a business that meets customers face to face | Each connection has a check that goes red and someone is told | agent (wiring); Phill or client (accounts) | console readouts recorded by location; dig and curl probes | L07-search-console, L07-bing-webmaster, L07-ga4, L02-gbp-online-only, L06-sending-domain-auth | unknown for unite-group.in: which Google account holds the verification record; Bing state; GA4 absent; Web Analytics off |
| 7 Pre-launch gates | Independent review at the exact commit (Codex or Cursor lane, never the builder's), browser funnel walk, smoke, contrast scan, Lighthouse runs | pr-release-gate receipt bound to the final commit; GitHub green on that SHA | agent; off-Claude review lane | `pr-release-gate` verify; playwright-cli walk; Lighthouse x3 | L09-post-promote-smoke-check, L10-merge-authority | partial: gates exist for our repo; no committed funnel walk; merge authority text conflicts between the charter and the 03/10 autoMode note (refuter C13) |
| 8 Sign-off and go-live authority | The client signs off the exact build, then Phill gives the production yes; for client sites the order is fixed before the first sale | Both approvals recorded against the commit | client; Phill | sign-off row with commit; promote event | L10-client-site-go-live-authority, L09-promote-to-production | unknown: no go-live rule for client sites; for our site production is Phill's |
| 9 Launch, smoke, uptime, rollback | Promote, post-promote smoke on the funnel pages, external uptime probe, a timed rollback drill written up once | Smoke passes on production; probe alerts on failure; drill record exists | Phill (promote, drill); agent (checks) | scheduled probe with a red control; drill note | L09-uptime-monitor, L09-rollback-path | unknown: no uptime monitor, no smoke workflow; 13 rollback candidates exist but no drill (refuter C14) |
| 10 Handover | Ownership of code, media and data stated; logins handed over by delegation; care terms and how to get help; offboarding path and data export | Handover note signed; our access removed where not retained | agent; client | checklist complete; access list reconciled | L08-website-delivery-handover, L08-offboarding, L10-client-site-ownership | unknown: no handover or offboarding runbook |
| 11 Monthly loop | Report with before-and-after scores from a stored baseline; Search Console and Bing readouts; update requests enter the J2 path; failed payments and cancellations handled | A report produced from stored data, not typed | agent; Phill (approve) | report file with its data sources; scoreboard row | L11-before-after-scores, L11-conversion-scoreboard, L06-monthly-fee-lifecycle | unknown: no baseline, no scoreboard; /grow promises the scores today (refuter C04 corrected the wording, not the gap) |

## 3. Schedule (appetites, not promises)

Shape Up appetites for a five-page small-business site once stage 0 holds. They are time budgets for us; the client-bound stages have no clock we control. No number here goes on a public page until the pipeline has run end to end once and the times are measured; the live /grow line "goes live in days, not months" is unsupported until then (register L01-claim-grow-process-promises).

| Stage | Appetite | Runs in parallel with | Client-bound |
|---|---|---|---|
| 0 Offer and terms | once per product (Phill) | | no |
| 1 Enquiry and alert | same day | | no |
| 2 Brief and discovery | 2 days | 3 (draft SOW from the brief as it lands) | yes (brief, access) |
| 3 Scope to deposit | 3 days of ours | 2 | yes (signature, payment) |
| 4 Design | 1 week | 6 (console access can be requested at the brief) | yes (approval) |
| 5 Build | 1 week | 6 | no |
| 6 Connections | 2 days | 4, 5 | yes (accounts) |
| 7 Pre-launch gates | 1 day | | no |
| 8 Sign-off and go-live | client-bound, then Phill the same day | | yes |
| 9 Launch, smoke, drill | 1 day | | no |
| 10 Handover | 1 day | 9 | yes (receipt) |
| 11 Monthly loop | monthly, half a day each | | no |

First-site appetite: about four weeks of our time, with stages 3 and 8 waiting on the client. An update (J2) runs stages 1, 2, 3 (quote only), 5, 7, 8, 9 and 11 at a one-week appetite for a small change once the rate card exists (register L01-update-rate-card, unknown).

## 4. The harness (what runs each stage)

| Stage | Tooling that exists today | Tooling to build or fix |
|---|---|---|
| 0 | claim-verifier; the claims rulebook (Chapter 13, drafted not locked, register L01) | the offer page; the claims ledger file; the terms page |
| 1 | /api/leads and crm_leads; notify() helper; drip processor (0 campaigns) | the alert call with its red test; reply templates; SPF record (Phill) |
| 2 | ai-website skill stage 1 intake (operator-run, needs a Business Profile location, wrong for online-only buyers) | a token-scoped brief form; the access checklist per host type |
| 3 | sow-draft skill (writes to a missing folder and copies a missing page); client-portal-provision (Hour-1 provisioner, accepts a signed SOW by file name); Stripe webhook ledger | fix the sow-draft paths; choose the signing method (Phill); the checkout.session handler |
| 4 | design discovery workflow (BRIEF, three designers, previews, screenshots, nine judges, synthesis); Design canvas artifact; doctrine 3 | a client-site design kit from the winning unite-group.in treatment |
| 5 | /spm, done-harness (donectl), engineering-requirements gate, CSS Modules house style, humanizer, unslop, no-emoji and AU English guards, playwright-cli | the landing-page Done contract (first); a per-site contract template |
| 6 | google-search-console skill, seo-schema, seo-sitemap, IndexNow note in the SEO page, Bing import order in the connections page | console access (Phill); GA4 property; the connection checks with red controls |
| 7 | pr-release-gate; lane_registry (Codex, Cursor); crew-reviewer, crew-security, eng-performance; Lighthouse | a committed funnel walk; contrast scan in CI |
| 8 | Phill's promote (Vercel); FOUNDER-QUEUE | the client sign-off record; the go-live rule for client sites (Phill) |
| 9 | Vercel instant rollback (moved production once on 16/10/2026 in about 2 seconds, refuter C14); /api/health canary | scheduled uptime probe; post-promote smoke workflow; the drill note |
| 10 | none found | handover and offboarding runbooks |
| 11 | overnight digest (cron not running); citation tracker (no prompt set); Search Console client (no scope) | baseline capture; scoreboard; the monthly report from stored data |

Generator bake-off for client sites (zero spend, from [[website-build-frontier-2026-10-23]]): bolt.diy, Dyad, OpenPage, v0 and DeepSite on one fixed brief, judged blind against the same reference; PLANNED, after the first site ships through the pipeline above. The generator is a replaceable stage-5 tool, never the pipeline.

## 5. Gates only Phill holds

Price, scope and terms for every product; sending any quote, SOW or deposit link; the alert channel and its secret; console and account access (Google, Bing, Stripe, DNS, registrar); COMPANY_ABN and every production setting; merge and promote; any spend (a paid monitor, a paid generator); the go-live rule and the access-custody rule for client sites; deletions, rights and client data return. Listed once; asked on one decision card per /spm run, never one at a time.

## 6. What is unknown today (the P0 list that blocks selling a website)

From the register's P0 list on 24/10/2026: the standalone new-website and update offers (L01); card and website order terms (L01, L04); the GST status behind the card payments (L01); the alert and first reply (L06, L07, L08, L09); brief capture and access grants (L08); the hosting pipeline for client sites and who pays for it (L09-client-site-hosting-pipeline); the go-live rule and access custody for client sites (L10); the Done contract for the website build (L10); the uptime monitor and post-promote smoke (L09). Each one is a register entry with an owner and a fix; the self-audit exits 1 until none of them sits on a customer path.

## 7. Building the factory itself (24/10/2026 build order, state)

1. Piece Register: done, rendered into the vault 24/10/2026 about 09:00 (521 pieces; audit exit 1 as expected).
2. Journey runbooks J1, J2, J3: done (rendered pages), each handover tied to its check and owner.
3. Landing-page spec: drafted 24/10/2026 (sections 1 to 19; judge provisional 83, REDUCE SCOPE to Stage 1); this factory page is its companion. Engineering gate and Done contract wait on the Mini SSD home answering ssh.
4. Design canvas and decision card: card published 24/10/2026 (private to Phill); canvas publish waits on the design synthesis.
5. Self-audit: done and watched failing on a fixture first; command in the register hub.

Next replacements of this page: when Phill's picks land (stage 0 decisions), when the landing page ships (stage 5 and 7 state), when the first client site runs the pipeline (measured times replace appetites).
