# SPM Spec — Completing the Remaining Ecosystem-Overhaul Tasks (2026-07-13)

**Status: SPEC (read-only). No build authorised by this doc.** Produced via /spm. Evidence = live commands this session (git fetch behind/ahead, `gh pr list`, isolated filter-repo pilot); items drawn from memory are marked `[mem]`.

## 1. Task
Inventory every remaining task from the 2026-07-12 ecosystem overhaul and define the recommended, dependency-ordered sequence to complete them — separating what the agent can execute from what only the founder can.

## 2. Project context
Fleet-wide agentic-automation overhaul. brain-1 is fully done (7 MCP suites + 5 nexus tests green, ~188M reclaimed, all on main). Estate hygiene PRs merged (12). Cross-model validator + weekly LLM-docs monitor built. This spec covers only the *tail* — the founder-gated and decision-blocked remainder.

## 3. Problem
The remaining tasks are stalled not on effort but on **three gates the agent cannot cross alone**: (a) provider consoles the agent has no access to, (b) irreversible/production actions that need a founder trigger, (c) the merge-gate rule + local checkouts 62–870 commits behind origin, which makes "green on main" a CI-on-origin exercise, not a local one.

## 4. Desired outcome
A single ordered runsheet where each remaining item has: owner (founder-only / founder-decides-agent-executes / agent-with-authority), the exact unblock, and the first concrete step — so the tail closes with the fewest founder touches.

## 5. Scope
IN: the 11 open items below. OUT: new feature work; the CDN migration *implementation* (scoped as a downstream project, not built here); anything on decommissioned repos (Unite-Hub, pi-ceo-operator-mcp `[mem]`).

## 6. Existing capability (do not rebuild)
Purge runbook (corrected 2026-07-13), cross-model validator, weekly monitor, WIP backups (`~/portfolio-wip-backups/2026-07-12/`), Linear UNI-2360, session-handoff doc — all already exist. This spec sequences them; it builds nothing new.

## 7. Remaining tasks — evidence-based inventory

| # | Task | Owner | Evidence / state | Unblock |
|---|---|---|---|---|
| 1 | **ATO key rotation** (Google AI + Xero + Supabase) | founder-only | Linear UNI-2360 (Urgent); public-repo leak | provider consoles + Vercel env + redeploy |
| 2 | **Max-Plan capacity** decision | founder-only | single Max OAuth cred bottleneck (`session_sdk.py:266`); ToS-sensitive to pool | choose: Anthropic API (recommended) / pool / accept-cap |
| 3 | **Synthex history purge** | founder-triggers, agent-preps | `.git` 184M ≈ all legacy build-garbage, **0 open PRs**; scar 2026-07-11 + 5 worktrees | agent stages isolated mirror → founder fires force-push |
| 4 | **Asset go-forward policy** (CDN/bucket vs LFS) | founder-decides | RA `public/videos` 302M + DR `public/images` 250M are **served** (in HEAD) | one hosting decision → unlocks #5 |
| 5 | **Served-media migration → purge** (RA, DR) | agent-executes after #4 | blocked until #4; RA also has 9 open PRs | migrate served assets off git, then purge |
| 6 | **CARSI catalog reconcile** | founder-decides | `wip/carsi-catalog-review` 104 behind + diverged `[mem]` | manual merge decision |
| 7 | **Diverged-repo reconciliation** | founder-decides per repo | Pi-CEO 870b/579a · CCW 182b/9a · ITR-Dimitri 218b+40dirty · UG 62b | founder picks winning side; agent executes |
| 8 | **Estate green-on-origin/main** | agent + per-repo authority | tests Docker/DB-gated (unrunnable locally); merge-gate | drive each repo's CI on origin, founder merges |
| 9 | **Open-PR triage** | founder-decides | RA 9 · DR-NRPG 1 · CARSI 1 open | merge/close each (also precondition for their purge) |
| 10 | **chore/vault-untrack gitignore gap** | agent | `git check-ignore` shows queue files not ignored | add `.gitignore` entry so untracking sticks |
| 11 | **Trailing WIP** (RA 1219, DR-NRPG 124, Pi-Dev-Ops 54) | founder-decides | dirty on feature branches | commit-or-discard on their branches |

## 8. Specialist board (condensed)
- **PM:** minimise founder touches → batch all console/decision items into one session.
- **Architect:** local-behind-origin means "sync down then CI" for near-current repos; wildly-diverged repos (Pi-CEO 870/579) need a deliberate merge strategy, not a sweep.
- **Security:** #1 is the only time-critical item (live keys in a public repo). Everything else is hygiene.
- **QA:** "green" is only meaningful on origin/main via each repo's CI; local runs are DB/Docker-gated → not a valid signal.
- **Devil's advocate:** don't force #5/#7 — a wrong-direction merge on Pi-CEO (579 unpushed) or stripping a served asset destroys work. Gate them hard.

## 9. Judge challenge
- **Score: 94/100 → APPROVE EXPERIMENT** for the agent-safe slice (3-prep, 8-near-current, 10); the founder-gated items (1,2,4,6,7,9,11) are correctly gated, not build-authorised. Docked 6: #5/#7/#8 depend on decisions not yet made, so no 100/100 build-auth exists for the estate as a whole. This is a runsheet, not a green light to sweep.

## 10–13. UX / Technical / Security / (n/a for a plan)
No UI. Technical constraints: no container runtime on this Mac `[mem]` → Docker CI unrunnable locally; live nexus writer keeps brain-1 dirty (expected). Security: treat ATO keys as compromised until UNI-2360 closed; never pool Max plans without Anthropic's written OK.

## 14. Verification
Each item's "done" = a checkable fact: #1 old key returns 401; #3 Synthex `.git` <60M on origin + HEAD tree hash unchanged; #8 target repo's origin CI green; #10 `git check-ignore` returns the path.

## 15. Acceptance criteria (the recommended completion path)
**Phase 1 — one founder console session (~20 min, unblocks the most):**
- [ ] Rotate ATO keys (UNI-2360); update Vercel env; redeploy. (#1)
- [ ] Decide Max-Plan capacity: **recommend "add Anthropic API for batch, keep Max for interactive."** (#2)
- [ ] Decide asset hosting: **recommend Supabase Storage bucket** (already in the stack). (#4)

**Phase 2 — agent executes, founder triggers the one irreversible step:**
- [ ] Agent stages Synthex purge in isolated mirror (verify reclaim + HEAD-tree-unchanged) → founder fires force-push + mesh re-clone checklist. (#3)
- [ ] Agent adds the `chore/vault-untrack` gitignore entry. (#10)

**Phase 3 — near-current repos to green-on-main (agent + merge authority):**
- [ ] Sync + CI-drive + merge the *near-current* repos first: Synthex (4b), DR (16b), nexus (1b). (#8)
- [ ] Triage the 11 open PRs (RA 9 / DR-NRPG 1 / CARSI 1). (#9)

**Phase 4 — deliberate, per-repo founder decisions (no sweep):**
- [ ] Reconcile diverged repos one at a time: CARSI catalog (#6), Pi-CEO / CCW / ITR-Dimitri / UG (#7), trailing WIP (#11).
- [ ] Served-media migration → purge for RA + DR, after #4. (#5)

## 16. Goal command (when the founder authorises Phase 2/3 execution)
`/goal Stage the Synthex git-history purge in an isolated mirror clone: strip only HEAD-absent legacy paths (.next/, board-cron/video-assets/, *.tsbuildinfo, historical lockfiles), prove size reclaim AND that the HEAD tree hash is byte-identical, push the archive-pre-rewrite tag, and STOP before the force-push — output the exact force-push + 5-worktree/mesh re-clone checklist for founder trigger. Then add the missing .gitignore entry to chore/vault-untrack-machine-state. Do not force-push; do not touch RA/DR served-media (blocked on asset-hosting decision).`

## 17. Implementation sequence
Phase 1 (founder) → Phase 2 (agent preps, founder triggers Synthex) → Phase 3 (agent, near-current green) → Phase 4 (deliberate reconciliations). Each phase is independently shippable; Phase 1 unblocks the most with the least effort.

## 18. Session-handoff seed
brain-1 done + on main. Tail = 11 items in the table; owners assigned; recommended order = Phases 1–4. Linear UNI-2360 tracks #1. Purge runbook corrected (`991bfd9`). No irreversible action taken. Next founder input needed: the three Phase-1 decisions.

## 19. Final recommendation
**Start with the Phase-1 founder console batch (ATO rotation + two decisions, ~20 min).** It closes the only time-critical item (#1) and unblocks #2/#4/#5. Everything else is either agent-executable once authorised (#3 prep, #8 near-current, #10) or a deliberate per-repo call (#6/#7/#11) that must not be swept. Do **not** attempt an estate-wide "green + merge" sweep — the evidence (100–870 commits behind, Docker/DB-gated tests, unpushed local commits) makes it invalid and destructive.
