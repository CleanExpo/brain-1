# Max-Plan Efficiency — Investigation Finding (2026-07-13)

**Status: DIAGNOSIS COMPLETE — build decision is FOUNDER-GATED (auth + ToS-sensitive).**
Closes the last open agent-actionable item of the 2026-07-12 ecosystem overhaul.

## The founder's question
"Use the Max Plans efficiently — it's a mini racing a Bugatti." Investigate whether the harness spends its Anthropic capacity well across the *several* Max subscriptions.

## What the harness does well (NOT the problem)
Model routing is already strong — two cooperating layers in Pi-Dev-Ops:
- **`app/server/provider_router.py`** — role→tier: Anthropic **top** (Opus: planner/orchestrator/board/debate), Anthropic **mid** (Sonnet: generator/evaluator), OpenRouter **cheap** (margot-casual/intent/monitor). Per-role env overrides.
- **`swarm/model_router.py`** — 4-tier fallback ladder (FRONTIER/WORKING/REMEDIAL/LOCAL) that degrades Anthropic→OpenRouter→Ollama when a provider is rate-limited/down.
- **`.harness/config.yaml`** — Opus **hardwired** to only 2 roles (planner + orchestrator; +adversary for pre-push review). Everything else Sonnet/Haiku. `budget.assert_model_allowed()` enforces it.
- **1h prompt caching** enabled (`ENABLE_PROMPT_CACHING_1H`); cheap work already offloaded to OpenRouter.

So the *model-per-role* dial is well-tuned. That is not where the waste is.

## The actual gap — single-account Anthropic auth
Every Anthropic call authenticates through **ONE** Max-subscription OAuth credential:
- `app/server/session_sdk.py:266` deliberately **pops `ANTHROPIC_API_KEY`** when empty or when it's an `sk-ant-oat01-` OAuth token, so the Claude Agent SDK falls back to the single `claude setup-token` credential in `~/.claude/`.
- There is **no account pool, no rotation, no round-robin** across the multiple Max plans for Anthropic.
  - The only "account pool" in the tree is a *single OpenRouter* pool — `tier0_lane.py:60`: "one global OpenRouter account pool (keys do NOT stack)."
  - The only round-robin is *mesh host* selection — `mesh.py:251` (machines, not accounts).

**Consequence:** when that one Max account hits its 5-hour or weekly cap, the whole fleet stalls while the other Max subscriptions sit idle. That is the "Bugatti idling" the founder felt — capacity the estate is paying for but not using.

## Why this is founder-gated, not an autonomous build
1. **Auth-touching + off-box.** The Max OAuth credentials live on the orchestrator host (the mini), not this CLI Mac (`~/.claude/.credentials.json` absent here). Wiring a credential pool means handling multiple real OAuth tokens.
2. **ToS-sensitive.** Max plans are per-user subscriptions. Programmatically pooling/round-robining several Max accounts to serve one automated fleet is **not a supported pattern** and may breach Anthropic's Terms. This is a business/compliance decision the founder must make with eyes open — not something an agent should silently ship.
3. **Half-measures make it worse.** A naive rotator that trips a per-account abuse flag could get an account limited/suspended, costing more than it saves.

## Options for the founder (recommendation first)
1. **RECOMMENDED — put heavy automated/batch load on the Anthropic API (pay-as-you-go, or Console/Team), keep Max for interactive/dev use.** This is the ToS-clean way to add capacity: the API is *designed* for programmatic fleets, stacks cleanly, and the routers already support an API key (just set `ANTHROPIC_API_KEY` and the pop-logic leaves it in place). Spend is metered but legitimate and observable via the existing `claude_api_costs` table.
2. **Confirm-with-Anthropic account pooling.** If Anthropic confirms multi-Max pooling is acceptable for this use, *then* build a credential-pool selector (mirror the mesh round-robin, but over `~/.claude` credential sets, with per-account cap tracking). Only after written OK.
3. **Do nothing / accept the cap.** If current single-account throughput is actually sufficient most weeks, the simplest option — revisit only when stalls become frequent.

## Bottom line
The model-routing layer is not the bottleneck and needs no work. The one lever left is **adding Anthropic capacity**, and the ToS-clean lever is the **API (option 1)**, not pooling Max plans. Founder call.

See [[ecosystem-overhaul-2026-07-12]]. Related: [[model-routing-claude-first]], [[no-openrouter-key-on-mac]].
