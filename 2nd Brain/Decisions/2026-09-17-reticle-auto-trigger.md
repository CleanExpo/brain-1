---
type: decision
component: reticle-auto-trigger
status: pending-founder
created: 2026-09-17
queue: AQ-014
---

# Let Reticle run for every agent, without being asked

**Recommendation: yes, but as a permission rule only. No global install.**

## What works today

- **Routing:** the `reticle-verify` skill ([[reticle-verify]]) fires on UI, route and copy
  changes in CARSI.
- **The gate:** `reticle-gate.mjs` drives the running app. It exits 0 only when the saved flows
  are proved on a clean commit, and donectl can use that exit code as Done evidence.
- **Tested outcomes:** proven; a planted false check caught; uncommitted change; app down;
  Reticle not running.

## What is blocked, and why

| Wanted | Blocked by | What you would do |
|---|---|---|
| Register Reticle as an MCP server for every agent on this Mac (`reticle init` globally) | the harness safety check ("unauthorised persistence") | Nothing. **Not needed:** the skill talks to Reticle over HTTP. |
| A hook that runs the gate automatically before an agent says "done" | the harness safety check on installing hooks | Add a Bash permission rule. The hook is then wired to fail open, capped, and able to be switched off. |
| Turn off Reticle telemetry in its global config | same | Nothing. **Not needed:** the environment variables `RETICLE_TELEMETRY=0 DO_NOT_TRACK=1` are used instead. |

**To answer:** reply `AQ-014: yes` to add the permission rule for the Done hook, or `no` to keep
routing-only.
