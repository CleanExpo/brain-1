---
title: "Claude API: Computer/Browser Use Tools Reach GA, Files/Skills APIs Exit Beta, Python SDK v1.0"
slug: anthropic-tool-use-ga-browser-tool-python-sdk-v1-aug-2026
domain: agent-engineering
subtopic: tool-use
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-08-27
retrieved: 2026-08-30
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude-api, computer-use, browser-use, files-api, agent-skills, python-sdk, breaking-change, tool-use]
status: verified
---

# Claude API: Computer/Browser Use Tools Reach GA, Files/Skills APIs Exit Beta, Python SDK v1.0

> **Source:** Anthropic · Claude Platform release notes (API changelog) · [Aug 19–27, 2026 entries](https://platform.claude.com/docs/en/release-notes/api) · retrieved 2026-08-30
> **Evidence grade:** A2 — official first-party API/platform documentation, dated changelog entries.

## Why this matters
In a single week Anthropic moved four beta agentic-tooling surfaces (computer use, Files API, Agent Skills API) to general availability, launched a new browser-scoped control tool, and shipped a major-version Python SDK with several breaking removals — together the clearest signal yet that Claude's computer/browser-control and skills-distribution primitives are now considered production-stable, and a concrete migration checklist for any fleet integration still pinned to beta headers or the pre-v1 Python SDK.

## Key claims
- **Computer use tool GA (Aug 19).** The computer use tool exits beta as `computer_toolset_20260801`: no beta header required, batch actions (several actions issued in one turn), `zoom` enabled by default, and per-member configuration via `configs`. Earlier beta tool versions remain available; upgrading changes the request shape and tool-handling code — Anthropic, Claude Platform release notes, Aug 19 2026.
- **Browser use tool launched (Aug 19), new.** `browser_toolset_20260801` is a client toolset for driving a browser the caller's application hosts — it operates inside a browser viewport rather than a full desktop, reading the page's accessibility tree/elements/forms/tabs rather than only screenshots, and adds element references, form input, tab management, download reporting, and opt-in file upload on top of screenshot-and-click control — Anthropic, Claude Platform release notes, Aug 19 2026.
- **Model coverage.** Both toolsets are available for Claude Fable 5, Claude Mythos 5, Claude Opus 5, Claude Sonnet 5, and Claude Opus 4.8 on the Claude API — Anthropic, Claude Platform release notes, Aug 19 2026.
- **Files API GA (Aug 19).** `/v1/files` endpoints and Messages API requests referencing an uploaded file no longer require the `files-api-2025-04-14` beta header. Requests sent without the header get the current response format: configurable file expiration (`expires_in_seconds` at upload; `expires_at` on the file object) and `page`/`next_page` pagination plus an `ids[]` filter on list — Anthropic, Claude Platform release notes, Aug 19 2026.
- **Agent Skills API GA (Aug 19).** Agent Skills and `/v1/skills` exit beta; the `skills-2025-10-02` beta header is no longer required, including for Messages API requests that load Skills via the `container` parameter — Anthropic, Claude Platform release notes, Aug 19 2026.
- **Python SDK v1.0 (Aug 20), breaking.** The SDK's HTTP layer moves from `httpx` to `httpx2` (a maintained, API-compatible fork); v1.0 requires Python ≥3.10 and removes long-deprecated surface — the legacy Text Completions API, the `temperature`/`top_p`/`top_k` parameters on Messages methods, and the tool runner's client-side `compaction_control`. On the async client, `.with_raw_response` results now need `await response.parse()`; `AnthropicBedrock` now raises an error when no AWS region is configured instead of defaulting to `us-east-1` — Anthropic, Claude Platform release notes, Aug 20 2026; [v1 migration guide](https://github.com/anthropics/anthropic-sdk-python/blob/main/MIGRATION.md).
- **Files/Skills beta headers dropped in SDK majors (Aug 27), breaking.** Python SDK 1.2.0, TypeScript 0.122.0, Go 1.68.0, Java 2.59.0, Ruby 1.67.0, and C# 12.44.0 make `client.beta.files`/`client.beta.skills` stop sending the `files-api-2025-04-14`/`skills-2025-10-02` beta headers and return the same (GA) response shapes as `client.files`/`client.skills` — completing the Aug 19 API-level GA at the SDK layer. Two concrete breaks: `client.beta.skills.delete()` now deletes a Skill together with all of its versions (previously version-scoped under the beta shape), and the beta Messages type `BetaSkill` (the container Skill reference) is renamed `BetaContainerSkill`. Requests/code that still explicitly send the beta headers keep the old shapes — Anthropic, Claude Platform release notes, Aug 27 2026.
- **Personal & service-account API keys (Aug 27).** The Claude Console can now issue personal keys and service-account keys that act as the linked user/service account (same permissions) and stop working when that account leaves the organization, scoped to a workspace or, for admin work, across any workspace the account can reach; workspace API keys remain supported as a legacy option — Anthropic, Claude Platform release notes, Aug 27 2026.
- **Admin API reaches SDK/CLI parity (Aug 26).** The Admin API is now available in the `ant` CLI and the Python/TypeScript/C#/Go/Java/PHP/Ruby SDKs under `client.beta.organization` (org info, members, invites, workspaces, API keys, rate limits, service accounts, WIF issuers/rules, CMEKs); usage/cost reports and Claude Enterprise user-management/analytics endpoints remain curl-only — Anthropic, Claude Platform release notes, Aug 26 2026. Enterprise/admin surface, noted for completeness rather than as a fleet-eng action item.

## Durable principles (the teaching)
1. A vendor moving a tool from beta to GA is not a no-op even when "no beta header required" is the headline — computer use GA changed the request/response shape (batch actions, `zoom` default, `configs`), so treat every beta→GA transition as a migration task, not a formality.
2. Screenshot-and-coordinate computer control and accessibility-tree/DOM-aware browser control are converging into two distinct, co-existing tools (desktop-general vs. browser-scoped) rather than one tool subsuming the other — pick based on whether the target surface is "any application" or "a browser your own app hosts."
3. Client-hosted browser tooling (the model reads the page's own accessibility tree/elements instead of only pixels) is materially cheaper and more reliable for web-scoped agentic tasks than vision-based computer use, when the target is already a browser under the caller's control.
4. Major SDK version bumps that remove long-deprecated parameters (`temperature`/`top_p`/`top_k`, legacy endpoints) are a forcing function to audit for silently-broken behaviour — any code still passing those parameters previously got no error, only ignored input; v1.0 turns that into a hard failure, which is safer but requires a proactive dependency-pin review before upgrading.
5. Swapping a core HTTP dependency (`httpx` → `httpx2`) inside a "compatible fork" still breaks anything that monkey-patches or introspects the original library (tracing, mocking) — the vendor's own migration note calling out `httpx2.alias_httpx()` for exactly this case is a useful template for how to document a dependency swap responsibly.
6. An API-level beta→GA transition (Aug 19) and the matching SDK-level cutover (Aug 27) can land more than a week apart — pin SDK versions deliberately and re-read the changelog at the SDK bump, not just at the API announcement, since the SDK cutover is where behaviour actually changes for callers using the typed client (e.g. `client.beta.skills.delete()`'s cascade-to-all-versions behaviour, or a renamed type like `BetaSkill` → `BetaContainerSkill`).

## Key quotes (fair use — short)
> "[Browser use] works inside a browser viewport rather than a whole desktop, reading the page itself (its accessibility tree, elements, forms, and tabs) and adding element references, form input, tab management, download reporting, and opt-in file upload on top of screenshot-and-click control." — Anthropic, Claude Platform release notes, Aug 19 2026.
> "v1.0 requires Python 3.10 or later and removes long-deprecated surface, including the legacy Text Completions API, the `temperature`, `top_p`, and `top_k` parameters on Messages methods." — Anthropic, Claude Platform release notes, Aug 20 2026.

## Applicability
- **fleet-eng** — the browser use tool is a directly relevant alternative to any current or planned computer-use/screenshot-based browser automation in the fleet's agent tooling (compare `agent-browser` skill usage); the Python SDK v1.0 breaking changes are a concrete pre-upgrade checklist item (`temperature`/`top_p`/`top_k` removal, `compaction_control` removal, Bedrock region requirement, `BetaSkill`→`BetaContainerSkill` rename) before any fleet service bumps its `anthropic` Python package to 1.2.0+.
- **synthex** — Agent Skills API reaching GA (no beta header) simplifies any content-pipeline integration currently gated behind `skills-2025-10-02`; note the Aug 27 SDK cutover changes `client.beta.skills.delete()` to a cascade-delete of every version, which matters for any pipeline that manages Skill versions individually.

## Links & further reading
- [Claude Platform release notes (API)](https://platform.claude.com/docs/en/release-notes/api)
- [Computer use tool — migrate from computer_20251124](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool#migrate-from-computer-20251124)
- [Browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool)
- [Files API — migrate from files-api-2025-04-14](https://platform.claude.com/docs/en/build-with-claude/files#migrate-from-files-api-2025-04-14)
- [Using Agent Skills with the API — migrate from skills-2025-10-02](https://platform.claude.com/docs/en/build-with-claude/skills-guide#migrate-from-skills-2025-10-02)
- [Python SDK v1 migration guide](https://github.com/anthropics/anthropic-sdk-python/blob/main/MIGRATION.md)
- Related: [[knowledge/ai-llm/anthropic-claude-tool-use-documentation]]
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
