# RA-2989 — Secret Rotation Runbook

**Status:** READY TO EXECUTE — founder-gated (each rotation needs external-console access).
**Prepared:** 2026-06-28 · **Owner:** Phill · **Source of truth:** memory `ra-2989-secret-rotation-state`.

This runbook contains **no secret values** — only var names, identifying prefixes (already
recorded in memory), file paths, and console URLs. Full leaked values live in the active
`~/.hermes/.env` and the memory note.

---

## Scope — 4 live secrets to rotate (+ 1 scrub-only)

| # | Secret (var) | Leaked id (prefix) | Console to regenerate at | Special note |
|---|---|---|---|---|
| 1 | `TAO_PASSWORD` / `PI_CEO_PASSWORD` | `J8OOAW…` | Railway → pi-dev-ops project vars | **Highest priority.** Same value is the current `PI_CEO_PASSWORD`; stale-vs-Railway mismatch is the root cause of the Pi-CEO health-API 401. Rotating fixes exposure **and** restores the `empire-status` health feed. |
| 2 | `LINEAR_API_KEY` | `lin_api_CedkC…` | Linear → Settings → API → Personal API keys | Revoke old key after new one propagates. |
| 3 | `PERPLEXITY_API_KEY` | `pplx-vfsYS33…` | Perplexity → Settings → API | — |
| 4 | `ANTHROPIC_API_KEY` (swarm) | `RdtKsQQ…` | console.anthropic.com → API keys | Slots already dead/401; value still lingers in files. Rotate or hard-delete. Distinct from working `_3`/`_4` keys (see memory `anthropic-api-key-state`). |
| — | `GITHUB_TOKEN` | `ghp_9XUR…` | n/a — **dead at source** (revoked 2026-06-10) | **Scrub-only.** No regen needed; just remove the stale copy. |

`ANTHROPIC_API_KEY` `Mo3q…` lives in Railway/1Password only — verify there, not local.

---

## Rotation order

Do **TAO_PASSWORD/PI_CEO_PASSWORD first** (unblocks the health feed), then the three API
keys in any order, then the GITHUB_TOKEN scrub. Treat each secret as **one atomic op**:
console-regen → update all local files → restart consumers → verify → revoke old.

---

## Per-secret procedure

### A. Live files to update (the real, active ones)

For each rotated secret, set the **new value** in every file below that contains its var:

```
~/.hermes/.env                          # primary
~/.hermes/config.yaml                   # check for literal value vs ${VAR} ref
~/.hermes/profiles/empire/.env          # active profile
~/.hermes/profiles/empire/config.yaml   # check literal vs ref
~/.hermes/profiles/empire-mac/.env
~/.hermes/profiles/empire-laptop-win/.env
~/.hermes/profiles/empire-tower-win/.env
~/Pi-CEO/Pi-Dev-Ops/.env.local          # PI_CEO_PASSWORD / TAO_PASSWORD consumer
```

Plus the rotated value at its remote home (Railway for #1; the SaaS console issues #2–#4).

> `config.yaml` uses the `${VAR}` env-ref pattern (memory `hermes-secrets-in-config`), but
> secrets have historically leaked as **literals** into two config.yaml files. Grep both
> before assuming they're refs:
> `grep -n 'TAO_PASSWORD\|LINEAR_API_KEY\|PERPLEXITY_API_KEY\|ANTHROPIC_API_KEY' ~/.hermes/config.yaml ~/.hermes/profiles/empire/config.yaml`

### B. Stale copies to scrub (old value, no new value needed)

The old value also sits in **~30 `.env.bak*` and `state-snapshots/*/.env`** files under
`~/.hermes/` (gitignored location, but still on-disk exposure). After rotation either:
- leave them (gitignored, lower risk), or
- scrub: `find ~/.hermes -name '.env.bak*' -o -path '*state-snapshots*' | xargs grep -l <var>` then redact.

For `GITHUB_TOKEN`: the only action is scrubbing these stale copies — the live `~/.hermes/.env`
and `profiles/empire/.env` plus the backups. Source token already revoked.

### C. Templates — verify, don't change

`*.env.example` files under `~/Pi-CEO/Pi-Dev-Ops/**` are **placeholders** (`change-me` /
empty), confirmed 2026-06-28. No real values — leave as-is. Re-confirm if edited since.

---

## Restart + verify (per secret)

```bash
# restart hermes consumers so the new value is picked up
launchctl kickstart -k gui/$(id -u)/ai.hermes.gateway
launchctl kickstart -k gui/$(id -u)/ai.hermes.workspace

# #1 PI_CEO_PASSWORD — confirm 401 is gone (the win condition):
#   run the empire-status skill, or hit the Pi-CEO health/autonomy API → expect 200, not 401
# #2 LINEAR_API_KEY — list_issues via Linear should authenticate
# #3 PERPLEXITY_API_KEY — a perplexity call returns 200
# #4 ANTHROPIC_API_KEY (swarm) — confirm old key 401s at source after delete
```

---

## Completion

After all four rotate clean + old keys revoked:
1. Update memory `ra-2989-secret-rotation-state` → live count 4 → 0; note Pi-CEO 401 resolved.
2. Update memory `anthropic-api-key-state` if the swarm key was deleted.
3. Close RA-2989 in Linear.

## Risk notes

- **Propagation gap:** rotating `PI_CEO_PASSWORD` breaks live auth until every consumer file
  + Railway carry the new value. Do all of section A in one sitting before restarting.
- **`hermes update` reverts:** vendored-repo edits get clobbered on update — but secrets live
  in `.env`/`config.yaml` (not vendored code), so rotation survives updates. The model-fix
  patch is the only update-fragile piece (separate guard).
- Order matters: regen-before-scrub, never scrub-before-regen (you'd lose the only working copy).
