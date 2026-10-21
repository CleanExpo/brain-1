---
type: wiki
name: Quality gates — testing, independent review and live proof (D6)
description: How to prove a change is live before marking done — smoke test keyed to the deployed commit SHA (Vercel/Railway/GitHub Deployments), canary via Vercel Rolling Releases, preview deploys with bypass, independent AI review evidence, mutation testing of agent-written tests, and the minimal live-proof contract for Done.
updated: 2026-10-22
council: D6
---

## Bottom line

"Merged" is not "live". The minimal fix is one rule: **Done = the production URL itself reports the merge commit SHA, and a smoke check run against that URL passed after that SHA appeared.** Every piece needed already exists on the platforms we use, at no extra cost: Vercel and Railway both expose the deployed commit SHA, Vercel lets automation bypass protection with one header, and GitHub's Deployments API gives a neutral place to record the result. Nothing here needs a new vendor. Independent AI review and mutation testing raise confidence in the change; they never prove liveness. Keep the two kinds of evidence separate.

## Patterns (table)

| Pattern | What it gives an agent | Fit for us | Source |
|---|---|---|---|
| Vercel deployment API with `withGitRepoInfo=true` | `gitSource` object with commit SHA, branch and repo, plus `readyState` (and `readyStateReason`: STAGED / ROLLING / PROMOTED) | Strong. Answers "which commit is Vercel serving" from the control plane | https://vercel.com/docs/rest-api/reference/endpoints/deployments/get-a-deployment-by-id-or-url |
| `VERCEL_GIT_COMMIT_SHA`, `VERCEL_DEPLOYMENT_ID` system env vars (build and runtime) | App can print its own SHA at a `/api/version` route | Strong. Proves the code answering requests is that commit, not just that Vercel says so | https://vercel.com/docs/environment-variables/system-environment-variables |
| Railway `RAILWAY_GIT_COMMIT_SHA`, `RAILWAY_DEPLOYMENT_ID` | Same self-report for Railway services; SHA only set when the deploy came from a GitHub trigger | Strong, with the caveat: CLI/manual deploys have no SHA, so treat missing SHA as UNPROVEN | https://docs.railway.com/reference/variables |
| Railway healthchecks | New deploy only goes live after a `2xx` from the check path (default 300 s timeout); failed check leaves old version serving; not monitored after go-live | Good gate, but a 2xx health path is weak proof of a feature | https://docs.railway.com/deployments/healthchecks |
| Railway GraphQL API deployment fields | Introspectable schema; the docs page does not state whether commit hash is in deployment `meta` | [UNVERIFIED] — introspect before relying on it | https://docs.railway.com/reference/public-api |
| GitHub Deployments + statuses API | Record `sha`, `environment`, states (`queued`, `in_progress`, `success`, `failure`, `error`, `inactive`), optional `environment_url` and `log_url` | Good. A neutral per-SHA ledger that Mission Control can read | https://docs.github.com/en/rest/deployments/deployments and https://docs.github.com/en/rest/deployments/statuses |
| Vercel Rolling Releases | Send a fraction of production traffic (e.g. 5%) to the new deployment, compare metrics, advance, abort or roll back; REST start / approve-stage / complete endpoints; Pro and Enterprise | Optional. Useful for risky changes; Pro allows one project. Needs Skew Protection | https://vercel.com/docs/rolling-releases |
| Force-canary cookie `vcrrForceCanary=true` | Lets a smoke test hit the release candidate even at 0% traffic | Good for pre-promotion proof. Not secret: anyone can set it | https://vercel.com/docs/rolling-releases |
| Preview deployments + Protection Bypass for Automation | Per-PR URL, tested by Playwright with header `x-vercel-protection-bypass`; all plans; secret exposed as `VERCEL_AUTOMATION_BYPASS_SECRET` | Strong and cheap. Also the likely unblocker for the nightly Playwright job (a missing secret) | https://vercel.com/docs/deployment-protection/methods-to-bypass-deployment-protection/protection-bypass-automation |
| Feature flags (Vercel Flags SDK) with E2E overrides | Ship dark, flip per-test; docs show Playwright flag overrides | Later. Adds a state to track; do not adopt for slice 1 | https://flags-sdk.dev/docs/frameworks/next/guides/e2e-tests |
| Playwright retries | Reports passed / flaky / failed separately; retries off by default | Use `--retries=1` and treat "flaky" as not-green for Done | https://playwright.dev/docs/test-retries |
| Independent AI review benchmarks | Martian's Code Review Bench (non-vendor lab, open dataset) is the most neutral; vendor-run numbers disagree wildly (one vendor 82% self-measured vs 45% by a rival on the same repos) | Review raises confidence only. Tool precision ranges roughly 30% to 76% across snapshots | https://github.blog/2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review/ and https://www.greptile.com/content-library/greptile-martian-code-review-benchmark |
| Mutation testing | Mutant "killed" = a test fails; survived or no-coverage = missing test; score = detected / valid x 100 | Best check that agent-written tests can fail | https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/ |
| LLM mutation-guided test generation (Meta ACH) | Few targeted mutants, tests written to kill them; of 571 tests, 277 would have been dropped by a line-coverage-only rule; engineers accepted 73% | Evidence that coverage is a poor bar for agent tests | https://arxiv.org/pdf/2501.12862 |

## The live-proof contract

A change is **Done** only when every line below is true and recorded against one SHA. Any line missing, stale or unreadable is UNPROVEN, never pass.

1. **Identity.** `merge_sha` = the commit on the production branch after merge. Recorded once.
2. **Deploy found.** The platform control plane reports a deployment for exactly `merge_sha` (Vercel `gitSource.sha`; Railway deployment for that commit) and its state is ready/success. Record the deployment ID.
3. **Self-report matches.** `GET <production-url>/api/version` (or equivalent) returns `merge_sha`, fetched fresh (cache-busting query, no CDN cache) after step 2. If the service cannot report its SHA, say so and mark the item UNPROVEN.
4. **Behaviour probe.** One acceptance check written before the build, run against the production URL, proving the changed behaviour (not just a 200). It must have failed on the previous SHA (positive control) and pass on `merge_sha`.
5. **Smoke set.** A short, fixed set (home loads, login page loads, health endpoint, plus the changed route) passes with zero retries needed. A "flaky" result is a fail.
6. **Observation window.** Runtime errors for that deployment ID stay at baseline for a stated window (suggest 10 minutes). Vercel has a runtime-errors surface; Railway has HTTP error-rate metrics.
7. **Rollback named.** The previous good deployment ID is stored, with the rollback described in words (Vercel Instant Rollback, Railway redeploy of the prior deployment).
8. **Evidence record.** Write the result to a GitHub deployment status (`sha`, `environment`, `state`, `environment_url`, `log_url`) and to the Mission Control run record. The record holds: merge_sha, deployment ID, version-probe output, behaviour-probe output, timestamps, who ran it.
9. **Separate review evidence.** The PR's independent-review verdict and local mirror receipt are bound to the pre-merge head SHA. They are inputs to merge, not to Done. Done cites them but does not substitute them.
10. **Agent-test quality floor** (when an agent wrote the tests): mutation score on the changed files above a stated threshold, or a named reason it was skipped. Start with changed files only, so cost stays low.

Status words Mission Control may show: `MERGED` (merge only), `DEPLOYED` (steps 1-2), `LIVE` (1-5), `DONE` (1-8 plus window). Today's "complete on merge" becomes `MERGED`.

## What this means for Nexus Mission Control (break (c))

- Break (c) is that nothing records which commit went live. The contract closes it with three small parts: a `/api/version` route per site, a deploy-poller that reads Vercel `gitSource.sha` / the Railway deployment and compares to `merge_sha`, and a stored record per run. The Vercel and Railway MCP connectors already in this environment expose deployment listing and status, so the poller can reuse them.
- Platform lag is the trap: Vercel and Railway deploy asynchronously after merge, so "merged, then curl" can hit the old build. The poll must wait for the SHA to appear, with a timeout that ends in UNPROVEN, not pass.
- Railway: the SHA only exists for GitHub-triggered deploys. A manual redeploy may show no SHA; Mission Control should refuse DONE for those.
- Nightly Playwright blocked on a missing secret: Vercel's bypass secret is available on all plans and is one header; the docs' config example throws if the variable is missing, which matches our fail-closed rule. Creating or rotating that secret is a founder action. Until then, the version probe plus a curl smoke set needs no secret if the production site is public.
- Do not wait for Rolling Releases. Pro allows one project, and each stage adds a human or metrics decision. Use it only for the first high-risk site, after the basics work.
- Treat AI review as a vote, not a proof. Benchmark precision varies widely and vendors disagree on the same repos, so Codex-on-Claude review stays a required input to merge but never counts toward LIVE.

## Musk lens

Delete first. Do not add a canary platform, a flags system, or a synthetic-monitoring vendor in slice 1. The smallest part that works is a version endpoint and one poller script. Delete the "complete on merge" status; replace it with `MERGED`. Simplify: one probe per change, written before the build. Speed up: poll every 15 seconds, not every 5 minutes. Automate last: only then wire it into the idea-to-live loop.

## Trump lens

The headline outcome is simple and sellable: "Phill sees a green tick that says the change is on the live site, with the commit number." Leverage: we already pay for Vercel, Railway, GitHub and Codex review, so the win costs nothing extra. Who loses: the false "done" that today lets a merged-but-not-deployed change count as shipped. The deal for Phill is one tap to merge, then proof arrives without asking.

## Open questions

1. Do all current Unite Group sites (UG, CARSI, RestoreAssist, Synthex) already expose a version route? Not checked here.
2. Does Railway deployment `meta` include the commit hash in the GraphQL schema? [UNVERIFIED]; introspect once.
3. Which sites are behind Vercel Deployment Protection, and does Phill want a bypass secret created (founder action)?
4. Mutation score threshold: no authoritative number found; pick one by measuring a baseline on one repo. [UNVERIFIED] for any figure quoted by tool vendors.
5. Do any benchmark figures (Martian, ReviewBench) apply to the Codex lane specifically? Not found; Codex was not in the sources read.
6. Do the Vercel and Railway GitHub integrations already write deployment statuses, or must Mission Control write them? Not checked.

## Sources (accessed 2026-10-22)

- Vercel, Get a deployment by ID or URL: https://vercel.com/docs/rest-api/reference/endpoints/deployments/get-a-deployment-by-id-or-url
- Vercel, System environment variables: https://vercel.com/docs/environment-variables/system-environment-variables
- Vercel, Rolling Releases: https://vercel.com/docs/rolling-releases
- Vercel, Protection Bypass for Automation: https://vercel.com/docs/deployment-protection/methods-to-bypass-deployment-protection/protection-bypass-automation
- Flags SDK, E2E tests with flag overrides (link seen on the Vercel bypass page; not fetched): https://flags-sdk.dev/docs/frameworks/next/guides/e2e-tests
- Railway, Variables reference: https://docs.railway.com/reference/variables
- Railway, Healthchecks: https://docs.railway.com/deployments/healthchecks
- Railway, Public API: https://docs.railway.com/reference/public-api
- GitHub, Deployments REST API: https://docs.github.com/en/rest/deployments/deployments
- GitHub, Deployment statuses REST API: https://docs.github.com/en/rest/deployments/statuses
- Playwright, Retries: https://playwright.dev/docs/test-retries
- Stryker, Mutant states and metrics: https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/
- Foster et al., Mutation-Guided LLM-based Test Generation at Meta (via search summary): https://arxiv.org/pdf/2501.12862
- GitHub Blog, ReviewBench (vendor-run, weaker evidence): https://github.blog/2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review/
- Greptile on Martian Code Review Bench (vendor-reported snapshot): https://www.greptile.com/content-library/greptile-martian-code-review-benchmark
