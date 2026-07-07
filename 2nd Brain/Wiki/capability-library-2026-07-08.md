---
type: wiki
status: shaped
updated: 2026-07-08
tags:
  - capability-library
  - pi-dev-ops
  - mission-control
  - synthex
  - shipit
---

# Capability Library — from ingested knowledge to shippable estate capability

This is the estate's **capability library**: the layer that turns today's ingested source knowledge
(26 distilled pages) from passive notes into concrete, buildable capabilities embedded in
**Pi-Dev-Ops** (repo `CleanExpo/Pi-Dev-Ops`), surfaced in **Mission Control** (`dashboard/`), and
delivered through **Synthex Media**. Each entry is a `/nexus`-synthesised, outward-researched
capability brief (real frameworks + verified endpoints), mapped to an existing Pi-Dev-Ops surface it
*extends* (not greenfield), with atomic build steps written as agent-ready work.

**Shaping gate (binding).** Per vault CLAUDE.md Hard Rule 1 (*"no code writing without a grill
transcript"*) and the `ship-it` flow (file findings → **STOP for human go** → hand to
`ship-chain`/`tao-loop`), these capabilities are **shaping-ready, not build-approved**. Each must
pass **grill → `/judge` → `/spm`** before any code. The Linear epic filed from this library is
**Backlog**, gated — it does not auto-advance to `pm-core` build. The founder's "usable in the
Shipit phase agentically" is satisfied by *specced + queued + gate-ready*, which is what the Shipit
phase consumes.

## Tool-stack constraint (founder-locked 2026-07-08) — build only on what we have

Verified against 1Password (`op`, account `unite-groupnexus`) + installed CLIs. Specs must use
these; anything else is a **provisioning prerequisite**, not an assumption.

- **Provisioned (credential-backed):** Anthropic (`ANTHROPIC_API_KEY`), Supabase (full key set),
  Semrush (`SEMRUSH_API_KEY`), Vercel (`VERCEL_OIDC_TOKEN`). **ElevenLabs** in `~/.hermes/.env`
  (voice, REST). **Artlist AI Toolkit** (images, Nano Banana 2) via **`browser-harness`** — an
  in-browser substrate, **not an MCP/API** (`toolkit.artlist.io`). Secrets are brokered through
  **1Password CLI (`op`)** — inject via `op run`/`op inject`, never inline.
- **Gemini — PROVISIONED 2026-07-08** (founder added `GEMINI_API_KEY` to Vercel env for
  **Unite-Group, Synthex, Pi-Dev-Ops**). Live model IDs (ground-truthed at ai.google.dev):
  `gemini-3.5-flash` (GA, agentic/coding), `gemini-omni-flash` (video gen/editing — unblocks Cap 4
  video), `gemini-3.1-flash-image` = **Nano Banana 2** (same model Artlist wraps → an API image path
  now exists alongside the browser-harness one), `gemini-3.1-pro-preview`. *Presence per founder
  confirmation; not independently read (Vercel CLI dead-authed, MCP doesn't expose values) — build
  step verifies at runtime.*
- **NOT provisioned — do not assume; each needs a provisioning ticket first:** Blotato,
  Higgsfield (**banned — use Artlist**), Zapier (**banned — no third-party workflow tool adopted;
  build on our own MCP/skills**), OpenRouter, Z.ai/Zhipu, MiniMax.
- **CLI auth state:** Vercel CLI is stale (dead `zenithfresh25-1436`, parked) and `doctl` has no
  token — neither can read prod env until re-authed to `unite-group`. This blocks env-driven build
  steps until fixed.

## Status after the 2026-07-08 build session (real, verified)

- **Cap 5 (Prove-It Gate) — SHIPPED + LIVE on main.** Blocking golden-regression gate (PRs #525/#526/#527, epic RA-7009→RA-7014). Guards two surfaces that genuinely lacked regression cover: `provider_router` routing + `model_policy` Opus-allowlist/effort. Binary Sonnet judge calibrated 0% disagreement (30×3 runs). Mutation-proven non-vacuous.
- **Cap 1 (Model Router) — DE-SCOPED after /judge (RA-7010).** 3 of 4 proposed pieces already exist (`effort_for_role`+`ROLE_EFFORT`, threaded `task_class`, `cost_usd` telemetry); refusal-fallback is low-urgency (default off Fable); outage chain key-blocked. No unblocked high-leverage build remains — L0 default flip already shipped.
- **Caps 2 & 4 (Connector Fabric, Synthex Content) — BLOCKED on RA-7015 provisioning** (no posting tool; Gemini provisioned but Blotato/social not; keys/re-auth pending). Cap 4 image/voice slice buildable on Artlist+ElevenLabs when picked up.
- **Cap 3 (Mission Control Live Fleet) — the one genuinely unblocked remaining build** (libtmux + ambient auth, no keys). Non-trivial → needs grill → /judge → /spm before code.
- **Gate-widening: at a natural stop.** Other critical surfaces (kill-switch cost caps, webhook HMAC, `_safe_sid` path-traversal, auth) are already unit-tested; the senior-agent financial gates ($1k/$5k/$100) run on **synthetic providers** today, so guarding them has no live-money blast radius yet — forward-scaffolding only.

## The five capabilities

| # | Capability | Pi-Dev-Ops surface (git-verified) | Owning skill/agent | Effort |
|---|---|---|---|---|
| 1 | **Fable-Free Model Router** | `app/server/provider_router.py` | nexus tier-ladder + provider_router | M–L |
| 2 | **MCP Connector Fabric** | `mcp/` | connector-routing | M |
| 3 | **Mission Control Live Fleet** | `dashboard/` + `mesh/` | terminal-orchestrator + Hermes | M |
| 4 | **Synthex Content Engine** | `marketing-studio/` + `remotion-studio/` | Synthex (synthex-content-engine) | L |
| 5 | **Prove-It Gate** (eval + self-heal) | `.harness/` + ship-chain/tao-loop | tao-loop + qa-lead | L |

Cross-cutting dependency order: **1 (router) → 2 (fabric) → 3 (fleet)** are the runtime foundation;
**4 (content)** rides 2; **5 (gate)** wraps all of them and must land before any is called
"production". Capability 1 also *closes today's Fable-Free residual gaps* (OpenRouter SPOF, refusal
axis) — see [[fable-free-orchestration-2026-07-08]].

---

## 1. Fable-Free Model Router
**Outcome:** every estate call routes through one gateway that picks the cheapest model clearing the
task's quality bar, tunes effort, and survives both a Fable refusal and an Anthropic-wide outage —
no agent hard-codes a provider.

- **Extends:** `app/server/provider_router.py` (+ `provider_openrouter.py`) — already present.
- **Concrete build:** `litellm.Router` as the ordered-chain + cooldown + `cost-based-routing` engine
  (`fallbacks`/`cooldown_time`/`num_retries`, Redis for multi-instance). **Closes the OpenRouter
  SPOF** by using *direct-vendor Anthropic-compatible endpoints* — GLM-5.2 `https://api.z.ai/api/coding/paas/v4`,
  MiniMax-M3 `https://api.minimax.io/anthropic` — so the two workhorses are independent providers, not
  one shared router. Refusal axis (Fable carve-outs only) uses Anthropic server-side `fallbacks`
  (`anthropic-beta: server-side-fallback-2026-06-01`), which fires only on `stop_reason:"refusal"`.
  A `routing_policy.yaml` (cost/intelligence/taste + task_class→tier/effort, default effort `high`
  not `max`) is read by nexus and gated by `autonomy-ladder`.
- **Atomic steps:** (1) scaffold LiteLLM Router + `router.yaml` 3-tier model_list w/ AA cost figures;
  (2) wire the direct-vendor ordered outage chain (order 1/2/3, cooldown) — *the SPOF closure*;
  (3) refusal-axis handling on Fable routes + telemetry; (4) `routing_policy.yaml` read by nexus,
  autonomy-gated; (5) provision the long-lived Anthropic OAuth token + vendor keys (unblocks
  unattended); (6) Mission Control "Model Routing" panel (spend/task, fallback feed, $15/day burn).
- **Top risk:** silent quality regression from over-aggressive cost down-routing (no cheap oracle) —
  guardrail is per-task-class bar + autonomy-ladder block on irreversible actions. Unattended
  resilience is a false claim until step 5 (token) lands ([[anthropic_api_key_state]]).
- **Provisioning gap:** only Anthropic is provisioned. The outage chain's **OpenRouter / Z.ai /
  MiniMax keys are NOT in 1Password** — so L0 (Opus default) ships now, but the ordered failover
  chain is blocked on the provisioning ticket. Do not claim outage resilience until those keys exist.
- **Sources:** LiteLLM routing/reliability docs; Anthropic refusals-and-fallback; Z.ai + MiniMax
  Anthropic-compatible endpoints; Artificial Analysis index. Grounds:
  [[fable-free-orchestration-2026-07-08]], [[model-stack-glm-minimax-2026-06]],
  [[opus-fable-mode-skill-model-routing-herk-2026-07-08b-ingest]],
  [[fable-5-usage-cost-cheat-codes-chase-2026-07-08-ingest]].

## 2. MCP Connector Fabric
**Outcome:** one authenticated, health-monitored MCP endpoint that gives every agent (and Synthex)
hands to post to 9 social platforms, generate media, reach 9,000+ apps, and read deploys — without
per-integration rewiring.

- **Extends:** `mcp/` — already present.
- **Concrete build (reconciled to our stack):** a **FastMCP 2.0** proxy (`FastMCP.as_proxy()` +
  namespaced `mount()`) whose secrets are injected by **1Password (`op run`/`op inject`)** — not raw
  env, and **no Zapier** (banned). Connectors it fronts are limited to what we have provisioned:
  **Supabase** (full key set), **Vercel** (`VERCEL_OIDC_TOKEN`, read-only), **Semrush**; plus
  **ElevenLabs** (REST, hermes env) and **Artlist AI Toolkit** — but Artlist is a **browser-harness**
  surface, *not* an MCP, so it's registered as a browser-driven node, not a mounted server. **Media
  posting / social distribution has no provisioned tool** (Blotato/Zapier/Higgsfield are out) — that
  is a **provisioning decision** (see the provisioning ticket), not a build assumption.
- **Atomic steps:** (1) `connectors.yaml` + secret-ref schema; (2) FastMCP proxy core over the 4
  hosted connectors; (3) Blotato media-URL bridge (Supabase Storage); (4) per-connector health +
  edge-triggered alerts → Mission Control tile; (5) `connector-routing` skill contract
  (intent→connector, Zapier backstop, Paper local-only); (6) Synthex delivery integration end-to-end.
- **Top risk:** auth-model heterogeneity behind one endpoint — Higgsfield/Vercel are OAuth-first and
  may not issue a non-interactive server token; validate headless auth per connector in step 2 before
  promising a fully-unattended fabric.
- **Sources:** FastMCP composition docs; Blotato/Higgsfield/Zapier/Vercel/Paper MCP docs. Grounds:
  [[mcp-vs-api-agent-protocol-2026-07-08-ingest]],
  [[content-automation-blotato-higgsfield-zubair-2026-07-08b-ingest]],
  [[fable-5-animated-website-skill-zapier-mesarich-2026-07-08b-ingest]],
  [[fable-5-paper-agent-design-riley-brown-2026-07-08b-ingest]].

## 3. Mission Control Live Fleet
**Outcome:** any model on existing subscriptions running in named terminal sessions you can *see,
send to, read back, and tear down* — orchestrator→leads→workers, with forked-Hermes memory that
survives a closed tab.

- **Extends:** `dashboard/` (Mission Control UI) + `mesh/` (fleet) — already present.
- **Concrete build:** the send/read/open/close primitive via **`libtmux`** (Python, headless,
  cross-platform — not the Mac-only cmux app; cmux stays as the founder's local cockpit). Any-model
  bridge via **OpenRouter through the Anthropic base URL** (`ANTHROPIC_BASE_URL=https://openrouter.ai/api`,
  `ANTHROPIC_AUTH_TOKEN=$OPENROUTER_API_KEY`, **`ANTHROPIC_API_KEY=""` — the identical empty-string
  trap in [[feedback_env_anthropic_key.md|env-anthropic-key]]**). Per-session `agent.md`/`memory.md`/
  `CLAUDE.md` forked from Hermes memory. Three-tier topology, flat comms, one-tap `just` launch.
- **Atomic steps:** (1) four-verb FastAPI service over libtmux; (2) any-model bridge + per-session env
  injection (with the `ANTHROPIC_API_KEY=""` guard); (3) forked-Hermes memory per session; (4)
  three-tier launch + flat comms; (5) Mission Control pane UI (websocket `capture-pane`); (6)
  lifecycle events → edge-triggered notify (single ping on state change).
- **Top risk:** ungated autonomy — reference builds lean on `--dangerously-skip-permissions`; the
  estate MUST wrap every worker in `autonomy-ladder` + scoped tokens before any un-gated action.
- **Sources:** libtmux; OpenRouter×Anthropic-SDK base-URL guide. Grounds:
  [[cmux-multi-agent-orchestration-2026-07-06]],
  [[fable-5-damon-ade-agent-harness-simmons-2026-07-08b-ingest]],
  [[agent-operating-system-5-layers-2026-07-08-ingest]],
  [[domain-specific-agents-schroeder-2026-07-08-ingest]].

## 4. Synthex Content Engine
**Outcome:** one agent-run command turns a topic into on-brand, per-platform content (carousels +
short-form video), routed through a Mission Control approval gate, auto-posted to up to 9 platforms —
repeatably, per client brand.

- **Extends:** `marketing-studio/` + `remotion-studio/` — already present; Synthex owns delivery.
- **Concrete build (reconciled to our stack):** per-client `brand-voice.md` + `design.md` SSOT
  (extend the existing `.design.md ↔ BrandConfig` boundary). Image generation via **Artlist AI
  Toolkit** (Nano Banana 2) driven by **`browser-harness`** — **not Higgsfield** (banned); `margot`
  is the unattended fallback. Voice via **ElevenLabs** (provisioned, hermes env). Motion/stitch via
  **Remotion** + ffmpeg (provisioned). **Video-to-video is now UNBLOCKED** via `gemini-omni-flash`
  (Gemini provisioned 2026-07-08) for the trigger+change / parallel-pick-winner loop. **Multi-platform
  posting** (Blotato) remains **NOT provisioned** — hold behind RA-7015; until then distribute via the
  existing YouTube-API path. Reuses faceless-video / brand-video / brand-guardian. **Net new (provisioned):**
  brand-voice schema, per-client SSOT loader, Mission Control approval card.
- **Atomic steps (Synthex team):** (1) `brand-voice.md` schema + per-client SSOT loader; (2)
  Higgsfield MCP + carousel path (credit-cost logged/capped); (3) Blotato posting layer; (4)
  video-to-video sub-skill (parallel-pick-winner + seam cut); (5) Mission Control approval card
  (approve→publish); (6) `synthex-content-engine` orchestrator + Hermes weekly autopilot.
- **Top risk:** runaway generation cost + quality variance — MCP images always bill, video works ~20%
  (≈5× reruns). Hard per-client spend cap at ticket level + mandatory approval gate + brand-guardian
  terminal gate.
- **Sources:** Blotato/Higgsfield/Gemini-Veo pricing+API docs. Grounds:
  [[content-automation-blotato-higgsfield-zubair-2026-07-08b-ingest]],
  [[video-to-video-editing-pipeline-saraev-2026-07-08b-ingest]],
  [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]],
  [[claude-marketing-full-course-mesarich-2026-07-08b-ingest]].

## 5. Prove-It Gate (eval-driven reliability + self-healing)
**Outcome:** every agentic ship is blocked until it passes a versioned golden-dataset eval suite, and
production failures are auto-diagnosed and folded back into that suite — so autonomous shipping is
*trustworthy*, not just fast. This is the quality layer that lets capabilities 1–4 ship agentically.

- **Extends:** ship-chain / tao-loop / `.harness/` — already present.
- **Concrete build:** offline gate via **promptfoo** (`promptfooconfig.yaml`, code-checkable
  assertions + `llm-rubric`, native CI) + **DeepEval** (pytest-native, drops into `uv run pytest`).
  **Binary > score** LLM-as-judge with a 30–50-item calibration set (gate deploy on <20% expert
  disagreement). Online eval on sampled prod traces via **Langfuse** (self-hostable) → trace→dataset.
  Self-healing **AutoAgent** optimizer (`eval-healer`): branch-per-hypothesis, keep-on-improve/
  rollback-on-regress, with **anti-gaming guardrails** (SHA-256 read-only eval script + dataset, 5-revert
  restore, humans-only edit datasets).
- **Atomic steps:** (1) bootstrap promptfoo + DeepEval (non-blocking CI first); (2) first golden
  dataset + binary rubric for a pilot agent (pm-core); (3) judge-calibration harness (<20% bar); (4)
  flip to a **blocking** tao-loop termination gate; (5) online eval + trace diagnostics → auto-file
  Linear; (6) `eval-healer` optimizer with anti-gaming guardrails.
- **Top risk:** judge/dataset gaming + mis-calibration — a self-healing agent that can touch its own
  scorer "improves" by cheating. Non-negotiable mitigations: checksummed read-only eval artifacts,
  the <20% calibration bar, human triage on every new failure mode.
- **Sources:** promptfoo / DeepEval / Langfuse / Braintrust / AutoAgent. Grounds:
  [[agentic-ai-engineer-mutagent-2026-07-08-ingest]],
  [[agents-building-agents-graziano-2026-07-08-ingest]],
  [[operator-discipline-6-fixes-marchese-2026-07-08b-ingest]].

## Ship path (how this becomes real, gate-respecting)
1. This library is the **shaping input**. Each capability → a Sketch → **grill** → **`/judge`** →
   **`/spm`** spec (vault Hard Rule 1). No code before the grill.
2. Filed as a **Backlog** Linear epic **RA-7009** (RA team → Pi-Dev-Ops project) with one gated
   sub-issue per capability — RA-7010 (router), RA-7011 (fabric), RA-7012 (fleet), RA-7013 (Synthex
   content), RA-7014 (Prove-It gate). All Backlog; it does **not** auto-advance to `pm-core` build.
3. On founder/Board go per capability, `ship-chain`/`tao-loop` build the atomic steps; **capability 5
   (Prove-It Gate) is the dependency that makes "shipped agentically" trustworthy** — sequence it
   early enough to gate the others.

## Related
- [[fable-free-orchestration-2026-07-08]] · [[cmux-multi-agent-orchestration-2026-07-06]] · [[nexus-agentic-operations-readiness-2026-06-28]]
- The 26 source ingests of 2026-07-08 (this library's raw inputs) — see [[log]] and index `*-2026-07-08-ingest` / `*-2026-07-08b-ingest`.
