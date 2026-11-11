# Unite living cards: top 5 product gaps, ranked

- Updated: 23/10/2026
- Ranked by how much each change should raise conversion or price.
- Effort guesses are mine. Nobody has scoped them.

| Rank | Change | Evidence | Effort guess | Risk |
|---|---|---|---|---|
| 1 | **Show a price and take payment online** (a Stripe checkout for the one-off build, with the proof step kept) | Unite shows no price and says "We're not taking orders online yet" (`cards/order/order-view.tsx` @ f967ab68). Every competitor shows a price and takes payment: https://blinq.me/pricing, https://www.hihello.com/pricing, https://www.mobilocard.com/pricing, https://v1ce.co/pages/pricing (all fetched 23/10/2026). | Small to medium. Stripe Payment Link plus one page change. Refund rules need writing. | Billing is founder-only. GST and refund terms must be correct under Australian Consumer Law. Taking money before the proof is approved needs a clear refund promise. |
| 2 | **Apple and Google Wallet pass** for every card | Free on Blinq and HiHello (https://blinq.me/pricing, https://www.hihello.com/pricing, fetched 23/10/2026). Mobilo bundles a wallet card (https://www.mobilocard.com/pricing, fetched 23/10/2026). | Medium. Needs an Apple pass signing certificate and a Google Wallet issuer account. A pass cannot play the video, so it links to the card. | New vendor accounts and a certificate to look after (founder-only). The pass shows a static image, so the "living" part only plays when opened. |
| 3 | **NFC tap card add-on** that opens the living card | Tradie channel: NFC cards $49.95 to $99.95 at Bunnings (search result, undated). Tapt sold at Officeworks (https://www.officeworks.com.au/brands/tapt, not opened). Mobilo sells cards for $5 to $25 (fetched 23/10/2026). | Medium. Finding a supplier is the work, not the code. The card just holds the card URL. | Stock, shipping, replacements. A new vendor and cost (founder-only). Low margin unless it is bundled. |
| 4 | **Lead capture back to the card owner** (a "share your details" button that emails the owner, and optional CRM sync) | Paid tiers are built on this: Blinq Business, HiHello Business, Popl Pro, Mobilo Teams (pricing pages fetched 23/10/2026; Popl via https://frontdeskreview.com/software/digital-business-card/popl/, verified 27/09/2026). | Medium. A form plus email first. CRM sync later. | Personal data under the Privacy Act. Spam on a public form. This is what makes a monthly fee possible, so it decides the business model. |
| 5 | **Team or crew plan** (one order, many cards, same edition, each crew member's own details) | Tapt AUD team tiers from $99/yr (https://help.tapt.io/en/articles/14130603-an-update-to-tapt-pricing-effective-1-may-2026, 23/03/2026). Blinq and HiHello per-user Business plans (fetched 23/10/2026). | Small to medium if done by hand at first: one film, many details pages. | Low tech risk. Pricing risk: a per-seat price can undercut the premium one-off price. |

## Not ranked, but worth noting

- **AI after the meeting** (notes, follow-up drafts) is where competitors are putting their effort: Blinq AI Notetaker, V1CE Scout and Co-Work, Linq Phone. It is too big for now, but it is the direction of the market. Sources: https://blinq.me/solutions/ai-notetaker (undated), https://v1ce.co/pages/pricing (fetched 23/10/2026), https://frontdeskreview.com/software/digital-business-card/linq/ (verified 12/10/2026).
- **Analytics** (who opened my card) is sold on HiHello Professional (fetched 23/10/2026). Unite also needs its own /cards analytics before any test in `angles.md` can be read.
