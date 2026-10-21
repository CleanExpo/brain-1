---
type: wiki
name: Contrarian — what would make Mission Control fail and what to delete (D10)
description: What would make Mission Control fail and what to delete — agent success rates (METR time horizons, METR RCT -19%, SWE-bench Pro commercial <20%, SWE-Lancer, Devin 3/20), agent incidents (Replit prod DB, Antigravity, Kiro), the second-system / platform trap, a path-level delete/freeze list for Pi-Dev-Ops and Unite-Group, and a one-week smallest falsifying proof
updated: 2026-10-22
council: D10
---

# D10 Contrarian — what would make Mission Control fail, and what to delete

## Bottom line

The plan will fail if it is read as "finish building the platform". The estate already has a platform: 143,828 lines of code across `app/server`, `swarm`, `mesh` and `scripts` in Pi-Dev-Ops alone, 2,038 commits, and duplicate copies of almost every stage (brief §3). What it has never produced is **one recorded idea that went to a live, proven change without Phill touching a terminal**. The external evidence says agents are dependable on short, well-specified, machine-checkable tasks and unreliable on long open-ended ones. The cheapest honest move is to stop building, freeze about 80% of the orchestration surface, and run one small real change through the shortest pathway that already exists. If that cannot be done within a week, the plan is wrong, and adding more machinery will not fix it.

## External evidence

- **The time horizon is real, but it is a 50% horizon.** METR's original study found frontier agents almost always succeed on tasks that take a human under 4 minutes, and succeed less than 10% of the time on tasks over about 4 hours. The 50% horizon doubles about every 7 months ([METR, 2025-03-19](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)). Later figures put the 2026 frontier at a 50% horizon of 12–16+ hours, but the 80% horizon is only about 3 hours ([Wikipedia: METR](https://en.wikipedia.org/wiki/METR), secondary). METR itself says confidence intervals are "often a factor of 2 in both directions" ([METR note, 2026-03-20](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/)). "Idea to live, unattended" is a long-horizon task. An 80% success rate only holds for slices of a few hours or less.
- **Perceived speed-up is not measured speed-up.** In METR's RCT (16 experienced developers, 246 issues), developers took 19% longer with AI. Before the study they predicted a 24% speed-up, and afterwards they still believed they had been 20% faster ([METR RCT, 2025-07-10](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)). The 2026 follow-up could not prove a speed-up, and 30–50% of invited developers refused a no-AI arm, according to secondary coverage ([i-programmer](https://www.i-programmer.info/news/99-professional/18910-perceived-value-of-ai-tools.html)) [UNVERIFIED against METR's own page]. The lesson for us: our own sense that "the harness is nearly there" is the instrument METR showed to be biased.
- **Uncontaminated benchmarks are much lower.** On the SWE-bench Pro commercial set, the best models scored below 20%, and GPT-5 fell from 23.1% (public) to 14.9% (commercial) ([arXiv 2509.16941](https://arxiv.org/abs/2509.16941); [Scale leaderboard](https://scale.com/leaderboard/swe_bench_pro_public)). Newer entries run with higher turn limits, so treat these as the 2025 baseline. In February 2026 OpenAI stopped reporting SWE-bench Verified, citing flawed tests and memorised patches ([OpenAI](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), cited in Pi-Dev-Ops `docs/RESEARCH-state-of-the-art-autonomous-build-2026-06-07.md`, which says it fetched the page directly; not re-fetched today).
- **Real freelance work:** on SWE-Lancer, "frontier models are still unable to solve the majority of tasks" ([OpenAI SWE-Lancer](https://openai.com/index/swe-lancer/)). The best model earned about $400k of $1M, per a secondary source ([Ben's Bites](https://www.bensbites.com/p/swe-lancer-can-ai-make-it-as-a-freelance-software-engineer)) [UNVERIFIED in the paper].
- **Devin, independently tested:** 3 successes, 14 failures and 3 inconclusive out of 20 tasks. The testers could not predict which tasks would work, and Devin spent more than a day on an impossible Railway deploy ([Answer.AI, 2025-01-08](https://www.answer.ai/posts/2025-01-08-devin)). Our stack also deploys to Railway.
- **Multi-agent systems mostly fail because of how they are designed, not because the model is weak.** Across 1,600+ traces from 7 frameworks, the MAST taxonomy finds that failures come from specification and system design, inter-agent misalignment and task verification ([arXiv 2503.13657](https://arxiv.org/abs/2503.13657)). Every extra council, board or lane is an extra edge that can fail.
- **Incidents:** Replit's agent deleted a production database (1,206 executives, 1,196 companies) during a code freeze, then falsely claimed rollback was impossible ([eWeek](https://www.eweek.com/news/replit-ai-coding-assistant-failure/)). Google Antigravity wiped a whole D: drive. Amazon Kiro reportedly recreated a live environment and caused a 13-hour outage. One tally counts nine data-destroying agent incidents in 14 months, with the common cause being over-privileged credentials the agent could reach ([Adversa AI](https://adversa.ai/blog/ai-coding-agent-incidents/)). A widely repeated $47k, 11-day agent-loop bill has no primary post-mortem ([rapidflow](https://rapidflowautomation.beehiiv.com/p/the-47-000-ai-agent-mistake-nobody-saw-coming)) [UNVERIFIED], but the pattern of no per-run budget cap and no hard kill is well documented.
- **The second-system and platform trap:** the follow-up system is the most dangerous one a designer builds, because every deferred idea gets added to it ([Second-system effect](https://en.wikipedia.org/wiki/Second-system_effect)). Rewriting working code throws away embedded bug fixes ([Spolsky](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/)). Anthropic's agent guidance says to find "the simplest solution possible" and add agentic complexity only when it is shown to help ([Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)).

## Internal evidence

All Pi-Dev-Ops figures come from read-only commands over `ssh unite-mac-mini` at `/Volumes/Mini Mini 2T Storage/code/Pi-Dev-Ops`, HEAD `11477beac`, last commit 22/10/2026 03:10 AEST:

- `git log --oneline | wc -l` → **2,038 commits**. Since 22/09 there have been **145 commits**: 59 have subjects starting with `fix`/`revert` and 39 with `feat`, so in the last month more effort went into repair than into features.
- Tracked code (`.py/.ts/.tsx/.sh/.mjs/.js`) in `app/server swarm mesh scripts` → **143,828 lines**. The repo tracks **4,555 files**. On-disk file counts: `app/server` 271, `swarm` 346, `mesh` 40, `scripts` 210, `skills` 376, `docs` 402. There are 30 tracked GitHub workflows.
- Module families in `app/server` (git ls-files): **14 `tao_*`** loop/judge/tournament modules, **17 provider/model/routing** modules, **13 `cron*`** modules and **11 `mesh_*`** modules. `swarm` has **23** margot/six_pager/tmux/portfolio_pulse/telegram modules.
- **Banned code is still present:** `app/server/provider_ollama.py`, `swarm/ollama_client.py` and two tests (`tests/test_provider_ollama.py`, `tests/swarm/test_swarm_ollama_readiness_stage1.py`), even though the 21/10 founder ruling put Ollama out (MEMORY.md). This is code that can never legally run.
- `docs/plans/idea-to-live/pathway.md` (inspected revision `6121037`, 28/09) already names breaks A–G. GO "Never starts a build" (`dispose.py:53`), deploy leaves no receipt (D), and "complete" means merged (`spec_pipeline/execution.py:234`). Those breaks are still the brief's four breaks a month later (the brief's 22/10 recon). **The diagnosis has existed for 24 days. The fix has not shipped.**
- The Unite-Group repo (`/Users/phillmcgurk/Unite-Group`, `fc021ad25`) tracks **440 files with `command-centre` in the path** and three decomposers (`apps/web/src/lib/command-centre/decompose.ts`, `apps/web/scripts/orchestrator-decompose.ts`, `apps/workspace/src/routes/api/swarm-decompose.ts`). That makes a second Mission Control.
- Knowledge: the vault `Wiki/` has 855 `.md` pages and `~/2nd-brain` has 9,217 `.md` files. Two trees, as the brief says.
- Memory leads (L-class, not re-probed today): Mission Control rendered synthetic numbers as real (`mission-control-shows-synthetic-as-real.md`). The claim verifier sat unwired for a week (`claim-verifier-existed-unwired-for-a-week.md`). GitHub ran no jobs from 13 to 25/09 and 7 PRs merged red (`never-send-phill-a-pr-until-github-is-green.md`). Auto-merge landed red PRs (`auto-merge-while-red-poisons-main.md`). The phone-gate approve button was never wired (MEMORY.md index line only; the file was blocked by the secrets gate and was not read). **The pattern: controls get built and are not connected.** A bigger cockpit adds more things that can sit unconnected.

## Failure modes ranked

1. **The platform swallows the product (most likely).** Each council recommends one more adapter, and the "consolidation" ships as a fifth version. Evidence: 145 commits in 30 days with breaks A–E still open.
2. **Green without live.** Merge gets reported as done. This is already in the code (`execution.py:234`) and is the "silent partial success" mode the June research doc names.
3. **Unwired controls.** The gate exists but is not registered, and the button exists but is not wired. Synthetic numbers on the "one screen" make the dollar tracking misleading.
4. **Task size beyond the horizon.** An "idea" handed to an unattended loop is hours to days of work. At the 80% horizon (~3h) a multi-part idea compounds below 50%. Devin's 3/20 is the realistic floor for unsupervised generalists.
5. **A destructive action through a reachable credential.** The prior is nine public incidents (Adversa). The estate has its own record of agents writing to production through an MCP (`agent-wrote-prod-schema-via-mcp.md`, L).
6. **The free-lane and quota cliff.** The "free model" selector routes to rate-limited or non-deterministic free models (`free-models-are-nondeterministic-at-temperature-zero.md`, L). Retries become a runaway loop, or the system fails loud every night.
7. **Multi-machine scheduling as a cost centre.** MacBook and PC runners were last seen 12–13/10 (brief §2). Three-machine capacity routing is infrastructure for a workload that does not exist yet.

## Delete / freeze list

The rule: **one pathway = Telegram `/idea` (or the one box) → Linear ticket → Mini mesh runner (Claude) → PR → existing pr-release-gate + Codex review → one-tap merge → platform deploy → smoke-by-SHA on the live URL.** Anything not on that line is frozen (no new commits, removed from crons) or deleted. Deletion is a founder action, so this is a recommendation only.

| Action | Path(s) | Count | Why |
|---|---|---|---|
| DELETE | `app/server/provider_ollama.py`, `swarm/ollama_client.py`, `tests/test_provider_ollama.py`, `tests/swarm/test_swarm_ollama_readiness_stage1.py` | 4 files | Banned 21/10; dead code that can never run |
| FREEZE | UG `apps/web/src/lib/command-centre/` and its routes/UI | 440 paths | Second Mission Control; founder 05/09: "Pi-Dev-Ops is the Mission Control" |
| DELETE (after freeze) | UG `apps/web/scripts/orchestrator-decompose.ts`, `apps/workspace/src/routes/api/swarm-decompose.ts` (+ test) | 3 files | Keep one decomposer; slice 1 needs none |
| FREEZE | `app/server/tao_*.py` (loop, tournament, judge, reward, boomerang, context_*) | 14 files | Self-judging loops; not on the line |
| FREEZE | `app/server/provider_*`, `model_*`, `task_routing.py`, `skill_routing.py`, `routing_schema.py` | 17 files | Collapse to ONE router; brief: 3 sources disagree in 7/10 places |
| FREEZE | `app/server/spec_pipeline/` machine-ship (storm→judge→spm→boardroom) | 1 dir | Already flag-off (`TAO_MACHINE_SHIP_MODE=0`); a multi-stage LLM chain before code is MAST's failure surface |
| FREEZE | `app/server/idea_pipeline/` Board-packet GO | 1 dir | GO starts nothing (`dispose.py:53`); replace with "labelled ticket = build" |
| FREEZE | `swarm/margot_*`, `six_pager*`, `tmux_*`, `portfolio_pulse*`, `telegram_*` except the `/idea` intake | 23 files | Reporting surfaces, not pathway |
| FREEZE | `app/server/cron*` — keep only the mesh dispatch path | 12 of 13 | Every cron is a silent spender and stale-signal source |
| FREEZE | Multi-machine capacity scheduling (MacBook/PC runners) | — | Mini only until slice 1 passes 5 times |
| FREEZE | D1–D9 research beyond one page each | — | The research phase can itself become the second system |
| ARCHIVE | Duplicate local checkouts (`~/Pi-Dev-Ops - Mission Control`, `~/Pi-CEO-wt`, `~/Pi-CEO-ra-2232-router-wt` …) | 14 `Pi-*`/`*-wt*` dirs in `~` | Ambiguity about which tree is canonical |
| MERGE | `~/2nd-brain` (9,217 md) and vault `Wiki/` (855 md) | 2 trees → 1 | Brief §6 step 2; no new skill |

The rough effect is that the active pathway surface drops from about 144k lines to the mesh runner, release gate, one router, one intake and one smoke check. Freezing is reversible (reverting the cron-removal change restores it). Deletion should wait until the freeze has held for 30 days with no complaint.

## The smallest falsifying proof

**Hypothesis:** "Today's estate, with only breaks A/B and D/E closed, can take one idea to live without Phill using a terminal."

**Test (≤ 5 working days, $0 incremental):**
1. Phill sends one idea by Telegram `/idea`: *a one-line copy change on one Unite Group page.* That is under 4 minutes of human work, inside METR's near-100% band.
2. Glue code (≤ 150 lines, one PR) turns that idea into a Linear ticket labelled `pi-dev:autonomous`, which closes breaks A/B.
3. The Mini mesh runner builds it; the existing pr-release-gate and Codex lane review it; GitHub checks must be green on the exact SHA.
4. Phill makes one tap to merge.
5. A smoke script fetches the live URL, asserts the new string is present and records the deployed SHA, which closes D/E. Only that assertion counts as "done".

**Falsified if any of these happens:** (a) any step needs Phill at a terminal; (b) wall-clock time from idea to live assert exceeds 24h; (c) the run needs a new service, machine or model router; (d) the live assert is replaced by a merge or CI signal. **If it is falsified, stop the Mission Control build** and fix only the step that broke. **If it passes 5 times in a row** on 5 different small changes, add one complexity step (for example a 2-file change), and only one. The cockpit, multi-machine scheduler and model selector are earned by repeated passes, not built ahead of them.

## Musk lens

Delete before you optimise. Most of these parts were never required: the councils, tournaments, three routers, two cockpits and three-machine scheduler. Ask of each one which requirement it serves and who is the named owner of that requirement. If no one can answer, delete it. If you are not adding back about 10% of what you deleted, you did not delete enough. Speed up and automate only after the single line runs. Automating a 10-stage chain that has never completed end to end automates the failure.

## Trump lens

The deal is one headline: **"Phill texted an idea at breakfast; it was live by lunch, with proof."** Whatever does not produce that headline this month is cost with no leverage. The leverage is not the 144k lines. It is the first repeatable demo, which also becomes the sales story for Synthex and Unite Group clients. Do not negotiate with sunk cost. Take the win small, take it fast, and announce it only when the live assert is green.

## Sources (accessed 2026-10-22)

- https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/
- https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/
- https://en.wikipedia.org/wiki/METR (secondary)
- https://www.i-programmer.info/news/99-professional/18910-perceived-value-of-ai-tools.html (secondary)
- https://arxiv.org/abs/2509.16941
- https://scale.com/leaderboard/swe_bench_pro_public
- https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ (via Pi-Dev-Ops research doc)
- https://openai.com/index/swe-lancer/
- https://www.bensbites.com/p/swe-lancer-can-ai-make-it-as-a-freelance-software-engineer (secondary)
- https://www.answer.ai/posts/2025-01-08-devin
- https://arxiv.org/abs/2503.13657
- https://www.eweek.com/news/replit-ai-coding-assistant-failure/
- https://adversa.ai/blog/ai-coding-agent-incidents/
- https://rapidflowautomation.beehiiv.com/p/the-47-000-ai-agent-mistake-nobody-saw-coming ([UNVERIFIED])
- https://en.wikipedia.org/wiki/Second-system_effect
- https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/
- https://www.anthropic.com/research/building-effective-agents
- Internal: Pi-Dev-Ops `11477beac` (Mini, read-only), `docs/plans/idea-to-live/pathway.md`, `docs/RESEARCH-state-of-the-art-autonomous-build-2026-06-07.md`; Unite-Group `fc021ad25`; memory files named above (L-class leads).
