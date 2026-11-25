---
type: wiki
updated: 2026-11-25
---

# Moving a WooCommerce store to Shopify and going live (Australia)

Summary: Shopify's own guide has you build the new store first (products, then customers, then orders), set up shipping, tax, payments and policies, run test orders, connect your existing domain, redirect the old web addresses, and only then remove the storefront password. Shopify's free Store Migration app brings across WooCommerce products and customers from CSV files, but not orders, passwords, blog posts, coupons or reviews. The owner must personally supply identity, business and bank details for Shopify Payments, control the domain registrar, and approve any outside helper's access. Trade pricing for "Call for Price" items has no official one-click answer outside Shopify's B2B features, which are on Basic, Grow, Advanced and Plus, not Plus only. All findings below were read on 2026-11-25. Shopify help pages change often, so re-check before acting.

## 1. Shopify's migration guide and the Store Migration app

Official checklist (11 steps):
1. Import content: products first, then customers, then historical orders (source: https://help.shopify.com/en/manual/migrating-to-shopify, seen 2026-11-25).
2. Check products: prices, weights, inventory, variants; publish hidden items; build collections.
3. Choose and customise a theme.
4. Shipping: store address, zones, rates, package sizes, fulfilment method.
5. Taxes.
6. Payments and checkout, including policies and customer information settings.
7. Test orders: success, failure, refund, cancel, fulfil, archive; check notification emails.
8. Add staff with suitable permissions.
9. Domain: buy or connect, and set up URL redirects for old pages.
10. Point of Sale (only if there is a shop front).
11. Optional SEO: redirects, meta descriptions, submit the sitemap.
(source: https://help.shopify.com/en/manual/migrating-to-shopify, seen 2026-11-25)

Store Migration app (Shopify-built, free):
- Imports WooCommerce products and customers from CSV exports. Products arrive as drafts and must be made available to sales channels (source: https://help.shopify.com/en/manual/migrating-to-shopify/migrating-from-woocommerce, seen 2026-11-25).
- Products can have at most 3 options. A product with 4 or more variation attributes imports without variants (same source).
- Customer CSV has no field mapping; the file must match Shopify headings. WooCommerce's built-in export lacks full address detail, so a plugin may be needed (same source).
- Does not import, per the guide: orders (use a third-party app such as LitExtension, Matrixify or Ablestar), customer passwords (customers sign in with email and a one-time code, or are invited to set a new password), blog posts and pages (add manually or via Matrixify), coupons (recreate as discounts), reviews (Judge.me or Ablestar) (same source). Redirects are not named on that page as imported; plan to build them yourself and import them as a CSV (see section 4).
- The app listing says it imports product and customer data from WooCommerce and other platforms and does not mention orders, passwords, blogs or reviews; its user reviews say some product photos did not come across, so back up images separately (source: https://apps.shopify.com/store-migration, seen 2026-11-25). The review claim is third-party opinion shown on the listing.
- Imported orders trigger new-order emails to staff; turn those notifications off before importing orders (source: https://help.shopify.com/en/manual/migrating-to-shopify/import-store, seen 2026-11-25).

## 2. What the owner must provide or do

Store ownership and access:
- Shopify generates a 4-digit collaborator request code in the Security section of the Users page. The owner gives it to the agency, who submits a request from a Partner account; the owner or an Administrator approves it. A new code can be generated at any time and old codes stop working (source: https://help.shopify.com/en/manual/your-account/users/security/collaborator-accounts, seen 2026-11-25).
- Collaborators cannot become owners or Administrators, cover one store each, do not count toward the user limit, and lose access after 90 days without login (same source).
- Account ownership transfer: UNVERIFIED, no official page was found in this research. Recommend the owner creates the store under their own login (see Unknowns).

Domain registrar: owner needs login access to the registrar (and its login email) to change DNS records or unlock and authorise a transfer (source: https://help.shopify.com/en/manual/domains/add-a-domain/transferring-domains, seen 2026-11-25).

Shopify Payments (Australia). Owner must supply, in their own name:
- Account representative: full legal name as on ID, date of birth, email, phone, Australian residential address, job title (not for individuals) and equity percentage if applicable.
- Business: registered business name, ABN, ACN (companies), business phone, registered address. A business verification document (ABN confirmation, ABR extract or ASIC record) may be requested.
- Other beneficial owners and directors (companies), or other partners (partnerships): names, dates of birth, home addresses.
- If automatic checks fail: government photo ID and proof of address.
- Bank: Australian AUD account eligible for BECS; 6-digit BSB, usually 6 to 8 digit account number; account name should match the business or representative, otherwise a bank statement under 6 months old may be needed.
- The account holder must be 18 or over, and the business must not be in a prohibited category.
(sources: https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/australia/requirements and https://help.shopify.com/en/manual/payments/shopify-payments/eligibility, seen 2026-11-25; bank rules via https://help.shopify.com/en/manual/payments/shopify-payments/onboarding/bank-account-requirements, seen only as a search result, UNVERIFIED detail)

GST and tax:
- Australia is a supported region for Shopify's Basic Tax, which needs a tax registration number entered in Settings > Taxes and duties; Shopify does not say that number is the ABN, so confirm with the accountant. The owner remains responsible for rates and filings (source: https://help.shopify.com/en/manual/taxes/registration.md, seen 2026-11-25).
- Tax-inclusive pricing is a store setting under Settings > Taxes and duties; Shopify says it cannot show tax-exempt prices for certain customers (source: https://help.shopify.com/en/manual/taxes/include-exclude-taxes.md, seen 2026-11-25).
- Shopify says an Australian store pays GST on its own Shopify subscription unless GST-registered with an ABN added under billing; this came from a search summary of Shopify help, not read in full (UNVERIFIED).

Shipping: set in Shipping and delivery; supports flat, free-over-value and carrier-calculated rates, and profiles for oversized items. Owner supplies origin address, package sizes and weights, and their rate policy (source: https://help.shopify.com/en/manual/shipping/setting-up-and-managing-your-shipping, seen 2026-11-25). Australia Post support: not covered on that page (UNVERIFIED).

Policies: Settings > Policies holds return and refund, privacy, terms, shipping, contact and legal notice. Shopify offers automated templates; the owner must review and approve the wording. Published policies appear in the checkout footer (source: https://help.shopify.com/en/manual/checkout-settings/refund-privacy-tos, seen 2026-11-25).

## 3. Connecting a third-party domain

Values Shopify documents (source: https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains/connect-domain-manual, seen 2026-11-25):
- A record, host `@`: 23.227.38.65. Delete other A records.
- AAAA record: 2620:0127:f00f:5:: (expanded form 2620:0127:f00f:0005:0000:0000:0000:0000 if the host rejects the short form). Delete other AAAA records.
- CNAME, host `www`: shops.myshopify.com. (trailing period).
- Enter only the root domain (no www) when connecting in Shopify.
- Propagation: that page says up to 48 hours; the connecting overview says usually within 2 hours, up to 2 days (https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains, seen 2026-11-25).

Email: the manual page lists no MX values and says wrong custom nameservers can break email. Leaving existing MX records untouched is therefore consistent with the page, but the page does not state that rule outright. Shopify says its transfer does not copy custom DNS records, including MX, so save them first (source: https://help.shopify.com/en/manual/domains/add-a-domain/transferring-domains, seen 2026-11-25).

SSL: the TLS certificate is provisioned for all connections once the domain connects (same manual page); no steps given.

Connect versus transfer: connecting keeps the domain and billing at the current registrar and only changes DNS. A transfer needs the domain unlocked and an authorisation code, a wait of 60 days since registration or contact change, includes a 1-year renewal, and can take up to 20 days; connect the domain first to avoid downtime. Recommendation: connect, do not transfer, for launch (source: transferring-domains page above).

## 4. URL redirects

- Online Store > Navigation (Menus) > URL redirects > Import accepts a CSV; Shopify provides a sample template; redirects can also be exported. They work immediately, but only on URLs that return a 404 (source: https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect, seen 2026-11-25).
- Limit: 100,000 redirects on standard plans, 20,000,000 on Plus. Some paths cannot be redirected (for example /apps, /cart, /orders, fixed paths such as /products). Query strings may misbehave; .html cannot redirect to the same path without .html (same source).
- Shopify says old page URLs often differ from the previous platform and will break, so redirects should be in place before the domain goes live (https://help.shopify.com/en/manual/migrating-to-shopify, seen 2026-11-25).
- Why map: old WooCommerce paths such as /product/x/ will return 404 on Shopify, losing search ranking and bookmarks. The pattern /products/x on Shopify is implied by the fixed /products path in the redirect page; the exact WooCommerce permalink structure is the owner's site and must be read from its sitemap export.

## 5. Launch checklist

Shopify's setup guide lists: remove password protection, place a test order, set up analytics, submit a sitemap, check search engine visibility (source: https://help.shopify.com/en/manual/intro-to-shopify/initial-setup/launching-your-store, seen 2026-11-25).
- Remove password: Online Store > click Private > Public > Launch store/Update (source: https://help.shopify.com/en/manual/online-store/themes/password-page, seen 2026-11-25).
- Test orders: Shopify Payments test mode (needs a paid plan and completed setup) or the Test payment gateway if not using Shopify Payments. Test card 4242 4242 4242 4242 succeeds; 4000 0000 0000 0002 declines. Do not fulfil test orders and turn test mode off before going live (source: https://help.shopify.com/en/manual/payments/shopify-payments/testing-shopify-payments, seen 2026-11-25). The name "Bogus Gateway" was not on this page; the official page calls it the Test payment gateway (UNVERIFIED that this is the same tool).

## 6. Trade accounts and "Call for Price"

- Shopify B2B is available on Basic, Grow, Advanced and Plus, not Starter or Retail; features vary by plan. B2B buyers are set up as companies, with per-company pricing, products, payment and shipping methods (source: https://help.shopify.com/en/manual/b2b/requirements-and-considerations, seen 2026-11-25). The per-plan feature table was not read (UNVERIFIED which features are Plus-only).
- Shopify Forms (Shopify-built, free) can collect wholesale leads and business information; it does not mention hiding prices or quotes (source: https://apps.shopify.com/shopify-forms, seen 2026-11-25).
- No official Shopify page describing a native "Call for Price" or hide-price feature was found. Options are third-party apps or theme edits (not official; UNVERIFIED).

## 7. Australian legal basics

- Privacy: the Privacy Act applies to businesses over $3 million annual turnover and to some smaller ones (health providers, personal-information traders, Commonwealth contractors); APP 1 requires a clear, current privacy policy, published on the website. A small business may opt in (source: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business, seen via search 2026-11-25; page not read in full). Publishing a privacy policy is sensible regardless, because the site has customer accounts.
- ACL consumer guarantees: automatic rights that cannot be excluded; a "no refunds" sign does not remove them; policy wording must not mislead customers. They cover business purchases under $100,000 in some cases (source: https://www.accc.gov.au/consumers/buying-products-and-services/consumer-guarantees, seen 2026-11-25). Whether the owner's B2B sales are covered depends on the purchase, so get legal advice (UNVERIFIED).
- Spam Act: marketing email needs consent (express or reasonably inferred), a working unsubscribe, honouring requests within 5 working days, and records of who agreed, when and how (source: https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages, seen via search 2026-11-25).
- Tax invoices: a GST-registered seller must give a tax invoice on request for taxable sales over $82.50; it must show the seller's identity and ABN, date, item description and the GST amount; sales of $1,000 or more also need the buyer's identity or ABN (source: https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices, seen via search 2026-11-25). Displaying the ABN in the site footer is common practice but no source was found requiring it (UNVERIFIED).

## Unknowns (UNVERIFIED)

- Official process to hand store ownership from an agency or partner to the owner (not found).
- Whether the Store Migration app can import via account connection for WooCommerce, or only CSV (the guide says CSV).
- Whether Basic Tax's "tax registration number" is the ABN.
- Shopify Payments bank-account page was seen only as a search result.
- Per-plan B2B feature split and any native hide-price option.
- Whether "Bogus Gateway" equals Shopify's current Test payment gateway.
- Australia Post rates and shipping zones detail.
- Whether a privacy-policy duty applies to this business (turnover not known) and current Privacy Act amendments (OAIC pages returned 403 on direct fetch).
- Spam Act, ATO and OAIC points came from search summaries of official pages, not full page reads.
- Number of redirects needed: depends on the real WooCommerce URL list.

## Sources

- https://help.shopify.com/en/manual/migrating-to-shopify
- https://help.shopify.com/en/manual/migrating-to-shopify/import-store
- https://help.shopify.com/en/manual/migrating-to-shopify/migrating-from-woocommerce
- https://apps.shopify.com/store-migration
- https://apps.shopify.com/shopify-forms
- https://help.shopify.com/en/manual/your-account/users/security/collaborator-accounts
- https://help.shopify.com/en/manual/payments/shopify-payments/eligibility
- https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/australia/requirements
- https://help.shopify.com/en/manual/payments/shopify-payments/testing-shopify-payments
- https://help.shopify.com/en/manual/taxes/registration.md
- https://help.shopify.com/en/manual/taxes/include-exclude-taxes.md
- https://help.shopify.com/en/manual/shipping/setting-up-and-managing-your-shipping
- https://help.shopify.com/en/manual/checkout-settings/refund-privacy-tos
- https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains
- https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains/connect-domain-manual
- https://help.shopify.com/en/manual/domains/add-a-domain/transferring-domains
- https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect
- https://help.shopify.com/en/manual/intro-to-shopify/initial-setup/launching-your-store
- https://help.shopify.com/en/manual/online-store/themes/password-page
- https://help.shopify.com/en/manual/b2b/requirements-and-considerations
- https://www.accc.gov.au/consumers/buying-products-and-services/consumer-guarantees
- https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business
- https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages
- https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices

Spot-checked by the lead session on 2026-11-25 through a separate fetch: DNS values, the 100,000 / 20,000,000 redirect limits and CSV import, and the WooCommerce import exclusions (orders, passwords, blog posts and pages, reviews).

Cross-refs: [[shopify-developer-reference]] · [[client-website-rebuild-intake-checklist]] · [[bulcs-website-rebuild-requirements-2026-11-25]]
