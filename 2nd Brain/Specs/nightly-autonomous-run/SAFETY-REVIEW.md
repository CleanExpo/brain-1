---
type: spec
component: nightly-autonomous-run
status: safety-gating
created: 2026-07-06
---

# Nightly Run — adversarial safety review (Opus, 2026-07-06)

An Opus reviewer attacked the 0%-HITL design. Verdict: **the code-pushing version is
UNSAFE to arm as asked.** The findings are load-bearing and gate what can run tonight.

## The killer finding
`--dangerously-skip-permissions` — which 0% HITL requires (headless can't answer
prompts) — **bypasses the whole permission engine: allow, ask, AND deny.** So a
settings `deny` list (`gh pr merge`, push-to-main, `rm -rf`, `git reset --hard`, DROP)
is **decorative** in that mode. The client-side `pre-push` hook is likewise trivially
skipped (`git push --no-verify`, `-c core.hooksPath=/dev/null`, or `gh api` direct).
**Client-side guards do not bound an adversarial/confused local process under bypass.**

## Irreversible things that hide inside "just a feature branch + PR"
- Secrets committed + pushed → leaked forever (rotate-only); CI logs may echo them.
- Bot PRs triggering deploy previews / CI that run migrations or hit live
  Supabase/Stripe/webhooks — a green-CI loop can run destructive migrations repeatedly.
- Force-push rewriting a **shared** feature branch → silently destroys others' un-pushed
  WIP (Synthex, CCW) with no `main` involved.
- Infinite "fix until green" loops (the estate already has the Unite-Group vitest
  exit-134 flake + Supabase-Preview 18s failure) → all-night churn, weakened tests,
  `[skip ci]`, burned CI minutes + tokens before a per-phase cost check even samples.
- The cleanup-deletion scar repeats: `rm -rf` with a bad path var, now headless.

## What safe actually requires (for the code-push version — deferred)
Server-side, not client-side: GitHub **branch protection** on main/master for all 5
repos + a **fine-grained token** that can create branches/PRs but NOT merge/admin;
**read-only prod creds** in the night env; **bot deploy-previews disabled**;
OS-level `git`/`rm` wrappers + gitleaks pre-commit the sandbox can't skip; hard
**per-ticket attempt cap (3)** and wrapper-enforced (timer, not per-phase) cost/time
ceiling; **forbid editing tests to pass**; **never write Synthex**.

## The call
**Tonight = a read-and-propose-only run** (zero client-repo writes) — which is exactly
the intelligence Phill emphasised most ("working overtime finding add-ons, SWOT,
missing elements, containers, packages, ready for morning"). It is provably safe at 0%
HITL because its only writes are to the founder's own vault + local drafts — no push,
no merge, no prod, no deploy surface.

**The code-push phases (efficiency/security-fix/dep PRs) are v3**, gated on the
server-side guard setup above — that setup needs Phill's GitHub admin and is its own
task, not an unattended arm.
