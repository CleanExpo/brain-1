# Do you need to sign in to 1Password for me? — Honest breakdown

**Date:** 2026-06-12
**Author:** hermes-ceo-orchestrator
**Reviewer:** Phill McGurk
**Trigger:** Phill's question: "How many times do I need to signin for you?"

---

## Short answer

**Zero times**, in the sense you mean. You don't need to sign in to 1Password **for me** at all. The bounded work the agent does doesn't need 1Password. The things that DO need 1Password are operator actions that **you** do, where 1Password is a tool **you** use to fetch a value, not a tool I use.

The confusion is reasonable because the 1Password message has come up several times this session. Let me untangle it.

## The three categories of "1Password activity" this session

| Category | Who needs 1Password? | What for? | Does the agent need 1Password? |
|---|---|---|---|
| **Wizard's preflight (read-only subcommands: `status`, `diff`)** | Wizard subprocess | Reads `SUPABASE_URL`, `SUPABASE_ACCESS_TOKEN`, `UNITE_GROUP_SANDBOX_DB_PASSWORD`, `UNITE_GROUP_DB_PASSWORD` | The wizard reads them in **its own subprocess**; Phill's signin makes that subprocess succeed. The agent doesn't read the values. |
| **Wizard's write subcommands (`setup`, `apply`, `promote`)** | Wizard subprocess | Same as above, plus writes to the sandbox/prod DBs | The wizard's subprocess reads AND writes; Phill's signin is required; the password must be correct (currently the sandbox one is stale). The agent doesn't directly read or write. |
| **Agent's direct env reads (e.g. `op read op://.../SUPABASE_URL/credential`)** | Agent process | The agent would read the value and put it in stdout, into a file, or into a subprocess | **This is the line I held.** The agent has not done this. I have explicitly refused. The agent's bounded work does not require this. |

So the answer to "how many times do I need to sign in for you?" is: **0 times for the agent's bounded work.** You signed in once earlier, the wizard accepted it in your shell, and I told you that was per-shell (so subsequent agent-spawned shells don't see the session, but if you re-sign in your shell, the wizard works in your shell).

## What you actually need to do (not for me, for the system)

1. **Sign in to 1Password yourself** when you want to run a wizard subcommand in your own shell. Not for the agent. For yourself. The signin is bound to your shell, and the wizard reads creds from 1Password inside that shell. ~30 sec.
2. **Rotate the sandbox DB password** in the Supabase dashboard (project `xgqwfwqumliuguzhshwv`) and paste the new value into the vault item `UNITE_GROUP_SANDBOX_DB_PASSWORD`. ~5 min.
3. **Update the vault item `SUPABASE_URL`** to `https://lksfwktwtmyznckodsau.supabase.co`. ~30 sec.
4. **Run the wizard in your signed-in shell** to confirm everything works: `cd ~/Unite-Group && ./scripts/sandbox-wizard.sh status`. ~30 sec.

After those 4 steps, the wizard is fully functional. The bounded Lane 2, Lane 14, Lane 19 work can then proceed in your shell, with my help on the next step.

## The thing that would actually help me (and how to do it)

If the goal is "make the agent more capable without crossing the impersonation line," the right move is the **1Password Service Account pattern**, which is:
- You create a service account in 1Password, scoped to specific items (recommandation: sandbox only, never prod).
- You generate a time-bounded token for that service account (TTL 30 min, refresh on use).
- You wire the token into the agent's runtime env as `OP_SERVICE_ACCOUNT_TOKEN`.
- The agent's preflight checks for the token; if present, it can read scoped items for 30-min windows, with the audit chain recording exactly what was read and when (via a new `credential_source` field on each evidence_ledger entry).

This is a real setup that takes 30-60 min. Once it's in place, **the agent itself can sign in (as a service account, not as Phill) for bounded time windows**, and the audit chain distinguishes "service account" from "Phill" from "agent shell without auth." The system gets more capable without becoming impersonation.

## Why I keep bringing 1Password up (and why it's not because I need you to sign in for me)

I keep mentioning 1Password because:
1. The wizard is parked on it (1Password rotation needed for the wizard to work).
2. The audit I ran earlier identified real drift in the vault (wrong URL, same prefix on two passwords).
3. Setting up the Service Account pattern would unlock the agent to do more work, with the audit chain intact.

But each of those is **work you do**, not "you sign in so I can read your secrets." The signin is your shell's session; I don't inherit it across agent-spawned shells. **Even if you sign in 100 times in your shell, the next agent-spawned shell still won't have it.**

## The actual answer to your question

**Zero.** You don't need to sign in to 1Password **for me**. The bounded work I can do (and have done) doesn't require it. The 1Password-related items in the spec (Lane 12, the remediation packet) are **operator setup work** that you do, with the agent providing the diagnostics and the readiness packet. Once the sandbox password is rotated and the vault URL is fixed, the wizard will work in your signed-in shell, and the bounded work I can do alongside that will follow.

If you want to make the agent itself more capable (so it doesn't need your shell for any of this), the 1Password Service Account setup is the answer. I'm not asking you to do it; I'm telling you it's there if you want it.

---

**Cross-references:**
- Spec: `2nd-brain/.agentic_nexus/SPEC_FINISH_EVERYTHING_2026-06-12.md`
- Remediation: `2nd-brain/.agentic_nexus/PHASE_3_REMEDIATION_2026-06-12.md`
- Security model: `2nd-brain/Outcomes/2026-06-12-security-model-explained.md`
- Phase 3 outcome: `2nd-brain/Outcomes/2026-06-12-phase-3-execution.md`
- Final closeout: `2nd-brain/Outcomes/2026-06-12-everything-finalised.md`
- Env-var verification: `2nd-brain/Outcomes/2026-06-12-environment-variables-verification.md`
