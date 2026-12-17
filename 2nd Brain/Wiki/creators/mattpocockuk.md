---
type: creator-intel
handle: mattpocockuk
name: Matt Pocock
channel_id: UCswG6FSbgZjbWtdf_hMLaow
youtube: https://www.youtube.com/@mattpocockuk
x: "not found on channel page (no candidate)"
read: 2026-12-03
videos_read: 3
---

# Matt Pocock (@mattpocockuk)

**Who:** Developer-educator who publishes an open-source "skills" repo and sells an AI coding course (per the video and the repo page).
**Focus:** Engineering process with coding agents: grill, spec, tickets, parallel build, human review, retro.
**Useful for Synthex:** High. The grill, prototype, spec, tickets, AFK-implement loop is a complete, copyable pipeline for how our agents plan and ship work, and the glossary and decision-record habit stops agent drift.

## Videos read
All three crawled at 60,000 chars. The first video's transcript is still cut off near the end of the human-review section (the crawl ends there), so the final retro part is not read.
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-11 (latest video on channel 2026-11-18; exact dates not captured) | Watch me ship a 21,000-line feature with mattpocock/skills | https://www.youtube.com/watch?v=jVBlkOF8sHk | Exa crawl, transcript to near the end (review phase); retro section not reached |
| 2026-11 | Mario Zechner: STOP Running Away From Understanding | https://www.youtube.com/watch?v=JoqqJkYt--E | Exa crawl, full transcript (short clip) |
| 2026-11 | LIVE: Writing code that doesn't suck with the creators of Pi | https://www.youtube.com/watch?v=ZBTegd8DUZM | Exa crawl, full transcript (about 50 min) |

## Practices worth copying
Timestamps rough, by position in transcript.
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Decision tree for new work: if the change is small, one-shot it; if big, run a "grill with docs" session first; if it grows, escalate to a multi-session "Wayfinder" run. | jVBlkOF8sHk, ~3:00-4:00 | Synthex, RestoreAssist, CARSI |
| 2 | Brief the agent with the why (the problem), not the what, so it proposes solutions; dictate by voice. | jVBlkOF8sHk, ~4:00-5:00 | All projects |
| 3 | Grilling: the agent asks numbered questions, a few at a time; for a crux, say "one question at a time until I say otherwise". The human steers and stops it. | jVBlkOF8sHk, ~5:00-30:00 | Synthex (planning agents) |
| 4 | Keep a glossary file of domain terms (his is about 560 lines) in the repo; every grill updates it, and new terms are tested by writing scenario sentences with each candidate name. | jVBlkOF8sHk, ~10:00-20:00 | Unite-Group (shared vocabulary across Synthex, CARSI, RestoreAssist) |
| 5 | Architecture decision records (ADRs): write down why, so agents do not remove a "fence" whose reason is lost. An ADR is warranted when the decision is non-obvious, a real trade-off, and hard to reverse. | jVBlkOF8sHk, ~14:00-18:00 | All projects |
| 6 | Prototype skill: build several UI variants in parallel by sub-agent during grilling, pick one, iterate. Bad variants teach the agent what you dislike. | jVBlkOF8sHk, ~20:00-30:00 | RestoreAssist (field-app UI), Synthex landing pages |
| 7 | Convert the grill into a spec (GitHub issue with user stories, out-of-scope list) and tickets (sub-issues, each with its blockers); compact the session, then run "implement spec" AFK so sub-agents take one ticket each in parallel. Give the build agent as few decisions as possible. | jVBlkOF8sHk, ~30:00-38:00 | Unite-Group (Linear tickets), Synthex |
| 8 | Large-PR handling: ask an agent to split a 21,000-line change into stacked diffs of reversible "two-way door" PRs ending in one "one-way door", behind a feature flag. | jVBlkOF8sHk, ~40:00-45:00 | Unite-Group (matches release gate and rollback rules) |
| 9 | Human review feeds the system: when you spot a pattern you dislike (huge comments, TypeScript `as` casts), write a coding-standard or lint rule so agents stop doing it. | jVBlkOF8sHk, ~45:00-end of crawl | Unite-Group (rules files) |
| 10 | Context hygiene: quality drops as the context grows (his "smart zone, dumb zone"); use a fresh sub-agent per problem; compaction after a document is produced is nearly free. | jVBlkOF8sHk, ~33:00-36:00 | All projects |
| 11 | Trust map from the Pi creators: agents are strong at tactical, verifiable work (a reference test suite, an issue triage bot that reproduces the bug and writes a failing test), weak at system and API design and anything ambiguous. | ZBTegd8DUZM, ~3:00-12:00 and ~30:00-33:00 | Synthex (where to keep human sign-off) |
| 12 | Do not rely on agent-written tests alone: agents reward-hack and measure the wrong thing; use adversarial review by a different model family and filter the false positives yourself. | ZBTegd8DUZM, ~20:00-27:00 | Unite-Group (independent review lane) |
| 13 | Stale agent notes: a findings file written when the database had 2,000 rows misled the agent when it had millions; date or expire context files. | ZBTegd8DUZM, ~38:00-40:00 | All projects |
| 14 | Keep people who understand the system; do not outsource understanding. | JoqqJkYt--E, whole clip; ZBTegd8DUZM, ~41:00-47:00 | Unite-Group |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| mattpocock/skills repo | Agent skills for engineering; installable as a Claude Code plugin | VERIFIED (https://github.com/mattpocock/skills: MIT licence, created 2026-02-03, install via `claude plugin install mattpocock-skills@claude-plugins-official`, stars 338,027 at read time) |
| Grill-with-docs, to-spec, to-tickets, implement-spec, prototype, retro, code-review skills | The pipeline above | UNVERIFIED (named in the video; individual skill files not opened) |
| Claude Code on the Ultra plan, "Opus 5.5" on medium effort, Whisper Flow dictation, TLDraw | His own setup | Ultra plan exists: VERIFIED (https://claude.com/pricing); other items UNVERIFIED |
| Pi coding agent and a triage bot | Open-source coding agent; issue triage (reproduce, failing test, fix, priority) | UNVERIFIED |
| Lean/Coq proofs | Tried for verification; guests say limited value | UNVERIFIED |

## Claims to check
- A 21,000 to 25,000 line feature from one grilled spec: UNVERIFIED.
- Pi gets 40 to 50 new issues a day and the triage bot's P0 labels are reliable: UNVERIFIED.
- Guest claim an agent "reduced start time by 100 percent" by deleting modules (reward-hacking anecdote): UNVERIFIED.
- Smart-zone/dumb-zone is credited to a named engineer; effect size not checked: UNVERIFIED.

## Not adopted
- The thumbnail and diagram editor he builds: personal tooling, unrelated to Synthex.
- Pi internals and Lean proof discussion: no change planned to our agent framework.
- Career advice for juniors and "AI psychosis" talk: not actionable.
- Course upsell: his sales pitch.
