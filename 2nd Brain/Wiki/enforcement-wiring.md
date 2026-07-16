---
type: wiki
updated: 2026-07-16
---

# Enforcement Wiring

How the estate's own guardrails silently stop existing, and what now prevents it. Established
2026-07-16 when the reviewer/veto loop was found running on the Mac Mini and nowhere else.

## The rule

**Infrastructure that cannot sync silently does not exist.** It does not fail loudly — the router
still points at it, the config still names it, and it simply never runs. The only signal is
absence, which looks identical to health.

Five instances found in one estate, four of them the same bug:

| Artifact | Why it vanished | Blast radius |
|---|---|---|
| `FABLE_PLAYBOOK.md` | lived only in unsynced `~/.hermes` while `nexus/SKILL.md` declared it "already in context" | loaded on **no** machine |
| `hooks/` + `settings.json` | gitignored — never propagate | reviewer/veto loop ran on the Mini only (8,357 verdicts there, 0 here) |
| `.github/` | `.gitignore` is deny-all (`*`) + allowlist; `.github/` was never allowed | repo **structurally could not hold CI**; that is why skills-library had none |
| absolute symlinks | `/Users/phill-mac/...` hardcoded into a synced file | resolved on the Mini, dangled everywhere else |
| phone subsystem | **different bug — see below** | wired, firing, failing since 2026-04-20 |

## Wired and firing is not working

The fifth is the inverse and the more dangerous shape. `hooks/phone/pretooluse_gate.py` (RA-1457)
gates `Bash(rm -rf*)|Write(**/.env*)` behind a Telegram approval card. It is wired, it fires, and
it has been **broken since 2026-04-20** — no `TAO_PASSWORD`, so it cannot auth to its Railway
backend. Evidence 2026-07-16: 93,524 error lines, 1,367 that day alone, every one
`TAO_PASSWORD not available`, growing ~1/min. Undetected for ~3 months because it fails silently.

It fails **closed** (`return 2`), so it hard-blocks instead of prompting — 23 blocks ever, 0 that
day, because `rm -rf`/`.env` writes are rare. Do not propagate it to a machine without the
credential: same missing password, every L3 op blocked, no approval path. Fix the credential or
switch it off; a dead gate that logs 1,300 errors/day also guarantees nobody reads that log again.

**Absence of alerts is not evidence of health.** Nothing detects a hook that runs and fails.

## The fix pattern

Ship enforcement through the **synced** tree, install it **per machine**:

- Vendor the hooks under `skills/<name>/install/`, which syncs.
- An idempotent installer copies them to `~/.claude/hooks/` and wires `settings.json`.
- **Copy-if-absent**: never overwrite an existing hook, so a battle-tested machine keeps its own.
- `bootstrap.sh` runs every installer on every machine.

Reference: `skills/enforcement-loop/install/install-enforcement-loop.py`. Proven on the Mini
2026-07-16: `copied=none | kept-existing=[all 5] | settings=already wired`, `settings.json` sha
byte-identical before/after.

## A suite that cannot fail is a green light wired to nothing

Every gate must be proven able to go **red**, or its green is worthless — `0 findings` from a
broken query is indistinguishable from `0 findings` from a clean system.

`skills/enforcement-loop/install/positive_control.py` sabotages the code under test and requires
each suite to go red **via the specific test that owns that regression**; a control firing for the
wrong reason is itself a failure. Anchors are asserted before patching, so a refactor that moves
the code fails loudly rather than silently disarming the control. Six sabotages run in CI on every
change.

Two properties worth stealing:
- **T7-shaped tests.** A `review()` hardcoded to `return NO` passes every fail-closed test
  vacuously. The suite must also prove a valid PASS survives, or it proves nothing.
- **Best positive control is a real violation.** `test_symlinks.py` needed no synthetic sabotage:
  it was written red against two live `/Users/phill-mac` links and went green only when fixed.

## Symlinks: relative, or clone the dep

A single tracked symlink value cannot be correct on machines with divergent layouts. Whack-a-mole
is the guaranteed outcome: `fee2698` repointed two supabase links off dead `/Users/phill-mac`
targets to `../../.agents/...` — the wrong directory — fixing them on the MacBook and breaking the
same two on the Mini. Net zero.

Rules:
- A tracked symlink MUST be **relative** to its own directory (`../../Pi-Dev-Ops/skills/foo`).
- If a dep is missing, **clone the dep** — never rewrite the link to chase it.
- Dangling-where-absent is honest; `bootstrap.sh` reports it.
- The old "re-point `phill-mac`→`phillmcgurk` after every pull" advice **was the bug generator**:
  it wrote absolute links. It is retired.

Enforced by `skills/estate-sync/scripts/test_symlinks.py`. Verified 2026-07-16: 136 tracked,
**0 dangling on both machines**. Only absoluteness is decidable in CI — the runner has no sibling
repos, so resolution checks belong on a real machine.

## estate-sync never auto-pushes CI config

`estate-sync.sh` runs `git add --ignore-removal .` and pushes to main unattended every 15 min —
whatever is on disk at minute 15 becomes a commit. Tolerable for inert markdown; not once
`.github/` became syncable, because workflows **execute on push**. Observed: the timer swept an
uncommitted test file into a commit mid-session.

Guard unstages `.github` before commit, mirroring the existing never-stage-deletions and
never-stage-symlinks rules. Asymmetric on purpose — `pull --rebase` still brings `.github` down,
so machines receive workflows; only the unattended push of WIP is suppressed. Logged, not silent.

`autogit` is **not** a second auto-push path for `~/.claude`: its Stop hook lists `main` in the
skip arm of its `case`, and `~/.claude` is on main.

## Operational

- `~/.claude` has **live concurrent agents**. All commits show Phill as author regardless of which
  agent made them — timestamps and `git log`, not authorship, identify the writer. Re-read files
  and re-check `git log` before acting on any audit older than ~5 min. See
  [[margot-conversation-os]].
- The Mini's `git pull` fails over SSH (`osxkeychain` needs the GUI session). Use
  `ssh mini-ts 'launchctl kickstart -k gui/$(id -u)/com.unite.estate-sync'` — do not credential-hunt.
- estate-sync's `pull --rebase` **aborts** when an incoming tracked file collides with an existing
  untracked file. Adding a tracked symlink wedged the Mini's sync this way. Check
  `~/.claude/logs/estate-sync.log` for `CONFLICT:`.

Related: [[decision-frameworks]], [[pi-ceo-architecture]], [[second-brain-standard]].
