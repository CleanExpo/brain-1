---
title: "Model Context Protocol — Official Specification"
slug: mcp-official-specification
domain: agent-engineering
subtopic: mcp
source_type: documentation
institution: "Model Context Protocol (Anthropic-stewarded open standard)"
authors: ["Model Context Protocol Working Group"]
url: "https://modelcontextprotocol.io/specification/2025-11-25"
published: 2025
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [mcp, protocol-spec, json-rpc, client-server, tool-use]
status: verified
---

# Model Context Protocol — Official Specification

> **Source:** Model Context Protocol · documentation · [link](https://modelcontextprotocol.io/specification/2025-11-25) · retrieved 2026-07-12
> **Evidence grade:** A1 — primary, authoritative protocol specification maintained by the MCP working group (Anthropic-originated, now multi-vendor); normative RFC2119 language; verified live 2026-07-12.

## Why this matters
MCP is the standard the fleet's own MCP servers (Railway, Supabase, Vercel, x-docs, etc.) and Hermes/Pi-CEO tool connectors implement or consume; the spec defines the exact security, consent, and capability-negotiation contract those integrations must honour.

## Key claims
- MCP is "an open protocol that enables seamless integration between LLM applications and external data sources and tools" — *Overview.*
- The protocol defines three roles: **Hosts** (LLM applications that initiate connections), **Clients** (connectors within the host), and **Servers** (services that provide context and capabilities) — *Overview.*
- Base protocol uses JSON-RPC 2.0 over stateful connections with explicit server/client capability negotiation — *Key Details, Base Protocol.*
- Servers may offer **Resources** (data/context), **Prompts** (templated workflows), and **Tools** (executable functions); clients may offer **Sampling**, **Roots**, and **Elicitation** back to servers — *Key Details, Features.*
- Security principles are normative: hosts **must** obtain explicit user consent before exposing data to servers or invoking any tool, and tool descriptions/annotations from untrusted servers must be treated as untrusted input — *Security and Trust & Safety.*
- MCP intentionally limits server visibility into LLM sampling prompts and requires user approval for any sampling request — *Security and Trust & Safety, LLM Sampling Controls.*
- MCP draws design inspiration from the Language Server Protocol, standardizing "how to integrate additional context and tools into the ecosystem of AI applications" the way LSP standardized language tooling — *Overview.*

## Durable principles (the teaching)
1. Separate the three roles (host/client/server) cleanly — conflating them is the most common integration bug.
2. Treat every tool description and server-supplied annotation as untrusted unless the server itself is trusted — never auto-execute on server-asserted metadata.
3. Consent is a protocol-level requirement, not an implementation nicety: explicit user approval gates data exposure, tool invocation, and sampling.
4. Capability negotiation (not assumption) is how client/server compatibility is established — always negotiate, never hardcode capability support.
5. The protocol cannot enforce security by itself; implementors are responsible for building the actual consent/authorization UI and access controls.

## Key quotes (fair use — short)
> "Hosts must obtain explicit user consent before invoking any tool" — Security and Trust & Safety, Tool Safety.

## Applicability
- **Fleet engineering** — Governs how every MCP server in the estate (Railway, Supabase, Vercel, x-docs) should gate tool execution and data exposure behind explicit consent, and clarifies the host/client/server boundary agents like Pi-CEO must respect.
- **Synthex** — Any MCP server Synthex exposes (e.g. its Railway media worker's MCP tools) must implement the same consent/tool-safety guarantees before being trusted by external hosts.

## Links & further reading
- [MCP Specification (2025-11-25)](https://modelcontextprotocol.io/specification/2025-11-25)
- [Anthropic: Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol)
- **Superseded (Jul 28, 2026):** the "stateful connections" claim above is superseded by [[knowledge/agent-engineering/mcp-2026-07-28-stateless-specification]], which moves the protocol to a stateless request/response core. Host/client/server roles, consent, and capability-negotiation principles on this page remain current.
