---
type: wiki
updated: 2026-07-25
---

# DPBVRS — Define → Plan → Build → Verify → Review → Ship

The estate's standing pipeline for turning a **gap finding** (from a grounded finalisation plan)
into a **shipped, human-merged fix** on a market-critical product, without false positives and
without an unauthorised prod merge. Founder directive 2026-07-25: start building the CARSI + RA
gap findings in parallel. Ties to [[portfolio-finalisation-initiative-2026-07-25]], the
pr-release-gate law, [[proof-discipline]].

## The six stages

**D — Define.** Each gap becomes a spec card: `{id, product, gap (verbatim from the finalisation
plan MUST), why-market-blocking, done= (a POSITIVE CONTROL, never mtime), scope-fence (exact
files/paths), gate: agent|founder}`. Only **agent-gated** items enter the build lane; founder-gated
items (credentials, IICRC approval, prod-DB writes) are queued for the founder, never faked.

**P — Plan.** Minimal change + test-first plan. Name the exact files, the FAILING test to write
first (encodes `done=`), and the guard/regression that must go RED if the bug is reintroduced.
Work in an **isolated git worktree off fresh `origin/main`** (never a stale local checkout).

**B — Build.** TDD: write the failing test that reproduces the gap, then the minimal fix to pass
it. Match repo style; no scope creep past the fence; remove only orphans your change created.
Run the repo's full DoD locally (typecheck / lint / tests / guards).

**V — Verify.** Positive control — prove the fix works AND prove the guard catches the bad case
(plant the bug → see RED; remove → GREEN). Report raw tool output. No "done" without evidence.

**R — Review.** Independent cross-vendor **Codex** review bound to the EXACT commit SHA:
`codex exec --cd <repo> --sandbox workspace-write` (or read-only) — **NEVER
`--dangerously-bypass-approvals-and-sandbox`** (a bypassed review is not valid gate evidence).
Drain every P0–P2; re-review at the new SHA after fixes. Receipt on PASS:
`PR_RELEASE_GATE_PASS head=<sha> reviewer=codex`.

**S — Ship.** Open a **DRAFT PR only** — never merge. Post the receipt + link to the Linear MUST
item + the finalisation-plan doc. **Human merge only** (or the UG-AUTONOMY-001 deterministic
controller for CARSI/RA/Unite-Group *after* its exact-HEAD checks + independent review + unanimous
Board + rollback all pass). Update the Linear plan status.

## Division of labour (safe) — distributed across the Tailscale fleet

- **Laptop (this machine) = build + orchestration.** Build agents run D→V in worktrees, self-verify,
  and hand back the branch + commit SHA — they do **not** run their own Codex review or open the PR
  (avoids the sandbox-bypass breach class, [[subagent-codex-sandbox-required]]).
- **Mac mini (`ssh mini-ts`, Tailscale) = Codex "mission control" review node.** PROVEN LIVE
  2026-07-25: `codex-cli 0.144.1` + `gh`(CleanExpo) + repos `~/CARSI ~/RestoreAssist ~/DR-NRPG` at
  `/Users/phill-mac`; a sandboxed `codex exec` executed an in-repo task end-to-end. The **R stage runs
  on the mini** for a true cross-MACHINE + cross-vendor independent review: the orchestrator pushes the
  WIP build branch to origin, then `ssh mini-ts 'zsh -lc "cd ~/<repo>; git fetch; git checkout <sha>;
  codex exec --sandbox read-only ..."'` returns the verdict + `PR_RELEASE_GATE_PASS head=<sha>
  reviewer=codex(mini)` receipt. Local Codex is the fallback if the mini is unreachable.
- **Hermes (mini, OpenAI OAuth) = optional second opinion** via the Margot/pi-ceo gateway
  (`margot_turn`) for a distinct-substrate refine pass on high-stakes copy/spec — not the release gate.

Parallel builds fan out on the laptop; reviews run on the mini so the gate stays trustworthy and the
laptop stays free to keep building. Never `--dangerously-bypass` anywhere on any node.

## First wave (2026-07-25) — CARSI + RA, agent-gated only

- **CARSI:** extend `check:iicrc-compliance` to catch static "earns/awards IICRC CEC" prose on
  non-approved courses + remediate the offending published course (the Codex-found gap the #651
  resolver fix doesn't cover). Licence-critical, market-blocking.
- **RA:** RA-7090 forward-fix — make `signing-policy` fail-closed (default ON, unknown=ON,
  no-key=reject when signing required), remove the silent unsigned-downgrade in capture, and
  canonicalise-then-verify over the exact persisted bytes; each with a negative/tamper test.
  Makes the privacy "signed / cannot be altered" claim actually true (the P0 that merged with #1987).

Founder-gated (queued, NOT built): CARSI Stripe/IICRC/prod-DB remediation; RA env vars, ABR GUID,
corpus ingest keys, one real purchase.
