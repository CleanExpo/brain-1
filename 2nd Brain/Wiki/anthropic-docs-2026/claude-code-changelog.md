---
type: wiki
updated: 2026-10-24
sources: [https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md, https://code.claude.com/docs/en/changelog, https://api.github.com/repos/anthropics/claude-code/releases]
---

# Claude Code changelog highlights, 2026-06-01 to 2026-10-24

Digest of about 127 releases (v2.1.159 to v2.1.310). The changelog file has no dates, so release dates come from the GitHub releases list. Installed on this machine: 2.1.310 (latest, released 2026-10-23). Only features are listed, not bug fixes. Source for every bullet: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md

## Cost, context and caching

- 2.1.299 (2026-10-14): idle compaction. A 200K+ token conversation idle for about 54 minutes is compacted before the one-hour prompt cache expires, so the next turn is not a full-price re-read. Settings key `idleCompaction`, env `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`.
- 2.1.296 (2026-10-09): `autoCompactWindow` per sub-agent; `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL` runs every workflow agent on one model (cheap workers).
- 2.1.292 (2026-10-06): the Agent tool takes an `effort` parameter (run a sub-agent at a chosen effort).
- 2.1.260 (2026-09-03) and 2.1.251 (2026-08-28): `/cost` and status line show prompt-cache hit ratio, misses, and a likely cause of each miss.
- 2.1.248 (2026-08-27): per-agent prompt cache TTL (`experimental.cacheTtl` 5m or 1h) in agent frontmatter.
- 2.1.267 (2026-09-09): `maxEffortLevel` setting caps effort on every provider.
- 2.1.261 (2026-09-04): `/skill-doctor` shows loaded skills that go unused and their context cost. 2.1.283 (09-25): `/doctor prompt-audit` flags CLAUDE.md, skills and agents written for older models. 2.1.206 (07-10): `/doctor` suggests trimming CLAUDE.md content Claude can derive from code.
- 2.1.247 (2026-08-26): `/claude-api cost-optimize` profiles a project's API spend (caching, batch, token hygiene). 2.1.239 (08-21): `/claude-api upgrade` for Python SDK 0.x to 1.x. 2.1.307 (10-21): `/claude-api api-version` moves code to API version 2026-10-21.
- 2.1.299 (10-14): `/usage` warns about max effort, workflows, always-on context and large tool results. 2.1.304 (10-19): warning when resuming an old conversation would burn a large share of the 5-hour limit.
- 2.1.169 (2026-06-08): `/cd` moves a session to a new folder without breaking the prompt cache.

## Models

- 2.1.219 (2026-07-24) Opus 5 default; 2.1.257 (09-01) Fable 5.1; 2.1.280 (09-22) Opus 5.5 is now the default Opus ($4/$20); 2.1.284 (09-28) Sonnet 5.5; 2.1.293 (10-07) Haiku 5.5 is now the default Haiku.
- 2.1.166 (2026-06-06): `fallbackModel` setting, up to three fallbacks tried in order when the main model is overloaded.
- 2.1.236 (2026-08-19): `ANTHROPIC_DEFAULT_MODEL` env. 2.1.251 (08-28): `PreModelSwitch` and `PostModelSwitch` hook events. 2.1.257: `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`.
- 2.1.300 (10-14): `/advisor` on Claude Platform on AWS (earlier text form of `/advisor` in 2.1.260).
- 2.1.271 (09-14): fast mode in Remote sessions.

## Agents, workflows, sessions

- 2.1.202 (2026-07-06) and 2.1.219: dynamic workflows with a size setting; 2.1.269 (09-11) `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` (1 to 256). Guard rails: caps on concurrent sub-agents (default 20, 2.1.217) and on sub-agent spawns per session (default 200, 2.1.212).
- 2.1.224 (2026-08-07): cross-session `SendMessage` and `ListAgents`: Claude Code sessions on any of your machines can message each other. 2.1.236 adds `notify_when_idle`.
- 2.1.224 (08-07): `claude self-hosted-runner` turns your own machines or containers into an environment for Claude Code web, mobile and desktop.
- 2.1.290 (10-05): `claude attach <name>` and `claude logs <name>`. 2.1.198 (07-01): background agent notifications in `claude agents`.
- 2.1.271 (09-14): `omitClaudeMd` in agent frontmatter (sub-agents without CLAUDE.md). 
- 2.1.277 (09-18): AGENTS.md is read when a project has no CLAUDE.md.
- 2.1.275 (09-17): skills and plugins enabled on your claude.ai account sync to terminal sessions (`syncClaudeAiSkills`).
- 2.1.269 (09-11): `claude plugin eval` runs a plugin's eval suite and writes a scored JSON and HTML report.
- 2.1.169 (06-08): `--safe-mode` starts with every customisation off, for debugging.
- 2.1.296 (10-09): Read tool `allow_large` option.

## Auto mode, permissions, safety

- 2.1.193 (2026-06-25): `autoMode.classifyAllShell`; denial reasons shown. 2.1.246 (08-25): Auto mode tab in `/permissions`. 2.1.257 (09-01): containment-escape rule. 2.1.281 (09-23): `/insights` estimates how many prompts auto mode could have handled. 2.1.302 (10-16): `CLAUDE_CODE_AUTO_MODE_MODEL` picks the classifier model. 2.1.304 (10-19): `/auto-mode-setup` guided setup.
- 2.1.178 (06-15): `Tool(param:value)` permission syntax, e.g. block sub-agents on Opus. 2.1.210 (07-14): startup warning that `Write(path)`, `NotebookEdit(path)`, `Glob(path)` rules never match (use `Edit(path)` / `Read(path)`).
- 2.1.295 (10-08): `onFailure: "block"` for command and HTTP hooks (fail closed). 2.1.259 (09-02): `--permission-prompts none` for unattended hosts.
- 2.1.187 (06-23) and 2.1.221 (08-04): `sandbox.credentials` and credential masking so sandboxed commands cannot read secrets. 2.1.219: `sandbox.network.strictAllowlist`. 2.1.248: `--restricted` mode.
- 2.1.305 (10-20): `sandbox.allowNestedUserNamespaces` (Linux).
- 2.1.305 (10-20) and 2.1.301 (10-15): unattended retry watchdog (`CLAUDE_CODE_RETRY_WATCHDOG`) limits for 429/529 and usage-limit waits.

## Mods, plugins, tooling

- 2.1.287 (2026-10-01): Claude Mods: plugins that change deeper behaviour (hooks on prompt, tool check, agent spawn, with later additions 2.1.288 to 2.1.304). 2.1.287 also ships "You should know", a side agent that flags what you or Claude might miss.
- 2.1.310 (10-23): Monitor tool and plugin monitors work on Bedrock, Vertex and Foundry.
- 2.1.290 (10-05): `/claude-api managed-agents-onboard` builds a Managed Agents setup as `ant apply` files. 2.1.304: `/claude-api managed-agents-secure` compares a Managed Agents agent with Anthropic's security guide.
- 2.1.181 (06-17): `/config key=value` sets any setting from the prompt. 2.1.186 (06-22): `claude mcp login/logout`. 2.1.284 (09-28): `/mcp reconnect all`.
- 2.1.260 (09-03): live diff panel beside the conversation. 2.1.237 (08-20): built-in "Concise" output style.
- 2.1.198 (07-01): bundled `/dataviz` skill.

## Observability and enterprise

- OpenTelemetry additions throughout: trace spans with GenAI attributes (2.1.300), cache write split by lifetime (2.1.300), classifier verdicts (2.1.301), `claude_code.safety_event` (2.1.307), per-prompt `prompt_id` (SDK 0.3.196).
- Claude apps gateway (self-hosted LLM gateway): spend limits in dollars (2.1.284), Bedrock role assumption and guardrails (2.1.281), `allowedProviders` (2.1.285), `deniedModels` (2.1.283).
- 2.1.302 (10-16): notice that standalone Claude Design (claude.ai/design) closes 2026-12-14.
