---
type: wiki
updated: 2026-10-21
source: Unite-Group nexus-docs-watch, branch automation/nexus-docs-intelligence @ c6e4fe36f2 (fetched 2026-10-17)
baseline: 2026-07-12 (changes are cumulative since then)
---

# Anthropic — developer docs digest

Scout diffs are truncated by the scout (long sections cut), so a bullet list is a floor, not a full changelog.

## Claude Code changelog
Source: https://code.claude.com/docs/en/changelog
- Latest entry seen: 2.1.302 (October 16, 2026); page now groups long releases into collapsed "improvements" and "bug fixes".
- Added `CLAUDE_CODE_AUTO_MODE_MODEL` to choose the model the client-side auto-mode classifier uses (does not change server-side auto mode).
- Added an `Idle compaction` row in `/config` to turn idle compaction off or on.
- `/design-sync` and `/design-login` now warn that standalone Claude Design (claude.ai/design) closes December 14, 2026.
- Changed: `claude -p` and Agent SDK sessions with no permission mode start in `default` mode on third-party providers, with telemetry off, or on a fresh install; `--permission-mode auto` keeps auto.
- Changed: fork subagents (`subagent_type: "fork"`) now on by default in `claude -p`, Agent SDK, desktop app and VS Code; `CLAUDE_CODE_FORK_SUBAGENT=0` turns them off; `claude mcp serve` never offers them.
- Changed: desktop app and VS Code always run the main conversation's subagents in the background; a subagent's own Agent calls in `claude -p`/SDK/desktop/VS Code run in the foreground by default.
- Changed: prompt and agent hooks run at most 12 of one event at a time; the rest queue.
- Improved auto-compact for 1M-context models: Opus and Fable sessions compact shortly before the 1M-token limit.
- Improved `/ultrareview` and `claude ultrareview` to wait up to 45 minutes (was 30).
- Improved `/effort` on Claude Fable 5.1: changing effort mid-session no longer invalidates the prompt cache.
- Improved the dangerous-`rm` prompt to catch `rm -rf` on positional parameters and inside double-quoted `sh -c` scripts.
- Improved `/schedule`: explains that MCP servers configured in Claude Code cannot be attached to cloud routines.

## Claude Code legal and compliance
Source: https://code.claude.com/docs/en/legal-and-compliance
- A BAA now extends to Claude Code in two configurations: (1) HIPAA configuration (Claude Code CLI or Code tab in Claude Desktop, with a Claude for Enterprise account, HIPAA enabled and the HIPAA configuration applied to Claude Code local mode and Cowork local mode); (2) Zero Data Retention, which is not available for all organizations.
- Under the HIPAA configuration, cloud sessions, Remote Control, Claude Code in the mobile app, and Claude Code via a third-party cloud provider or gateway are NOT covered.
- Previously the BAA covered Claude Code only with ZDR enabled.

## Platform: Access Transparency
Source: https://platform.claude.com/docs/en/manage-claude/access-transparency
- New transparency log (beta): each event is also committed to an append-only, signed, independently verifiable log (https://platform.claude.com/docs/en/manage-claude/access-transparency-log).
- New event fields: `workspace_uuid` (not covered by inclusion proofs) and `transparency_log_leaf_index`.
- `created_at` now means when Anthropic recorded the event; `anthropic_access` and `cmek_preserve` events can appear up to two business days late. Poll windows by `created_at` must overlap by at least two business days or late events are dropped.
- Scope note: API-compliance surface only; not Claude Max usage telemetry.

## Platform: authentication
Source: https://platform.claude.com/docs/en/manage-claude/authentication
- Doc examples moved from `claude-opus-5` to `claude-opus-5-5` (SDK constants `ClaudeOpus5_5`, `CLAUDE_OPUS_5_5`).
- Admin API reference paths moved from `/api/admin/...` to `/api/organization/...`.
- List Workspaces now includes the Default Workspace only when `include_default=true` (its ID is also in the `anthropic-workspace-id` response header).
- Console wording only otherwise (API keys, Workspaces, Service accounts pages); key expiration via `expires_at` unchanged.

## Platform: data retention
Source: https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- Claude Code on Claude Enterprise now has its own separate ZDR offering (qualified accounts, separate enablement by Anthropic); the API ZDR page covers Claude Code with pay-as-you-go API keys from a Commercial organization only.
- Claude Code metrics logging exempts usage statistics from ZDR.
- Workspace-level 30-day retention (to use models that need retention) is set in Console > Data retention; the Default Workspace always follows the organization setting.
- New ZDR table row: OpenTelemetry export (ZDR yes, HIPAA no, beta; data is held by your chosen backend after delivery).
- Not ZDR-eligible: Agent skills, Claude Managed Agents, Code execution, MCP connector, Programmatic tool calling (container data up to 30 days for code execution).
- Web fetch and web search dynamic filtering are not ZDR or HIPAA eligible.
- Activity Feed retains data 6 years; local session transcripts stored 6 years by default.

## Platform: release notes
Source: https://platform.claude.com/docs/en/release-notes/overview
- Oct 15: Fast mode out of research preview for Claude Opus 5.5; `fast-mode-2026-02-01` beta header no longer required (still accepted). Fast mode for Claude Opus 5 and Opus 4.8 remains preview and keeps the header. Also on Claude in Microsoft Foundry.
- Oct 15: Compliance API returns member "Instructions for Claude" / Cowork "Global instructions" (beta, Enterprise): `GET /v1/compliance/organizations/{org_uuid}/user_preferences`.
- Oct 14: OpenTelemetry export beta for Messages API and Managed Agents; SDK spans in Python, TypeScript, C#, Go, Java, PHP, Ruby.
- Oct 9: Managed Agents dynamic workflows (beta, `managed-agents-2026-04-01`; agent `multiagent` = `multiagent_20261001`).
- Oct 7: Claude Haiku 5.5 (`claude-haiku-5-5`) launched: 1M context, 128k max output, adaptive thinking. Breaking vs Haiku 4.5: `budget_tokens`, `temperature`/`top_p`/`top_k`, assistant prefill, and `computer_20250124` return 400 (use `computer_toolset_20260801` on API/Google Cloud, `computer_20251124` on Bedrock); no structured outputs on Bedrock.
- Oct 7: Prompt cache reads on Claude Sonnet 5.5 cut from $0.20 to $0.10 per million tokens (0.05x base input).
- Oct 7: Claude Max and Team plans now include monthly API credits (https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers).
- Oct 7: Managed Agents `web_fetch` now only fetches URLs already seen in the session (`url_not_in_prior_context`); `limited` networking applies `allowed_hosts` to web tools.
- Oct 1 to 6: Models API gained `line`, `capabilities.thinking.types.disabled`, `capabilities.server_tools`.
- Sep 30: Admin API methods out of beta under `client.organization` / `ant organization` (Python SDK 1.10.0, TypeScript 0.130.0, `ant` CLI 1.37.0).
- Sep 30: `claude-sonnet-4-5-20250929` deprecated; retirement on the Claude API November 30, 2026; migrate to Sonnet 5.5.
- Sep 28: Claude Sonnet 5.5 (`claude-sonnet-5-5`) launched. Breaking vs Sonnet 5: disable up-front thinking with `thinking: {"type": "between_tools"}` (not `"disabled"`, at `high` effort or below); forced `tool_choice` (`any`, `tool`) returns 400; thinking blocks are account-bound; `computer_20251124` not accepted; advisor tool rejects Opus 4.8, Opus 4.7 and Sonnet 5 as advisors.
- Sep 24: Billing resumes for pre-output refusals with `stop_details.category` of `bio`, `frontier_llm`, `reasoning_extraction`.
- Sep 24: Compliance Activity Feed no longer returns file names, project document names or artifact titles.

## Platform: token counting
Source: https://platform.claude.com/docs/en/build-with-claude/token-counting
- Docs examples switched to `claude-opus-5-5`; ZDR eligible, GA on Claude API, Platform on AWS, Bedrock, Google Cloud, Foundry.
- Endpoint returns `invalid_request_error` for server tools other than the advisor tool, the MCP connector, and `image`/`document` blocks with `url` or `file` sources; send base64 to count them.

## Watch next
- 2026-11-30: `claude-sonnet-4-5-20250929` retired on the Claude API.
- 2026-12-14: standalone Claude Design (claude.ai/design) closes.
