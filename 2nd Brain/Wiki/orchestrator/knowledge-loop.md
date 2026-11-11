# Knowledge-growth loop (the wiki as the estate's knowledge organ)

Sources: SKILL.md frontmatter of the skills named below (`~/.claude/skills`, MacBook checkout `285028ce`);
`~/2nd Brain/2nd Brain/Wiki/second-brain-standard.md` (updated 06/07/2026); `_system/brain.js` usage line
(`find "<question>" [--root] [--json] | check | skills | bench`); vault HEAD `6dc583d`, 307 entries in `Wiki/`.
Date: 23/10/2026.
What this is for: how the orchestrator keeps each project's wiki growing, using skills that already exist.

## Rule zero: it runs inside a budget

- The Mini account hit its weekly limit on 23/10 (resets 25/10, 7 am). Growth work is the first thing to pause.
- The loop only runs on an account with spare weekly budget (see README, scheduling input). Below a set floor
  (suggest 30 % weekly left), it stops.
- Cheapest model that passes: Haiku/Sonnet for search and extract, Opus only to judge a keep-or-drop.
- Fixed cap per project per week (runs and dollars). No unbounded loops. `deep-loop` and `gauntlet-loop` must be
  given a round cap.

## Four fronts per project

| Front | What it asks | Existing skill that does it | Writes to |
|---|---|---|---|
| Competitors and market | Who else sells this, at what price, what changed | `nexus-research` (multi-source, sourced), `deep-loop` (drill one topic to saturation), `storm` (neutral cited article), `seo` (`seo-competitors`, `seo-content-gap`, DataForSEO) | `Wiki/<project>/market.md` |
| What works, what does not (metrics) | Which pages, offers, features move the numbers | `seo` (`seo-rankings`, `seo-watchlist`), project analytics via MCP (Vercel analytics, Supabase reads) | `Wiki/<project>/metrics.md` |
| Marketing angles | Hooks and positions worth testing | `marketing-orchestrator`, `nexus-copywriter`, `geo-optimization`, `eeat` | `Wiki/<project>/angles.md` |
| Code and engineering quality | Defects, slow paths, test gaps, debt | `engineering-requirements` (/bench), `code-review`, `opus-adversary`, `wiki-lint`-style stale checks on engineering notes | `Wiki/<project>/engineering.md` |

## Keep the vault itself healthy

| Skill / tool | Job |
|---|---|
| `wiki-ingest` | Write session learnings into existing pages; new page only for a new topic; append `log.md` |
| `wiki-growth` | Senior-review board over shortlisted ideas: disposition each, route survivors to `storm` / `spm` / skill authoring. Writes only in `_system/wiki-growth/` |
| `wiki-lint` | Weekly: orphans, missing cross-refs, stale claims, contradictions; flags stale for founder |
| `wiki-query` / `nexus-recall` | Ask the wiki first, with a confidence score and a go-external flag |
| `brain.js find / skills / check` | Deterministic index lookup with no model call; `skills` lists skills the index knows |
| `second-brain-adopt` | Bring a project's knowledge tree under the standard (OKF index) |
| `gauntlet-loop` (prove mode) | Make a proposed change beat the current version, judged blind, before it ships |

No new skill is needed. The orchestrator only schedules these and records the result.

## Test, measure, keep or drop (per finding)

Each finding becomes a small record (front matter on the wiki page, or a row in Mission Control):

```
finding_id, project, front, claim, source_urls, test (what we will try), metric (what number), baseline,
started, check_on, result, verdict (keep | drop | retest), decided_by
```

1. **Test** — the finding names one cheap test (an A/B headline, a page change, a refactor behind a flag).
2. **Measure** — a number that existed before the test (baseline) and a check date. No baseline, no test.
3. **Keep or drop** — `gauntlet-loop` prove mode or a blind judge compares. Keep: scale it and link the skill that
   produced it. Drop: mark the page section `retired: <date> <reason>`, never delete. Retest only once.
4. Old winners get re-checked on a schedule (suggest 90 days). A winner that stopped winning is retired.

Public-facing tests (ads, posts, emails, site copy) still need Phill's yes. The loop drafts and measures; it does not
publish.

## The index the orchestrator reads

- One file per project: `Wiki/<project>/index.md` listing the four front pages, their `updated:` date, open tests,
  and the last verdicts.
- `brain.js check` already proves "code can find the right file from the index alone". Add the per-project index
  pages to the OKF index so `brain.js find "<project> competitors"` lands on `market.md`.
- The orchestrator, before it ranks work, runs `brain.js find` for the issue and attaches the hit to the brief. It
  uses `brain.js skills` to pick the skill. This is the "always knows what the wiki holds" requirement.

## Schedule (suggested, cheap first)

| Cadence | Work | Model |
|---|---|---|
| Daily | `wiki-ingest` from finished sessions | Sonnet |
| Weekly per project | one front, rotating (4-week cycle covers all four) | Sonnet search, Opus judge |
| Weekly | `wiki-lint` | Haiku/Sonnet |
| Monthly | `wiki-growth` board | Opus |
| On demand | `deep-loop` / `storm` when Phill asks | capped rounds |

## Open questions

- Per-project folders do not exist yet for every project (flat `Wiki/` today: `restore-assist.md`, `ccw.md`, ...).
  Moving pages needs Phill's yes because links break.
- Where metrics come from per project is not mapped. Each project needs one named source of truth for its numbers.
- `wiki-growth` and `wiki-lint` overlap on staleness. Pick one owner for "stale" before scheduling both.
