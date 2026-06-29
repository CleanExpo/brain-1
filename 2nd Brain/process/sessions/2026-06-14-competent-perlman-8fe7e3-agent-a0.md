---
type: session-digest
name: session-agent-a0
description: "Review GitHub PR #1304 in repo CleanExpo/RestoreAssist (branch for Linear RA-4956: "enable RLS on unprotected tables"). It is currently a D…"
project: competent-perlman-8fe7e3
branch: claude/competent-perlman-8fe7e3
session_id: agent-a0ab87812cde143c5
date: 2026-06-14
turns: 14u/29a
---

# Session digest — competent-perlman-8fe7e3 (2026-06-14)

## Intent
Review GitHub PR #1304 in repo CleanExpo/RestoreAssist (branch for Linear RA-4956: "enable RLS on unprotected tables"). It is currently a DRAFT and is the last critical ship-blocker before RestoreAssist v1.0.0 can be finalised. I need a ri…

## Tools used
Bash×13, Read×2

## Follow-up user turns (corrections / decisions)

- (eval):2: no matches found: repos/CleanExpo/RestoreAssist/contents/prisma/migrations/20260614000000_ra_4956_tenant_scoped_rls_policies/migration.sql?ref=ra-rls-ra-4956 (eval):3: no matches found: rep…
- === Does AuthorityFormSignature emit insert/update/delete, or SELECT-only? === --- AuthorityFormSignature policies (should be 4 for full CRUD, or 1 select-only?) --- 1 CREATE POLICY "ra4956_select" =…

## Conclusions (last assistant output)

That confirms a meaningful asymmetry worth flagging: `AuthorityFormSignature` gets **SELECT-only** (no insert/update/delete policy → those operations are default-deny for authenticated). Same for `Organization` (intentional — writes are service-role) and the org-scoped tables. That's actually the *safe* direction (default-deny on writes), not a vulnerability. But it's an inconsistency vs the PR b…

Everything checks out. Exactly **68** distinct tables receive a policy, matching the static test's locked assertion (`emitted.size === 68`). The PR body says "75" in its table but that double-counts — the authoritative number is 68, and the test pins it. The `Estimate` "2 occurrences" is just `Estimate` + `EstimateLineItem`/`EstimateVariation`/`EstimateVersion` substring matches, not a duplicate.…
