---
type: wiki
title: Anti-slop software factory: what Nexus takes from Dex Horthy's 12 rules
source: "[[2026-11-23-dex-horthy-12-rules-software-factory-no-slop--NFMsM2y0Vk]]"
source_url: https://www.youtube.com/watch?v=-NFMsM2y0Vk
updated: 2026-11-25
status: draft
---

# Anti-slop software factory: what Nexus takes from it

**Source:** Dex Horthy (Factory), AI Engineer talk, published 23/11/2026. Full condensed transcript in the linked source note. Figures quoted below are the speaker's, not checked by us.

## The idea in one line

A software factory is ordinary good engineering with an agent doing the building. It works when forward pressure starts the right work automatically and back pressure (review, tests, linters, CI) raises quality before a human looks. Humans still own intent, taste and the final check.

## The practices, and where Nexus stands

| Practice from the talk | Nexus today | Gap or action |
|---|---|---|
| Forward pressure: requests and incidents start work automatically | Linear tickets feed Command Desk jobs; the Telegram intake route (RA-8632) files tickets | Incidents do not yet arrive with a candidate fix. Candidate: route a Sentry or health alert into a Command Desk job. |
| Back pressure: agents climb to a better result before a human | Release gate, CI mirror, Codex verdict review, discovery sweep, Done gate | Strong already. Keep it. |
| Know your enemy: models do not maintain codebases unattended | Founder rule "a repeated finding means fix the design" | We do not measure codebase health over time. Candidate: run Slop Code Bench's quality metrics (complexity, lines per symbol) on one repo weekly and chart the trend. |
| Plan before building, sized by expected pain (chance of change x cost of change) | /spm, Tier 1 and Tier 2 review tiers | Matches. Use "expected pain" as the plain-English test for how much planning a job gets. |
| Align visually (HTML mockups, tables, charts, not walls of text) | Artifacts, Phill reads results not diffs | Matches founder style. Command Desk plans could show a visual summary by default. |
| Let agents test their own work (screenshots, browsers, curl) | reticle-verify, browser verification, iOS simulator tools | Matches. |
| Lint rules against slop | ESLint and ruff, our own guards (no-emoji, AU English) | Not using the published anti-slop rule sets. Candidate: trial Dylan Moy's Anti-Slop TypeScript rules on one repo, through skill-watch, before any adoption. |
| Slop is a tool in the right place (prototypes behind flags) | GSD "Stage 1 that runs" | Matches. |
| Feature flags so agents can try and measure | Not standard across repos | Low priority. |
| Compound: eval everything, learn from past sessions | 2nd Brain, sync-claude-sessions, lessons file | Matches. |
| Unify the forge: decisions and designs next to the code | 2nd Brain plus Linear plus repos | Agents still pass answers by hand between sessions. Keep decisions in the vault, linked from the ticket. |
| What you cannot buy: verification of your own code | Our gates are our own | Matches. |
| Review still matters; review the plan, design or result by stakes | Tier rules, human merge only | Matches. |

## Anti-Slop Manifesto values that match house rules

- Outcomes over outputs; improving the system over patching outputs (our "fix the source, not the instance").
- Slop compounds: slop in the knowledge base is copied by the next agent (our "no dirty data" rule for the vault and board).
- Say when an agent wrote something, and check it before sending (our unslop and nexus-copywriter gates).

## Prompt tip to test, not adopt yet

The speaker says telling Fable 5.2 that it owns the codebase and should keep it clean may improve quality. He has not tested it. Treat it as untested.

## Status

Draft distillation, 25/11/2026. The candidates above are ideas, not approved work.
