---
title: RestoreAssist payments and mobile stack — Stripe Connect Express, Stripe SDKs, Capacitor/Apple, Xero (21/10/2026)
type: source
status: working-interpretation
project: restoreassist
retrieved: 2026-10-21
created: 2026-10-21
repo_snapshot: /Volumes/Mini Mini 2T Storage/worktrees/RestoreAssist/ra-8043b (read-only grep)
sources:
  - https://docs.stripe.com/connect/accounts
  - https://docs.stripe.com/connect/express-accounts
  - https://docs.stripe.com/connect/migrate-to-controller-properties
  - https://docs.stripe.com/connect/risk-management/best-practices
  - https://stripe.com/au/connect/pricing
  - https://docs.stripe.com/changelog/endive
  - https://raw.githubusercontent.com/stripe/stripe-node/master/CHANGELOG.md
  - https://github.com/stripe/stripe-js/releases
  - https://capacitorjs.com/docs/config
  - https://capacitorjs.com/docs/guides/deploying-updates
  - https://capacitorjs.com/docs/guides/storage
  - https://developer.apple.com/app-store/review/guidelines/
  - https://developer.xero.com/changelog
  - https://developer.xero.com/faq/granular-scopes
---

# RestoreAssist payments and mobile stack — 21/10/2026

Evidence classes: **READ_PRIMARY** = page fetched today and the quote taken from it (WebFetch pages are
passed through a summariser model, so quotes are near-verbatim; the stripe-node changelog, Xero changelog
and Capacitor type declarations were read raw). **SNIPPET_ONLY** = search-result text only.
**UNVERIFIED** = model memory or inference not checked against a source. **REPO** = file:line grep.

## Version table

| package | installed | latest (npm, 21/10/2026) | gap |
|---|---|---|---|
| stripe (node) | 22.6.2 (node_modules) | 23.0.0 (published 01/10/2026) | 1 major; pins API `2026-09-30.endive` |
| @stripe/stripe-js | 9.17.0 (node_modules) | 10.1.0 (13/10/2026) | 1 major |
| @capacitor/core / ios / android / cli | 8.5.3 | 8.5.3 (8.5.4 nightlies only) | none |
| expo (mobile/) | ~52.0.0 declared; not installed in worktree | 58.0.16 | 6 SDK majors |
| expo-sqlite (mobile/) | ~15.0.0 declared | 58.0.13 (now versioned with SDK) | 6 SDK majors |
| xero-node | not a dependency (raw fetch to api.xero.com) | 20.0.0 | n/a |

Evidence: npm view output (READ_PRIMARY); package.json:147-162, 210, 283; mobile/package.json:15,19 (REPO).
Pinned server API version today: `lib/stripe.ts:26` `STRIPE_API_VERSION = "2026-08-26.dahlia"` (REPO).

## 1. Stripe Connect Express — who carries losses (U-06)

**Answer: under Express, the platform (RestoreAssist) is liable to Stripe for disputes, fraud and
negative balances. Stripe can pass losses back to the firm only through the firm's connected-account
balance (future payouts, transfer reversals, bank debits). If the firm cannot pay, RestoreAssist pays.**

- "Fraud and dispute liability" row: Standard = "Connected account for direct charges, Platform for destination charges"; **Express = "Platform"**; Custom = "Platform". — docs.stripe.com/connect/accounts (READ_PRIMARY)
- "Because your platform is responsible for losses incurred by Express connected accounts, you must closely examine all accounts that sign up through your platform for potential fraud." — docs.stripe.com/connect/express-accounts (READ_PRIMARY)
- "Typically, the platform is responsible for handling disputes and refunds, which is similar to a Custom connected account. However, platforms can enable connected accounts to manage disputes and issue refunds directly through the Express Dashboard." — docs.stripe.com/connect/accounts (READ_PRIMARY)
- Express maps to `losses.payments: application`, `fees.payer: application` (`application_express` when created with `type=express`), `requirement_collection: stripe`, `stripe_dashboard.type: express`. — migrate-to-controller-properties (READ_PRIMARY)
- `application`: "Your platform is responsible for negative balances and manages credit and fraud risk on the connected account". `stripe`: "Stripe is liable when this account can't pay back negative balances resulting from payments. Your platform is still liable for a negative balance on your platform account." — same page (READ_PRIMARY)
- "We advise that new platforms have Stripe take responsibility for negative balances on connected accounts. Only consider taking responsibility as the platform if you're confident in your ability to manage merchant risk." — connect/risk-management/best-practices (READ_PRIMARY)
- Recovery tools: "If their balance can't cover the refund, you can reverse the transfer without issuing the refund, which results in a negative balance on the account." Australian connected accounts: "you can allow Stripe to cover negative balances by automatically debiting their external accounts." Setting: `settings.payouts.debit_negative_balances`. "By default, automatic debiting is set to false for connected accounts where the platform is responsible for collecting updated information ... (including Custom accounts)." — same page (READ_PRIMARY). Whether the default is `true` for Express (Stripe collects requirements) is implied, not stated (I, inference).

**Account types are now "legacy".** Both Express pages carry a "Deprecated feature" banner: "applies only to
platforms that already use legacy connected account types (Standard, Express or Custom accounts)", and
"Stripe recommends that you use controller properties instead of account types." New platforms are pointed
to Accounts v2. (READ_PRIMARY). Migration to controller properties "is optional" for existing integrations.

**Option worth putting to the founder (I, inference):** the controller-properties "unsupported configurations"
list does not forbid `stripe_dashboard.type=express` with `losses.payments=stripe`. That suggests an
Express-dashboard account where Stripe carries uncollectable losses. Before relying on it, check the platform
profile in the Stripe Dashboard and the fee model that comes with it. Not verified.

### Fees (Australia)

- Platform handles pricing: "A$2 per monthly active account" (active = "any month payouts are sent to its bank account or debit card") and "0.25% + A$0.25 per payout sent". Stripe handles pricing: "No fees for your platform." — stripe.com/au/connect/pricing (READ_PRIMARY, summarised)
- "There's an additional cost for using Express or Custom connected accounts." — connect/accounts (READ_PRIMARY)
- Direct charges on legacy Express "charges connected accounts directly at standard sticker rates rather than billing the platform. For pricing control, use destination charges instead." — connect/accounts footnote (READ_PRIMARY)
- Card processing rates and dispute fees for AU: not checked.

### Repo state (REPO)

- No Connect code found: grep of lib/, app/, components/ for `stripe.accounts`, `accountLinks.create`, `stripeAccount:`, `transfer_data`, `on_behalf_of`, `application_fee`, `controller` returned nothing relevant.
- `lib/invoices/online-payment.ts:4-6`: invoice checkout used RestoreAssist's own account and "stays off until payments route to the firm's own connected account". FD-22 is therefore still unbuilt, so the account configuration can still change without migrating any accounts.

## 2. Stripe SDKs — breaking changes since ours

stripe-node 23.0.0 (2026-09-30) — "This release changes the pinned API version to `2026-09-30.endive`." Breaking items (READ_PRIMARY, raw changelog):
- Removes `payment_method_types` from `Checkout.SessionCreateParams`, `PaymentIntentCreateParams/UpdateParams/ConfirmParams`, `SetupIntentCreateParams/UpdateParams`; use `allowed_payment_method_types`, `excluded_payment_method_types` or dynamic payment methods (also Endive API change, docs.stripe.com/changelog/endive).
- Drops Node 18 (Node 20 minimum). Repo: engines `"20.x || 22.x"`, `.nvmrc` 22.22.3 — fine (REPO package.json:5-6).
- `verifyHeader`/`verifyHeaderAsync` now default to `DEFAULT_TOLERANCE`; `constructEvent(..., 0)` now really skips tolerance. Repo calls `constructEvent(body, signature, webhookSecret)` with no tolerance — `app/api/webhooks/stripe/route.ts:116`. Likely unaffected (I).
- Removes `Stripe.constructEventWithoutVerification` and the `ErrorType` export; incomplete bodies now throw `StripeConnectionError`; `AccountRejectParams.reason` becomes an enum; `Charge...card.mandate` becomes expandable; billing_cycle_anchor type changes.
- Endive Connect breaking changes: specific fraud rejection reasons, platform vs Stripe rejection reasons, errors for eventually-due requirements (changelog/endive, READ_PRIMARY).

**Repo hits that break on v23 / Endive (REPO):** `payment_method_types: ["card"]` at
app/api/create-checkout-session/route.ts:313, app/api/checkout-lifetime/route.ts:87,
app/api/addons/checkout/route.ts:286 and :392, app/api/revenue/job-file-audit/checkout/route.ts:77.

@stripe/stripe-js 10.0.0 (01/10/2026): "Removed payment request button for Endive" and "Removed Elements
paymentMethodTypes from types for Endive". 10.1.0 (13/10) is additive (READ_PRIMARY, GitHub releases).
Repo grep for `paymentRequest|PaymentRequestButton|paymentMethodTypes` in app/components/lib: no hits (REPO).

## 3. Capacitor `server.url` and Apple

- Capacitor's own config docs for `server.url`: "Load an external URL in the Web View. This is intended for use with live-reload servers. **This is not intended for use in production.**" Same wording for `server.cleartext` and `server.allowNavigation`. — capacitorjs.com/docs/config (READ_PRIMARY), confirmed in installed `node_modules/@capacitor/cli/dist/declarations.d.ts:567-575` (8.5.3, REPO).
- RestoreAssist ships it: `capacitor.config.ts:22` `url: "https://restoreassist.app"`. The comment at lines 7-21 records an App Review black screen on build 1.0(2) (REPO).
- Apple 4.2: "Your app should include features, content, and UI that elevate it beyond a repackaged website. If your app is not particularly useful, unique, or 'app-like,' it doesn't belong on the App Store." 4.2.2: "apps shouldn't primarily be marketing materials, advertisements, web clippings, content aggregators, or a collection of links." 4.2.3(ii): if an app downloads resources on first launch, "disclose the size of the download and prompt users". — developer.apple.com/app-store/review/guidelines (READ_PRIMARY; only the first 100k of 114k characters read; no last-updated date shown)
- Apple 2.5.2: apps "may not ... download, install, or execute code which introduces or changes features or functionality of the app". (READ_PRIMARY). A remote-URL shell changes behaviour with every web deploy. Whether review treats that as a 2.5.2 breach is UNVERIFIED; 4.2 is the more direct risk.
- Live updates: Capacitor docs point to Ionic Appflow: "Apple and Google explicitly allow web content updates to apps, so this feature is app store compatible", valid "as long as those changes do not require binary updates" — capacitorjs.com/docs/guides/deploying-updates (READ_PRIMARY; this is a vendor claim, not Apple's text). Appflow's current status/pricing: not checked.
- Offline: capacitorjs.com/docs/guides/storage — "the OS will reclaim local storage from Web Views if a device is running low on space"; use the native Preferences API for small key/value data, and "The most widely supported option is SQLite" for larger data (READ_PRIMARY). Installed Capacitor also supports `resolveServiceWorkerRequests` (declarations.d.ts:263-269) and `limitsNavigationsToAppBoundDomains` (declarations.d.ts:384-396) (REPO).

**Recommended offline approach (I, inference from the above):** bundle a real app shell in `webDir` (not
`server.url`), keep field data (moisture readings, photos, job notes) in on-device SQLite with a sync queue,
use `@capacitor/network` (already a dependency, package.json:157) to drive sync, and call the live API
over HTTPS. That also gives App Review native features beyond a "repackaged website". The separate
Expo/SQLite `mobile/` app on SDK 52 is six majors behind; decide whether it or the Capacitor shell is the
offline client before investing in either.

## 4. Xero — changes affecting invoices and payments

Source: developer.xero.com/changelog, "Last updated: 15 October 2026" (READ_PRIMARY, raw HTML):
- **Broad scopes deprecation (6 Aug 2026):** "Existing apps have until 13 September 2027 to migrate. The accounting.transactions scope is replaced by accounting.invoices, accounting.payments, accounting.banktransactions, and accounting.manualjournals." Granular scopes FAQ: "the user must provide explicit consent for the granular scopes" (re-authorisation needed). Repo requests `accounting.transactions` — `lib/integrations/oauth-handler.ts:457` (REPO). A September 2027 webinar date of 27/09 appeared only in a search snippet (SNIPPET_ONLY); the changelog says 13/09/2027.
- **Invoices Email 429 (15 Oct 2026, target 14 Jan 2027):** `POST Invoices/{InvoiceID}/Email` will return 429 instead of 500 at the daily limit, "No Retry-After header". Repo grep of lib/integrations/xero for `/Email`: no hits (REPO).
- **Contact matching for allocations (8 Oct 2026):** credit note, prepayment and overpayment allocations must match the invoice's contact or they return a validation error. Repo grep for `Allocations`: no hits.
- **InvoiceNumber on Prepayments/Payments (16 Jul 2026):** for RECEIVE-PREPAYMENT, "InvoiceNumber should be treated as the source of truth ... rather than Reference", including PUT Payments responses. Repo reads `Payments/{id}` in `lib/integrations/xero/webhook-processor.ts:329` (REPO); check whether it relies on `Reference`.
- Additive: `UpdatedDateUTCString` on Payments/Invoices etc. (16 Jul); Invoices `allowBackorders` (10 Aug); Prepayments and Overpayments webhooks (Aug–Sep); `ULTRA` org class for AU (30 Jun). Developer Remote MCP (15 Oct, Core tier or above).
- Changelog states `accounting.journals.read` "is no longer granted by default ... you'll need the Advanced tier and certification" (4 Mar 2026).

## Recommended actions

1. **U-06 / FD-22:** take the decision with the founder before any Connect code ships. Plain Express = RestoreAssist carries uncollectable dispute and negative-balance losses. Ask Stripe (platform profile) whether a controller-properties configuration with an Express dashboard and `losses.payments=stripe` is offered for AU, and at what fee. Build on controller properties or Accounts v2, not `type: "express"` (legacy).
2. If platform-liable: turn on `debit_negative_balances` for AU accounts, use destination charges, delay payouts for new firms, enable Radar, and alert on dispute rate over 0.75%.
3. **Stripe v23 / Endive upgrade:** replace the five `payment_method_types: ["card"]` call sites first, then bump `stripe` to 23 and `STRIPE_API_VERSION` to `2026-09-30.endive` together; then stripe-js 10. Test webhook signature tolerance.
4. **Capacitor:** plan to move off `server.url` toward a bundled shell plus SQLite offline store; it is documented "not intended for use in production" and leaves the app open to a 4.2 rejection.
5. **Xero:** move from `accounting.transactions` to `accounting.invoices` + `accounting.payments` (plus any bank transaction scope still needed) with a reconnect flow before 13/09/2027. Check the webhook payment path against the InvoiceNumber change.
6. Decide the future of `mobile/` (Expo 52 → 58).

## Not checked

- Stripe AU card processing rates, dispute fee amount, and the price of the Express "additional cost" beyond the AU pricing page summary.
- Whether `debit_negative_balances` defaults to true on AU Express accounts (implied only).
- Whether AU platforms can actually choose `losses.payments=stripe` with an Express dashboard, and its fee model.
- Stripe Connect service agreement / platform terms on platform liability (legal text not read).
- Accounts v2 pages (docs.stripe.com/connect/accounts-v2) not read.
- Apple guidelines characters 100,000–114,428; Apple's guideline revision date; any App Review history beyond the repo comment.
- Ionic Appflow current availability and pricing; Capacitor live-updates page (404 at /docs/guides/live-updates).
- Expo SDK 52 support status and EAS/App Store policy for it.
- Xero full scope mapping page (JS-rendered, content not retrieved); Xero app tier pricing.
- Full repo audit: greps covered lib/, app/, components/ only; tests and scripts not reviewed.
