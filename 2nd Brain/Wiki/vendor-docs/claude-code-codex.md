---
type: wiki
updated: 2026-10-21
source: Claude Code / Claude API / OpenAI Codex CLI changelogs and deprecation pages
evidence: official vendor pages read 2026-10-21 by a research sub-agent; lines under 'Coordinator checks' were re-run directly
---

> **Coordinator note:** local versions at read time were Claude Code 2.1.306 and Codex CLI 0.163.0 (sub-agent ran `--version`). Model-ID hits in skills are listed at the end of this page; fix them through the skills-library release gate, not by direct edit.


Researched 2026-10-21. Read-only. No paid APIs called. Sources were fetched today, so "fetched 2026-10-21" is the observation date for every page below.

The Claude Code CHANGELOG.md has no dates. Version dates come from the npm registry `time` field (`https://registry.npmjs.org/@anthropic-ai/claude-code`, fetched 2026-10-21). Line numbers below refer to `https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md` as fetched 2026-10-21.

Version-to-date map (npm): 2.1.263 = 09-06, 2.1.267 = 09-09, 2.1.268 = 09-10, 2.1.271 = 09-14, 2.1.274 = 09-16, 2.1.277 = 09-18, 2.1.280 = 09-22, 2.1.281 = 09-23, 2.1.283 = 09-25, 2.1.284 = 09-28, 2.1.285 = 09-29, 2.1.287 = 10-01, 2.1.288 = 10-02, 2.1.290 = 10-05, 2.1.292 = 10-06, 2.1.293 = 10-07, 2.1.295 = 10-08, 2.1.296 = 10-09, 2.1.299 = 10-14, 2.1.300 = 10-14, 2.1.301 = 10-15, 2.1.302 = 10-16, 2.1.303 = 10-18, 2.1.304 = 10-19, 2.1.305 = 10-20, 2.1.306 = 10-21.

---

## 0. Local comparison (observed 2026-10-21, this MacBook)

| Item | Local | Latest | Status |
|---|---|---|---|
| `claude --version` | 2.1.306 | npm `latest` = 2.1.306 (2026-10-21T02:28Z); `stable` = 2.1.304 | Current |
| `codex --version` | codex-cli 0.163.0 | Latest non-prerelease = rust-v0.163.0 (2026-10-15T21:30Z); 0.164.0-alpha.8 is a prerelease (2026-10-20) | Current |
| `ls ~/.claude/skills \| wc -l` | 405 entries (657 SKILL.md files found with `find -L`, counting nested library skills) | n/a | n/a |
| `~/.codex/config.toml` | `model = "gpt-6.1-sol"`, `model_reasoning_effort = "ultra"`, `sandbox_mode = "workspace-write"`, `approval_policy = "never"` | Codex default is GPT-6.1 Sol since 0.161.0 | Current |
| `~/.claude/settings.json` | 33 hooks across 16 events, `onFailure: "block"` on none of them; `defaultMode: auto`; `model: opus[1m]`; `effortLevel: medium`; 57 MCP allow rules, all in full `mcp__server__...` form | n/a | See actions |

### SKILL.md grep for retired or retiring model IDs

Command: `/usr/bin/grep -rlE --include=SKILL.md <pattern> ~/.claude/skills`. Positive control: `claude-opus-5-5` matched 2 files, so the grep reaches the files.

| Pattern (retiring/retired) | Files |
|---|---|
| `claude-sonnet-4-5` (retires 2026-11-30) | `~/.claude/skills/nexus-scientific/library/pi-agent/SKILL.md` (line 67) |
| `gpt-3.5-turbo` (shuts down 2026-10-23) | `~/.claude/skills/nexus-scientific/library/gget/SKILL.md` (line 745) |
| `o3` (o3-2025-04-16 shuts down 2026-12-11) | `~/.claude/skills/pi-dev-ops-model-farm/SKILL.md` line 69: label "`codex-1` (o3)". The label is stale: the slot actually runs the Codex default, GPT-6.1 Sol |
| `gpt-5` bare (gpt-5-2025-08-07 shuts down 2026-12-11) | `~/.claude/skills/pr-release-gate/SKILL.md` line 63. This is a historical benchmark mention (`openai/gpt-5`), not a call site |
| `anthropic/claude-opus-4.5` (OpenRouter slug; the API's `claude-opus-4-5-20251101` retirement is "not sooner than 2026-11-24") | `~/.claude/skills/nexus-scientific/library/markitdown/SKILL.md` lines 142, 265, 422 |
| claude-opus-4-1 / opus-4 / sonnet-4 / claude-3.x / haiku-4-5 / opus-4-5 (dashed form) / gpt-4 / gpt-4-turbo / gpt-4o / gpt-4.1 / o1 / o4-mini / o3-mini / gpt-5.x-codex / codex-mini-latest / dall-e / tts-1 / whisper-1 / gpt-image-1 | none |

The `claude-2` / `claude-3` hits in pi-dev-ops-model-farm are farm session-slot names, not model IDs. Scope limits: only SKILL.md files under `~/.claude/skills` were grepped (with symlinks followed). Other files in skill folders, PDO's own skills and repos were not checked.

Extra scan (hooks/bin/agents/settings.json): `TaskOutput` appears only as a name in a frozenset in `~/.claude/hooks/phone/tier_classifier.py:318`. That is harmless, but the tool no longer exists.

---

## 1. Claude Code (latest 2.1.306, 2026-10-21)

### 1a. Breaking or behaviour changes (FIX candidates)

- **Removed the TaskOutput tool.** Claude now reads a background task's output file with Read. `taskOutputMaxChars` and `TASK_MAX_OUTPUT_LENGTH` no longer have any effect. Source: CHANGELOG line 2243, v2.1.277 (2026-09-18).
  - Action for us: FIX (low). Remove `TaskOutput` from `hooks/phone/tier_classifier.py` `_HARNESS_INTERNAL`, and from any skill or brief that tells agents to call TaskOutput.
- **Hook `updatedInput` is now validated.** For PreToolUse and PermissionRequest hooks, unknown keys are dropped, and input the tool rejects denies the call. Source: line 318, v2.1.300 (2026-10-14).
  - Action for us: FIX/verify. Any estate hook that rewrites tool input must emit only valid keys.
- **`PermissionRequest` agent-type hooks no longer run.** They now error and point you to command or http hooks. Source: line 2137, v2.1.280 (2026-09-22). Our only PermissionRequest hook is a command hook (pixel-agents), so we are not affected.
  - Action for us: NONE.
- **`UserPromptSubmit` hooks now run before a skill or slash command expands.** A blocking hook also stops the skill's embedded `!` commands. A skill's own frontmatter UserPromptSubmit hook first runs on the prompt after the one that invokes it. Source: lines 511-512, v2.1.299 (2026-10-14).
  - Action for us: FIX/verify. Check that the L1 `decision_rights_matrix.py` (UserPromptSubmit) output is still correct when the prompt is a `/skill` invocation.
- **MCP allow rules now match exact server names.** `mcp__a` no longer covers `a__b`. Agent `tools:` lists take only the named server's tools. Source: lines 502-503, v2.1.299 (2026-10-14). Our settings have no short-form rules (checked).
  - Action for us: NONE for settings.json. Verify agent `tools:` lines in plugins.
- **Skill and command names are filtered.** Names containing hidden, direction-changing or blank-like characters, `<` or `>`, are no longer offered. Source: line 498, v2.1.299. Agent, skill and plugin `name` is capped at 256 characters. Source: line 905, v2.1.292 (2026-10-06).
  - Action for us: NONE (unlikely to hit).
- **Skill folders in the `anthropic-skills` or `claude-ai` namespace no longer load.** `Skill(anthropic-skills:*)` allow rules now cover only claude.ai-synced skills. Source: lines 1845-1847, v2.1.282 (2026-09-24).
  - Action for us: NONE, unless a local skill was named with that prefix.
- **Skill hooks are capped** at 1,024 hooks and 16,384 matcher characters per source per session. Under a plugins-only hook policy, a skill whose hooks are kept out also loses its `allowed-tools`. Source: lines 110-111, v2.1.304 (2026-10-19).
  - Action for us: NONE (informational).
- **Subagents preload at most 32 skills** from their `skills` field. Source: line 732, v2.1.295 (2026-10-08).
  - Action for us: FIX/verify for any agent definition that lists more than 32 skills.
- **Fork subagents are on by default** in `claude -p`, the Agent SDK, desktop and VS Code (turn off with `CLAUDE_CODE_FORK_SUBAGENT=0`). Desktop and VS Code always run main-conversation subagents in the background. A subagent's own Agent calls run in the foreground in `-p` and the SDK. Source: lines 164-165, v2.1.302 (2026-10-16).
  - Action for us: FIX/verify for headless `claude -p` harnesses (reviewer.py, Shipyard, mesh runners). The available subagent types changed.
- **Default permission mode is now auto.** Interactive terminal and VS Code sessions with no configured permission mode start in auto mode on every plan (line 1645, v2.1.284, 2026-09-28). `claude -p` and the SDK on third-party providers or with telemetry off start in auto (line 1535, v2.1.285). On 3P providers with telemetry off, `-p` reverted to `default` (line 163, v2.1.302).
  - Action for us: FIX/verify. Pin `--permission-mode` explicitly in every headless runner instead of relying on the default.
- **Auto mode classifier changes:**
  - A subagent now reports back through a classifier-reviewed hand-back call (line 2613, v2.1.271, 2026-09-14).
  - A skill's inline `!` commands follow default-mode rules (line 2612).
  - Where the classifier runs server-side, read-only and sandboxed commands also wait for review (line 2007, v2.1.281).
  - The dangerous-`rm` prompt auto-denies after 2 minutes (line 2009).
  - Action for us: NONE/ADOPT. Expect a little more latency in unattended runs.
- **Self-hosted runners now pass system prompts as files.** A wrapper or command hook that appends `--system-prompt` or `--append-system-prompt` must switch to the `-file` variants. Source: line 2012, v2.1.281 (2026-09-23).
  - Action for us: FIX if any mesh or self-hosted runner wrapper does this (UNVERIFIED; not checked).
- **Task-tracking tools are hidden on newer models.** TaskCreate/Get/Update/List and TodoWrite are offered only on Claude 3.x, Opus 4.0-4.7, Sonnet 4.0-4.6 and Haiku 4.5. On Opus 5.5 you need `CLAUDE_CODE_ENABLE_TODO_TOOLS=1`. Source: line 2811, v2.1.268 (2026-09-10).
  - Action for us: FIX/verify. Our `TaskCompleted` hook and any skill that depends on TodoWrite or TaskCreate are inert on Opus 5.5 unless the env var is set.
- **Project settings lost some powers.** Project settings can no longer set telemetry export vars (line 1843), `CLAUDE_CODE_DISABLE_ATTACHMENTS` (line 1088), or turn on Claude in Chrome (line 1071). Sources: v2.1.282 / v2.1.290.
  - Action for us: NONE.
- **Older saved effort no longer applies to new models.** An effort level saved before per-model `/effort` does not carry over to newly released models such as Opus 5.5, which start at their default. Source: line 2131, v2.1.280.
  - Action for us: verify. settings.json has `effortLevel: medium`, which matches the API default for Opus 5.5.

### 1b. New features worth adopting

- **Hooks:** `onFailure: "block"` for command and http hooks. A hook that can't start, times out or exits with an unexpected code then blocks the action instead of letting it through. Requires v2.1.295 (2026-10-08). Sources: CHANGELOG line 620; https://code.claude.com/docs/en/hooks (fetched 2026-10-21). We use it on 0 of 33 hooks.
  - Action for us: ADOPT on the enforcement hooks: `04_evidence_gate.py`, `standards_claim_egress_gate.py`, the supabase-write-gate and the release-gate hooks. Today a crash in any of them fails open.
- **Hooks reference** (https://code.claude.com/docs/en/hooks, fetched 2026-10-21):
  - 33 events, including `UserPromptExpansion`, `PostToolBatch`, `MessageDisplay`, `PreModelSwitch`/`PostModelSwitch` (added v2.1.251-252, about 2026-08-28), `DirectoryAdded`, `PermissionDenied`, `StopFailure` and `Setup`.
  - Handler types: command, http, mcp_tool, prompt, agent (experimental).
  - `additionalContext`, `systemMessage` and stdout are capped at 10,000 characters per field. Overflow is saved to a file and Claude gets only a 2,000-character preview.
  - At most 12 prompt or agent hooks per event run at once (also line 168, v2.1.302).
  - Action for us: FIX/verify that the L1 inject hook output stays under 10k characters. Overflow is silently reduced to a preview.
- **Skills** (https://code.claude.com/docs/en/skills, fetched 2026-10-21):
  - Frontmatter fields: `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context: fork`, `agent`, `background` (v2.1.218+), `hooks`, `paths`, `shell`, `metadata`, `license`, `compatibility` (500 characters max).
  - `description` plus `when_to_use` is truncated at 1,536 characters in the listing.
  - "Keep SKILL.md under 500 lines" is a tip, not a hard limit.
  - After compaction, the first 5,000 tokens of each invoked skill are re-attached, with a 25,000-token combined budget.
  - Outside Claude Code (Skills API, claude.ai upload) only name, description, license, compatibility, metadata and allowed-tools are allowed. Any other key is a hard error.
  - Compaction now re-sends the skill list, and `/reload-skills` sends only new or changed skills (line 109, v2.1.304).
  - Action for us: ADOPT. Use `when_to_use` and `paths` for trigger phrases instead of long descriptions. Strip non-spec keys before uploading any skill to the Skills API.
- **Subagent frontmatter:**
  - `autoCompactWindow` (line 539, v2.1.296, 2026-10-09).
  - `omitClaudeMd` (line 2553, v2.1.273, 2026-09-15), which runs a custom subagent without user, project or local CLAUDE.md. Useful for independent reviewer agents.
  - Agent tool `effort` parameter (line 831, v2.1.292).
  - `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL` (line 540).
  - Action for us: ADOPT `omitClaudeMd: true` on reviewer and crew-reviewer agents for real context independence, after the founder decides whether reviewers should see the operating contract.
- **SendMessage fixes:** resolving by name after a restart and resume (line 468, v2.1.299; names given before the last compaction still need the agent ID), and the resume-hint fixes (lines 679, 779).
  - Action for us: NONE. The persistent-subagents skill should note "use agent ID after compaction".
- **Idle compaction:** a 200K+ token idle conversation is compacted after about 54 minutes. Controlled by `idleCompaction: false` or `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`. Source: lines 346-347, v2.1.299.
  - Action for us: ADOPT, or turn it off for long-lived sessions that hold evidence state.
- **AGENTS.md is read when a project has no CLAUDE.md.** Source: line 2175, v2.1.280; extended to 3P providers at line 2010.
  - Action for us: NONE (we already ship both).
- **Managed and other settings:** `maxEffortLevel` (line 2852), `deniedModels` and `availableModelsMatch` (lines 1688-1689), `"attribution": false` (line 1877), `/doctor prompt-audit`, which audits CLAUDE.md, skills, agents and commands for older-model prompting patterns (line 1691, v2.1.283), `/auto-mode-setup` (line 54, v2.1.305) and `CLAUDE_CODE_AUTO_MODE_MODEL` (line 134).
  - Action for us: ADOPT `/doctor prompt-audit` as a one-off pass over the 657 SKILL.md files. It is a read-only audit.
- **Plugins:**
  - npm-source plugins install with `--ignore-scripts` and integrity verification (line 2319).
  - `claude plugin install --marketplace` (line 830).
  - `claude plugin configure` (line 1447).
  - "Claude Mods" let plugins modify deeper behaviour (line 1245, v2.1.287); a large mod-hook API follows.
  - Action for us: NONE now.
- **Workflows:** `/workflows`, the `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` limit (1-256, line 2658) and Pro plan default size small (line 2616).
  - Action for us: NONE.
- **New models in Claude Code:**
  - Opus 5.5 (`claude-opus-5-5`) is the default Opus. 1M context, $4/$20 per Mtok. Source: line 2053, v2.1.280 (2026-09-22).
  - Sonnet 5.5 (`claude-sonnet-5-5`) is the default Sonnet. Source: line 1584, v2.1.284 (2026-09-28).
  - Haiku 5.5 (`claude-haiku-5-5`) is the default Haiku. $0.10/$0.50. Source: line 771, v2.1.293 (2026-10-07).
  - Action for us: NONE. Note that `claude --print --model haiku` in the L6 reviewer.py now resolves to Haiku 5.5.

---

## 2. Claude models and API

Source for the deprecation facts below: https://platform.claude.com/docs/en/about-claude/model-deprecations (fetched 2026-10-21).

### 2a. Retirements before 2027-01-31

- **`claude-sonnet-4-5-20250929`** was deprecated 2026-09-30 and **retires 2026-11-30**. Replacement: `claude-sonnet-5-5`.
  - Action for us: FIX `nexus-scientific/library/pi-agent/SKILL.md:67`.
- **`claude-haiku-4-5-20251001`** is Active, retiring "not sooner than October 15, 2026". That date has passed, so it can be deprecated at any time with at least 60 days' notice. This is an inference from the page's own notice policy.
  - Action for us: FIX proactively anywhere it is pinned. No SKILL.md hits.
- **`claude-opus-4-5-20251101`** is Active, retiring "not sooner than November 24, 2026".
  - Action for us: watch. The markitdown skill uses the OpenRouter slug `anthropic/claude-opus-4.5`; OpenRouter's retirement date is UNVERIFIED.
- `claude-opus-4-6` is "not sooner than February 5, 2027", which is just outside the window.
- Already retired:
  - `claude-opus-4-1-20250805` (2026-08-05)
  - `claude-opus-4-20250514` and `claude-sonnet-4-20250514` (2026-06-15)
  - `claude-3-7-sonnet` and `claude-3-5-haiku` (2026-02-19)
  - `claude-3-haiku` (2026-04-20)
  - `claude-mythos-preview` is deprecated, retirement date TBA.

### 2b. Current models

Source: https://platform.claude.com/docs/en/models/overview (fetched 2026-10-21). Current IDs: `claude-fable-5-1`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`.

- All have 1M context and 128K max output.
- Default effort is high / medium / high / medium respectively.
- Legacy models still available: Fable 5, Opus 5, Opus 4.8, 4.7, 4.6, 4.5, Sonnet 5, Sonnet 4.6, Haiku 4.5. `claude-mythos-5-1` and `claude-mythos-5` are listed Active on the deprecations page.

### 2c. Opus 5.5 request rules (all return 400)

Source: https://platform.claude.com/docs/en/models/opus-5-5/migration-guide (fetched 2026-10-21).

- Adaptive thinking is always on. `thinking: disabled` and `budget_tokens` are rejected.
- `tool_choice` `any` and `tool` are rejected.
- Non-default `temperature`, `top_p` and `top_k` are rejected.
- Assistant prefill is rejected.
- `computer_20251124` is rejected; use `computer_toolset_20260801`.
- Default effort is `medium` (Opus 5's was `high`).
- `max_tokens` covers thinking plus text. Start at 64k for xhigh or max.
- Action for us: FIX/verify in any estate code that calls the Messages API directly (Pi-CEO, Synthex, RA AI features). This is separate from Claude Code, which handles it itself. Code scan UNVERIFIED (out of scope here).

### 2d. API features relevant to agents

Source: https://platform.claude.com/docs/en/release-notes/overview (fetched 2026-10-21).

- 2026-08-19: Agent Skills and `/v1/skills` are out of beta; the `skills-2025-10-02` header is no longer needed. The Files API is out of beta. Managed Agents memory stores work in self-hosted sandboxes.
- 2026-08-20: Python SDK v1.0. It moves to httpx2, removes `temperature`/`top_p`/`top_k` (TypeError), removes Text Completions and the tool runner's `compaction_control`, and requires Python 3.10+.
  - Action for us: FIX/verify. Any estate Python that pins `anthropic>=1.0` and passes `temperature` will crash.
- 2026-08-27: SDKs renamed `BetaSkill` to `BetaContainerSkill`. `client.beta.skills.delete()` now deletes all versions.
- 2026-09-10: Managed Agents `auto` permission policy.
- 2026-09-14: on-demand compaction (`compact-2026-09-04` beta, top-level `compaction` parameter that returns a signed block).
  - Action for us: ADOPT for long-running custom agent loops (Hermes / PDO) that currently hand-roll summaries.
- 2026-09-22: Opus 5.5 launch, and the `inline-tools-2026-09-15` beta.
- 2026-09-23: cache diagnostics GA.
- 2026-09-28: Sonnet 5.5 launch. Five breaking changes versus Sonnet 5, including forced tool use returning 400 and `computer_20251124` being rejected.
- 2026-09-30: Admin API GA; Sonnet 4.5 deprecation announced.
- 2026-10-09: Managed Agents dynamic workflows (beta).
- 2026-10-15: fast mode GA on Opus 5.5 with no beta header.
- 2026-10-20: inference hooks GA for Enterprise.
- Note: the release-notes page was read to character 100,000 of 128,414. Earlier entries (before about 2026-08-18) were not read.

---

## 3. OpenAI Codex CLI

Sources: https://github.com/openai/codex/releases via the GitHub API (fetched 2026-10-21) and https://developers.openai.com/api/docs/deprecations (fetched 2026-10-21; platform.openai.com/docs/deprecations 301-redirects there).

### 3a. Versions and changes

Latest stable is **0.163.0 (2026-10-15)**, which is what we run locally.

Stable releases in the window: 0.153.0-0.153.4 (09-03/04), 0.154.0 (09-09), 0.155.0/0.155.1 (09-17/18), 0.156.0/0.156.1 (09-22/23), 0.160.1 (10-05), 0.161.0 (10-07), 0.162.0/0.162.1 (10-08/09), 0.163.0 (10-15). No 0.157-0.160.0 stable entries appeared in the 400 most recent releases fetched; UNVERIFIED whether they exist.

**Model defaults:**
- 0.153.4 (2026-09-04) made GPT-6-Astra the bundled default.
- 0.156.1 (09-23) added GPT-6 Sol and GPT-6 Luna, and the rate-limit switch prompt now recommends Luna.
- **0.161.0 (2026-10-07) made GPT-6.1 Sol the default** in the bundled and Bedrock catalogs.
- 0.162.0 respects server model and reasoning-summary defaults for new threads.
- Action for us: FIX the docs and memory. The estate memory note "Astra is the codex review lane" is out of date: our config pins `gpt-6.1-sol`. Update the `pi-dev-ops-model-farm` "(o3)" label and lane docs.

**`codex exec`:**
- 0.152.0 (09-01) shows credential-refresh progress.
- 0.153.0: `codex exec resume` handles compressed rollouts.
- 0.161.0: `--cyber-access-program`.
- 0.163.0: no longer re-prints duplicate diffs, and can select Daybreak with an API key.
- Retries honour `Retry-After` (0.161.0, 0.162.0).
- 0.155.1 (09-18): new local TUI sessions leave reasoning summaries off by default.
- Action for us: NONE. Review lanes should still close stdin (the existing memory note).

**Sandbox:**
- Linux sandbox fixes: multiple denied files, rejecting writable bubblewrap executables, and ripgrep config no longer weakening deny-globs (0.162.0).
- Isolation gaps closed (0.156.0).
- The macOS sandbox blocks terminal input injection, and startup won't run workspace helpers before trust (0.154.0).
- Thread resume restores permissions and network approvals (0.163.0).
- Approved filesystem escalation keeps denied reads (0.161.0).
- Action for us: NONE (security hardening, nothing to change).

**Auth and quota:**
- Plus and Team get an early warning below half of the roughly 5-hour allowance (0.153.0).
- Rate-limit banners offer "managing credits, resetting limits, managing plans" (0.152.0).
- Auth guidance now covers keyring storage, so credentials may not be in `auth.json` (0.161.0).
- Switching accounts invalidates the model catalog and remote sessions (0.155.0).
- Action for us: FIX. Any lane-status or find-cred probe that checks only `~/.codex/auth.json` can give a false "absent" result when keyring storage is used. Never click "manage credits" from an automated lane.

**Other:**
- Worktrees are on by default (0.156.0).
- The `/usage` dashboard (0.156.0).
- The `features.context_management.experimental_mode` flag (0.153.0; ChatGPT plans only).
- Daybreak is default-on for eligible accounts (0.163.0) after being opt-in in 0.161.0.
- Python SDK 0.154.0 (09-10) changes: `HookMetadata` now wraps its handler in `.root`, and adds `max` and `ultra` effort.
- The deprecated `thread/rollback` API was removed (in the 0.156.0 changelog).
- Action for us: NONE, unless we use the Codex Python SDK.

### 3b. OpenAI model retirements before 2027-01-31

Source: deprecations page as above.

**2026-10-23** (announced 2026-04-22): confirmed. The page lists `gpt-3.5-turbo-0125` (`gpt-3.5-turbo`) → `gpt-5.6-terra` and `gpt-4-0613` (`gpt-4`) → `gpt-5.6-sol`. The same date also covers:
- GPT-4 Turbo
- GPT-4.1 nano
- `gpt-4o-2024-05-13`
- GPT Image 1
- `o1` and `o1-pro`
- `o3-mini`
- `o4-mini`
- the `ft-gpt-3.5-turbo`, `ft-gpt-4` and `ft-o4-mini` fine-tunes

Other dates:
- 2026-11-30: reusable prompts (`v1/prompts`), the Evals platform (read-only from 10-31) and Agent Builder.
- 2026-12-01: `gpt-image-1-mini`, `gpt-image-1.5`, `chatgpt-image-latest`.
- 2026-12-11: `gpt-5-2025-08-07`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro`, `o3-2025-04-16`, `o3-pro`.
- 2027-01-06: `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts-*`; fine-tuning new jobs blocked.
- 2027-01-14: `gpt-4o-2024-08-06`, `gpt-4o-2024-11-20`, `gpt-4o-mini-2024-07-18`, `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14` → `gpt-6-luna`.
- 2027-01-20: `gpt-realtime`, `gpt-audio` and related.

Already shut down: `gpt-5-codex`, `gpt-5.1-codex(-max/-mini)` and `gpt-5.2-codex` (2026-07-23), `codex-mini-latest` (2026-02-12), and the Assistants API (2026-08-26).

Later: `gpt-5.3-codex`, `gpt-5.1` and `gpt-5.4-nano` shut down 2027-04-01; whisper-1 and gpt-4o-transcribe on 2027-02-26.

Action for us:
- FIX `nexus-scientific/library/gget/SKILL.md:745` (gpt-3.5-turbo). This is a vendored third-party skill, so either patch it or note that gget's OpenAI path breaks after 10-23.
- FIX the stale "(o3)" label in `pi-dev-ops-model-farm/SKILL.md:69`.
- Outside SKILL.md, grep the estate repos (Synthex, Pi-CEO, RA) for `gpt-4o`, `gpt-4.1`, `o4-mini` and `gpt-3.5` call sites. UNVERIFIED: not scanned here.

---

## 4. Unverified or not covered

- Each changelog line's date is inferred from the npm publish date of the version header it sits under.
- The skills and hooks doc pages were read to character 100,000 only, so the hard SKILL.md body limit (if any) and per-event hook details further down were not read.
- OpenRouter's own retirement schedule for `anthropic/claude-opus-4.5` was not checked.
- Not scanned for retiring model IDs: estate repo code outside `~/.claude/skills`, PDO's skills, and mesh-runner wrappers that pass `--append-system-prompt`.
