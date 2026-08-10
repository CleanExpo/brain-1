---
title: "MCP 2026-07-28 Specification: Stateless Core, Auth Hardening, Tasks/Apps Extensions"
slug: mcp-2026-07-28-stateless-specification
domain: agent-engineering
subtopic: mcp
source_type: documentation
institution: "Model Context Protocol (Anthropic-stewarded open standard) / Anthropic"
authors: ["Model Context Protocol Working Group", "Anthropic"]
url: "https://blog.modelcontextprotocol.io/posts/2026-07-28/"
published: 2026-07-28
retrieved: 2026-08-02
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [mcp, protocol-spec, stateless, oauth, oidc, tasks, mcp-apps, breaking-change, json-rpc]
status: verified
---

# MCP 2026-07-28 Specification: Stateless Core, Auth Hardening, Tasks/Apps Extensions

> **Source:** Model Context Protocol Working Group · official spec blog · [The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) · Anthropic · [Bringing MCP 2026-07-28 to Claude](https://claude.com/blog/bringing-mcp-2026-07-28-to-claude) · retrieved 2026-08-02
> **Evidence grade:** A1 — primary, authoritative spec-release post co-authored by the MCP Working Group's lead maintainers, cross-confirmed by Anthropic's own product blog; supersedes normative claims in the prior [[knowledge/agent-engineering/mcp-official-specification]] (2025-11-25) page.

## Why this matters
This is the fifth and, per the maintainers, largest MCP spec revision since launch — it moves the protocol from stateful to stateless, which directly contradicts a normative claim already recorded in this Academy's 2025-11-25 MCP spec page ("Base protocol uses JSON-RPC 2.0 over stateful connections"). Every MCP server/client the fleet operates (Railway, Supabase, Vercel, x-docs, and any custom connector) sits on the protocol this describes; the breaking changes here (dropped handshake, header-based routing, DCR deprecation) are migration work, not optional reading.

## Key claims
- **Stateless core, breaking change.** MCP moves from a bidirectional stateful protocol to a request/response model; the `initialize`/`initialized` handshake and the `Mcp-Session-Id` header are retired. Each request carries its own protocol version, client identity, and capabilities in `_meta`; an optional `server/discover` RPC exists for clients that want capabilities up front but is not required — any request can now land on any server instance behind a plain round-robin load balancer with no shared session storage — blog.modelcontextprotocol.io, Jul 28 2026.
- **Server-held state still possible, explicitly.** Dropping protocol-level sessions doesn't force stateless servers — a server can mint an explicit handle from a tool call and have the model pass it back as an argument; the working group states this "works better than session state hidden in the transport" because the model can see and thread the handle itself.
- **Multi Round-Trip Requests (MRTR) replace held-open bidirectional streams.** MRTR (SEP-2322) replaces server-initiated `elicitation/create`, `sampling/createMessage`, and `roots/list`: the server returns `resultType: "input_required"` with the requests it needs answered, and the client retries the original call with `inputResponses` attached.
- **Header-based routing is now required.** Streamable HTTP requests must include `Mcp-Method` and `Mcp-Name` headers (SEP-2243), so gateways, rate limiters, and WAFs can route/meter on headers instead of parsing JSON bodies.
- **List responses are cacheable.** `tools/list`, `prompts/list`, `resources/list`, and `resources/read` responses now carry `ttlMs` and `cacheScope` (SEP-2549), letting clients cache tool catalogs and keep upstream prompt caches stable across reconnects.
- **Auth hardening.** Authorization servers must return `iss` per RFC 9207 and clients must validate it before redeeming a code (SEP-2468, closes an authorization-server mix-up hole); clients set `application_type` during Dynamic Client Registration so `localhost` redirects for desktop/CLI apps stop being rejected (SEP-837); client credentials are bound to the issuer that minted them, no cross-authorization-server reuse (SEP-2352); Dynamic Client Registration itself is formally deprecated in favour of Client ID Metadata Documents (CIMD), though DCR keeps working for backward compatibility until removed in a future spec version.
- **Tasks graduates to a versioned extension.** Tasks moves out of the experimental core into the `io.modelcontextprotocol/tasks` extension, with poll-based `tasks/get` and a new `tasks/update` (SEP-2663); MCP Apps and Enterprise Managed Authorization (EMA) join it under a formal, versioned extensions framework so new capabilities ship without changing the core protocol.
- **Formal deprecation policy.** The spec now commits to a twelve-month minimum deprecation window, replacing ad hoc breaking-change timing.
- **Scale context.** The working group reports close to half-a-billion Tier-1-SDK downloads/month, with the TypeScript and Python SDKs each past 1 billion total downloads; Anthropic separately reports Claude's connector directory lists over 950 MCP servers.

## Durable principles (the teaching)
1. A protocol's "stateful vs stateless" choice is not cosmetic — it determines whether servers can run behind a plain load balancer with no shared storage, which is the deciding factor for horizontal scaling of any MCP server the fleet operates.
2. When a spec removes protocol-level session state, the correct replacement pattern is an explicit, model-visible handle threaded through tool arguments — not smuggling state back in via a custom header or cookie, which defeats the stability the stateless model buys you.
3. Auth hardening in agent protocols tends to converge on the same fixes production OAuth/OIDC already required (issuer validation, no cross-server credential reuse, metadata documents over dynamic registration) — treat MCP's auth evolution as a lagging indicator of what enterprise IdPs (Entra, Okta) already enforce, and pre-build for it rather than reacting per spec bump.
4. A versioned extensions framework (Tasks, Apps, EMA) lets a protocol add capability without core breaking changes going forward — new fleet-built MCP capabilities should be designed as extensions against this framework rather than core-protocol proposals.

## Key quotes (fair use — short)
> "MCP is transforming from a bidirectional stateful protocol into a request/response stateless protocol. It was one of the most highly-requested features from developers who were eager to get better reliability and scalability for their MCP servers." — MCP Working Group, blog.modelcontextprotocol.io, Jul 28 2026.
> "Dropping the protocol-level session doesn't force your application to be stateless... We found this works better than session state hidden in the transport." — MCP Working Group, same source.

## Applicability
- **fleet-eng** — every existing MCP server in the estate needs a migration pass: drop reliance on `initialize`/session-ID continuity, add `Mcp-Method`/`Mcp-Name` headers, and move any server-initiated sampling/elicitation flow to the MRTR pattern before the prior spec version's twelve-month deprecation clock runs out.
- **synthex** — any MCP server Synthex exposes should adopt CIMD over DCR for new OAuth client registration and confirm `iss` validation, since these are now normative rather than best-practice.

## Links & further reading
- [The 2026-07-28 Specification (official spec blog)](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- [Bringing MCP 2026-07-28 to Claude (Anthropic)](https://claude.com/blog/bringing-mcp-2026-07-28-to-claude)
- Related: [[knowledge/agent-engineering/mcp-official-specification]] — prior (2025-11-25) spec page; its "stateful connections" claim is superseded by this page.
- Related: [[knowledge/agent-engineering/anthropic-introducing-mcp]]
- Related: [[knowledge/agent-engineering/mcp-workshop-mahesh-murag-ai-engineer]]
