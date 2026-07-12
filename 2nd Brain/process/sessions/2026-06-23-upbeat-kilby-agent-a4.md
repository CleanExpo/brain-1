---
type: session-digest
name: session-agent-a4
description: "Find top 10 competitors for `disasterrecovery.com.au`. Return JSON with competitive_score (0-100), competitors list (domain, keywords, traf…"
project: upbeat-kilby
branch: claude/upbeat-kilby
session_id: agent-a4df94035c7512d07
date: 2026-06-23
turns: 11u/22a
---

# Session digest — upbeat-kilby (2026-06-23)

## Intent
Find top 10 competitors for `disasterrecovery.com.au`. Return JSON with competitive_score (0-100), competitors list (domain, keywords, traffic, rank), and serp_overlap. Also report the total DataForSEO API cost (sum of `cost` fields) and n…

## Tools used
Bash×9, Read×2

## Follow-up user turns (corrections / decisions)

- /Users/phill-mac/.claude/skills/seo/scripts/domain_overview.py ---FOUND---
- done scan
- (Bash completed with no output)
- usage: domain_overview.py [-h] [--location LOCATION] [--language LANGUAGE] exit: 0
- { "total_cost": 0.0631, "per_call_cost": [ 0.012, 0.0103, 0.0102, 0.0102, 0.0102, 0.0102 ], "num_api_calls": 6, "overlap_shared_counts": { "randrmagonline.com": 3, "si-restoration.com": 2, "restoreit…

## Conclusions (last assistant output)

I have all the data. 6 API calls, total cost $0.0631. Now let me compute the competitive score and assemble the final result. The target ranks for only 5 keywords with an estimated traffic value (ETV) of ~0.38 — extremely thin organic footprint. The "competitors" surfaced by DataForSEO are largely keyword-overlap artifacts (YouTube, Facebook, Scribd, AWS, IICRC) rather than true Australian disast…

Analysis complete. Here is the structured result. ```json { "target": "disasterrecovery.com.au", "competitive_score": 0, "competitive_score_note": "Target has near-zero organic footprint (5 ranked keywords, ETV 0.38). Score rounds to 0 because the top-10 'competitors' surfaced are global mega-domains (YouTube, Facebook, AWS) whose traffic dwarfs the target. Against true restoration-industry peers…
