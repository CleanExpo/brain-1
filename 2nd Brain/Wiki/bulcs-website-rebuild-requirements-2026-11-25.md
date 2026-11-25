---
type: wiki
updated: 2026-11-25
---

# Bulcs website rebuild: what we need from Ivi and how it goes live

Prepared 25/11/2026, before any request is sent to Ivi Sims ([[bulcs-holdings]]). It combines what we could see from the outside today, the house intake list ([[client-website-rebuild-intake-checklist]]) and the Shopify migration guide ([[shopify-woocommerce-migration-go-live-au]]). Stock import detail: [[bulcs-stock-import-to-shopify-2026-11-25]]. Sending anything to Ivi needs Phill's yes.

## What Bulcs runs today (observed 25/11/2026)

| Site | What it is | Evidence |
|---|---|---|
| bulcs.com.au | Main shop. WordPress + WooCommerce, Astra theme with Elementor, LiteSpeed server. 341 product URLs, 15 product-category and 14 brand sitemap entries, 17 blog posts. Plugins seen in the page source: woocommerce, elementor, astra-addon, contact-form-7, elex-australia-post-shipping, google-site-kit, duracelltomi-google-tag-manager (container GTM-WD2C34GJ), widget-google-reviews, testimonial-slider-and-showcase, ajax-search-for-woocommerce, woocommerce-ajax-filters, quadmenu | Page source and sitemaps at https://bulcs.com.au/ (seen 2026-11-25) |
| bulcs.com.au DNS and email | Nameservers ns1 to ns4.discoverwebhosting.net.au (Discover Web Hosting); website on 202.37.74.154; email on Microsoft 365 (MX bulcs-com-au.mail.protection.outlook.com); SPF includes relay.hosting-cloud.net and spf.protection.outlook.com | `dig` (seen 2026-11-25) |
| bulcs.com.au registration | Registrar Web Address Registration Pty Ltd; registrant BULCS HOLDINGS PTY LTD | whois.auda.org.au (seen 2026-11-25) |
| moisturemeterexperts.com.au | **Already a Shopify store**: points at Shopify's IP 23.227.38.65, 179 products (181 variants, 178 with SKUs) in its public product feed, theme "Dev Jun 24, 2022 promotion popup" based on Debut 1.0.1. DNS at GoDaddy (domaincontrol.com); email Microsoft 365 behind an mtaroutes.com filter; registrant BULCS HOLDINGS PTY LTD | https://moisturemeterexperts.com.au/products.json, `dig`, whois (seen 2026-11-25) |
| bulcsholdings.com.au | Same host as bulcs.com.au (202.37.74.154, Discover Web Hosting DNS); email Microsoft 365 behind mtaroutes.com; SPF also includes au.zcsend.net | `dig` (seen 2026-11-25) |
| bulcsholdings.com | Separate host (Digital Pacific DNS, Apache, 116.90.51.251); email Microsoft 365 | `dig` (seen 2026-11-25) |
| aeroair.com.au | Registered to BULCS HOLDINGS PTY LTD but has no DNS records, so no website or email is live | whois and `dig` (seen 2026-11-25) |
| iaqventilation.com.au, airpurifier.net.au | Not registered ("Domain not found"). The division list in [[bulcs-holdings]] names these sites, so either the names are wrong or the domains have lapsed | whois.auda.org.au (seen 2026-11-25) |

Inference, not confirmed with Bulcs: the Debut base theme is a pre-Online Store 2.0 theme, so the Moisture Meter Experts store would need a new theme as part of any rebuild.

## Decision update — 25/11/2026 (Phill)

Phill: "Ivi want to build a new Shopify account for BEWG and Bulcs." So the platform is Shopify, on a new account, covering two brands: Bulcs and BEWG.

What BEWG is remains UNVERIFIED: the only wiki mention is the pilot table in [[search-intelligence/unite-living-website-pricing-2026-10]], which lists "BEWG (Ivi Sims) | Friend, pro bono" with "What BEWG is" as the blocking item. No BEWG domain was found (bewg.com.au not registered; bewg.au and bewg.com resolve to unrelated parked or third-party hosts, owner not checked) and a web search found nothing (25/11/2026). The same table records this work as pro bono, which conflicts with the SOW and deposit step below; Phill to confirm.

How Shopify handles two brands (official pages via search summaries, seen 2026-11-25; not every page read in full):
- One owner can hold several stores on one login and switch between them; two or more stores can be grouped into an Organization if the same person owns all of them, with one billing currency (source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores, seen 2026-11-25).
- Several domains can point at one store (source: https://help.shopify.com/en/manual/international/managing-international-domains, seen 2026-11-25), but a different look per domain on one store is not documented: UNVERIFIED, treat as not supported.
- Expansion stores (extra stores at no extra plan fee) are a Plus feature (source: https://www.shopify.com/au/pricing, seen 2026-11-25).
- No Shopify-built way to share products or stock between two stores was found; a third-party sync app would be needed: UNVERIFIED.
- Each store on Basic, Grow or Advanced pays its own plan (inferred from the pricing page, UNVERIFIED). AU prices per month, monthly or yearly billing: Basic A$56 or A$42, Grow A$149 or A$114, Advanced A$575 or A$431, Plus from A$3,700 (source: https://www.shopify.com/au/pricing, seen 2026-11-25).
- Agency route: the owner creates the account under their own email and approves us as a collaborator; or a Shopify Partner builds a development store and transfers it, after which the client picks a plan; the transfer cannot be undone (source: https://help.shopify.com/en/partners/manage-clients-stores/development-stores/hand-off-development-stores, seen 2026-11-25). Whether Unite-Group holds a Shopify Partner account: UNVERIFIED.

Confirmed 25/11/2026 (Phill): BEWG is a separate company from Bulcs. That settles it: two Shopify stores, one per company. Each store sets up its own Shopify Payments with that company's ABN, directors and bank account, and its own GST settings (source: https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/australia/requirements, seen 2026-11-25). Grouping both stores in one Organization requires the same person to own both stores (source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores, seen 2026-11-25); if BEWG has different owners or directors, keep it as a fully separate account. Still needed from Ivi: BEWG's legal name, ABN, domain and who owns it.

Moisture Meter Experts (lead session recommendation): keep it running as its own store and bring it into the Bulcs owner's Organization, then rebuild its theme after the two new stores are live. That avoids moving a working store during the build.

Recommended setup (lead session, 25/11/2026):
1. Ivi creates the Shopify account herself, under a Bulcs email she controls, so she owns it and can complete Shopify Payments in her own name.
2. Two stores, Bulcs and BEWG (separate companies, confirmed 25/11/2026), each with its own domain, theme, brand, payments and GST settings; grouped in one Organization only if one person owns both.
3. She approves our collaborator request on each store.
4. Decide with Ivi whether Moisture Meter Experts (already on Shopify) joins the Organization or is rebuilt into the Bulcs store.

## Recommendation to Phill (decision needed)

Rebuild bulcs.com.au on Shopify, under a Shopify account Ivi owns, and bring Moisture Meter Experts onto the same design system. Reasons: Bulcs already pays for and runs one Shopify store; the stock import Phill asked about lands in Shopify; and the house Vercel template is a brochure site with no checkout ([[client-website-rebuild-intake-checklist]], open decisions). Also decide: one combined store or separate stores per brand, which Shopify plan, and whether trade pricing ("Call for Price") uses Shopify B2B (available on Basic, Grow, Advanced and Plus; source: https://help.shopify.com/en/manual/b2b/requirements-and-considerations, seen 2026-11-25).

Commercial status is still "prospect/proposal unproven" ([[bulcs-holdings]]): no signed SOW or deposit has been seen. The house order is SOW and deposit before build work (website-factory-plan-and-schedule-2026-10-24.md, stage 3).

## What we need from Ivi (the request list)

**1. Decisions and brief**
- BEWG (a separate company): its legal name, ABN, directors, domain, and whether Ivi owns it.
- Roughly what share of sales are paid online at checkout versus quotes or invoices.
- Which sites are in scope: bulcs.com.au only, or also Moisture Meter Experts, bulcsholdings.com.au and bulcsholdings.com.
- The correct domains for IAQ Ventilation and Air Purifier, and whether AeroAir should go live.
- Goals, best-selling products, target customers (contractors, consultants, hygienists), pages to keep or drop.
- One named approver for design and launch.
- Legal entity details for the footer and invoices: BULCS HOLDINGS PTY LTD ABN (not shown on the current contact page).

**2. Products and stock**
- WooCommerce product export (WooCommerce > Products > Export, all columns) plus the current stock-take spreadsheet (SKU, name, quantity, cost, sell price).
- How "Call for Price" items should work: hidden price with a quote form, trade login, or published prices.
- Customer list export, if existing customers should move (they will set a new password on the new store; source: https://help.shopify.com/en/manual/migrating-to-shopify/migrating-from-woocommerce, seen 2026-11-25).
- Whether order history is needed (not importable by CSV; same source).
- Shipping rules: dispatch address (Bayswater VIC), Australia Post or other carriers, rates, oversized items.

**3. Brand and content**
- Logo files (vector if held) for BULCS and each division, brand colours and fonts.
- Product and team photos and videos they own, with confirmation of ownership.
- Testimonials and Google reviews they are happy to republish.
- Certifications and credentials to be claimed (IAQA, IICRC and others listed in [[bulcs-holdings]]), with proof for each.
- Blog posts, technical tips and training content to keep.
- A Google Drive or Dropbox folder for the files.

**4. Access (by invite only; never send passwords)**
- Domain: confirm the Web Address Registration account login sits with Bulcs. At launch we send the exact DNS records and Bulcs (or Discover Web Hosting) adds them.
- DNS host: Discover Web Hosting for bulcs.com.au, GoDaddy for moisturemeterexperts.com.au.
- Email: confirm Microsoft 365 is the mail system and who manages it, so mail records stay untouched.
- WordPress: an application password or an Editor user on bulcs.com.au, for the content export and backup.
- Shopify (Moisture Meter Experts): approve our collaborator request using the 4-digit code from Settings > Users > Security (source: https://help.shopify.com/en/manual/your-account/users/security/collaborator-accounts, seen 2026-11-25).
- Google Tag Manager (GTM-WD2C34GJ), Google Analytics, Search Console and Site Kit: add our account as a user.
- Google Business Profile for the Bayswater premises, Bing Webmaster Tools, LinkedIn, Facebook, Instagram and YouTube: admin or partner access.

**5. Things only Ivi can do**
- Shopify Payments setup in Bulcs' name: director identity, ABN/ACN, beneficial owners and the business bank account (source: https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/australia/requirements, seen 2026-11-25).
- GST settings confirmed with Bulcs' accountant.
- Approve refund, returns, shipping, privacy and terms wording.
- Sign the SOW and pay the deposit; approve the design; sign off the final build.

## How it goes live (Bulcs-specific)

1. Full backup of bulcs.com.au (files and database) and a WooCommerce product, customer and blog export before anything changes.
2. Build the Shopify store on its temporary myshopify address with the storefront password on.
3. Import products with the Store Migration app or CSV (products arrive as drafts), then load stock-take quantities with the inventory CSV ([[bulcs-stock-import-to-shopify-2026-11-25]]).
4. Copy blog posts, technical tips and pages; rebuild forms (Contact Form 7 replacement) and the Australia Post shipping rates.
5. Build the redirect map from the old sitemaps: each `/product/<slug>/` to `/products/<slug>`, plus category, brand and blog addresses. Import it as a CSV before launch.
6. Test orders, refunds and emails; phone and desktop check; independent review; Ivi signs off; Phill gives the production yes.
7. DNS cutover at Discover Web Hosting: first record the Microsoft 365 MX, SPF and all TXT verification records, then change only the website records (A `@` 23.227.38.65, CNAME `www` shops.myshopify.com; source: https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains/connect-domain-manual, seen 2026-11-25). Confirm email still flows.
8. Remove the storefront password, submit the new sitemap in Search Console and Bing, check for 404s over the following weeks, keep the old host until the new site is proven.
9. Handover pack and removal of our access when the engagement ends.

## Unknowns (UNVERIFIED)

- Whether Bulcs wants Shopify at all, and whether this is a paid engagement (no SOW seen).
- Turnover (decides whether the Privacy Act binds them; a privacy policy is recommended anyway because the site has customer accounts).
- Who manages the Discover Web Hosting and Microsoft 365 accounts.
- Whether the bulcs.com.au WordPress install has customer accounts with order history that matters.
- Correct domains for IAQ Ventilation and Air Purifier.
- Shopify plan currently used by Moisture Meter Experts.

## Draft request to Ivi (not sent; needs Phill's yes)

Subject: What we need to build the BULCS and BEWG Shopify stores

Hi Ivi,

To design and build your new BULCS and BEWG Shopify stores and bring them live without disrupting your email or orders, we need a few things from you. None of it needs a password: for each system you either send us a file or add us as a user.

1. A short call (20 minutes) to confirm which sites are in scope, what BEWG covers, how most customers buy (online checkout or quotes), and who approves.
2. When you create the new Shopify account for BULCS and BEWG, please use a company email you control, then approve the access request we send. We will walk you through it.
3. Your WooCommerce product export and your current stock-take spreadsheet.
4. Logo files, brand colours, and any photos or videos you own.
5. Your ABN and legal entity details for the website footer.
6. User access to Google Analytics, Search Console, Tag Manager and your social pages (we will send the steps).
7. Confirmation of who manages your domain (Web Address Registration) and your web host (Discover Web Hosting), so the switch keeps your Microsoft 365 email working.

We will send a shared folder link for the files.

Kind regards,
Phill

Cross-refs: [[bulcs-holdings]] · [[bulcs-stock-import-to-shopify-2026-11-25]] · [[client-website-rebuild-intake-checklist]] · [[shopify-woocommerce-migration-go-live-au]] · [[shopify-developer-reference]]
