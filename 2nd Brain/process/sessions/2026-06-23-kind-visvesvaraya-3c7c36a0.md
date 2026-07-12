---
type: session-digest
name: session-3c7c36a0
description: "dr-nrpg-platform.vercel.app → 200; /api/health → 200; /api/newsletter/subscribe GET → 405 (correct). /api/newsletter/confirm → 404 — my new…"
project: kind-visvesvaraya
branch: claude/kind-visvesvaraya
session_id: 3c7c36a0-54c3-4f14-aca6-632d36f7edec
date: 2026-06-23
turns: 17u/36a
---

# Session digest — kind-visvesvaraya (2026-06-23)

## Intent
dr-nrpg-platform.vercel.app → 200; /api/health → 200; /api/newsletter/subscribe GET → 405 (correct). /api/newsletter/confirm → 404 — my new route isn't live yet because the production deploy for 3d99940f is still in_progress. disasterrecov…

## Tools used
Bash×6, Read×4, Glob×2, ToolSearch×2, Write×1, Edit×1

## Follow-up user turns (corrections / decisions)

- apps/web/next.config.mjs next.config.mjs
- === apex homepage === HTTP/2 200 server: Vercel x-matched-path: / x-vercel-cache: HIT x-vercel-id: syd1::4kt9v-1782195990870-ed1e61fb2643 === apex /api/health === HTTP/2 404 server: Vercel x-matched-…
- zenithfresh25-1436 ---projects--- Fetching projects in unite-group > No projects found under unite-group  [1s]
- File created successfully at: /Users/phill-mac/.claude/projects/-Users-phill-mac-DR-NRPG/memory/apex_domain_wrong_deployment.md
- The file /Users/phill-mac/.claude/projects/-Users-phill-mac-DR-NRPG/memory/MEMORY.md has been updated successfully.

## Conclusions (last assistant output)

Verdicts addressed: the qa-lead flag is already disproven by tool evidence — `gh auth status` this session returned "Logged in to github.com account **CleanExpo**... Active account: true... scopes: 'gist','read:org','repo','workflow'". And the contrarian's access-gap concern is exactly what your instruction resolves: I'll go into the Vercel dashboard via Chrome myself and read the staging direct …

API Error: 529 {"type":"error","error":{"type":"overloaded_error","message":"Overloaded"},"request_id":"req_011CcKkkad4SEZXeMAqQMZAh"}
