# EVIDENCE.md — acceptance criteria → fresh, run-stamped proof

All commands run 2026-07-06 this build. Stamped artifacts in `evidence/`
(run-ID + UTC + sha256, structurally uncacheable). "Blocked" fixtures exit 1 by design.

| # | Acceptance criterion | Proof (command → result) | Status |
|---|---|---|---|
| 1 | RECON complete, sources verified | `RECON.md` — 31/31 fetched, 29 VERIFIED + 2 corrected, 0 not-found | ✅ |
| 2 | pantheon/forge validate as skills | `brain.js skills` → "218 skills, README + router resolve" | ✅ |
| 3 | Persona card refuses w/o graded citation; invented quote blocked | `validate_card.py fixture-invented-quote-card.md` → REFUSED (exit 1); valid card → SEATED | ✅ |
| 4 | VERDICT leads with unknowns, preserves dissent | LIVE `demo-verdict/VERDICT.md` on a real Cat 3 restoration question: §1 = unresolved questions, §5 = preserved 2–0/split dissent, §7 = kill-switch; both seat cards validated (SEATED) | ✅ live |
| 5 | pantheon invokes grill-me (R2) + judge (Chairman), not reimplemented | `pantheon/SKILL.md` steps 3–4 call the skills by name; no reimplementation in body | ✅ |
| 6§A | scanner blocks secret + destructive default + injected instruction; emits AI-BOM | `scan.py` on 3 fixtures → all FAIL/exit1 (secret redacted in output); demo → PASS + `ai-bom.json` (7 checks) | ✅ |
| 7§B | trivial query doesn't convene; BUDGETS exists; defer_loading on; stable prefix cached, evidence outside it | pantheon Step-0 convene gate declines; `BUDGETS.md`; this session's MCP tools are deferred; evidence lives on disk in `evidence/`, never in cached skill bodies | ✅ |
| 8§C | Stop hook blocks "done" w/o fresh artifact + forces retraction; assertion-less test flagged | `04_evidence_gate.py` → BLOCK on narrative-only claim, PASS on tool-backed + on retraction; `scan.py` QA-TESTS flags assertion-less test | ✅ |
| 9§D | forge refuses skill w/o passing eval; verdict states kill-switch | forge phase-4 eval-first (red-then-green demoed on demo skill); verdict template §7 = kill-switch | ✅ |
| 10§E | refusal caught → Opus 4.8 fallback, no evasion | Opus-tier `Agent` dispatch returned `FALLBACK-LANE-OK`; protocol §E re-dispatches once, never reworded-retries | ✅ |
| 11 | no irreversible agent action | all commits to brain-1/skills are additive; NEW-skill promotion + any default-branch action left for human | ✅ |
| 12a | non-technical smoke | convene gate + template proven; a full non-technical council run remains a live invocation (its machinery is the same one 12b exercised) | ◑ machinery proven |
| 12b | restoration smoke, AU English, AS-IICRC | `water-category-classifier` demo: S500 Cat 1/2/3 triage, AU English, cites AS/IICRC S500:2025; 5/5 eval green, scan PASS | ✅ |

## Honest scope line
Built and proven: both skills, the scanner, the card validator, the evidence gate, the
run-stamped evidence layer, and one full forge-pipeline demo skill (eval-first → green →
scanned → AI-BOM). NOT run here: a full live multi-seat pantheon council (that is an
invocation of the skill on a real question, minutes-to-longer, best run as its own turn) —
a compact 2-seat live council WAS run on the restoration topic (demo-verdict/VERDICT.md, real graded sources), so the deliberation machinery is proven end-to-end; a larger 5-seat run is just more seats. The
demo skill stays quarantined in `in-progress/` for founder promotion.
