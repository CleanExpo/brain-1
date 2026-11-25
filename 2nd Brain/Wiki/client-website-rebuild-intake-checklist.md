---
type: wiki
updated: 2026-11-25
---

# Client website rebuild: intake checklist and go-live path (reusable)

The one list of what Unite-Group needs from a client before it can design, rebuild and launch their website, and the order of steps to go live. Built 25/11/2026 from the house process pages (cited by filename) plus official Shopify and Australian government sources. Use it for any client; the first use is [[bulcs-website-rebuild-requirements-2026-11-25]]. Most of the house intake tooling (access checklist, brief form, intake bot) is specified but not built yet (website-os-register-L08-client-management-2026-10-24.md marks those pieces "unknown"), so today this list is worked by hand.

## House rules for collecting access (do not break)

- The client never sends a password. Access is by invite, delegate access or the client signing in with their own login; passwords by email is the named failure (client-journey/cj-04-access-connections.md; website-os-register-L08-client-management-2026-10-24.md, L08-client-access-grants).
- Domain and DNS: we send the exact records and the client adds them, or the client adds us as a delegate. Never take registrar ownership or transfer auth codes (client-journey/cj-04-access-connections.md).
- WordPress: an application password approved in the client's own wp-admin, or a dedicated Editor user; never their admin password (client-journey/cj-04-access-connections.md).
- Any API key or token goes into our secrets store and is recorded by location only, never by value (website-operating-system-charter-2026-10-24.md, layer 7).
- "I don't know what I have" is an acceptable answer; a connection is only green after a real test read (client-journey/cj-04-access-connections.md).
- Which of our accounts receives client invites, and custody of client logins, are Phill's decisions (website-os-register-L10-governance-2026-10-24.md, L10-client-account-access-custody).
- Sending any request, quote, SOW or deposit link to a client needs Phill's yes (website-factory-plan-and-schedule-2026-10-24.md, section 5).

## A. Business facts and brief

| Item | Why | House source |
|---|---|---|
| Legal entity name, ABN/ACN, trading names | Footer, tax invoices, payments, claims | website-os-register-L01-business-truth-2026-10-24.md |
| Name, address, phone (NAP) exactly as it should appear | Required build input | website-os-journey-J1-customer-buys-new-website-2026-10-24.md, step 22 |
| Goals of the site, target customers, priority products or services | Brief | website-os-register-L08-client-management-2026-10-24.md, L08-project-brief-capture |
| Page list they want kept, dropped or added | Brief | same |
| Named approver (one person who signs off) | Approvals | website-factory-plan-and-schedule-2026-10-24.md, stage 2 |
| Every claim they want made (certifications, years, awards, results) with proof | Claims ledger; one unproven claim fails client copy | website-os-journey-J1-customer-buys-new-website-2026-10-24.md, step 17 |

## B. Brand and content

| Item | House source |
|---|---|
| Logo files in the best quality held (vector preferred), brand colours, fonts | client-journey/cj-08-creative-direction.md |
| Photos and video they own, with confirmation they own them | client-journey/cj-08-creative-direction.md |
| Any change to logo or main colour needs their explicit approval | client-journey/cj-08-creative-direction.md |
| Testimonials and reviews they are allowed to republish | website-os-journey-J1-customer-buys-new-website-2026-10-24.md, step 17 |
| Shared folder for files: a Google Drive or Dropbox file-request link | client-journey/cj-04-access-connections.md |

## C. Online store data (e-commerce rebuilds)

| Item | Source |
|---|---|
| Product export (CSV) from the current store, including stock and prices | https://woocommerce.com/document/product-csv-importer-exporter/ (seen 2026-11-25) |
| Customer export, if customers move across; customers will need a new password or one-time code on the new store | https://help.shopify.com/en/manual/migrating-to-shopify/migrating-from-woocommerce (seen 2026-11-25) |
| Order history: decide whether it is needed (not importable by CSV) | same |
| Blog posts and pages: copied separately (not in the product export) | same |
| Discount codes to recreate | same |
| Shipping rules: origin address, carriers, rates, package sizes | https://help.shopify.com/en/manual/shipping/setting-up-and-managing-your-shipping (seen 2026-11-25) |
| Refund, returns, shipping, privacy and terms wording, approved by the client | https://help.shopify.com/en/manual/checkout-settings/refund-privacy-tos (seen 2026-11-25) |
| Trade or wholesale pricing rules | https://help.shopify.com/en/manual/b2b/requirements-and-considerations (seen 2026-11-25) |

Detail: [[shopify-woocommerce-migration-go-live-au]].

## D. Accounts and access (invite or delegate only)

| Platform | What we ask for | House source |
|---|---|---|
| Domain registrar | Name of registrar; client adds the DNS records we send, or adds us as a delegate | client-journey/cj-04-access-connections.md |
| DNS host (if different from registrar) | Same | same |
| Current website (CMS) | WordPress application password or an Editor user | same |
| Shopify (if used) | Owner creates or keeps the store under their own login and approves our collaborator request using the 4-digit code from Settings > Users > Security | https://help.shopify.com/en/manual/your-account/users/security/collaborator-accounts (seen 2026-11-25) |
| Email host | Which provider runs their email, so the DNS change keeps mail working | website-os-journey-J1-customer-buys-new-website-2026-10-24.md, failure path |
| Google Search Console, GA4, Tag Manager | Add our account as a user | client-journey/cj-04-access-connections.md; website-connections-socials-consoles-2026-10-23.md |
| Bing Webmaster Tools | Add our account | client-journey/cj-04-access-connections.md |
| Google Business Profile | Only if they serve customers face to face | client-journey/cj-04-access-connections.md |
| Meta, Instagram, LinkedIn page, YouTube | Partner or admin access | client-journey/cj-04-access-connections.md |

## E. Things only the client can do themselves

- Shopify Payments (Australia): legal name, date of birth, residential address, ABN/ACN, registered business details, directors and beneficial owners, and an Australian AUD bank account. Photo ID and proof of address if the automatic check fails (source: https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/australia/requirements, seen 2026-11-25). We never enter these for them.
- GST settings: tax registration number and price display (GST-inclusive or not), confirmed with their accountant (source: https://help.shopify.com/en/manual/taxes/registration.md, seen 2026-11-25).
- Sign the SOW and pay the deposit (website-factory-plan-and-schedule-2026-10-24.md, stage 3).
- Approve the design against the exact preview version, within the agreed revision rounds (client-journey/cj-11-client-review-revisions.md).
- Final sign-off on the exact build before launch (website-os-register-L10-governance-2026-10-24.md, L10-client-site-go-live-authority).

## F. Australian legal basics for the site

- Privacy policy: the Privacy Act covers businesses over $3 million turnover and some smaller ones; APP 1 needs a clear privacy policy. Publish one anyway if the site has customer accounts (source: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business, seen via search 2026-11-25, page not read in full: UNVERIFIED detail).
- Refund wording must not suggest consumer guarantees can be excluded (source: https://www.accc.gov.au/consumers/buying-products-and-services/consumer-guarantees, seen 2026-11-25).
- Marketing email needs consent, a working unsubscribe and consent records (source: https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages, seen via search 2026-11-25).
- Tax invoices over $82.50 must show the seller's ABN (source: https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices, seen via search 2026-11-25).

## Go-live path (in order)

1. Brief, claims and access collected (sections A to D); every connection tested with a real read (client-journey/cj-04-access-connections.md).
2. Backup and staging copy of the current site before anything is changed, with a tested restore (website-os-register-L09-operations-2026-10-24.md, L09-client-site-staging-and-backup).
3. Design direction approved (client-journey/cj-08-creative-direction.md; client-journey/cj-11-client-review-revisions.md).
4. Build on a branch under a locked Done contract; copy gates (claims, humanizer, Australian English, no emoji), accessibility, performance, structured data, sitemap, robots (website-factory-plan-and-schedule-2026-10-24.md, stages 5 to 7).
5. Content and products loaded; old-to-new URL redirect map built from the old sitemap and imported (Shopify: CSV import, limit 100,000 redirects on standard plans; source: https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect, seen 2026-11-25).
6. Test orders and refunds on the store (source: https://help.shopify.com/en/manual/payments/shopify-payments/testing-shopify-payments, seen 2026-11-25).
7. Independent review at the exact commit, release receipt, GitHub green on that commit, browser walk on phone and desktop, smoke check (website-factory-plan-and-schedule-2026-10-24.md, stage 8).
8. Client signs off on the exact version, then Phill gives the production yes (website-os-register-L10-governance-2026-10-24.md, L10-client-site-go-live-authority).
9. DNS change: record the existing MX, SPF, DKIM and verification TXT records first, change only the website records, then confirm email still works (website-os-journey-J1-customer-buys-new-website-2026-10-24.md, failure path). Shopify values: A `@` 23.227.38.65, CNAME `www` shops.myshopify.com (source: https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains/connect-domain-manual, seen 2026-11-25). Connect, do not transfer, the domain for launch.
10. After launch: smoke check, sitemap submitted to Search Console and Bing, uptime probe, rollback drill (website-factory-plan-and-schedule-2026-10-24.md, stage 9; website-os-register-L09-operations-2026-10-24.md).
11. Handover pack: who owns what, logins by role, how to leave, and removal of our access at close (website-os-register-L08-client-management-2026-10-24.md, L08-handover-pack).

## Open house decisions that affect every rebuild

- Hosting: client sites host on Vercel for now (Phill, 16/11/2026, UNI-3433, recorded in website-os-register-L09-operations-2026-10-24.md). That template is a brochure site; an online store with checkout needs a commerce platform (for example Shopify). Platform per client is a decision to record on the client page.
- Go-live authority, login custody, site ownership and exit terms, and who may roll back are open (website-os-register-L10-governance-2026-10-24.md).

Cross-refs: [[website-os-journey-J1-customer-buys-new-website-2026-10-24]] · [[website-factory-plan-and-schedule-2026-10-24]] · [[shopify-woocommerce-migration-go-live-au]] · [[shopify-developer-reference]] · [[bulcs-website-rebuild-requirements-2026-11-25]]
