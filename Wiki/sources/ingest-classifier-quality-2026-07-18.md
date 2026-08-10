---
type: wiki
updated: 2026-08-10
---

# Research-ingest classifier: product tags are feed-determined, not content-determined

Finding from the 2026-08-10 ingest of the 332-source Sources/ backlog (2026-07-08 → 07-18).
Zero-loss listing: [[sources/catalog-2026-07c]] + [[sources/catalog-2026-07d]].

This is the **second consecutive sweep** to hit the same fault. The 2026-07-04 ingest recorded
it qualitatively ("~a third of CARSI-tagged pipeline captures are US collision-repair/auto
news"). Measuring it this time shows the earlier estimate was far too generous, and that the
mechanism is not a mis-tuned classifier but an absent one.

## The measurement

Tag counts across 332 items: CARSI 190, RestoreAssist 149, Unite-Group 102, Synthex 101,
CCW 51. Zero untagged. Grouping the same items by source domain:

| Domain | Items | Distinct tag-sets | Dominant tag-set |
|---|---|---|---|
| insurancejournal.com | 132 | 6 | `CARSI + RestoreAssist` (94×) |
| arxiv.org | 61 | 6 | `Unite-Group` (43×) |
| collisionweek.com | 32 | 4 | `CARSI` (18×) |
| constructiondive.com | 30 | 2 | `CCW` (26×) |
| repairerdrivennews.com | 24 | 3 | `CARSI` (17×) |
| cisa.gov | 24 | 2 | `Synthex + Unite-Group` (19×) |
| constructionexec.com | 11 | 3 | `CCW` (8×) |
| cleanfax.com | 11 | 2 | `RestoreAssist` (10×) |
| nist.gov | 3 | 1 | `CCW + Unite-Group` (3×) |

Tag-set entropy within a domain is near zero. **The product tag is a function of the feed the
item arrived on, not of what the item says.**

## Three specific failures

**1. Every single insurancejournal.com item is tagged CARSI *and* RestoreAssist.**
132 of 132 — zero exceptions, verified by counting the complement in both directions. The
resulting corpus tagged to a restoration-training academy includes US workers'-comp rate
filings, London marine-insurance rates during the Hormuz conflict, an Indian insurance
aggregator's IPO bank selection, a Ryanair window failure, and roughly forty "People Moves"
appointment notices. None of it bears on CARSI.

**2. The trade press that actually covers CARSI's industry gets zero CARSI tags.**
All 11 cleanfax.com items — the cleaning/restoration trade publication — were tagged
`RestoreAssist` and never `CARSI`. Those 11 include the two most CARSI-relevant items in the
entire 332-item sweep:

- **NIH awarded $3M to study a potential link between mould exposure and chronic fatigue
  syndrome** (2026-07-16) — funded evidence for the IAQ/mould course cluster.
- **IICRC named a new director of government relations & advocacy** (2026-07-09) — the only
  IICRC item in the sweep, for the one product with a licence-critical IICRC dependency.

So the classifier assigned CARSI 132 US insurance articles and withheld the IICRC one.
Any content queue driven off these tags is being fed on exactly inverted signal.

**3. arXiv is a dumping ground for Unite-Group.**
56 of 61 arXiv items carry `Unite-Group`, 43 of them as the sole tag. The set includes
Balmer-break evolution in JWST spectra, dark-matter halo signatures in LISA, ring-cavity
optomagnomechanics, Cox rings of Calabi-Yau varieties, and the Mpemba effect in polymer
beads. The holding company is functioning as the default sink for anything unmatched.

There is also cross-tag inflation: 47 items carry three or more product tags and 8 carry four.
A source tagged to four of five portfolio businesses is not routed; it is broadcast.

## Why the null result here is trustworthy

cleanfax.com is the positive control. It proves the pipeline **can** emit a tag set that
differs from the insurancejournal default — 11 items, tagged `RestoreAssist`, one of them
tagged with three products. So the uniformity on insurancejournal.com is a real property of
the tagging, not an artefact of how the frontmatter was parsed for this analysis.

## What follows

- **Do not drive content queues, SEO briefs or course-planning off `product_tags` from this
  pipeline.** Until it is retuned, the tags identify the feed, not the relevance. The signal
  pages in this ingest were produced by reading all 332 items and hand-filtering; that is not
  a repeatable weekly cost.
- **Retune as content classification, then re-verify with a held-out control** — and prove the
  new rule can *reject* an insurancejournal item and *accept* a cleanfax one before trusting
  any count it produces. Tracked against the Second Brain project (brain-1) alongside
  UNI-2442.
- **Add feeds before adding rules.** The sweep contains **no** SEO, GEO, AEO or
  search-visibility sources at all — the previous sweep's SEO cluster came from manual
  clippings, not the pipeline. No tag change can conjure coverage the feed list doesn't carry.
  Same for Australian sources: across 332 items the only substantially Australian story is the
  Steadfast takeover. A portfolio of Australian businesses is being briefed almost entirely on
  US trade press.
- The four `route` values are similarly uninformative here: 296 of 332 arrived as
  `READY_FOR_DRAFT`, including the astrophysics preprints.

Related: [[brain1-sources-wiki-ingest]] (the 2026-07-04 bulk ingest that first flagged this),
[[carsi-seo-geo-aeo-initiative]] (the content queue that would have consumed these tags).
