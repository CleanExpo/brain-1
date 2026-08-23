---
title: "Claude API: Computer/Browser Use Tools Reach GA, Files/Skills APIs Exit Beta, Python SDK v1.0"
slug: anthropic-tool-use-ga-browser-tool-python-sdk-v1-aug-2026
domain: agent-engineering
subtopic: tool-use
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-08-20
retrieved: 2026-08-23
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [anthropic, claude-api, computer-use, browser-use, files-api, agent-skills, python-sdk, breaking-change, tool-use]
status: verified
---

# Claude API: Computer/Browser Use Tools Reach GA, Files/Skills APIs Exit Beta, Python SDK v1.0

> **Source:** Anthropic · Claude Platform release notes (API changelog) · [Aug 19 & Aug 20, 2026 entries](https://platform.claude.com/docs/en/release-notes/api) · retrieved 2026-08-23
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

## Durable principles (the teaching)
1. A vendor moving a tool from beta to GA is not a no-op even when "no beta header required" is the headline — computer use GA changed the request/response shape (batch actions, `zoom` default, `configs`), so treat every beta→GA transition as a migration task, not a formality.
2. Screenshot-and-coordinate computer control and accessibility-tree/DOM-aware browser control are converging into two distinct, co-existing tools (desktop-general vs. browser-scoped) rather than one tool subsuming the other — pick based on whether the target surface is "any application" or "a browser your own app hosts."
3. Client-hosted browser tooling (the model reads the page's own accessibility tree/elements instead of only pixels) is materially cheaper and more reliable for web-scoped agentic tasks than vision-based computer use, when the target is already a browser under the caller's control.
4. Major SDK version bumps that remove long-deprecated parameters (`temperature`/`top_p`/`top_k`, legacy endpoints) are a forcing function to audit for silently-broken behaviour — any code still passing those parameters previously got no error, only ignored input; v1.0 turns that into a hard failure, which is safer but requires a proactive dependency-pin review before upgrading.
5. Swapping a core HTTP dependency (`httpx` → `httpx2`) inside a "compatible fork" still breaks anything that monkey-patches or introspects the original library (tracing, mocking) — the vendor's own migration note calling out `httpx2.alias_httpx()` for exactly this case is a useful template for how to document a dependency swap responsibly.

## Key quotes (fair use — short)
> "[Browser use] works inside a browser viewport rather than a whole desktop, reading the page itself (its accessibility tree, elements, forms, and tabs) and adding element references, form input, tab management, download reporting, and opt-in file upload on top of screenshot-and-click control." — Anthropic, Claude Platform release notes, Aug 19 2026.
> "v1.0 requires Python 3.10 or later and removes long-deprecated surface, including the legacy Text Completions API, the `temperature`, `top_p`, and `top_k` parameters on Messages methods." — Anthropic, Claude Platform release notes, Aug 20 2026.

## Applicability
- **fleet-eng** — the browser use tool is a directly relevant alternative to any current or planned computer-use/screenshot-based browser automation in the fleet's agent tooling (compare `agent-browser` skill usage); the Python SDK v1.0 breaking changes are a concrete pre-upgrade checklist item (`temperature`/`top_p`/`top_k` removal, `compaction_control` removal, Bedrock region requirement) before any fleet service bumps its `anthropic` Python package major version.
- **synthex** — Agent Skills API reaching GA (no beta header) simplifies any content-pipeline integration currently gated behind `skills-2025-10-02`.

## Links & further reading
- [Claude Platform release notes (API)](https://platform.claude.com/docs/en/release-notes/api)
- [Computer use tool — migrate from computer_20251124](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool#migrate-from-computer-20251124)
- [Browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool)
- [Files API](https://platform.claude.com/docs/en/build-with-claude/files)
- [Using Agent Skills with the API](https://platform.claude.com/docs/en/build-with-claude/skills-guide)
- [Python SDK v1 migration guide](https://github.com/anthropics/anthropic-sdk-python/blob/main/MIGRATION.md)
- Related: [[knowledge/ai-llm/anthropic-claude-tool-use-documentation]]
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
