---
type: strategy
status: active
created: 2026-07-25
owner: Margot
north_star: AUD $2B acquisition by 2028-06-30
---

# Pathway to success — four-project execution system

Generated: 25/07/2026 · Horizon: 20 moves · Planner: forward-planner

## Win condition

Within the first execution runway, Unite Group has one governed operating system spanning this MacBook and the Mac mini, and CARSI, Unite-Group, RestoreAssist and Synthex each have a current evidence-bound delivery lane.

- [auto] Claude CLI and Codex CLI produce verified local responses, with no secret exposure.
- [auto] Mac mini is Tailscale-reachable and has least-privilege SSH access from this MacBook; no password or broad production credential is copied.
- [auto] Every project works from a clean isolated worktree or an immutable review clone; dirty canonical repositories remain untouched.
- [auto] Every lane has a checkable outcome, owner, dependency, stop condition, test command and evidence location.
- [auto] CARSI closes its exact-spec standalone Codex gate before implementation.
- [auto] RestoreAssist closes immutable-candidate, Swift/Xcode, hardware, storage and database evidence gates before PR or production claims.
- [auto] Unite-Group closes M14A constitutional verification and sequences PR #913 behind the dependency repair in PR #914.
- [auto] Synthex clears low-risk dependency readiness and scopes the unresolved RLS/Redis integrity lane from current source.
- [human] Phill retains sole approval for merges, production deployment, migrations, spend, credentials and external commitments.
- [human] The portfolio can show weekly evidence of revenue relevance: client outcome, activation, retention, conversion, or defensibility—not just engineering activity.

## Board state

**Exit authority:** the current wiki exit thesis requires a platform narrative, proprietary data/network effects, international scalability, repeatable onboarding and revenue retention. It also records an implied $167M–$250M ARR requirement at an 8–12x strategic multiple; engineering throughput alone cannot bridge that gap.

**Operational authority:** CCW remains priority #1. No ad spend. Synthex owns in-house marketing. Vetted clients only. Agents execute, but production and external commitments remain human-gated.

**Local execution plane:** Claude CLI 2.1.219 and Codex CLI 0.145.0 both returned verified responses on 25/07/2026. Tailscale reaches `unite-mac-mini` directly at 100.107.147.59 in 81 ms; ports 22 and 5900 are open. SSH authentication is not yet established.

**Repository truth:**
- CARSI canonical checkout is dirty on `chore/nexus-agents-bridge`; use the frozen v4 clone/worktree. PR #650 is open and mergeable.
- Unite-Group canonical checkout is six commits ahead and twelve behind `origin/main`; do not build in it. PR #914 is CI-green. PR #913 is blocked only by the active-lockfile audit and must not leapfrog #914.
- RestoreAssist canonical checkout is hundreds of commits behind and heavily dirty; preserve it. Current custody candidate is frozen at `b0b4e3b0…`; source review passed but immutable manifest verification, Xcode/hardware and live fixture gates remain.
- Synthex canonical checkout is on `fix/remove-redis-from-health-check`; open dependency PRs #815/#817/#818/#819 are CI-green. PR #816 is blocked and is a major Sharp change, so it stays out of the fast lane.

## The gap

| Win-condition item | Status | Gap |
|---|---|---|
| Local Claude/Codex operating | present | Convert one-shot proof into governed project lanes |
| Mac mini collaboration | partial | SSH trust/auth and remote CLI inventory absent |
| Durable four-project board | partial | Existing board exists; current pathway cards and evidence contract absent |
| CARSI execution | partial | Exact v4 standalone Codex verdict absent |
| RestoreAssist execution | partial | Source semantics pass; immutable/hardware/live-path evidence absent |
| Unite-Group execution | partial | M14A successor gates blocked; PR #913 dependency ordering unresolved |
| Synthex execution | partial | Green dependency PRs await approval; RLS/Redis current-state scope not frozen |
| Revenue proof loop | absent | Engineering outputs not yet linked to weekly revenue/retention evidence |

## The spine — 20 moves

1. **Freeze current authority and source state** — Deliverable: exact wiki, Git, PR, CI and dirty-tree snapshot. Verify: paths, HEADs and GitHub URLs recorded. Unlocks: every lane. Requires: none.
2. **Prove local model workers** — Deliverable: read-only Claude and Codex heartbeat receipts. Verify: exact `CLAUDE_CLI_CONNECTED` and `CODEX_CLI_CONNECTED` outputs. Unlocks: specialist build/review separation. Requires: move 1.
3. **Establish least-privilege Mac-mini trust** — Deliverable: SSH key-based command channel over Tailscale, without shared passwords. Verify: remote host/user/version plus CLI inventory; key fingerprint recorded, no secret output. Unlocks: physical two-Mac rehearsal and workload split. Requires: move 2 and one operator login/key-install action.
4. **Create the execution-board contract** — Deliverable: four parent lanes plus gated review/integration cards with worktree, owner, heartbeat, stop and evidence fields. Verify: `hermes kanban show` read-back for each card. Unlocks: durable multi-profile execution. Requires: moves 1–2.
5. **Run CARSI’s standalone Codex specification review** — Deliverable: verdict bound to v4 HEAD `4b9bbdd0…`, tree and manifest. Verify: real Codex session ID, exact hash, severity-ranked findings. Unlocks: CARSI gate closure. Requires: moves 1–2.
6. **Close the CARSI judge/spec gate** — Deliverable: 100/100 judge packet if Codex passes, or a repaired v5 spec plus fresh review if it fails. Verify: no open unsupported claim or finding. Unlocks: implementation. Requires: move 5.
7. **Implement CARSI source-package integrity under TDD** — Deliverable: six-course import/preflight/equality/CEC controls in a clean worktree. Verify: RED→GREEN tests, type-check and content guards. Unlocks: independent review. Requires: move 6.
8. **Freeze, review and package the CARSI PR** — Deliverable: immutable manifest, independent review and merge-ready PR—not merged. Verify: CI and exact-diff evidence plus PR URL. Unlocks: founder approval. Requires: move 7.
9. **Close RestoreAssist immutable-candidate authority** — Deliverable: independently verified manifest and 50 members for `b0b4e3b0…`. Verify: aggregate/member hash report. Unlocks: technical evidence continuation. Requires: explicit permission after prior command denial.
10. **Compile and exercise RestoreAssist’s native surface** — Deliverable: Xcode/Swift build and simulator proof for RoomPlan/device-signing registration. Verify: build log and launched bundle. Unlocks: real-device test. Requires: move 9 and explicit permission after prior Xcode denial.
11. **Run RestoreAssist physical/live evidence rehearsal** — Deliverable: LiDAR capture, Keychain relaunch/lock, original-object retrieval and live Postgres snapshot/pagination proof. Verify: signed fixture receipts and retrieval hashes; no production migration. Unlocks: final independent review. Requires: moves 3 and 10.
12. **Freeze, review and package RestoreAssist** — Deliverable: successor manifest, provider-independent review and merge-ready PR—not merged. Verify: full suite, hardware/live evidence references and PR URL. Unlocks: founder approval. Requires: move 11.
13. **Close Unite-Group M14A controller gates** — Deliverable: complete Python, Node, type-check, build and container evidence for the repaired mutable tree. Verify: fresh controller logs. Unlocks: successor freeze. Requires: explicit permission after prior command denial.
14. **Freeze and independently review M14A** — Deliverable: exact commit/tree/manifest and standalone Codex constitutional verdict. Verify: relabelling/exploit regressions fail closed and all gates pass. Unlocks: board continuity candidate. Requires: move 13.
15. **Sequence Unite-Group PRs #914 then #913** — Deliverable: dependency-safe decision pack: #914 remains CI-green; #913 is rebased/rechecked only after #914 lands with explicit approval. Verify: no stacked PR, no active-lockfile failure, exact PR status. Unlocks: governed continuity release. Requires: move 14 and founder merge approval for #914.
16. **Triage Synthex dependency PRs** — Deliverable: exact-diff and compatibility decision pack for #815/#817/#818/#819; #816 isolated as a major upgrade. Verify: all current required checks and source changelog impact. Unlocks: low-risk dependency approvals. Requires: move 1.
17. **Freeze Synthex’s current integrity gap** — Deliverable: current-source spec for four OPEN-TRUE RLS leaks plus the Redis health-check branch, with real user/revenue impact. Verify: source/test evidence and judge score; unsupported “SOC 2” claims excluded. Unlocks: bounded repair. Requires: move 16.
18. **Build and independently review the Synthex repair lane** — Deliverable: clean-worktree TDD repairs, current CI, and merge-ready PR—not merged. Verify: RLS adversarial/static tests, auth ratchet, unit, type, lint and build. Unlocks: safer CCW/internal marketing engine. Requires: move 17.
19. **Connect outputs to portfolio proof** — Deliverable: Nexus/CRM evidence rows linking each shipped candidate to client outcome, activation, retention, conversion or defensibility. Verify: weekly RYG report contains source links and no invented metrics. Unlocks: acquisition-grade operating narrative. Requires: moves 4, 8, 12, 15 and 18.
20. **Run the weekly judge-and-learn loop** — Deliverable: board review that stops stale lanes, measures the prior week, reprioritises by revenue and recertifies the next move graph. Verify: no unresolved critical dependency and every “done” claim has immutable evidence. Unlocks: continuous execution without motion theatre. Requires: move 19.

## Branch points

- **Move 3 — remote trust:** if Tailscale SSH is enabled and advertises a host key, use it; otherwise install the existing `nexus_ed25519.pub` key through one operator-authenticated Screen Sharing session. Never copy a private key or password.
- **Move 5 — CARSI verdict:** PASS → move 6 judge packet; REQUEST_CHANGES → repair the spec and re-freeze before move 6. Implementation remains blocked either way until move 6 closes.
- **Move 9/10/13 — denied commands:** explicit approval → execute once and preserve logs; no approval → keep the lane blocked and continue independent work elsewhere. Never disguise or retry a denial.
- **Move 16 — Synthex upgrades:** patch/minor with verified compatibility → approval packet; major/native-image change → isolated migration worktree and deeper test matrix.

## Risk horizon

- **Activity without ARR impact** → move 19 makes commercial evidence a completion requirement.
- **Dirty canonical trees lose work** → moves 1 and 4 require clean worktrees/manifests and prohibit resets/stashes.
- **Two agents edit the same files** → board card owns branch and file scope; dependency-bound work stays serial.
- **Mac mini becomes an ungoverned production operator** → move 3 grants command access only; merges, deployments, migrations, spend and secrets remain L3.
- **Green CI hides provenance/security defects** → each meaningful candidate gets immutable freeze and independent review.
- **Synthex marketing claims outrun evidence** → move 17 excludes unsupported SOC 2/revenue claims and move 19 requires sourced metrics.
- **RestoreAssist simulation is mislabelled hardware proof** → moves 10–11 separate simulator, physical device, live storage and live database evidence.

## Red-team findings pulled forward

- The $2B target cannot be justified by “one business at $8M ARR”; the current thesis implies $167M–$250M ARR at 8–12x. Revenue evidence is therefore move 19, not optional reporting.
- Mac-to-Mac reachability is not collaboration. SSH authentication and remote CLI inventory are separate proof in move 3.
- RestoreAssist’s source review passing does not authorise a PR while candidate binding and real Apple/live-path evidence are absent; moves 9–12 preserve that distinction.
- Unite-Group PR #913 cannot be treated as ready merely because most checks pass; its one failing dependency check is intentionally sequenced behind #914 in move 15.
- Synthex’s four green dependency PRs are not auto-merge authority. They become a founder decision packet in move 16.

## Immediate next move

Run move 5 now because the exact CARSI v4 candidate is already frozen and local Codex is live. In parallel, prepare move 4’s board contract and move 16’s Synthex decision packet. Mac-mini SSH remains a one-action operator trust bootstrap rather than a reason to stop local progress.
