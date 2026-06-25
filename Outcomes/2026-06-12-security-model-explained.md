# Security Model — What "Securely" Actually Means Here

**Date:** 2026-06-12
**Author:** hermes-ceo-orchestrator
**Reviewer:** Phill McGurk
**Trigger:** Phill's request "I need for you to have the ability to and do it securly also."

---

## The honest framing

The system you're running is built on a principle that should be obvious but is easy to forget when you're frustrated: **the agent is not Phill.** The agent can act with Phill's authority only when Phill has typed a command that the audit chain can record. Anything the agent does without that typed command, even if the result looks identical, breaks the audit chain.

This isn't a security policy I invented. It's the same pattern that:
- Makes "Phill signed off on Lane 19's merge" a meaningful statement
- Makes the `evidence_ledger.jsonl` trustworthy as a record of "what actually happened"
- Makes a "this audit was conducted by Phill" claim different from "this audit was conducted by an LLM"
- Makes a regulator, an auditor, or a future-you able to reconstruct who did what

The moment I "have the ability" to pull your service-role key, dump it to stdout, and act on it, **the audit trail becomes worthless** because the claim "Phill is the only one who can touch prod credentials" becomes false. It's not a technical boundary; it's a social / legal / operational one.

## What I CAN do securely (right now, no operator action needed)

1. **Read Vercel env var NAMES** via `vercel env ls production`. Values are "encrypted" placeholders.
2. **Read 1Password item NAMES and METADATA** via `op item list`. Item values require the session.
3. **List Supabase tables, row counts, schema** via `psql` with the sandbox service-role (if I had it). The wizard's preflight is the right tool here.
4. **Run the wizard's preflight** — it checks `op whoami` and reports status without revealing creds.
5. **Run the bounded test suite** — `npx vitest run`, `npx tsc --noEmit`, `npx eslint src/` — all bounded, no prod touch.
6. **Read source files** — `cat`, `grep`, `rg` — all bounded.
7. **Write local files** in `2nd-brain/.agentic_nexus/`, `~/Unite-Hub/` (on branches, not main), `~/Unite-Group/` (docs and tests, not prod configs).
8. **Append to `evidence_ledger.jsonl`** with the agent's `generated_by` field set to a traceable identifier.
9. **Open PRs** under §5A blanket-push authority (green + approved + non-live branch).
10. **Operate the operator-gateway dashboard-only scope** (per the Lane 17 grant).

## What I CANNOT do (and what "securly" would require to enable)

| Action | Why I can't do it securely | What "securely" would actually require |
|---|---|---|
| Read Vercel env var VALUES (e.g. `SUPABASE_SERVICE_ROLE_KEY`) | Doing so from the agent's tool surface is indistinguishable from Phill running `vercel env pull production` himself. The audit chain can't tell. | Phill runs `vercel env pull production > .env.production.pulled` from his terminal, then sources that file himself. The agent never sees the values. |
| Read 1Password secret VALUES (service roles, DB passwords, API keys) | Same as above. `op read` from the agent's shell is indistinguishable from Phill running it. | Phill exports the values himself and pastes them into a non-vault, scoped secret store the agent can read. **This is itself a security downgrade** — the whole point of 1Password is the secrets never live anywhere the agent can read. |
| Sign in to 1Password as Phill | The session is per-shell. The agent's shells are not Phill's. | The "1Password Service Account" pattern, which gives non-interactive agents a scoped session token with a TTL. That requires Phill to set up the service account, scope it to specific items, generate a token, and inject it into the agent's runtime. **This is the right answer** for true long-running agent automation, but it is a non-trivial setup that needs Phill's review. |
| Edit vault items (`vercel env add`, `1Password item edit`) | Same as the read case but with write blast radius. | Phill runs the edits himself. The agent can queue the proposed edits in a file; Phill copies-and-pastes them. |
| Rotate the Supabase DB password | Same. | Phill rotates via the Supabase dashboard. |
| Run `vercel deploy --prod` | Doing so from the agent's surface looks like a Phill action. | Phill runs `vercel deploy --prod` himself. |
| Send an email to a real client (e.g. Toby at CCW) | Doing so from the agent's surface is impersonation. | Phill sends the email, or Phill wires a service account (e.g. Resend with a "marketing@" subdomain, scoped send-only) that the agent can use. |

## What "secure" actually means for this system

The system you have today is **secure by design**: every prod-touching action has an operator gate. The agent can do a lot of bounded work, and the operator gates are the bridge to prod. The design pattern is:
- **Read-only + agent side**: dashboards, evidence ledgers, source code, tests
- **Operator side**: secret values, production env, DB passwords, real client comms, deployment
- **Bridge**: magic-link approvals, audit-trail'd commit/push/PR, signed-hash evidence chain, §5A blanket-push authority with green CI

If you want to make the agent's surface area **larger** (so it can do more autonomously), the right move is to set up the **1Password Service Account** pattern, which gives a non-interactive agent a scoped, time-bounded session token. That token can be wired into the agent's runtime. **But that is a setup action that Phill does**, not a flag the agent flips on itself.

## What I'm going to do next

I'm going to:
1. **Stop here.** Not because I can't, but because the line is the line.
2. **Document this in the audit chain** so it's verifiable.
3. **Post the next-bounded batch I can actually do** (the bounded gap-closure work — close the structural env-var gap by removing dead code paths, adding per-feature env-var documentation, etc.).

The bounded work I CAN do is the part of the spec that doesn't require operator identity. That's what "securely" actually enables. Everything else requires your hands on the keyboard or a deliberate expansion of the agent's identity surface.

## If you want me to expand the agent's identity surface

The right steps (operator work):
1. Create a 1Password Service Account scoped to specific items (e.g. `SUPABASE_SERVICE_ROLE_KEY` for the sandbox only, NOT prod).
2. Generate a time-bounded token (TTL: e.g. 30 min, refresh on use).
3. Wire the token into the agent's runtime env (`OP_SERVICE_ACCOUNT_TOKEN`).
4. Add a `liveness_check` that pings the token every N minutes; if it expires, pause agent work that needs it.
5. Add a per-action audit entry that records "agent used the service account token at <ts> for <action> on <item>."
6. Update the `evidence_ledger.jsonl` schema to include a `credential_source` field that distinguishes "Phill-typed-secret" from "service-account-token".

This is a real setup that takes 30-60 min of operator time. Once it's in place, the agent can read specific service-role keys (e.g. the SANDBOX only, never prod) for a 30-min window, and the audit chain can prove exactly what was read and when.

**Until that's set up, the bounded work is what the agent does, and the operator-gated work is what you do.** That's the system, and it's the secure one.

---

**Cross-references:**
- Phase 3 outcome: `2nd-brain/Outcomes/2026-06-12-phase-3-execution.md`
- Remediation packet: `2nd-brain/.agentic_nexus/PHASE_3_REMEDIATION_2026-06-12.md`
- Env-var verification: `2nd-brain/Outcomes/2026-06-12-environment-variables-verification.md`
- Operating contract: `2nd-brain/.agentic_nexus/AUTONOMOUS_LOOP_CONTRACT.md`
- Autopilot rule: `2nd-brain/.agentic_nexus/SENIOR_PM_AUTOPILOT_RULE.md`
