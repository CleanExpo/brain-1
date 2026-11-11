---
title: "Ad library — product and industry video references"
type: wiki
updated: 2026-10-23
tags: [living-card, video, ad-library, reference, australian]
---

# Ad library

Built 23/10/2026 for Phill's request: "Pull 1000 of these style and type adds from X and other media to use in our 2nd Brain training". Benchmark: the PhoneUse launch film (see [[lc-10-phoneuse-style-treatments]]).

| File | Rows | Australian/NZ | Source |
|---|---|---|---|
| `x-launch-videos.jsonl` | 400 | 58 | X API search (US$9.12 credit) |
| `web-product-films.jsonl` | 879 | 163 | YouTube and Vimeo, each confirmed by oEmbed |
| `industry-ads.jsonl` | 291 | 124 | Restoration, trades software, training, contractor networks, virtual expos (YouTube, oEmbed-confirmed) |
| **Total** | **1,570 rows, 1,485 unique URLs** | **321 unique** | 85 URLs appear in two files |

[VERIFIED: counted by the coordinator from the three files on 23/10/2026]

## How to use it

- **Metadata only.** No video was downloaded or watched. `style_tags`, `story_beats` and `why_it_works` are guesses from titles, post text and descriptions [INFERENCE]. Watch a reference before relying on its style tags.
- **Borrow structure and pacing, never the look.** Phill: "We are Australian and need to maintain company branding." Every film uses the business's own colours, logo, real screens, Australian settings and voice.
- Filter by `relevance` (restoreassist, disaster-recovery, carsi, nrpg, tradehall, synthex, unite-group) and `au`.
- Australian Consumer Law flags for ad claims ("#1", percentages, before/after, testimonials, 24/7, awards) are in `industry-ads.md`. Not legal advice.

## Gaps

- Exact publish dates exist for only some rows; YouTube's bot check blocked date lookups.
- Award lists (Cannes, Clio, Webby) and Vimeo Staff Picks were not reached.
- Restoration and insurance ads are scarce on X (about 6).

Per-file summaries and top picks: `x-launch-videos.md`, `web-product-films.md`, `industry-ads.md`.
