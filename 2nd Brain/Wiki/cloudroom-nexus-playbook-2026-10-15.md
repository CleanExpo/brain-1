---
type: wiki
updated: 2026-10-15
integrated: 2026-10-15
tags: [cloudroom, nexus, mission-control, pi-dev-ops, durable-agents, harness, playbook]
---

# Cloudroom operating playbook for the Unite-Group Nexus

Related: [[cloudroom-ondrej-2026-10-14-ingest]] (launch pitch, class L),
[[../Sketches/durable-agent-harness-2026-10-14]] (durable-agent sketch: Cloudroom is a *trial backend
behind the adapter*, not the foundation).

**Evidence legend.** **O** = observed on the Mac Mini 2026-10-14 with read-only `room-cli`, `readlink`,
`df`, `launchctl`. **L** = vendor documentation (https://www.cloudroom.dev/docs and the
`davidondrej/cloudroom-gui` / `cloudroom-core` repositories). Nothing here was tested with a live
cloud thread. Nothing in Cloudroom was changed by this page: every setting below is a
recommendation for the founder to click or run.

Short source keys used below:
- **CFG**: `cloudroom-gui/gui/docs/configuration.md`
- **WT**: `cloudroom-gui/gui/docs/worktrees.md`
- **API**: `cloudroom-core/docs/api.md`
- **LIFE**: `cloudroom-core/docs/session-lifecycle.md`
- **HARN**: `cloudroom-core/docs/harnesses.md`
- **RCLI**: `cloudroom-gui/gui/plugins/bb-guide/skills/room-cli/SKILL.md` (the Mac's room-cli)
- **RCLI-C**: `cloudroom-core/src/mac/room-cli/SKILL.md` (the smaller cloud-side room-cli)
- **MAC**: `cloudroom-core/src/mac/cloud-mac/SKILL.md`
- **AUTO**: `cloudroom-gui/gui/plugins/automations/skills/automations/SKILL.md`
- **RETRY**: CFG § Provider retry plugin

## In plain English

Cloudroom is a control room for coding agents. Each job gets its own thread. A thread runs either on
the Mini (local) or in a rented Linux computer in Cloudroom's cloud. Cloud threads keep going when the
Mini sleeps or reboots. Pro costs US$50 a month. It covers about 1,000 cloud agent runs and "300+ hours"
of sandbox time every 30 days. The AI work itself is still paid by our own Claude Max and ChatGPT Pro
subscriptions, so Cloudroom adds no token bill.

What it is good for, for us:
1. **One thread per Linear ticket.** Each thread has its own sandbox and its own branch. It sends the
   work back as a pull request, which a human still merges.
2. **Fan-out.** A lead agent can start helper agents and gets a message each time one finishes.
3. **Teleport.** A chat started on the Mini can be moved to the cloud, so the Mini can be closed.
4. **Scheduled check-ups.** It can re-ask a cloud thread on a schedule, even with the Mini off.
5. **Several Claude logins.** Up to 10 Claude Max and 10 ChatGPT accounts can be stored.
   **It does not switch automatically when one runs out.** It waits for the limit to reset, or you
   click "Use" on another account.

What it is **not** for: anything that touches production, merges code, spends money, sends messages to
customers, or must never run twice. Those stay with Mission Control's own gates and with you.

**Five clicks I recommend you make (none applied yet):**
1. Settings → Mac access: change **Full → Ask first**. It is currently Full, which lets cloud agents act
   on the Mini as you without asking.
2. Settings → Defaults: turn **Remove AI co-authors** off. It currently strips the "Co-Authored-By
   Claude" line that our commit rules require.
3. Settings → General → Privacy & diagnostics: turn **Share usage data** off.
4. Settings → Agents → Claude Code: add Max accounts #2 and #3 (each needs `claude setup-token`). Then
   Settings → Plugins → Provider retry: set **maximumWait** to **24 hours**.
5. Add the four repos as projects (Pi-Dev-Ops first) after tonight's estate migration has finished.

Run a two-week trial against T3 Code (section 5). Keep Cloudroom only if it wins on the numbers.

---

## 1. Cloudroom features mapped to Nexus needs

| Nexus need | Cloudroom feature | Fit | Notes and source |
|---|---|---|---|
| One durable run per Linear ticket | **Cloud thread**: own Linux sandbox, own branch, durable queue, "Open pull request" | Good | Accepted work survives closing the app. A sandbox sleeps after 20 idle minutes on Pro; files and history survive (L, cloudroom.dev/docs/cloud-threads). Core keeps an fsynced journal, and unfinished work becomes `unknown`/`unknown_after_restart` and **is never resent** (L, LIFE). This matches the sketch's "unknown is not replayed" rule. |
| Resume instead of restart | Core sleep/resume restarts the same native conversation | Good (cloud) | "The next prompt … resumes the same native conversation" (L, LIFE § Sleep idle sessions). This is the behaviour Slice 2 of the sketch wants. Local threads stop when the Mac sleeps (L, cloudroom.dev/docs/local-threads). |
| Hand a running chat to the cloud | **Teleport** (`/teleport`, `room-cli cloud teleport THREAD_ID [--to-local\|--status\|--cancel]`) | Useful | Works for Claude Code, Codex, Pi and OpenCode. Parent threads only. `.env`, running processes and terminals never move. On return, the Mac's version wins and cloud copies go to `.cloudroom/teleport/` (L, cloudroom.dev/docs/teleport). `cloud status` reports `teleport = True` (O). |
| Sub-agent fan-out | `room-cli thread spawn` children; parent gets a notice per finished child turn | Good | Each cloud child gets its own sandbox and a copy of the code on its own branch. It does not see the parent's later edits, so share work through Git (L, RCLI-C). The docs conflict: one page says cloud children share the parent's sandbox, while changelog v101 says they get their own. Treat isolation as **UNPROVEN** until observed. A Local parent's cloud child "starts from GitHub, so push first" (L, RCLI). |
| Scheduled jobs | **Automations**: local (agent or script mode; runs only while the Mac is awake) or cloud (`--cloud --thread`; re-prompts one cloud thread while the Mac is off) | Partial | A missed cloud run fires once. A run waits for the previous one. Three failures in a row pause it (L, AUTO). Cloud has no script mode. See section 4 for what goes where. |
| Use several subscriptions | **Accounts** plugin: up to 10 Claude Code + 10 Codex | Partial | "**Use** selects another; **nothing switches automatically**" (L, CFG § Accounts). "Cloud Codex is not covered yet." Accounts plugin is running (O). |
| Survive a usage limit | **Provider retry** plugin | Partial | It re-queues the turn after the window resets. Default `maximumWait` is 6 hours, and resets further out are **not scheduled**. It never moves work to another account. Credit or spend exhaustion schedules nothing (L, RETRY). It is running (O). This contradicts the sketch's "quota parks **or reroutes**": Cloudroom parks; rerouting stays our job (Slice 6). |
| Feedback loop | Agent self-filed bug reports (`bugReportsEnabled`), "Report a bug" in the thread header | Low value | It currently sends reports to the vendor (`bugReportsEnabled = True`, O). This is vendor feedback, not Nexus learning. Our learning sink stays `.harness/learning/*.jsonl` and the vault. |
| Skills in sandboxes | One-way sync of skills and instructions from Mac to sandboxes, "within a minute" | Good, with a caveat | L, cloud-threads page and changelog v68. Claude Code reads `~/.claude/skills` (L, CFG § Skills). This covers the **whole** estate skill library, including skills that assume Mini paths (`/Volumes/...`) and will fail in a Linux sandbox. Cloud Hermes copies the `~/.hermes` login and keys (L, cloudroom.dev/docs/harnesses). |
| Agents controlling Cloudroom | `room-cli` (Mac: every command; cloud: own thread, children, automations, `mac run\|pull\|push`) | Good | Local agents get `ROOM_CLI`, `ROOM_SERVER_URL`, `ROOM_PROJECT_ID`, `ROOM_THREAD_ID` (L, CFG § Cloudroom CLI). The Mac CLI works against `http://127.0.0.1:39886` (O). |
| Secrets | `room-cli secret request VAR … --write-env .env.local` (secure form, mode 0600) | Good | Never in chat (L, `cloud-secrets/SKILL.md`). Fits credential-custody. |
| Multi-harness cockpit | Providers: claude-code, codex, pi, ACP (cursor, hermes-agent, opencode …) | Good | Running: provider-claude-code, provider-codex, provider-pi, provider-acp (O). Cloud harnesses advertised: codex, pi, cursor, claude-code, fx, opencode, hermes (O, `cloud status --json`). |

## 2. Recommended settings (exact values)

Current values were read on 2026-10-14 with `room-cli settings show --json` and `room-cli cloud status --json` (O).
The "Command" column lists the CLI equivalent. **Founder to click or run; not applied by this page.** The
founder is configuring providers in the GUI right now, so do not run two writers at once.

`room-cli` on the Mini needs a full path:
`ELECTRON_RUN_AS_NODE=1 /Applications/Cloudroom.app/Contents/MacOS/Cloudroom /Applications/Cloudroom.app/Contents/Resources/app.asar.unpacked/node_modules/bb-app/host-daemon/dist/room-cli`
(below written as `room-cli`).

| Setting | Now (O) | Recommend | Command / where | Why |
|---|---|---|---|---|
| Provider order (`providerOrder`) | `[]` (install order) | `["claude-code","codex","acp-cursor","acp-hermes-agent","pi"]` | `room-cli settings general providerOrder '[...]'` / Settings → Providers | Puts subscription lanes first. Hermes (MiniMax/OpenRouter) is the only API-key lane, so it goes last. Ids are from L, CFG § Custom ACP Agents. Check `acp-hermes-agent` appears once `hermes` is on PATH. |
| Default provider (`defaultProviderId`) | `claude-code` | keep `claude-code` | — | Max subscription; matches policy. |
| Branch prefix (`managedBranchPrefix`) | `room/` | `cloudroom/` | `room-cli settings general managedBranchPrefix cloudroom/` | Keeps Cloudroom branches apart from `mesh/<machine>/<ticket>` (mesh runner) and from human branches. This makes the scorecard countable with `git branch -r --list 'origin/cloudroom/*'`. It only affects new branches (L, CFG). Leave `mesh/*` to the mesh runner, whose push exemption covers only its own refs. |
| Worktree retention (`worktreeRetention`) | `30d` | `7d` | `room-cli settings general worktreeRetention 7d` | Branches survive removal; uncommitted changes are lost (L, CFG). 7d bounds disk use while still covering a weekend. Our rule is to push before archiving. |
| Command Guard (`commandGuardEnabled`) | `true` | keep `true` | — | "Accident prevention, not a sandbox" (L, CFG). It does not cover Cloud Claude Code: the doc lists only Cloud Codex/Pi. |
| Telemetry (`telemetryEnabled`) | `true` | `false` | `room-cli settings general telemetryEnabled false` / Settings → General → Privacy & diagnostics | Telemetry goes to PostHog (L, cloudroom.dev/privacy). It applies immediately (L, CFG). |
| Agent bug reports (`bugReportsEnabled`) | `true` | `false` during trial | Settings (see changelog v79) | Agents should not send estate context to a third party unprompted. |
| Remove AI co-authors (`stripAiCoAuthorsEnabled`) | `true` | **`false`** | `room-cli settings general stripAiCoAuthorsEnabled false` | When on, it strips `Co-authored-by` lines **and turns off Claude Code's own commit/PR attribution** (L, CFG). That conflicts with the estate commit-attribution rule. Start a new session after changing it. |
| Mac access | `full` (`macAccessLevel`, O) | **Ask first** for the trial; Read-only once stable | GUI only (sidebar chip / Settings). **Do not change from an agent.** | At Full, cloud agents run `room-cli mac run --write` on the Mini as Phill without approval (L, MAC). The sketch's NO-GO says: "Hosted Cloudroom with Full Mac access is not a production substrate." Under Ask first, approvals wait up to 5 minutes. |
| Copy logins to cloud (`copyLogins`) | `true` (O) | founder decision; leave unchanged | GUI | Sandboxes hold our subscription logins, and "the agent can read anything inside its own sandbox, including your logins" (L, cloud-threads). |
| Provider retry `maximumWait` | default 6 hours | `24 hours` | `room-cli plugin config provider-retry set maximumWait "24 hours"` | Claude Max weekly windows and Codex resets can be more than 6 hours away. Without this, those retries are dropped silently. |
| Accounts | machine login only (assumed; not inspected, since secrets live there) | add Max #2 and #3 | Settings → Agents → Claude Code → add (`claude setup-token`) | Founder-only credential action. Switching is manual (**Use**). |
| Claude Code memory and native subagents | default | leave on locally | Settings → Providers → Claude Code | The cloud adapter already disables hidden native subagents (L, HARN). |
| Workflows plugin | disabled (O) | leave disabled | — | Overlaps with Mission Control's dispatcher, and the harness-wrapper contract allows no second executor. |
| Keep Awake plugin | running (O) | enable for the Mini host | `room-cli keep-awake enable` (CFG uses `bb keep-awake`) | Local automations and threads stop when the Mac sleeps. |

### Projects (one per repo on the SSD)

Only `proj_personal` exists today (O). **Wait until the overnight estate migration is finished**, then
add projects pointing at the canonical checkouts. Do not point a project at a worktree or a stale clone.

| Project | Source path | First use |
|---|---|---|
| Pi-Dev-Ops | `/Volumes/Mini Mini 2T Storage/code/Pi-Dev-Ops` | trial tickets, mesh reconciler automation |
| Unite-Group | `/Volumes/Mini Mini 2T Storage/code/Unite-Group` | Mission Control tickets |
| CARSI | `/Volumes/Mini Mini 2T Storage/code/CARSI` | later |
| RestoreAssist | `/Volumes/Mini Mini 2T Storage/code/RestoreAssist` | later. RA Tier-1 work (auth, tenancy, billing, migrations) stays out of Cloudroom. |

To add one: Settings → Projects, or `room-cli project create --help` and follow live help. Per-repo setup
should be a **later PR in each repo, not now**. It needs a committed `.worktreeinclude` (gitignore syntax;
`.env*` is copied, symlinks skipped) and `.bb-env-setup.sh` (bash, 15-minute timeout; failure blocks the
thread) (L, WT). Install dependencies in the setup script rather than copying `node_modules`, which WT says
is slow. Cloning is also the estate lesson: a symlinked `node_modules` gets emptied by `npm ci` (memory:
receipt_npm_ci_wipes_symlinked_node_modules_target). Cloud threads use a separate account-wide setup script
under Settings → Cloud environment (L, changelog v76).

### Where worktrees land (internal disk vs SSD)

- Managed worktrees live at
  `<data dir>/plugins/environment-git-worktree/host-data/worktrees/<thread-id>/<repo-name>`
  (L, WT; `apps/server/src/services/threads/workspace-paths.ts` joins the data dir and `worktrees`).
  **There is no separate worktree-location setting.** The only lever is the data dir
  (`ROOM_DATA_DIR` / `BB_DATA_DIR`, set together with the ports; CFG § Packaged Cloudroom desktop).
- On the Mini, `~/.gui-cloudroom` is a symlink to
  `/Volumes/Mini Mini 2T Storage/Application-Data/Cloudroom/gui-cloudroom` (O). The SSD has 1.8 TiB free,
  while internal `/` has about 20 GiB free (O, `df`). So **worktrees land on the SSD through the symlink.
  No fix is needed.** The worktrees directory does not exist yet, because no worktree thread has run.
  This is therefore inferred from the doc and the symlink, not observed. To prove it, start one Worktree
  thread, then run `ls "$(readlink ~/.gui-cloudroom)/plugins/environment-git-worktree/host-data/worktrees"`.
- **Still on the internal disk:**
  - Claude/Codex native session stores (`~/.claude`, `~/.codex`)
  - T3 Code's data at `~/mission-control/t3-runtime/data` (O, launchd plist)

  The `mac-mini-external-storage` skill owns any move of these. Do not move them during the migration.
- Do not "fix" this by replacing the symlink with a Cloudroom launcher override. The packaged app ignores
  inherited BB settings, and an isolated instance needs all three `ROOM_*` values changed together (L, CFG).
  The symlink is simpler and already in place.

## 3. Mission Control / Pi-Dev-Ops dispatch into Cloudroom

The rules come from the harness-wrapper contract (Unite-Group `origin/main` 76c56b6c,
`docs/mission-control/harness-wrapper-contract.md`): **no new executor, no new dashboard, no third job
surface**. Dispatch goes through `apps/workspace/src/server/lanes/` (`cli-adapter.ts`). So Cloudroom
joins as **one more backend behind the CLI adapter**, not as a new dispatcher.

**Recommended path: `room-cli … --json` against the local backend (127.0.0.1:39886).**

```sh
# admission (truthful backend availability)
room-cli status --json
room-cli cloud status --json      # ready, harnesses, macAccessLevel, teleport …
# start one supervised lane = one thread, idempotent
room-cli thread spawn --project <PROJ> --machine cloud --provider codex \
  --model <MODEL> --request-id <runId> --title "<LINEAR-ID> <title>" --prompt "<ticket brief>"
# observe and steer
room-cli thread show <THREAD> --json ; room-cli thread output <THREAD> ; room-cli thread log <THREAD>
room-cli thread queue list <THREAD>
room-cli thread tell <THREAD> "..." ; room-cli thread stop <THREAD> ; room-cli thread archive <THREAD>
```

(L, RCLI § Cloud threads.) Note that RCLI lists **Codex and Pi** as the supported cloud spawns from
the Mac's room-cli, while core advertises claude-code too (O). Verify a cloud Claude Code spawn before
relying on it.

How this maps to the contract's Tier-3 DISPATCH duties:

| Contract duty | Cloudroom mechanism | Gap |
|---|---|---|
| Canonical run identity (`runId`, `laneId`, `machineId`, backend id) | `--request-id runId`; thread id; `--title` carries the Linear id | Our ledger must store the thread id. Cloudroom does not know `laneId`. |
| Duplicate dispatch returns a conflict | Same `--request-id` returns the same start; different content returns `request_conflict` (L, API conventions) | Good. The atomic claim must still be taken in our ledger **before** spawning (UNI-2403/2410). |
| Truthful backend admission | `status --json`, `cloud status --json` (`ready`, `error`, harness list) | A `ready=True` flag is not proof that a run will start. Treat a spawn receipt `failed` as a refusal. |
| Stop = process-tree termination acknowledged, then cleanup | `thread stop` pauses the queue and stops the turn. Archive gives a 5-minute grace, then `git worktree remove --force` (L, WT). Core waits for descendants on protected Linux (L, LIFE). | **Not equivalent** for Local threads. `thread wait --status idle` "only checks a status" (L, RCLI). Confirm stop by reading the thread state and the queue. |
| Bounded, redacted event evidence | Core events/SSE (`/v1/sessions/{id}/events`, 256 per page) | Records are not harness-neutral (L, API), so our adapter must redact and cap before persisting. |

**Other surfaces:**
- **`@cloudroom/sdk`** (`gui/packages/sdk`, version **0.0.1**; `createNodeBbSdk`): it is pre-1.0 and
  undocumented on the site. Do not build Mission Control on it yet. Re-evaluate at a tagged release.
- **Core HTTP API** (`:9840`, bearer `CLOUDROOM_TOKEN`; L, API) is the **self-hosted Linux Core**, not the
  hosted product. It is the strongest durability surface, with idempotent `request_id`s, fsynced receipts,
  `GET /v1/sessions/{id}/recovery`, and resume without replay. However, self-hosting means a Linux VM, and
  the guide is "still being prepared" (L, FAQ). This is the sketch's open question ("Core backend in a VM
  on the SSD?"). Defer it until after the trial.

**What NOT to dispatch to Cloudroom:**
- Waterline Class 2/3 actions: production mutation, merge, deploy, credential or permission change, spend,
  publication, customer messages. L3 stays forbidden in Phase 1.
- Anything that must be at-most-once and could already have had an external effect. Cloudroom will not
  resend `unknown` work, but our side must not re-dispatch it blindly either.
- RestoreAssist Tier-1 changes (auth, tenancy, billing, migrations, AI-in-claims) and anything needing
  the release gate's independent review lane. Cloudroom produces a branch; the release gate still governs
  push, PR and merge.
- Work that needs the vault, `/Volumes/...` paths or Mini-only tooling (Keychain, launchd, Hermes memory)
  from a cloud sandbox. Using Mac access to reach these is exactly the NO-GO.
- Hermes-in-cloud with Claude models over OpenRouter (`openrouter:anthropic/...`). That is an API-key path
  to Claude and breaks the subscriptions-only policy. Hermes lanes use MiniMax or non-Anthropic and
  non-OpenAI OpenRouter models only.

## 4. Automation candidates for Nexus

The rule (L, AUTO): use **script** mode when the output is fixed by code. It runs locally and prints
nothing when there is nothing to report, giving a silent tick. Use **agent** mode only when reasoning is
needed. Use **cloud** only when it must run with the Mini off. Create with `--project` set explicitly.
Agent-spawned threads cannot create automations.

| # | Automation | Mode / where | Harness, model | Cadence | Cost / quota | Overlap check |
|---|---|---|---|---|---|---|
| A1 | **Mesh-claim reconciler check**: list `mesh_work_claims` rows in `working` whose run is not alive and print only offenders | script, local (Mini) | none (no model) | every 15 min | $0, no quota | Read-only check; it does **not** release claims. That stays Slice 1 of the sketch. Must not duplicate `com.unite-group.mesh-heartbeat` / `mesh-runner` (both loaded, O). |
| A2 | **Nightly dependency watch** for Pi-Dev-Ops and Unite-Group: `npm outdated --json` / `pip list --outdated`, plus `gh api` Dependabot alerts; summarise new high/critical only | agent, local, 02:00 AEST | Codex (Pro), low reasoning | nightly | ChatGPT Pro window; about 1 turn | Report to the founder queue; never auto-bump. |
| A3 | **Linear triage digest**: new `mesh:auto` / unlabelled tickets, proposed labels and duplicates, output as a draft list | agent, local | Claude Code (Max), Sonnet-class | weekdays 07:30 | Max window; 1 turn/day | Draft only. Linear writes are Class 2 and need approval, so the agent proposes and Mission Control applies. Uses the existing pi-ceo Linear lane, not a new connector. |
| A4 | **Provider-retry and account health**: `room-cli provider-retry status --json` and the accounts "Limit hit" state; print only on a stuck retry or a limited account | script, local | none | hourly | $0 | Feeds the scorecard. Pairs with `com.unite.hermes-model-health`. |
| A5 | **Mission Control runner liveness while the Mini sleeps**: cloud thread prompted to `room-cli mac run` a read-only status of the continuous-runner | cloud, re-prompts one thread | Codex (cloud login) | every 2 h | Uses cloud agent quota (1,000 per 30 days on Pro: 12/day ≈ 360 per month) | **Only under Read-only/Ask-first Mac access.** If the Mac is unavailable, report and stop. Otherwise prefer A1-style local scripts. |

**Keep elsewhere:**
- Hermes cron (`com.hermes.empire.cron-tick`, O): keep it for Hermes-native jobs. It has known
  weaknesses (sketch: "not a retry queue"; 263 out-of-credit failures), but moving jobs to Cloudroom
  local automations would add a third job surface (wrapper contract §2). Move a job only by retiring its
  Hermes twin in the same change.
- Mesh runner (`com.unite-group.mesh-runner`): keep it as the ticket executor. Cloudroom is trialled as a
  backend it could call, not as a replacement.

## 5. Two-week trial scorecard: Cloudroom vs T3 Code

**Window:** Thu 15 Oct to Thu 29 Oct 2026. **Baseline:** T3 Code, `com.unite.mission-control.t3-mini`
(node `t3 start --port 3781`, data `~/mission-control/t3-runtime/data`, log `t3-mini.log`; O).
**Workload:** run 10 comparable Nexus tickets (Class 0–1, Pi-Dev-Ops / Unite-Group) on each, assigned
alternately. Never run the same ticket twice in parallel.

| Metric | How counted | Cloudroom source | T3 source | Bar to adopt |
|---|---|---|---|---|
| Tickets reaching a PR-ready pushed branch | count | `git branch -r --list 'origin/cloudroom/*'` + `gh pr list --search head:cloudroom/` | T3 runs' branches + `gh pr list` | ≥ T3 |
| Work lost (uncommitted changes gone, thread `failed`/`process_lost` with no branch) | count | `room-cli thread list --include-archived --json` (status, error) | `t3-mini.log` + worktree check | 0, and < T3 |
| Survived Mini sleep or reboot without restart | count of runs that resumed vs restarted | thread events (`state` after reboot) | log | Cloudroom > T3 |
| Founder minutes per ticket (prompting, unblocking, approvals) | founder tally, 1 line per ticket in the daily note | — | — | ≤ T3 |
| Quota stalls and how they resolved | count + wait hours | `room-cli provider-retry status`, accounts "Limit hit" | T3 log | no silent drops (`maximumWait` exceeded = fail) |
| Duplicate or uncertain side effects | count | thread receipts `unknown*` | — | 0 |
| Cloud usage | agents used / 1,000; sandbox hours / 300 | Cloudroom account page (founder) | n/a | < 50% of Pro allowance |
| Disk used on SSD vs internal | GiB | `du -sh "$(readlink ~/.gui-cloudroom)"` daily; `df -h /` | `du -sh ~/mission-control/t3-runtime/data` | internal free never < 15 GiB |
| Policy breaches (API-key Claude/OpenAI, Mac `--write` without approval, Class 2+ action) | count | thread logs grep, Mac access approvals | — | 0, and any breach ends the trial |

**Rules:**
- Read state only through `room-cli … --json` and the GUI. Never query `bb.db` directly.
- Record each day's numbers once in the vault daily note.
- A metric with no reading that day is **UNPROVEN**, not zero.
- **Decision on 29 Oct:** adopt Cloudroom as a lane backend if every bar holds. Otherwise keep T3 and
  revisit Core self-hosting.

## 6. Risks and the settings that mitigate them

| Risk | Mitigation |
|---|---|
| Cloud agents act on the Mini as Phill (Mac access currently **Full**, O) | Mac access → Ask first, then Read-only. Never dispatch Mini-dependent work to cloud. MAC says refused changes must not be retried. |
| Logins and keys readable inside sandboxes (copyLogins on; Hermes copies `~/.hermes` keys to cloud) | Use dedicated subscription accounts for cloud (Max #2/#3), not the primary. Do not run Hermes in cloud until a key-scoped OpenRouter/MiniMax key exists. Secrets only via `room-cli secret request`. |
| Claude routed through an API key by mistake (Hermes `openrouter:anthropic/...`, Pi `openrouter/...`) | Provider order puts subscriptions first. Treat any Anthropic/OpenAI model string on an API-key lane as a policy breach on the scorecard. |
| Account switching assumed automatic | It is manual (L, CFG § Accounts). Set `maximumWait` 24h. Mission Control's lane registry (sketch Slice 6) owns rerouting. |
| Commit attribution silently stripped | `stripAiCoAuthorsEnabled false`. |
| Uncommitted work lost on archive or retention | `worktreeRetention 7d`; agents push a WIP branch before archive; the 5-minute archive grace is not a backup. |
| Command Guard seen as a safety boundary | It is not (L, CFG). It skips Cloud Claude Code. The real boundaries are branch-only work, the release gate and human merge. |
| Third job surface / second dashboard | Cloudroom stays behind `cli-adapter.ts`. Workflows plugin stays disabled. Automations replace a Hermes job only one-for-one. |
| Product maturity: early beta, single maintainer, doc conflicts (child sandboxes), SDK 0.0.1, `gui/docs/cloudroom.md` 404 | Trial-only status. Re-verify every behaviour above with a live thread before relying on it. Pin the app version during the trial (turn Auto-update off only if an update breaks a run). |
| Vendor data flow (telemetry to PostHog, thread-title text sent for naming, voice to OpenRouter; cloud history kept until deleted, 1-year auto-delete) | `telemetryEnabled false`, `bugReportsEnabled false`; turn off "Rename vague titles" if titles may hold client names. No RA customer data in cloud threads. |
| Internal disk pressure (about 20 GiB free) | Cloudroom data already on the SSD. Watch `df -h /` daily during the trial; harness session stores stay internal. |
| Running during the estate migration | No projects added and no repo touched until migration completes. |

## Founder actions (summary)

1. **Click** Mac access → Ask first.
2. **Run or click** telemetry off, bug reports off, co-author stripping off, branch prefix
   `cloudroom/`, retention `7d`, provider order, `maximumWait` 24h.
3. **Credential (founder only):** add Max #2/#3 via `claude setup-token`.
4. **After migration:** add 4 projects, start one Worktree thread, and confirm the worktree path is on
   the SSD.
5. **Trial:** 15–29 Oct, as in section 5.
