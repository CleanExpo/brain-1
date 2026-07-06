---
type: decision
component: sensitive-op-authority-protocol
status: draft
created: 2026-07-06
---

# Sensitive-Op Authority Protocol — Phill authorises, agent executes, gated + logged

How the agent performs founder-gated sensitive ops (secret rotation, prod reads/writes, credential scrubs, deploys) with Phill supplying **authority + authentication** and keeping **full visibility + a stop control**. Built on the [[autonomy-ladder]] and existing estate infra.

## Core principle — two separated planes

**Authentication plane (Phill-only, never delegated to the agent):**
- Console logins (Google Cloud, Linear, Perplexity, Vercel), 1Password unlock, key regeneration, Railway/prod secret writes.
- The agent NEVER holds, stores, or sees a root credential or console session. This is the hard wall.

**Execution plane (agent, gated per action):**
- Mechanical propagation only: scrub old→new value across files, verify, restart services, run smoke tests.
- Every L3 action posts to Telegram (`pretooluse_gate.py`) with the exact command (values redacted) → Phill taps approve/deny → runs or fail-closes. Logged to `.pi-ops-audit.jsonl`.

The bridge between planes is a **single secure inbox**: Phill drops each new secret value into one gitignored `chmod 600` file (`~/.hermes/.rotation-inbox`) or pastes it via the session `!` command. The agent reads only from there — console credentials never transit the agent.

## Tier gates (from [[autonomy-ladder]])
- **L0 read / L1 reversible-local** → agent proceeds, leaves a trail. (secret *scan*, memory update, local file edit)
- **L2 outward/reversible** → agent acts, stops before the human-only step (opens PR, drafts send). Self-verifies + audit stamp.
- **L3 irreversible/secret/prod** → STOP → Telegram authority prompt BEFORE acting. Secret rotation, prod writes, deploy, spend >$1k. Never self-authorised.
- **KILL** → `~/.claude/HARD_STOP` or `/panic` halts everything instantly, any tier.

## Stop controls (three independent layers)
1. **Fail-closed gate** — no Telegram approval = action does not run (default deny).
2. **Kill-switch** — `~/.claude/HARD_STOP` file halts all agent action mid-stream.
3. **Audit trail** — every gated action appended to `.pi-ops-audit.jsonl`; Phill reads it anytime to see exactly what ran.

## The enforcement gap — CLOSED 2026-07-06
Built + merged (Pi-Dev-Ops PR #523) + deployed live: `~/.claude/hooks/phone/tier_classifier.py` classifies EVERY tool call L0–L3; `pretooluse_gate.py` auto-allows L0–L2 and routes only L3 to the Telegram approval flow. Hardened against 38 Opus-adversary-confirmed bypasses (newline evasion, `find -delete`, `rsync --delete`, env-exfil, non-Vercel deploy, DB drops, `gh` side-effects); 9/9 tests + full Pi-Dev-Ops CI incl. secrets scan green. Fail-safe (classifier error → L3). Activation switch = the `settings.json` PreToolUse matcher (`Bash|Write|Edit|MultiEdit|NotebookEdit`); behavior-preserving until broadened. Nightly `claude_hooks_sync.sh` keeps the mirror consistent. Superseded the old hardcoded matcher regex.

## Immediate application — rotate the 4 still-leaked credentials
Still-leaked (fresh scan 2026-07-06, [[ra-2989-secret-rotation-state]]): **Google/Gemini `AIzaSy` (do FIRST — value re-exposed in a session transcript 2026-07-06), Linear, Perplexity, PI_CEO_PASSWORD.**

| Step | Plane | Who | Action |
|---|---|---|---|
| 1 | Auth | **Phill** | Google Cloud console: regen the `AIzaSy` key **and add API/referrer restrictions** (kills the unrestricted-key risk). Repeat regen in Linear + Perplexity consoles. Railway: read/reset `PI_CEO_PASSWORD`. |
| 2 | Bridge | **Phill** | Drop each new value into `~/.hermes/.rotation-inbox` (or paste via `!`). |
| 3 | Exec (gated) | **Agent** | Scrub old→new across the 9 files (`~/.hermes/.env`, `config.yaml`, 4 profiles' `.env`, `profiles/empire/config.yaml`, `~/.codex/config.toml`); each write approved via Telegram. |
| 4 | Verify | **Agent** | grep confirms old value = 0 hits estate-wide; restart Hermes gateway + swarm; confirm Pi-CEO 401 clears (PI_CEO_PASSWORD sync) and Gemini swarm tools (`wiki_lint/ingest/query`, `analyst`, `margot_tools`) still call OK. |
| 5 | Close | **Agent** | Scrub stale copies in `~/Backups`/snapshots; update [[ra-2989-secret-rotation-state]]; audit-log the rotation. |

PI_CEO_PASSWORD may skip console regen — its rotated value already lives in Railway; step 1 for it = read Railway, step 3 = sync local (fixes leak + the 401 together).

## Linkage note (why step 4 restart matters)
The Google/Gemini key powers the Pi-Dev-Ops swarm's Gemini calls (`swarm/wiki_lint.py`, `wiki_ingest.py`, `wiki_query.py`, `analyst.py`, `margot_tools.py`, `preamble_trainer.py`) + Codex CLI Google Drive/Calendar plugins + the RestoreAssist env manifest. Rotating without restart silently breaks those tools.
