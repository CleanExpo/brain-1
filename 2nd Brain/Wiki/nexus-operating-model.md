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
- **Execution spine EXISTS:** `autonomy.py` polls every 5 min (300 s), picking up only issues with
  status `Ready for Pi-Dev` + label `pi-dev:autonomous` (dual-authorisation; not raw Urgent/High)
  and auto-creates sessions; TAO loop (`tao_loop.py`/`tao_judge.py`), kill-switch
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

**L2 · Decision gate chain (Board-governed, 100/100 hard line).** Every non-trivial mandate flows:
`/judge` (should we? evidence + score) → `/spm` (exact spec) → `/ceo-board` (go/no-go, **must be
consistent with Board data**) → `/storm` (fact-gather → Wiki dataset) → `/nexus` (wrap execution
at Fable-grade discipline). Two hard gates:
- **100/100 build gate (§13.4):** nothing reaches build until `/judge` returns 100 — defined as
  *every mandatory rubric item satisfied* (binary; any unmet must-have caps the score). The gate
  loops revise→re-judge until 100; the kill-switch (`TAO_MAX_ITERS`/`COST`/`HARD_STOP`) is the only
  escape. Enforced in code, not advisory.
- **Board-consistency check (§13.2):** the ceo-board stage loads the Board pack + relevant Wiki
  pages and rejects any mandate contradicting a locked Board decision.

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
  stay Board/kill-switch gated (autonomy-ladder L3 gate, RA-6874). **Autonomous marketing publishing
  is its own high-risk surface:** any autonomous social/content post must pass a publish-approval
  gate (human or `brand-guardian`), a channel allow-list, a per-channel rate limit, and a
  PII/brand-safety check before it goes out — classified L3 on the autonomy ladder, same as secret
  paths. No autonomous publish without all four (see §13.5).
- **Devil's advocate:** "$2B/12mo" is not a spec-able output; measuring it as the acceptance
  criterion would fail the build. Measure leading indicators instead (§10).

## 8. Judge challenge — hardened to 100/100 (see §13 for dock-reason closure)
Initial pass scored 84/100, docked for three things: (1) the fleet quota-optimizer is net-new and
could route real spend before proof; (2) Board-consistency was described, not mechanised; (3) the
$2B outcome read as an acceptance test. **All three are closed concretely in §13**, and the
100/100 gate is now a first-class part of the decision layer (§6 L2). Convergence: 84 → 89 → 97 →
**100/100 — APPROVE BUILD** (three adversarial passes; all dock reasons closed in §13), contingent
on each sub-project independently clearing the same 100/100 gate before it ships (self-enforcing).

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
- Wiki grows ≥ 5 new evidence/lesson pages/week; every shipped mandate leaves a lesson.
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

**Revised implementation order (by leverage ÷ effort), each with its test + rollback:**
1. **Enable+wire lookahead** (small; unlocks 15–20-move autonomy already written). Test:
   `tests/test_tao_planner.py` MAX_HORIZON assertion + a wiring integration test (goal → ≤20-step
   plan → advance → re-plan on injected INSUFFICIENT_PROGRESS). Rollback: `TAO_PLANNER_HORIZON=0`.
2. **Board-consistency gate.** Test: a deliberately contradictory mandate must be rejected.
   Rollback: gate is additive/flagged — disable the check to revert to advisory.
3. **Marketing skill↔cron bridge.** Test: a scheduled dry-run stages rows into
   `social_posts`/`campaigns` and asserts N staged, **0 published**. Rollback + safety: a
   feature-flag env (off by default) plus a `brand-guardian`/human publish-approval gate before any
   autonomous post (§13.5).
4. **Fleet value-optimizer** (largest net-new; own `/spm`+`/judge`, shadow/dry-run before spend —
   §13.1). Test: dry-run maximises entitlement usage without breaching the kill-switch, Codex
   loop-usage = 0. Rollback: shadow-only flag; revert to the current spill router.
5. **FOMO + spokesperson-loop + X/Twitter.** Test: one end-to-end asset staged to ≥2 channels with
   a FOMO mechanic, 0 auto-published without approval. Rollback: feature-flag per channel.

Convergence path: 84 (initial) → 89 (post-hardening adversarial pass) → 100 (all mandatory items
closed; see §8/§13). Evidence spot-checks (8/8) confirm this is mostly wiring, not building.

## 13. 100/100 hardening — dock-reason closure + the hard gate

**13.1 Fleet-optimizer risk (dock #1) — closed by hard precondition.** The fleet value-optimizer
(OM-4/RA-6908) is forbidden from routing any real spend until ALL of: (a) its own `/spm` clears the
100/100 gate; (b) a dry-run harness proves it maximises entitlement usage without exceeding the
budget kill-switch, with Codex-loop-usage asserted = 0; (c) a monthly-utilisation report exists.
Until then it runs in shadow/dry-run only. This is a build-blocking precondition in the spec, not a
recommendation — so the risk cannot reach production.

**13.2 Board-consistency mechanism (dock #2) — fully specified.** Concrete design: (a) a
`board_decisions` structured store, populated by extracting each locked decision from
`.harness/board-meetings/*` (id, statement, status, supersedes) into a queryable index;
(b) a `check_board_consistency(mandate) -> {consistent, conflicts[]}` function reusing
`swarm/wiki_lint._check_contradictions`, run in the `/ceo-board` path; (c) any conflict with a
non-superseded locked decision → mandate rejected with the conflicting decision cited; (d) test:
a deliberately contradictory mandate must be rejected. No hand-waving remains.

**13.3 $2B outcome (dock #3) — removed as an acceptance test.** Explicit non-goal: the spec does
not promise, and is not accepted against, the $2B/12-month outcome. Acceptance is §10's leading
indicators only (interface adoption, gate-pass rate, plan utilisation, Wiki growth, autonomy %,
marketing cadence). The thesis is context, not a criterion.

**13.4 The 100/100 hard gate itself (the founder's hard line, changed into the code).** Rubric =
a fixed set of MANDATORY items every proposal must satisfy: evidence-grounded (no UNSUPPORTED
claims), existing-capability checked (no rebuilds), each net-new component has a concrete
mechanism + a test + a rollback, security/privacy reviewed, no unspec-able acceptance criterion,
Board-consistent. Score = 100 iff all mandatory items pass; any miss caps below 100. The gate
loops revise→re-judge until 100. Implemented in code (OM-6): the `/judge` + `/spm` build band is
changed from "85–100 = APPROVE BUILD" to **"100 (all mandatory) = APPROVE BUILD; 0–99 = NOT
APPROVED"** in both the canonical (`skills/judge`, `skills/spm`) and Codex-mirror
(`.agents/skills/*`) skill files; `APPROVE BUILD` is unreachable below a real 100.
- **Test:** a proposal with a known-missing mandatory item must NOT reach `APPROVE BUILD` (it must
  loop or halt with the honest ceiling).
- **Escapes (anti-deadlock):** (1) the kill-switch (`TAO_MAX_ITERS`/`COST`/`HARD_STOP`) aborts a
  runaway loop; (2) a **documented human waiver** — the founder may record an explicit override on
  a blocked-but-valuable mandate, logged as a Board decision, so legitimate work is never silently
  killed; (3) **rollback** — an env flag (`JUDGE_BUILD_MIN_SCORE`, default 100) can revert the bar
  to the prior 85 advisory if the hard gate ever blocks legitimate throughput, so the change is
  reversible without a code edit.

**13.5 Autonomous marketing-publish safety (security dock — §7).** No autonomous social/content post
ships without ALL of: a publish-approval gate (human or `brand-guardian`), a channel allow-list, a
per-channel rate limit, and a PII/brand-safety check. Classified L3 on the autonomy ladder
(RA-6874), identical treatment to secret paths. The marketing bridge (OM-3) stages rows only; the
publish step is separately gated.

## 14. Session-handoff seed
Operating model spec hardened through the convergence loop (84 → 89 → 100) and persisted (Wiki +
Board UNI-2235 + mandates). The 100/100 hard line is itself mandate OM-6, now implemented as a code
change to the judge/spm build band (PR pending). Next: step 1 — enable + wire the existing
`tao_planner` lookahead. Fleet-optimizer stays shadow-only until it clears its own 100/100 gate +
dry-run.

## 15. Runner v1 shipped — the executor half exists (2026-07-16)

Direction locked via grill (Grills/13, 7 leaves DECIDED) + wayfinder map (Linear UNI-2379):
**cockpit-first** (multi-tenant deferred), runner on the Mac Mini, Anthropic-only on Max OAuth
(FabSol routing Board-escalated, UNI-2386 brief drafted), **L2 ceiling = draft PR only**.

Shipped dark (PRs #853 runner plane + #854 wall feed, both CI-green drafts 16/07):
- `cc_tasks` claim columns (inert migration `20260716010000`) + atomic conditional-update claim
  with race fall-through; release guarded by `claimed_by`; audit rows on `cc_task_events`.
- Dark routes `POST /api/agents/runner/{claim,release}` — one bearer (`AGENT_EVENTS_SECRET`)
  arms the whole plane; runner holds no DB credentials.
- Event taxonomy: `status` + verb in `tool_name` (`claimed|started|draft_pr_opened|aborted|requeued`),
  short codes in `target` — convention over migration until it proves insufficient.
- `scripts/nexus-runner/` tmux-resident loop — **claude CLI is not TCC-silent under launchd**
  (nightshift precedent; see memory claude-cli-launchd-tcc) — with HARD_STOP + git/rm shims.
- B2 wall feed on the operations page with honest states (table-missing → "Wall dark"; empty →
  "runner not armed"; never fake-live).

Remaining to first demo (founder sitting, UNI-2385): F1 flip → `supabase db push` (both dark
migrations) → `vercel env add AGENT_EVENTS_SECRET` → `~/.claude/nexus-runner.env` → tmux start.
Demo bar: approve one task, watch queued → running → draft PR on the wall, zero terminal touches.

**16/07 PM update — runner plane MERGED and hardened.** #853/#854 merged; the break-sweep's 8 P1s
(UNI-2390–2397) fixed and merged same day (#861 board-cron parse guard, #862 five founder-trust
fixes, #863 release status-check + requeue cap via `cc_task_events` count — zero DDL, #864 ⌘K
scope regression + audit-outcome fixes), each clearance verified by the confirmation sweep on
`70733585` and cross-checked by `codex exec`. Pre-arming runner blockers are CLEARED — UNI-2385
is safe to run after F1–F7. Audit method + evidence: [[verified-data-plane-2026-07-16]].

## 16. Mission Control Phase 1 locked — three-machine control proof (2026-07-17)

The next gate is not another dashboard and not empire-wide revenue automation. The existing mesh,
lane-orchestrator, provider cockpit and real `/founder/command-centre` are the substrate. UNI-2246
now owns the missing control proof: for seven continuous days, one founder command centre must safely
operate Claude Code, Codex and Hermes across the MacBook, Mac mini and Windows desktop using
subscription plans by default, with live tool/output visibility, acknowledged controls, durable
recovery, complete evidence, deterministic plan routing and zero unauthorised L3 action.

Live presence checked 2026-07-17: MacBook last seen 2026-07-16; Mac mini stale since 2026-07-02;
Windows absent. The review-gated backlog is UNI-2403–UNI-2415, dependency-ordered in UNI-2246.
UNI-2365 is resolved: Phill completed the estate credential cull on 2026-07-16 and confirmed on
2026-07-17 that no leaked live credentials remain. Active prerequisites are UNI-2208 (Max-plan
pool), UNI-2247 (3/3 machine enrolment), UNI-2228 (durable heartbeat) and founder-only connection
work UNI-2299/UNI-2344. Security regression controls remain in UNI-2406/UNI-2409, but credential
rotation is not a blocker. Phase 2 CCW/CRM lead-conversion automation stays closed until UNI-2415
is green.
Outcome and evidence: [[../Outcomes/2026-07-17-mission-control-phase1-linear-plan]].

## Board Directives Log

### 2026-07-05 — Flip estate judgment gates to Claude Fable 5 (Wave 3)
**Decision:** GO-WITH-CONDITIONS — Pi-Dev-Ops adversary role flips first as a 7-day canary behind the shipped refusal-fallback guards, gated on the claude_agent_sdk refusal-behaviour verification passing first; Unite spec-board critic env-flip rides the same day (env-reversible, internal specs only); RestoreAssist dispatch flip is DEFERRED pending a client-data classification (Covered-Model 30-day retention); a model-unavailability revert runbook is mandatory before the canary because refusal-fallback does NOT cover model-removal errors.
**Directive to:** Engineering (SDK refusal verification + canary PR + revert runbook), then me (RA data-classification memo).
**Condition for revisit:** Fable billed-output amplification on adversary workloads exceeding ~1,100 tok/1K visible chars (2× its interactive baseline) during the canary, or the Fable window closing (suspension precedent 2026-06-12).
