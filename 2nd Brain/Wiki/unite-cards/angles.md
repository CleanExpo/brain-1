# Unite living cards: marketing angles to test

- Updated: 23/10/2026
- Every baseline is "unknown, needs measuring". I did not find, and did not look for, analytics on /cards. Step one for every test is to record two weeks of the current numbers.
- Metric names used below:
  - **order-click rate** = clicks to /cards/order divided by /cards visits
  - **enquiry rate** = enquiries sent (`/api/leads` with `business_key: 'unite-cards'`) divided by /cards visits
- Each test changes one thing on /cards only. None of them needs payment.

---

### A1

- finding_id: UC-A1
- claim: Every competitor shows a price and Unite shows none. A clear one-off price with "no subscription" may lift enquiries, because the low end of the market is one-off NFC cards ($49.95 to $99.95 at Bunnings) and the done-for-you intro anchor is about $799.
- source_urls:
  - https://blinq.me/pricing (fetched 23/10/2026)
  - https://www.hihello.com/pricing (fetched 23/10/2026)
  - https://www.mobilocard.com/pricing (fetched 23/10/2026)
  - https://www.bunnings.com.au/tap-and-share-executive-contactless-sharing-smart-nfc-business-card-with-dynamic-qr-code_p0611003 (undated, search result)
  - https://harmonicove.gumroad.com/l/Animated-Video-Business-Cards (undated)
  - Unite code: `apps/web/src/app/cards/page.tsx` @ f967ab68 (no price)
- test: A/B on /cards. A = today. B = adds one line under the hero: "From $[price] one-off. No subscription." The price is Phill's call.
- metric: enquiry rate
- baseline: unknown, needs measuring
- check_on: 20/11/2026
- verdict: pending

### A2

- finding_id: UC-A2
- claim: A tradie headline will beat the general headline with Australian tradies, because no competitor speaks to trades and the "Restoration", "Forge" and "Blueprint" editions already look like trade work.
- source_urls:
  - https://printshop.paperlust.co/blog?p=1431 (2026 inferred; says there is no data on trades)
  - Unite code: `apps/web/src/app/cards/editions.ts` @ f967ab68
- test: A/B the H1. A = "A business card that opens like a film and ends on your logo." B = "The business card your customers remember. Built for tradies. Ends on your logo." Send the same tradie traffic to both, for example a small Meta ad set targeted to trades.
- metric: order-click rate
- baseline: unknown, needs measuring
- check_on: 20/11/2026
- verdict: pending

### A3

- finding_id: UC-A3
- claim: "We build it for you" sells better than the film itself, because every competitor is self-serve and a tradie has no time to set one up.
- source_urls:
  - https://blinq.me/pricing, https://www.hihello.com/pricing, https://v1ce.co/pages/pricing (all fetched 23/10/2026, all self-serve)
  - Unite code: `apps/web/src/app/cards/page.tsx` STEPS @ f967ab68
- test: A/B the sub-headline. A = today. B = "Send us your logo. We build your card and send you a proof. You do nothing else."
- metric: enquiry rate
- baseline: unknown, needs measuring
- check_on: 20/11/2026
- verdict: pending

### A4

- finding_id: UC-A4
- claim: Seeing a card that ends on a TRADIE's logo, not Unite's, will lift enquiries. Today every example ends on the Unite logo.
- source_urls:
  - Unite code: `apps/web/src/app/cards/page.tsx` ("Every example ends on the Unite Group logo") @ f967ab68
- test: Put one demo clip on /cards that ends on a made-up plumbing logo (labelled as a sample). A/B it against the signature reveal in the hero slot.
- metric: order-click rate
- baseline: unknown, needs measuring
- check_on: 27/11/2026
- verdict: pending

### A5

- finding_id: UC-A5
- claim: "Lands in Apple and Google Wallet" is now expected. Blinq and HiHello give it free. Stating it, once it ships, removes an objection.
- source_urls:
  - https://blinq.me/pricing (fetched 23/10/2026)
  - https://www.hihello.com/pricing (fetched 23/10/2026)
- test: Run this only after a wallet pass exists. Never advertise it first. A/B a "Saves to Apple and Google Wallet" badge under the hero buttons.
- metric: enquiry rate
- baseline: unknown, needs measuring
- check_on: set when the wallet pass ships
- verdict: pending

### A6

- finding_id: UC-A6
- claim: Crew or team pricing will pull bigger orders. Tapt prices in AUD by team size ($99/yr for 5 to 9 profiles), and Blinq and HiHello sell per user.
- source_urls:
  - https://help.tapt.io/en/articles/14130603-an-update-to-tapt-pricing-effective-1-may-2026 (23/03/2026)
  - https://blinq.me/pricing, https://www.hihello.com/pricing (fetched 23/10/2026)
- test: Add one line and a link on /cards: "Kitting out a crew? Cards for your whole team" that pre-fills the enquiry message with "team". Count the team enquiries.
- metric: share of enquiries that say "team", and the average number of cards asked for
- baseline: unknown, needs measuring
- check_on: 27/11/2026
- verdict: pending

### A7

- finding_id: UC-A7
- claim: Pairing the film card with a physical tap card meets tradies where they already buy (NFC cards at Bunnings and Officeworks).
- source_urls:
  - https://www.bunnings.com.au/tap-and-share-executive-contactless-sharing-smart-nfc-business-card-with-dynamic-qr-code_p0611003 (undated, search result)
  - https://www.officeworks.com.au/brands/tapt (not opened)
- test: A fake-door question in the enquiry form: an optional tick box "I'd also like a tap card to hand out". It must not promise delivery or a price.
- metric: share of enquiries that tick the box
- baseline: unknown, needs measuring
- check_on: 20/11/2026
- verdict: pending
