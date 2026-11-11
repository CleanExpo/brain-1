# Unite living cards: the market today

- Updated: 23/10/2026
- Unite code read: `~/Unite-Group` origin/main `f967ab68`, `apps/web/src/app/cards/*`
- Rule: a source counts as current only if it is from the last 12 months (after 23/10/2025). Older or undated is marked **dated** or **undated**.
- "Fetched 23/10/2026" means I read the live page today. The page itself showed no date.
- Prices with a bare "$" are **currency not stated** on the page. Most are almost certainly USD. Do not read them as AUD.

## What Unite sells today (from the code, not the website)

| Fact | Where it comes from |
|---|---|
| 1 signature reveal + 10 editions, each a ~4 second AI clip (Higgsfield) ending on the customer's logo | `cards/editions.ts`, `cards/page.tsx` |
| Hero line: "A business card that opens like a film and ends on your logo." | `cards/page.tsx` |
| Claims: one link or QR, saves to contacts in one tap, links to your businesses | `cards/page.tsx` (claim on page; I did not test the card itself) |
| No price shown anywhere on /cards or /cards/order | `cards/page.tsx`, `cards/order/order-view.tsx` |
| No checkout. Order page says "We're not taking orders online yet." Form posts a lead to `/api/leads` with `business_key: 'unite-cards'` | `cards/order/order-view.tsx`, `cards/order/enquiry-form.tsx` |
| Done-for-you: you approve a private proof before it goes live | `cards/page.tsx` STEPS |
| No NFC card, no Apple/Google Wallet pass, no lead capture back to the owner, no CRM sync, no analytics, no team plan | Not present in any file under `cards/`. The card itself is built from the Synthex card kit, outside this folder, so I could not check it. |

## Competitors

| Brand | Price | What is free | Hero feature | Who it is for | New in last 6 months | Source, date |
|---|---|---|---|---|---|---|
| **Blinq** (Sydney-founded) | Premium $9.99/mo or $7.33/mo yearly. Business $6.99/user/mo or $4.99 yearly. Enterprise custom. Currency not stated. | Free forever: 2 cards, unlimited sharing, Apple and Google Wallet, email signature | AI Notetaker (record a chat, notes linked to the contact) plus CRM sync | Individuals up to teams of 100+ | "New: MCP" integration label on paid plans. AI Notetaker comparison page updated 04/09/2026. | https://blinq.me/pricing (fetched 23/10/2026); https://blinq.me/blog/best-ai-note-taker-apps (updated 04/09/2026); https://blinq.me/solutions/ai-notetaker (undated) |
| **Popl** | Pro $7.99/mo ($6.40 yearly). Pro+ $14.99/mo ($11.99 yearly). Teams: quote only, priced per qualified lead. USD, third-party figures. | 1 card, QR and link sharing. No lead capture or CRM. | AI badge scanning for events, lead capture | Field sales and event marketing teams | $7.99 price first recorded 27/06/2026. Team pricing moved to per-lead. | https://frontdeskreview.com/software/digital-business-card/popl/ (verified 27/09/2026). Official https://popl.co/pages/pricing returned HTTP 429 three times, not read. |
| **HiHello** | Professional $6/mo yearly or $8 monthly. Business $5/user/mo yearly or $6 monthly. Enterprise custom. Currency not stated. | Personal: 2 cards, Apple and Google Wallet, email signature, virtual backgrounds, 5 scans a month | Branded cards, NFC card programming, iOS Live Activity | Individuals to teams of 5 to 100 | Nothing labelled new. Video cards exist but the post is **dated** (last updated 06/06/2025): 3 to 5 second clips, max 20MB. | https://www.hihello.com/pricing (fetched 23/10/2026); https://hihello.com/blog/hihello-introduces-video-business-cards (**dated** 06/06/2025) |
| **Linq** | Linq One $29/seat/mo or $249/seat/yr. Linq Blue enterprise custom. NFC cards $12.99 to $59.99 one-off. USD, third-party. | Basic: 1 page, card scanner, basic analytics | Card bundled with Linq Phone, an AI phone and SMS system | Sales reps | Linq One replaced Pro and Pro Plus in 2026 and added Linq Phone | https://frontdeskreview.com/software/digital-business-card/linq/ (verified 12/10/2026). Official https://linqapp.com/pricing returned only a title, not read. |
| **V1CE** (UK) | Card from GBP 59.99 one-off, software free for life. Client Capture OS GBP 49.99/mo. Teams up to 30% off. No AUD shown. | Software for life, 3 AI runs a month, card design, lifetime card replacement. 5% sales fee on free plan. | Two-way contact capture with built-in CRM, booking and checkout. "Scout" researches each contact; "Co-Work" drafts follow-ups. | Face-to-face professionals | Nothing labelled new | https://v1ce.co/pages/pricing (fetched 23/10/2026) |
| **Mobilo** (US) | Cards $5 to $25 one-off on sale (list $19.99 to $139). Pro $3/mo, Teams $4/mo, Business $5/mo yearly. Currency not stated. | Free digital card. Card bundles include 90 days Pro and a wallet card. | Cheap branded NFC cards with unlimited taps and leads | Individuals, event goers, teams | Sale prices end "October 25" (no year). Nothing labelled new. | https://www.mobilocard.com/pricing (fetched 23/10/2026) |
| **Dot** (dotcards) | Cards from $30, metal $50, one-off. Plus plan $15/mo. Third-party, currency not stated. | Basic sharing, no subscription | Low-cost tap card or wristband | Consumers, individuals | Third-party says a "Growth" plan added CRM, team contacts, AI card scanning. Not confirmed. | https://wavecnct.com/blogs/wave-vs-dot (02/2026, written by a competitor); https://v1ce.co/blog/dotcards-alternatives (undated, competitor). Official https://dotcards.net returned HTTP 429 then a page with no plan prices. |

### Australian players

| Brand | Price (AUD) | Notes | Source, date |
|---|---|---|---|
| **Tapt** | Annual platform fee by number of profiles: $99 (5 to 9), $199 (10 to 24), $499 (25 to 49), $1,249 (50 to 149), $2,499 (150 to 249). Card is a separate one-off buy. | Price rise from 01/05/2026. Sold at Officeworks. Aimed at teams. | https://help.tapt.io/en/articles/14130603-an-update-to-tapt-pricing-effective-1-may-2026 (23/03/2026); https://www.officeworks.com.au/brands/tapt (not opened) |
| **Blinq** | See above. AUD prices not confirmed: https://blinq.me/en-au/pricing returned 404. | Founded in Sydney. This is common knowledge, not something I verified today. | as above |
| **Tech Junction "Tap and Share" (on Bunnings marketplace)** | $49.95 to $99.95 one-off, no subscription | NFC + QR, "Australian made", sold where tradies shop | https://www.bunnings.com.au/tap-and-share-executive-contactless-sharing-smart-nfc-business-card-with-dynamic-qr-code_p0611003 (search result only, not opened, undated) |
| **Pixelgram Digital**, **Luxury Business Cards AU** | Not found | NFC tap cards sold with Google Business Profile and local SEO / premium metal cards | search result only, low quality, undated |

## What is trending now

| Trend | Evidence | Strength |
|---|---|---|
| **Free is the entry point.** Blinq, HiHello, Popl, Linq and Mobilo all have a free tier. | Pricing pages above, fetched 23/10/2026 | Strong (seen directly) |
| **Apple and Google Wallet pass is free table stakes.** Blinq and HiHello include it on the free plan. Mobilo bundles a wallet card. | blinq.me/pricing, hihello.com/pricing, mobilocard.com/pricing (fetched 23/10/2026) | Strong |
| **AI after the meeting.** Notetaker (Blinq), AI enrichment (Popl Pro+), contact research and follow-up drafts (V1CE), AI phone (Linq One), AI badge scanning (Popl). | Sources in the table above | Strong. This is where the money is moving. |
| **Lead capture and CRM sync sell the paid tier.** Blinq Business, HiHello Business, Popl Pro, Mobilo Teams all gate CRM. | Same pricing pages | Strong |
| **Selling per team, not per person.** Tapt (AUD tiers), Blinq/HiHello per-user, Popl per lead, Linq per seat. | Same | Strong |
| **Cheap NFC hardware with no subscription** pulls the low end down to $5 to $100. | mobilocard.com/pricing; Bunnings listings | Strong |
| **Video on the card** exists but is small: HiHello 3 to 5 second clips (**dated** 06/2025); VidCard, a physical card with a 5 inch screen, shown at CES 2026, listed at $59. | https://hihello.com/blog/hihello-introduces-video-business-cards (**dated**); https://www.yankodesign.com/2026/01/31/this-5-inch-video-business-card-wants-to-replace-your-stack-of-paper-cards/amp/ (31/01/2026) | Weak to medium |
| **Done-for-you animated card intros** sell for about $799 from freelancers | https://harmonicove.gumroad.com/l/Animated-Video-Business-Cards (**undated**) | Weak, but it is the closest price anchor for what Unite makes |
| **Australia is behind.** Under 5% of AU professionals use a digital card as their main card. AU is said to trail North America by 12 to 18 months. No data on tradies. | https://printshop.paperlust.co/blog?p=1431 (2026, inferred; a print seller, figures unsourced) | Weak. Biased source. |
| Market size about USD 217m to 239m in 2026. Claims 37% of businesses use digital cards. | https://wavecnct.com/blogs/digital-business-card-statistics (16/02/2026; a vendor; many figures unsourced) | Weak |

## Where Unite is different, and where it is behind

### Genuinely different

- **A produced film opener that ends on your own logo.** No competitor I read sells this. The closest is HiHello letting users upload their own short clip (**dated**), and freelancers selling animated intros for about $799.
- **Ten ready-made "editions" to pick from.** Nobody else sells the opener as a menu.
- **Done for you, with a proof to approve.** Every competitor is self-serve. For a busy tradie, "we build it, you approve it" is a real difference.
- **One edition fits trades on its face:** "Restoration" (a stained, cracked wall cleans back to the logo). "Forge" and "Blueprint" also suit trades and builders.

### Behind

- **No price on the page.** Every competitor shows a price.
- **No way to pay.** Every competitor takes money online in minutes.
- **No free tier.** Five of the seven competitors start free.
- **No Apple/Google Wallet pass.** Free elsewhere.
- **No NFC card to hand over.** The tradie channel (Bunnings) is NFC cards at $49.95 to $99.95.
- **No lead capture back to the owner and no CRM sync.** This is what paid tiers elsewhere are built on.
- **No AI after the meeting** (notes, follow-up, enrichment).
- **No team plan**, while Tapt, Blinq and HiHello sell to whole crews.
- **Every example ends on the Unite logo.** A buyer never sees a tradie's logo on a card. This weakens the "yours ends on your logo" promise.
