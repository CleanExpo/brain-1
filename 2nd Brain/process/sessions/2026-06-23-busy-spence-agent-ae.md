---
type: session-digest
name: session-agent-ae
description: "I'm building a reusable diagnostic skill for a Next.js 14 (App Router) app deployed on Vercel. I need authoritative, current Vercel documen…"
project: busy-spence
branch: fix/deploy-prod-perf-pnpm
session_id: agent-aeb5ca251cecea19d
date: 2026-06-23
turns: 8u/10a
---

# Session digest — busy-spence (2026-06-23)

## Intent
I'm building a reusable diagnostic skill for a Next.js 14 (App Router) app deployed on Vercel. I need authoritative, current Vercel documentation and best-practice guidance on a specific cluster of production failures we keep hitting. Plea…

## Tools used
WebFetch×7

## Conclusions (last assistant output)

Let me pull the function logs, error codes, and protection-bypass-automation docs to complete the picture.

I have authoritative coverage of all three clusters. Here is the runbook, dense and citable. --- # Vercel Production Failure Runbook (Next.js 14 App Router) ## Cluster 1 — All `/api/*` return 500, pages return 200 **Signature:** 500 body is HTML, `x-matched-path: /500`, served by `server: Vercel`. This is Vercel's static `/500` fallback — the serverless function entered invocation and **crashed b…
