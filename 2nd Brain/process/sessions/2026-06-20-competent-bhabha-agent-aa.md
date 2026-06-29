---
type: session-digest
name: session-agent-aa
description: "I'm replacing the server-side HTML sanitizer in Synthex's `lib/sanitize.ts` to fix a production incident, and I need your threat-model asse…"
project: competent-bhabha
branch: claude/competent-bhabha
session_id: agent-aad43a961d7b8c36b
date: 2026-06-20
turns: 11u/14a
---

# Session digest — competent-bhabha (2026-06-20)

## Intent
I'm replacing the server-side HTML sanitizer in Synthex's `lib/sanitize.ts` to fix a production incident, and I need your threat-model assessment BEFORE I implement — not a generic OWASP pass, but a concrete equivalence audit of the securi…

## Tools used
Read×4, Glob×3, Bash×3

## Follow-up user turns (corrections / decisions)

- app/api/email/send/route.ts app/api/health/email/route.ts app/api/webhooks/email/sendgrid/route.ts
- lib/sanitize.ts tests/unit/lib/sanitize.test.ts
- Exit code 1 Traceback (most recent call last): File "<string>", line 1, in <module> import json,sys; d=json.load(sys.stdin); deps={**d.get('dependencies',{}),**d.get('devDependencies',{})}; [print(k,…
- htmlparser2 ^10.1.0 isomorphic-dompurify ^3.0.0 dompurify ^3.4.11
- ABSENT htmlparser2: ^10.1.0

## Conclusions (last assistant output)

Good. Now I have everything I need. `sanitize-html` is NOT already in the tree — `htmlparser2` is. Let me verify one more thing before giving the full assessment.

I have everything I need. Here is the full threat-model assessment. --- ## Scope `/Users/phill-mac/pi-seo-workspace/Synthex/.claude/worktrees/competent-bhabha/lib/sanitize.ts` — specifically `sanitizeHtml`. The only production call site is `/app/api/email/send/route.ts` line 100: `variables?.html ? sanitizeHtml(variables.html) : undefined`, where the result is passed as an email HTML body. The `d…
