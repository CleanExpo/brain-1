# Nexus Operating Model — Margot-Fronted Autonomous Empire

Canonical operating-model spec (2026-07-02). How Unite-Group Nexus turns one founder's
human-language intent into Board-consistent, autonomously-executed work across the whole
portfolio, maximising monthly value from the paid model fleet, while continuously building
its own dataset. Produced via `/spm`; judge-challenged (below). Board-of-record: Linear
Unite-Group initiative "Nexus Operating Model". Related: [[nexus-prompt]],
[[unite-group-nexus-autonomy-baseline]], [[margot-conversation-os]], [[reference-llm-max-plans]],
[[feedback-anthropic-first]], [[feedback-margot-hands-off]].

## 1. Task
Design the standing operating model where **Margot is the single human↔ecosystem interface**
and the system autonomously enhances, builds, plans 15–20 moves ahead, fact-gathers, markets,
and distributes — governed by the Board and the gate chain, recording everything to the Wiki.

## 2. Current context (first-source; do not rebuild)
- **Execution spine EXISTS:** `autonomy.py` polls Linear every 5 min for Urgent/High Todo and
  auto-creates sessions; TAO loop (`tao_loop.py`/`tao_judge.py`), kill-switch
  (`TAO_MAX_ITERS`/`TAO_MAX_COST_USD`/`TAO_HARD_STOP`), ship pipeline (CLAUDE.md).
- **Model routing EXISTS (partial):** `model_policy.py select_model()` + RA-1099 (Opus only for
  planner/orchestrator; Sonnet/Haiku else); `swarm/model_router.py` tier ladders. **GAP:** no
  cross-plan, quota-aware scheduler that *maximises monthly plan utilisation* across the 5 plans.
- **Board substrate EXISTS:** `ceo-board` skill, `agents/board_meeting.py`,
  `.harness/board-meetings/*`, board pack RA-6461. **GAP:** decisions aren't programmatically
  checked for consistency with Board data — it's manual.
- **Wiki dataset EXISTS:** 2nd Brain Wiki + `codebase-wiki` post-merge workflow + `wiki-ingest`.
- **Interface EXISTS:** Margot (conversation OS) — internals owned by Codex, **hands-off**
  ([[feedback-margot-hands-off]]); this spec wires *to* Margot, not inside it.
- **Marketing/distribution EXISTS (partial):** marketing-* / seo-* / geo-optimization / eeat /
  heygen-director / video-director / brand-video skills; content-engine + social-publisher crons.
  **GAP:** social OAuth largely unconfigured; no standing spokesperson/FOMO cadence engine.
- **Autonomy baseline:** ~45% ([[unite-group-nexus-autonomy-baseline]]); `CC_LINEAR_LIVE=1` set
  2026-07-02 (ops loop now writes real tickets).

## 3. Problem
Intent today dies in translation and drift: no single interface, no enforced Board-consistency,
no lookahead beyond the next ticket, no mechanism to burn each plan's monthly quota for maximum
value, and marketing that direct-sells instead of building authority-led demand.

## 4. Desired outcome
Phill speaks to Margot only. Margot clarifies, converts intent to a Board-consistent mandate on
the Linear work bus. The autonomous fleet plans 15–20 moves ahead, executes, fact-gathers, and
markets — Board-governed, Wiki-recorded, fleet-value-maximised — with leading indicators trending
toward the $2B/12-month thesis.

## 5. Scope / non-goals
**In:** the five-layer loop below; the fleet value-optimizer; the Board-consistency gate; the
marketing authority engine wiring. **Out:** Margot internals (Codex); the $2B *outcome* itself
(we build the machine and measure leading indicators, not promise the number); net-new model
providers.

## 6. The operating model — five layers

**L1 · Interface (Margot).** Phill → Margot (human-speak, multi-turn clarify) → a structured
mandate filed to Linear (the work bus) with intent, success criteria, and constraints. Margot is
the *only* standing human touchpoint. Single-point-of-failure mitigation: mandates are plain
Linear issues, so if Margot is down Phill can file directly.

**L2 · Decision gate chain (Board-governed).** Every non-trivial mandate flows:
`/judge` (should we? evidence + score) → `/spm` (exact spec) → `/ceo-board` (go/no-go, **must be
consistent with Board data**) → `/storm` (fact-gather → Wiki dataset) → `/nexus` (wrap execution
at Fable-grade discipline). A **Board-consistency check** is added: the ceo-board stage loads the
Board pack + relevant Wiki pages and rejects any mandate that contradicts a locked Board decision.

**L3 · Forward planning (15–20 moves).** Extend the planner: each accepted mandate expands into a
multi-move plan (dependency-ordered, with 2nd/3rd-order consequences and a scenario branch), not
just the next task. Persisted as a plan-of-record on the mandate; re-planned when reality diverges.

**L4 · Autonomous execution + fleet value-optimizer.** The `autonomy.py`→TAO loop executes; the
**new fleet scheduler** routes each task-class to the best-value plan and treats each plan's
monthly allotment as a *use-it-or-lose-it budget to maximise*:
- Anthropic Max ×3 = workhorse (all autonomous loop/build/review) — [[feedback-anthropic-first]].
- OpenAI $200 (Codex) = precision-only, never in autonomous loops or every-PR review.
- Minimax = media/generation lane.
- OpenRouter = overflow, cheap classification, experimental models.
Monthly utilisation is reported so no plan's value is wasted; budget kill-switch stays the ceiling.

**L5 · Knowledge (Board + Wiki dataset).** Every cycle writes lessons + evidence to the Wiki
(continually growing our proprietary dataset) and decision records to the Board; `/storm` and
`source-ingest` feed verifiable facts. This is the compounding moat.

**Marketing as a first-class lane (sell-without-selling → spokesperson → FOMO):** authority/EEAT +
content-led (STORM long-form, GEO/AI-search visibility) builds trust; heygen/video/brand-video
build the spokesperson/influencer presence; a launch-cadence engine manufactures FOMO (scarcity,
waitlists, drops). Runs on the same L1–L5 loop; distribution via the content/social crons once
OAuth is wired (UNI-2233 and the social-OAuth gap tickets).

## 7. Specialist board review (condensed)
- **Product:** the composition is right — 80% wires existing pieces; only the fleet-optimizer,
  Board-consistency check, and lookahead planner are net-new. Ship those three.
- **Architect:** Linear-as-work-bus is already the integration point; keep it. The fleet scheduler
  belongs beside `model_policy.py`, not inside it (policy = correctness; scheduler = value).
- **Security:** Margot-as-sole-interface widens blast radius — every autonomous secret path must
  stay Board/kill-switch gated (autonomy-ladder L3 gate, RA-6874).
- **Devil's advocate:** "$2B/12mo" is not a spec-able output; measuring it as the acceptance
  criterion would fail the build. Measure leading indicators instead (§15).

## 8. Judge challenge — score 84/100 → APPROVE BUILD (phased), REDUCE SCOPE on the outcome claim
Strong because it mostly composes proven infrastructure and closes the exact gaps the 2026-07-02
audit found. Docked for: (1) the fleet quota-optimizer is genuinely new and needs its own spec +
tests before it routes real spend; (2) Board-consistency enforcement must be concrete (a loaded
pack + explicit reject), not vibes; (3) the $2B outcome is a thesis, not an acceptance test.
Verdict: build the operating-model wiring now; treat the fleet-optimizer as a gated sub-project.

## 9. Implementation sequence (each = a mandate through the chain)
1. **Board-consistency gate** — add to the `/ceo-board` stage: load Board pack + Wiki, reject
   contradictions. (S–M)
2. **Fleet value-optimizer** — quota-aware scheduler beside `model_policy.py`; monthly-utilisation
   report; honours [[feedback-anthropic-first]]. Own `/spm` + `/judge` before it routes spend. (L)
3. **Lookahead planner** — expand mandates to 15–20-move plans-of-record. (M)
4. **Marketing authority engine** — standing spokesperson/FOMO cadence on the content/social crons;
   depends on social-OAuth wiring. (L)
5. **Close the 45%→autonomous gaps** already ticketed (UNI-2227/2228/2229/2234; the fake-data
   fixes RA-6902/6903, UNI-2230).

## 10. Acceptance criteria (leading indicators, not the $2B)
- Phill's inbound requests this month go through Margot→Linear (interface adoption).
- 100% of merged non-trivial mandates carry a `/judge`+`/spm` record and a Board-consistency pass.
- Monthly plan utilisation reported for all 5 plans; Anthropic ≥ target, Codex loop-usage = 0.
- Wiki grows ≥ N new evidence/lesson pages/week; every shipped mandate leaves a lesson.
- Autonomy % climbs from 45 toward 70+ as the ticketed gaps close.
- Marketing: authority/content output shipping on cadence; ≥1 spokesperson asset/week.

## 11. Verification / stress
Each sub-project gates green in CI; the fleet-optimizer gets a dry-run mode + budget kill-switch
stress test before live spend; Board-consistency gate tested with a deliberately contradictory
mandate (must reject). No claim of "autonomous" for any step that needs this Mac awake
(always-on = Railway + Vercel + Actions + Supabase only).

## 12. Verified capability inventory (2026-07-02, two read-only capability maps — first-source)

Sharpens §2/§9. Most of the loop exists; the work is enabling and wiring, not building.

- **Forward planning ALREADY EXISTS** — `app/server/tao_planner.py` (`DEFAULT_HORIZON=15`, `MAX_HORIZON=20` — literally 15–20 moves), `tao_loop.py run_until_done()` lookahead mode with re-plan on `tao_judge` INSUFFICIENT_PROGRESS, and the `forward-planner` skill (branch-point/scenario forking). **Gaps:** lookahead is OFF by default (`config.py:298`); the skill's branch-point plan is not consumed by `tao_loop`; planning is per-goal, not portfolio-wide; plans are ephemeral. → §9.3 becomes "**enable + wire** existing lookahead", not "build a planner".
- **Fleet logic is the INVERSE of the goal** — `swarm/model_router.py` + `app/server/provider_router.py` + `tier0_lane.py` currently *minimise* Max-plan load by spilling to free/cheap tiers (`claude_print` = $0 marginal under Max). **No Minimax wiring** (planned only, RA-6470, stale). **No direct OpenAI/Codex chat provider** (OpenAI only via OpenRouter free slugs + whisper). **No quota-aware maximiser.** → §9.2 is explicitly: invert spill-to-cheap into a **use-it-or-lose-it monthly-entitlement maximiser**, add Minimax + direct-Codex providers, reconcile with the open RA-6470 board decision.
- **Board-consistency is manual** — `board_meeting.py` re-reads only the last 2 minutes files (≤4k chars) for continuity; `swarm/wiki_lint.py` has LLM contradiction-detection but only on wiki pages, not wired to decisions; board data is unstructured markdown + per-bot jsonl, not a queryable decision store. → §9.1 must add a **queryable decision store** + a real reject-on-contradiction gate, reusing the wiki_lint approach.
- **Autonomy loop only self-sources from human-stamped Linear** — `autonomy.py` requires status `Ready for Pi-Dev` + label `pi-dev:autonomous`; it does not queue its own work from the planner/board. → a controlled "planner generates next mandates" path is the bridge from 45% toward self-sustaining.
- **Marketing: strong skills, all manual; no skill→cron bridge** — `content-engine`/`social-publisher`/`campaign-engine`/`engagement-monitor` crons are LIVE but drain rows a human/skill seeded; the `marketing-*`/`seo-*`/`eeat`/`geo`/`video-*`/`heygen-director`/`brand-video` skills never auto-pipe output into `social_posts`/`campaigns`/`video_assets`. **No FOMO engine (zero code), no X/Twitter, no nurture/newsletter, no attribution loop.** HeyGen spokesperson is LIVE but un-orchestrated. Authority-intelligence + industry-association are doctrine-only. → §9.4 is the highest-leverage marketing build: the **skill↔cron bridge** + a FOMO/scarcity engine + X/Twitter + a trend→script→avatar→multi-channel autonomous loop.

**Revised implementation order (by leverage ÷ effort):** (1) enable+wire lookahead (small, unlocks 15–20-move autonomy that's already written); (2) Board-consistency gate; (3) marketing skill↔cron bridge (turns 15+ built skills into autonomous output); (4) fleet value-optimizer (largest net-new, own `/spm`+`/judge`, dry-run before spend); (5) FOMO + spokesperson-loop + X/Twitter. Judge score holds at 84/100 — evidence *raised* confidence that this is mostly wiring, but the fleet-optimizer risk is unchanged.

## 13. Session-handoff seed
Operating model spec persisted (Wiki + Board initiative + Linear implementation mandates). Next
mandate: step 1 — enable + wire the existing `tao_planner` lookahead (flip `config.py:298` behind a
test, wire the `forward-planner` skill's machine plan into `tao_loop`). Fleet-optimizer needs its
own `/spm` before it routes real spend.
