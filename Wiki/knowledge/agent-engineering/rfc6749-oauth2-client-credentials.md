---
title: "RFC 6749: The OAuth 2.0 Authorization Framework — Client Credentials Grant"
slug: rfc6749-oauth2-client-credentials
domain: agent-engineering
subtopic: connections
source_type: standard
institution: "IETF (Internet Engineering Task Force)"
authors: ["D. Hardt (Editor)"]
url: "https://datatracker.ietf.org/doc/html/rfc6749"
published: 2012
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex]
tags: [oauth2, machine-to-machine, client-credentials, api-auth, standard]
status: verified
---

# RFC 6749: The OAuth 2.0 Authorization Framework — Client Credentials Grant

> **Source:** IETF · standard (RFC) · [link](https://datatracker.ietf.org/doc/html/rfc6749) · retrieved 2026-07-12
> **Evidence grade:** A1 — official IETF standards-track RFC, the primary normative definition of OAuth 2.0; published October 2012; verified live at IETF Datatracker 2026-07-12.

## Why this matters
Section 4.4's Client Credentials Grant is the canonical pattern for exactly the connections the fleet's agents need most: server-to-server API access (Railway, Supabase, Vercel, third-party APIs) with no human in the loop, and it defines the security boundary that pattern must respect.

## Key claims
- Section 4.4 defines the Client Credentials Grant: the client authenticates directly with the authorization server using its own credentials and receives an access token with no user redirection or human involvement — *§4.4.*
- This grant applies when "the authorization scope is limited to the protected resources under the control of the client, or to protected resources previously arranged with the authorization server" — *§4.4.*
- The client acts on its own behalf, not on behalf of a resource owner — it is suitable specifically when the client itself is effectively the resource owner (service accounts, daemons, backend jobs) — *§4.4.*
- The framework as a whole separates four core roles — resource owner, client, authorization server, resource server — and Client Credentials is the one grant type that collapses resource-owner and client into the same actor — *§1.1, §4.4.*
- Access tokens issued under this flow are the sole credential passed to the resource server; no refresh token is implied by the base spec for this grant when client authentication alone can re-obtain a token — *§4.4, general access-token handling in §1.4-§1.5.*

## Durable principles (the teaching)
1. Machine-to-machine connections should authenticate as the *service*, not impersonate a user — Client Credentials is the correct grant precisely because it has no human resource owner to represent.
2. Scope access tokens to the minimum resource set "under the control of the client" — the grant is explicitly bounded, not a blanket credential.
3. No user redirection step means this flow is safe for headless/background jobs but also means the client secret itself becomes the full trust anchor — it must be protected like a root credential (pairs directly with OWASP secrets-management practice).
4. Short-lived access tokens obtained programmatically are preferable to long-lived static API keys precisely because they can be re-issued and revoked without rotating a shared secret everywhere it's used.

## Key quotes (fair use — short)
> "The client can request an access token using only its client credentials... when the client is requesting access to the protected resources under its control." — §4.4.

## Applicability
- **Fleet engineering** — The correct model for how fleet agents (Pi-CEO, Hermes) should authenticate to backend APIs (Railway, Supabase, Vercel) as services rather than via shared static tokens or impersonated user sessions.
- **Synthex** — Governs how Synthex's server-to-server integrations (e.g. Railway media worker, third-party publishing APIs) should obtain and scope access tokens without embedding long-lived user credentials.

## Links & further reading
- [RFC 6749: The OAuth 2.0 Authorization Framework](https://datatracker.ietf.org/doc/html/rfc6749)
- [OAuth 2.0 Client Credentials Grant Type (oauth.net)](https://oauth.net/2/grant-types/client-credentials/)
