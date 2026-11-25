---
type: wiki
updated: 2026-11-25
---

# Bulcs stock into Shopify: what bulcs.com.au offers and how to import the stock take

Phill asked (25/11/2026) how to get the stock from bulcs.com.au and load all of it, from the current stock take, into a Shopify store. Short answer: bulcs.com.au is Bulcs Holdings' own WooCommerce shop (the same Ivi Sims business as [[bulcs-holdings]]). It publishes product names, SKUs and an "in stock" status, but no stock quantities, no supplier feed and no open API. The quantities have to come from Bulcs: either their stock-take spreadsheet or a WooCommerce product CSV export. Once we have that file, a Shopify product CSV plus an inventory CSV loads it in one pass; a small custom app keeps it in sync afterwards. Shopify details: [[shopify-developer-reference]].

## What the site is (observed 25/11/2026)

| Fact | Evidence | Source |
|---|---|---|
| Site title "Moisture Testing & Restoration Equipment Australia, BULCS" | Homepage HTML title | https://bulcs.com.au/ (seen 2026-11-25) |
| Built on WordPress + WooCommerce (WooCommerce markup throughout the homepage; not Shopify, `/products.json` returns 404) | curl probe | https://bulcs.com.au/ , https://bulcs.com.au/products.json (seen 2026-11-25) |
| Operator is BULCS Holdings, "established in 2012" | About page text | https://bulcs.com.au/about-us/ (seen 2026-11-25) |
| Address 23 Corporate Boulevard, Bayswater VIC 3153; phone 1300 654 684; sales email at bulcsholdings.com.au | Contact page | https://bulcs.com.au/contact-us/ (seen 2026-11-25) |
| No ABN or legal entity name on the contact page | Contact page | https://bulcs.com.au/contact-us/ (seen 2026-11-25) |
| 341 product URLs in the product sitemap; the shop page shows "1–12 of 332 results" over 28 pages | Sitemap count; shop page | https://bulcs.com.au/product-sitemap.xml , https://bulcs.com.au/shops/ (seen 2026-11-25) |
| Product pages show a SKU (example "E5 PRO") and a Stock field with a status only ("In Stock Only"), no quantity | Product page | https://bulcs.com.au/product/e5-pro/ (seen 2026-11-25) |
| Some products show "Call for Price" instead of a price; no trade or wholesale price wording seen | Product and shop pages | https://bulcs.com.au/product/e5-pro/ , https://bulcs.com.au/shops/ (seen 2026-11-25) |
| `/my-account/` is an ordinary customer login and registration page; no trade or wholesale account wording | Page read | https://bulcs.com.au/my-account/ (seen 2026-11-25) |
| The WordPress and WooCommerce REST APIs (`/wp-json/`, `/wp-json/wc/store/v1/products`, `/wp-json/wc/v3/products`) return 401 "The REST API has been restricted to authenticated users" | curl probe | https://bulcs.com.au/wp-json/wc/store/v1/products (seen 2026-11-25) |
| No public product feed (`/?feed=product` returns 403, `/product/feed/` 404) | curl probe | https://bulcs.com.au/?feed=product (seen 2026-11-25) |
| robots.txt allows AI crawlers and blocks only `/wp-admin/` | robots.txt | https://bulcs.com.au/robots.txt (seen 2026-11-25) |

Nothing was signed into and no form was submitted.

## Conclusion: no public supplier stock feed

There is no supplier feed, API, CSV download or wholesale portal open to the public. Stock quantities are not published at all; only an in-stock status is. Scraping the 341 product pages would give names, SKUs, images, descriptions and prices where shown, but not the stock-take counts, and would copy content Bulcs owns.

## Blocker (exact)

The stock-take quantities exist only inside Bulcs' own systems. To import them we need one of these from Ivi Sims or her team, with her written OK to use the data:

1. **Preferred: the current stock-take spreadsheet**, with at least SKU, product name and quantity on hand (cost, sell price, barcode and location if they have them).
2. **Or a WooCommerce product CSV export** from their shop admin (WooCommerce > Products > Export). The built-in exporter includes a "Stock" quantity column and an "In stock?" column (source: https://woocommerce.com/document/product-csv-importer-exporter/, seen 2026-11-25).
3. **Or a read-only WooCommerce REST API key** issued by Bulcs, if they want an ongoing automatic sync. This is a credential and must be stored in our secrets store, never in a file or chat.

Also UNVERIFIED and needed before building: which Shopify store this goes into (a new Bulcs store, one of the five Bulcs division sites, or a Unite-Group store reselling Bulcs stock), and whether Bulcs is a supplier to us or a client we are building for. The commercial status in [[bulcs-holdings]] is still "prospect/proposal unproven". CCW-CRM is hands-off and is not part of this.

## How the import would work (once the file arrives)

**One-off load (no code, fastest):**

1. Clean the spreadsheet: one row per SKU, Australian dollars, quantities as whole numbers, SKUs unique.
2. Map it to Shopify's product CSV template (Handle, Title, Variant SKU, Variant Price, etc.) and import via Shopify admin > Products > Import. See [[shopify-developer-reference]] for the template and limits.
3. Load quantities with Shopify's inventory CSV (admin > Products > Inventory > Import). It matches rows on Handle, Location and Option 1 Value, not on SKU, so build a SKU-to-Handle lookup from the product export first and put the stock-take count in "On hand (new)" (source: https://help.shopify.com/en/manual/products/inventory/setup/inventory-csv, seen 2026-11-25). A single-location store can instead use the product CSV's "Inventory quantity" column in step 2.
4. Spot-check 20 SKUs against the source sheet; record counts in, counts out and any rejected rows.

**Ongoing sync (if stock changes often):** a small custom Shopify app reads the Bulcs file or WooCommerce API on a schedule and writes products with `productSet` and absolute quantities with the inventory quantity mutation documented in [[shopify-developer-reference]]. If Bulcs or the target store runs Zoho Inventory, its native Shopify integration is the alternative; see [[zoho-developer-reference]].

"Call for Price" items need a decision: hide them, list them without a price, or set prices from Bulcs' price list.

## Next step

Ask Ivi Sims (Bulcs) for the current stock-take spreadsheet or a WooCommerce product export, plus written permission to load it into the named Shopify store. Sending that request needs Phill's yes. When the file arrives, the one-off load above is about a day of work including checks (estimate, UNVERIFIED).

## Sources

- https://bulcs.com.au/ (seen 2026-11-25)
- https://bulcs.com.au/about-us/ (seen 2026-11-25)
- https://bulcs.com.au/contact-us/ (seen 2026-11-25)
- https://bulcs.com.au/shops/ (seen 2026-11-25)
- https://bulcs.com.au/product/e5-pro/ (seen 2026-11-25)
- https://bulcs.com.au/my-account/ (seen 2026-11-25)
- https://bulcs.com.au/product-sitemap.xml (seen 2026-11-25)
- https://bulcs.com.au/robots.txt (seen 2026-11-25)
- https://bulcs.com.au/wp-json/wc/store/v1/products (401, seen 2026-11-25)
- https://woocommerce.com/document/product-csv-importer-exporter/ (seen 2026-11-25)

Cross-refs: [[bulcs-holdings]] · [[shopify-developer-reference]] · [[zoho-developer-reference]]
