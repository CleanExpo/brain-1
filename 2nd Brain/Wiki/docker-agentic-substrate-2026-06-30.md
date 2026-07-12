---
type: wiki
updated: 2026-06-30
---

# Docker Agentic Substrate + Local Model Runtime (UNI-2213, 2026-06-30)

Spike outcome for the OpenShell agent-pilot programme ([[pi-ceo-architecture]], epic
UNI-2207). **Verdict: GO — plain Docker is the pilot's isolation + local-inference
substrate; OpenShell (alpha) is demoted to an additive policy/credential-mediation layer,
never a blocker.** Lets the agent pilot start now instead of betting on alpha software.
Lives in `CleanExpo/Unite-Group` at `tools/harness-pilot/` and
`docs/research/spike-docker-isolation-and-model-runner.md`. Sibling of
[[agentic-engineering-harness-2026-05-21]] and the ephemeral-Docker isolation pattern in
[[restoreassist-engineering-patterns-2026-06-15]].

## Docker plays three roles

1. **OpenShell compute driver** (UNI-2210, out of scope here).
2. **Standalone per-agent isolation, no OpenShell.** A squid forward-proxy sidecar with a
   deny-by-default allowlist; the app container runs on a Docker `--internal` network with
   no route off-box except through the proxy. `api.anthropic.com` is never allowlisted, so
   **"$0 Max" is a network fact, not a promise**. Proven: `prove_egress.sh` exit 0 —
   Anthropic + non-allowlisted hosts blocked.
3. **Local model runtime — Docker Model Runner.** OpenAI-compatible endpoint; serves real
   local inference (llama.cpp; vLLM/MLX on Apple-Silicon Desktop 4.62+). Collapses the
   local-model lane and the isolation lane into one tool already owned.

## Hard-won technical facts (verified)

- **Host-vs-container endpoint duality.** From inside a container the runner is
  `http://model-runner.docker.internal/engines/v1` (no port). From the host (e.g. `run.py`
  executing on the Mac) it is `http://localhost:12434/engines/v1`. Code must resolve the
  right one per deployment — handled by `router.local_endpoint(env)` with
  `LOCAL_BASE_URL` / `LOCAL_MODEL` overrides defaulting to the in-container address.
- **`--internal` severs Model Runner too.** A bare `--internal` network blocks *everything*,
  including the local runner (model response came back empty). So the **confidential lane is
  proxy-mediated**, not `--internal` alone: app on `--internal`, forced through a squid
  sidecar that allowlists **only** `model-runner.docker.internal` over HTTP. Proven:
  `prove_local_confidential.sh` exit 0 — local inference allowed, openrouter.ai +
  api.anthropic.com both `000` (blocked).
- **Real isolation boundary on macOS.** Docker Desktop is a Linux VM
  (`kernel=6.12.76-linuxkit`, aarch64). Namespaces/seccomp/Landlock operate *inside* the VM;
  the host boundary is the VM, not the container — same caveat as OpenShell-on-Docker, so
  plain Docker trades nothing on host isolation.
- **Enabling Model Runner mutates global Docker Desktop config** (`docker desktop enable
  model-runner`) — a shared-machine change; founder-authorised here, reversible with
  `disable`.

## Harness wiring + end-to-end SUCCESS

The pilot harness (`tools/harness-pilot/`, 27 unit tests) routes a cost-ordered ladder
owned→free→cheap→local with a fail-closed data-class gate (anything not "public" →
local-or-REFUSE). Before this session `_prepare_live()` hard-coded `local_available=False`,
so confidential `--live` jobs always exited 30 (refuse). Now `_prepare_live()` probes the
local endpoint and the §16.1 prerequisite passes when **either** a public tier **or** the
local lane is live.

**SUCCESS artifact (2026-06-30):** a confidential `run.py --live` task on a JSON-capable
local model (`ai/qwen2.5`, 7.6B, via Model Runner) returned `exit 0`, `anthropic_calls=0`,
`secret_leaks=[]`, trace `tier=local-ornith / confidential->local-only / zdr=false`, and a
schema-valid `result.json`. The confidential source was summarised as data (injection-safe),
never executed. A 361M stand-in (smollm2) earlier proved the lane but exited 40
(schema_invalid) — model capability, not lane wiring, was the only gap.

## Shipped (PRs into main)

#572 Role-2 isolation · #575 Role-3 local runtime · #578 confidential lane · #579 router →
verified endpoint · #581 live-local wiring (`local_endpoint`, liveness probe) · #583 SUCCESS
recorded. Re-targeted ticket: RA-6863 (ex-UNI-2211) self-improvement loop → a Pi-Dev-Ops
session (cross-repo, off-limits from the isolated Unite-Group worktree).
