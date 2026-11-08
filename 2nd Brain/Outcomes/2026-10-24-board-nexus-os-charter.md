---
type: outcome
component: nexus-os
status: draft
created: 2026-10-24
---

# Board on the Nexus OS charter (24/10/2026)

Board review of [[nexus-os]] against [[nexus-doctrine]]. Draft: nothing changes until Phill ratifies. Lean run: research stage skipped (internal brief, tight allowance); grounding came from [[nexus-os]], [[nexus-doctrine]], [[exit-thesis]] and the 23/10 money plan memory ($249/$449 card tiers, 28/10 GST deadline). Stage 7 Supabase write-back not run (no production writes tonight).

**Core question (CEO):** what is the smallest Nexus OS that puts card money in the bank this week and still grows into the full charter?

**Debate in brief.** Revenue: the charter never mentions a dollar; the OS must count money or it is a hobby. Architect: five layers and seven roles exist on paper while the one live front end that can sell (cards) has no wired backend path. Contrarian: "15 to 20 moves ahead" cannot be measured, so it will turn into long guesswork lists; and "beats make.com, Bolt, Replit" has no named test. Compounder: the stored prediction is the right idea, keep it. Moonshot: keep the 15 to 20 ambition for Board-level bets only.

## 1. Wrong, missing, over-built
- Missing: a money line. The Ledger records code changes but not orders, revenue or cost per job. Add revenue and spend to the Ledger.
- Missing: a named, fetchable bar for "beats make.com, Bolt, Replit". Without it the claim is a slogan, not a standard.
- Missing: a turnaround rule for step 7 (Phill's yes). Batch merges once a day so the night's work does not pile up.
- Missing: the Ledger has no home. Name one file or table.
- Wrong: the brief lock's `approved_by: phill` is a line any agent can write. It needs a check the agent cannot fake.
- Over-built for now: the 1% loop and a whole-estate red team running before any money path is wired. Point both at the money path first.

## 2. Moves-Ahead: not workable as written. Mechanism: a prediction ledger
- For each change: six directions, three moves each, each move a yes/no prediction with a check date and an evidence tag (seen, sourced, guess).
- The Done gate checks the map exists. A weekly job scores old predictions against what happened.
- Depth is earned by hit rate. 15 to 20 moves only on Board-level bets, and every move past the evidence is labelled a guess.

## 3. Build first: the card order backend path
- Payment link, order record, brief lock, generation with a spend cap, private proof, delivery, money logged. $249 Ready-made first (reuses the 10 existing films), $449 Made for you second.
- It goes through the one path (branch, tests, red control, review, Done gate, Phill's yes). The brief lock already built (8d190c92) is reused, not rebuilt.

## 4. First three parallel lanes
1. Cards money path: Claude builds, Codex reviews.
2. Cash and GST: read-only receivables and the 28/10 GST deadline, so Phill sees money owed tonight.
3. Red team, scoped to the money path: payment link, webhook, secrets.

**Dissent that almost won:** Contrarian wanted the Moves-Ahead layer cut entirely until cards earn. Kept, but only as the three-move version.
**Risk to watch:** review lanes. Cursor has an unpaid invoice (23/10) and is UNVERIFIED tonight; check it before routing reviews.
**Needs Phill:** ratify these charter edits; approve the brief-lock install.
