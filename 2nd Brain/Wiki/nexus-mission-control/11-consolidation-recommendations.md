---
type: wiki
name: Consolidation — which duplicate implementation survives (Board ruling)
description: Board ruling on which duplicate implementation survives consolidation for Mission Control: one mission control, one intake, one decomposer, one task queue, one model router, one review runner, one kill switch, one docs fetcher, the four breaks in order, first falsifying proof
updated: 2026-10-22
status: ratified 2026-10-22 (founder: "commit to the consolidation") — see Decisions/2026-10-22-mission-control-consolidation
---

# Consolidation: the Board ruling (22/10/2026)

The seats are sourced reasoning emulations, not the real people. Chair A uses a "Musk" first-principles lens and Chair B a "Trump" leverage lens. CTO, CFO, Contrarian (D10), Founder-UX (D9) and Safety (D7) sit as named seats. Founder law (cost, bans, SSD, founder-gated merge/prod/spend/secrets/deletes) was not debated.

## Ruling in one paragraph

Build nothing new until one idea has gone live with proof. Most of the pipeline already exists two or three times ([[00-brief]] §3). The diagnosis has been written down for 24 days and still has not been fixed ([[10-contrarian-delete-list]]). So the Board picks one survivor per duplicate and freezes the rest; freezing can be undone, deleting is up to Phill. It then closes the four breaks in this order: idea to build, live proof, honest cost, machine-and-model choice. First test: one copy change on one Unite Group page goes from Telegram to live in 24 hours, with Phill using no terminal and tapping once. If that fails, the Mission Control build stops and only the broken step gets fixed. Headline (Chair B): "Texted at breakfast, live by lunch, with proof, $0 extra."

## Duplicate families — one row each

| Family | Candidates (paths) | Survivor | Retire/freeze | Why | Evidence page |
|---|---|---|---|---|---|
| Mission Control | PDO `/control`; UG `apps/web/src/lib/command-centre/` (440 paths) | PDO `/control` (founder 22/10) | Freeze UG command-centre; hide 12 tabs behind one screen, without rebuilding the UI yet | One cockpit; founder already ruled | [[09-founder-cockpit-ux]], [[10-contrarian-delete-list]] |
| intake | PDO `app/server/idea_pipeline/`; Telegram `/idea`; `/control/goal`; UG command-centre | One intake record: a Linear ticket labelled `pi-dev:autonomous` that inserts a `mesh_work_claims` row. Doors: Telegram `/idea` now; `/control` box (the Goal tab) writes the same record later | Freeze `idea_pipeline` Board-packet GO (`dispose.py:53` starts nothing); freeze UG intake | Of the four intakes, none reaches a build. A labelled ticket is the build signal | [[02-orchestration-multi-machine]], [[10-contrarian-delete-list]] |
| decomposer | PDO `plan_lane`, `app/server/spec_pipeline/`; UG `command-centre/decompose.ts`, `apps/web/scripts/orchestrator-decompose.ts`, `apps/workspace/src/routes/api/swarm-decompose.ts` | PDO `plan_lane` (not used in slice 1) | Freeze `spec_pipeline` machine-ship (already `TAO_MACHINE_SHIP_MODE=0`); freeze all three UG decomposers; delete two later (founder) | A chain of several LLM stages before any code is where MAST finds failures; slice 1 needs no split | [[10-contrarian-delete-list]] |
| task queue | Supabase `mesh_work_claims` / `mesh_run_records` / `mesh_machines`; UG command-centre queue | Mesh claim table | UG and `/control` read and write that table only | Already paid for, holds claims, reaper and journal; adopting an engine would add a third queue | [[02-orchestration-multi-machine]] |
| model router | Three routing sources that disagree in 7 of 10 places; PDO `app/server/provider_*`, `model_*`, `task_routing.py`, `skill_routing.py`, `routing_schema.py`; env-var quota in `provider-usage.ts` | One PDO router running the D3 selector table and reading the `lane_availability` view. Which file carries it is picked from the code at build time | Freeze the 17 router modules; delete `provider_ollama.py`, `swarm/ollama_client.py` and their two tests (banned code, founder delete) | Slice 1 is Claude on the Mini only; the router is earned later | [[03-model-fabric]], [[08-telemetry-cost]], [[10-contrarian-delete-list]] |
| review runner | `pr-release-gate`; Codex lane; `tao_*` judge/tournament loops | `pr-release-gate` with Codex (`gpt-6.1-sol`, own-machine login) as the cross-vendor reviewer | Freeze the 14 `app/server/tao_*` modules | Review is a vote that gates merge. It never counts toward LIVE | [[06-quality-gates-live-proof]], [[03-model-fabric]] |
| kill switch | `TAO_MAX_COST_USD` + `~/.claude/HARD_STOP`; Telegram swarm switch | One HALT record `{on, by, at, reason}` read before every step. Slice 1: `~/.claude/HARD_STOP`, read by the mesh runner before each dispatch | Fold the Telegram switch and cost cap into it as writers | Two switches means neither one is trusted; if HALT can't be read, the system treats it as halted | [[07-safety-governance]] |
| docs fetcher | Vault `Wiki/vendor-docs/`; Mission Control `llm_docs_sync`; Mini weekly scout (`feat/vendor-docs-weekly`) | Vault `Wiki/vendor-docs/` (official, dated sources), served by `nexus-recall` → `brain.js find` | Retire `llm_docs_sync`; the scout keeps only its schedule and writes into the vault | Index first, one section, then drop. Copying vendor docs into three places just duplicates them | [[05-knowledge-second-brain]], [[12-canonical-brain-tree]] |

## The four breaks, in build order

1. **Break (a): idea box to executing build.**
   - What closes it: an intake write that a runner actually claims.
   - Smallest slice: at most 150 lines of glue, Telegram `/idea` → labelled Linear ticket → `mesh_work_claims` insert, with dispatch ON for one repo on the Mini only.
   - Proven live: a real `/idea` message produces a claim, the Mini runner picks it up, and a PR opens whose run record names the idea.
   - Pages: [[02-orchestration-multi-machine]], [[10-contrarian-delete-list]].
2. **Break (c): live proof before "done".**
   - What closes it: the live-proof contract.
   - Smallest slice: a `/api/version` route on the chosen site plus a poller that waits until Vercel `gitSource.sha` equals `merge_sha`. Then a behaviour probe, written before the build, that failed on the old SHA, must pass on the new one. Today's "complete on merge" (`spec_pipeline/execution.py:234`) becomes `MERGED`.
   - Proven live: a GitHub deployment status and a run record both hold the SHA, the probe output and timestamps. A timeout reads UNPROVEN, never pass.
   - Page: [[06-quality-gates-live-proof]].
3. **Break (d): one honest cost view.**
   - Smallest slice: a Supabase `llm_events` table, a `quota_snapshots` table and a `lane_availability` view, with Claude Code OpenTelemetry switched on for the Mini. Every number carries its source and age. Subscription lanes show tokens, never dollars. A missing value shows "Not known yet", and seed rows are never added into totals.
   - Proven live: the proof run's page shows real token rows from the Mini. A deliberately killed probe renders "unknown", not zero. Track "quota per shipped change" from here.
   - Pages: [[08-telemetry-cost]], [[04-token-economy]], [[09-founder-cockpit-ux]].
4. **Break (b): machine and model chosen together from live capacity.**
   - What closes it: a capacity ledger (machine, agent, account, free slots, "capped until") feeding the D3 rules, failing loud and never falling back to paid.
   - Precondition: the MacBook and PC heartbeat again (last seen 12–13/10), and slice 1 has passed 5 times.
   - Proven live: a capped account is skipped and the run lands on another subscription lane, or it stops with a stated reason. The run never touches a paid lane.
   - Pages: [[02-orchestration-multi-machine]], [[03-model-fabric]].

## The first falsifying proof

- **Idea:** Phill texts `/idea` with a one-line copy change on one Unite Group page. That is less than 4 minutes of human work, which is METR's near-certain band.
- **Path:** labelled Linear ticket → Mini mesh runner (Claude, own login, unmodified CLI) → PR → `pr-release-gate` + Codex review → GitHub checks green on the exact SHA → Phill's one tap, which per founder 22/10 covers merge and go-live → the poller confirms the SHA is serving → a script fetches the live URL and checks the new string is there.
- **The tap:** if the Telegram approval card is still unwired, the tap is GitHub's merge button on his phone. That is not a terminal.
- **Pass:** the live check sees the new string at `merge_sha` within 24h, with zero terminal steps, no new service, machine, router or spend, and the run's machine, model and tokens recorded.
- **Fail:** any terminal step, more than 24h, a new component needed, or the live check replaced by a merge or CI signal.
- **If it fails:** stop all Mission Control build work, including cockpit UI, router, HALT expansion, multi-machine scheduling and research beyond one page each, and fix only the step that broke.
- **If it passes 5 times in a row:** add one complexity step only.
- Pages: [[10-contrarian-delete-list]], [[06-quality-gates-live-proof]].

## What we will NOT build

Chair A's delete list, merged with D10. FREEZE means no new commits and removed from crons, which can be undone. DELETE means founder-only, after 30 days frozen with no complaint.

- **No** bespoke coding agent and no prompt-to-UI features. Claude Code and Codex are the executors ([[01-market-idea-to-live-products]]).
- **No** workflow engine (Temporal, Inngest, Hatchet) and no observability SaaS ([[02-orchestration-multi-machine]], [[08-telemetry-cost]]).
- **No** canary platform, flags system or Rolling Releases in slice 1 ([[06-quality-gates-live-proof]]).
- **No** vector database, docs server or new skill. `nexus-recall` gets a freshness warning and citations, nothing more ([[05-knowledge-second-brain]]).
- **No** xAI, Mistral or Qwen adapters in v1, no quota scraper, and no reading or replaying of subscription tokens ([[03-model-fabric]]).
- **FREEZE:**
  - UG command-centre
  - `tao_*` (14 modules)
  - 17 router modules
  - `spec_pipeline` machine-ship
  - `idea_pipeline` GO
  - 23 swarm reporting modules (`margot_*`, `six_pager*`, `tmux_*`, `portfolio_pulse*`, and every `telegram_*` module except `/idea`)
  - 12 of 13 `cron*` modules
  - multi-machine scheduling
  - D1–D9 follow-up research
- **ARCHIVE:** 14 duplicate `Pi-*`/`*-wt*` checkouts.
- **DELETE (founder):** the four Ollama files, then two UG decomposers after the freeze.

## Dissent

- **CTO (against Contrarian):** wanted the capacity ledger and HALT record built with slice 1, since retrofitting costs more. Overruled: a scheduler over one live machine "is not a fleet" ([[02-orchestration-multi-machine]]).
- **Safety:** objects to the GitHub-button fallback, because our own card is the only thing that binds Phill's approval to one SHA and expires it. The objection is recorded, not overruled. GitHub's required checks on the exact SHA and branch protection do that binding for slice 1. Wiring the Telegram return path is the first task after the proof passes ([[07-safety-governance]]).
- **Founder-UX:** a Telegram-door proof does not test the `/control` box Phill will actually use. Accepted as a gap. The second passing run uses the `/control` box as its door, since it writes the same record ([[09-founder-cockpit-ux]]).
- **CFO:** objects to unattended `claude -p` on Max until Anthropic confirms it is "ordinary, individual usage"; the risk is a ban, not a bill. Wants headless triage on the included Max API credits lane, which stops at zero ([[03-model-fabric]]). Partly accepted: proof runs capped at five.

## Founder decisions needed

1. **Run the falsifying proof on one Unite Group page this week, as specified above (Telegram door, GitHub button as the tap fallback)?** Recommendation: yes. If that site's production deploy is not triggered by the merge, your one tap must trigger go-live too. **Yes / No**
2. **Approve the FREEZE list, with deletes (the Ollama files first) deferred 30 days?** Recommendation: yes. Freezing can be undone; deletes stay your call one by one. **Yes / No**
3. **Ask Anthropic, through the contact link on its legal page, whether unattended `claude -p` on your own machines counts as ordinary use, and cap automated Max runs until it answers?** Recommendation: yes; one suspension costs more than the programme saves. **Yes / No**

## Sources

- [[00-brief]]
- [[01-market-idea-to-live-products]]
- [[02-orchestration-multi-machine]]
- [[03-model-fabric]]
- [[04-token-economy]]
- [[05-knowledge-second-brain]]
- [[06-quality-gates-live-proof]]
- [[07-safety-governance]]
- [[08-telemetry-cost]]
- [[09-founder-cockpit-ux]]
- [[10-contrarian-delete-list]]
- [[12-canonical-brain-tree]]

Paths and counts come from those pages (D10: Pi-Dev-Ops `11477beac`, Unite-Group `fc021ad25`), not re-probed by the Board; re-check at build time.
