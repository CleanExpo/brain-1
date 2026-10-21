---
title: RestoreAssist framework stack — latest versions, advisories and gaps (21/10/2026)
type: source
status: working-interpretation
project: restoreassist
retrieved: 2026-10-21
created: 2026-10-21
repo_checked: /Volumes/Mini Mini 2T Storage/worktrees/RestoreAssist/ra-8043b (read-only; installed versions from node_modules/*/package.json)
sources:
  - https://registry.npmjs.org (npm view <pkg> version / dist-tags, run 21/10/2026)
  - https://github.com/vercel/next.js/security/advisories (gh api repos/vercel/next.js/security-advisories)
  - https://github.com/vercel/next.js/releases (v16.3.6, v16.3.8, v16.4.0, v16.4.1, v16.4.2, v16.4.0-canary.54)
  - https://nextjs.org/blog/next-16-4
  - https://github.com/facebook/react/security-advisories (gh api)
  - https://react.dev/blog/2026/09/09/react-19-3
  - https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
  - https://eslint.org/version-support/
  - https://eslint.org/blog/2026/02/eslint-v10.0.0-released/ (SNIPPET_ONLY)
  - https://github.com/tailwindlabs/tailwindcss/releases
  - https://nodejs.org/dist/index.json
  - https://raw.githubusercontent.com/nodejs/Release/main/schedule.json
  - https://nodejs.org/en/blog/vulnerability/june-2026-security-releases
  - https://nodejs.org/en/blog/vulnerability/july-2026-security-releases
---

# RestoreAssist framework stack — 21/10/2026

Evidence classes: **READ_PRIMARY** = I read the primary source (page, registry or GitHub API) this session.
**SNIPPET_ONLY** = I saw only a search result snippet. **UNVERIFIED** = model knowledge or inference that
was not checked. Repo facts carry file:line references and were read from the ra-8043b worktree.

## Version table

| package | installed | latest stable (source URL) | gap |
|---|---|---|---|
| next | 16.4.2 | 16.4.2 — npm `latest` tag; GitHub release v16.4.2 dated 15/10/2026 (https://github.com/vercel/next.js/releases/tag/v16.4.2) | none |
| react / react-dom | 19.3.1 | 19.3.1 — npm `latest`; GitHub release v19.3.1 dated 14/10/2026 (https://github.com/facebook/react/releases) | none |
| typescript | 6.0.3 | 7.0.2 — npm `latest`; GitHub v7.0.2 dated 20/08/2026 (https://github.com/microsoft/TypeScript/releases). 6.0.3 is the newest 6.x on npm. 7.1-beta is out 20/10/2026 | one major (6 to 7) |
| tailwindcss / @tailwindcss/postcss | 4.3.3 | 4.3.3 — npm `latest`; GitHub v4.3.3 dated 16/07/2026 (https://github.com/tailwindlabs/tailwindcss/releases) | none |
| eslint | 9.39.5 | 10.13.0 — npm `latest`, dated 16/10/2026. 9.39.5 has the npm `maintenance` tag (https://github.com/eslint/eslint/releases) | one major. **v9 is end-of-life** |
| eslint-config-next | ^16.4.2 | 16.4.2 (npm) | none |
| Node.js (.nvmrc, Dockerfile:17) | 22.22.3 (13/05/2026) | 22.23.3 is the newest 22.x (23/09/2026). Newest LTS lines: 24.22.0 (14/10/2026). 26.12.0 is not LTS yet (https://nodejs.org/dist/index.json) | **misses two 22.x security releases** |

All rows: READ_PRIMARY (npm registry, GitHub releases API and nodejs.org dist index, queried 21/10/2026).

## next 16.4.2

**Changes that matter**
- 16.4 (blog, 06/10/2026): Next recommends Cache Components (`cacheComponents: true`, `partialPrefetching: true`) for every app. The blog says it "will become the default in Next.js 17". It adds `ensureStatic`, the `navigation()` and `prefetch()` APIs from `next/cache`, `next upgrade --agent`, `experimental.agentUpgrade` (default policy `'security'`), Turbopack export mangling, shorter CSS Module class names in production, and it ships React 19.3. READ_PRIMARY (https://nextjs.org/blog/next-16-4).
- The repo does not use `'use cache'` or Cache Components: a grep of app/, lib/ and components/ found no `use cache`. That means the Next 17 default switch is a migration to plan for. READ_PRIMARY (repo grep). The Next 17 date is UNVERIFIED.
- The 16.4.0 notes include "fix: detect proxy.ts correctly with compound pageExtensions (#93246)". The repo uses root `proxy.ts` (430 lines, `config.matcher` at proxy.ts:401) and has no middleware.ts. READ_PRIMARY (release notes and repo).
- The 16.4.0-canary.63 notes say "Revert stabilization of `forbidden()` and `unauthorized()`", so both stay experimental. READ_PRIMARY (releases).
- 16.4.2 is a backport-only release (Turbopack fixes and docs). READ_PRIMARY.

**Security advisories.** The ranges come from the GitHub advisory API. 16.4.2 sits above every patched version listed, so **none of these affect our installed version**.

| ID | sev | what | patched | uses the feature? |
|---|---|---|---|---|
| GHSA-673q-mjm6-r5xr | critical | Unauth RCE, `use cache` functions returning typed arrays | 16.4.1 | No `use cache` found in the repo. The advisory says to "upgrade immediately even if" you don't use it. |
| GHSA-2464-fhr4-w9xw / CVE-2026-96889 | critical | Unauth RCE, Image Optimizer with SVG, on glibc Linux (upstream sharp) | 16.4.1; workaround sharp >= 0.35.5 | Yes. The image optimiser is on (next.config.mjs:323-339, remotePatterns res.cloudinary.com). Prod is glibc (Dockerfile:17, `bookworm-slim`). Installed sharp is 0.35.5 (package.json:280, override at :59), so this is mitigated twice. |
| GHSA-p3m5-59mp-jv5r | high | DoS, App Router Server Actions | 16.4.1 | No `use server` found in app/, lib/ or components/ (0 files; there is no src/ or pages/ dir; scripts/ and other dirs were not grepped), so we are likely not exposed. |
| GHSA-cjq9-62q9-8jv4 / CVE-2026-94483 | high | SSRF in Image Optimization through allow-listed remote hosts | 16.3.8 (API field reads "16.3.?"; the v16.3.8 release notes list it) | Uses remotePatterns (next.config.mjs:326). Fixed in our version. |
| GHSA-f87g-xv8r-7p7x / CVE-2026-94485 | medium | metadata image routes ignore `dynamicParams` (webpack builds) | 16.3.8 | app/opengraph-image.tsx and app/twitter-image.tsx exist. Fixed. |
| GHSA-4jqv-mc3x-m676, GHSA-mcj8-r9mp-w47p / CVE-2026-94543, -94484 | medium | SSG/ISR cache poisoning. The first is self-hosted Pages Router only | 16.3.8 | We self-host (Docker) and have no pages/ dir. Fixed. |
| GHSA-3w37-wq28-93x7, GHSA-h694-7cp9-m8p3 | medium | `use cache` draft-mode leak / root-param leak | 16.3.8 | Not used (no `use cache`, no `draftMode`). |
| GHSA-39w2-rjm5-chcv / CVE-2026-94486 | low | `next dev` MCP endpoint readable cross-origin | 16.3.8 | Dev machines only. Fixed. |
| GHSA-vcvr-r3jv-pc5j / CVE-2026-94545 | critical | RCE in `next/og` ImageResponse | 16.3.6 | **Yes, used.** lib/og/share-card.tsx:1, served by app/og/route.tsx and app/opengraph-image.tsx. Fixed in our version. |
| GHSA-2xp9-vwfh-vxw4 | critical | Unauth RCE, Image Optimizer with AVIF | 16.3.3 | `formats` includes avif (next.config.mjs:334). Fixed. |
| GHSA-6gpp-xcg3-4w24 / CVE-2026-64642 | high | **Middleware/Proxy bypass**, Turbopack plus a single locale | 16.2.11 | Uses proxy.ts and Turbopack (next.config.mjs:42). Fixed. |
| GHSA-26hh-7cqf-hhc6 / CVE-2026-45109 | high | **Middleware/Proxy bypass** through segment-prefetch routes (follow-up fix) | 16.2.6 | Uses proxy.ts. Fixed. |
| GHSA-p9j2-gv94-2wf4 / CVE-2026-64645 | high | SSRF in rewrites through an attacker-controlled destination host | 16.2.11 | Rewrites exist (next.config.mjs:108) with static destinations. Fixed. |
| GHSA-89xv-2m56-2m9x (CVE-2026-64649), GHSA-4633-3j49-mh5q (-64647), GHSA-68g3-v927-f742 (-64648), GHSA-4c39-4ccg-62r3 (-64646), GHSA-q8wf-6r8g-63ch (-64644), GHSA-955p-x3mx-jcvp (-64643), GHSA-m99w-x7hq-7vfj (-64641) (Jul 2026) | med/high | Server Actions SSRF/DoS, cache confusion, SVG DoS, server-function disclosure | 16.2.11 | Fixed. |

The advisory list itself is READ_PRIMARY (gh api, 25 newest advisories). The "fixed in our version" verdicts are I, inferred from the patched ranges plus the v16.3.8 release notes. The 16.3.8 fixes also show up in v16.4.0-canary.54 (PRs #99477-#99482), which comes before 16.4.0. That ordering is I (READ_PRIMARY release notes).

**Recommended action:** none for the version. Keep `experimental.agentUpgrade` at its default `'security'` nudge, or watch the advisories page. Plan the Cache Components migration ahead of Next 17. Whether 16.4.2 is actually running in production is UNVERIFIED: I did not inspect the deployed image.

## react / react-dom 19.3.1

- 19.3 (blog, 09/09/2026): View Transitions and Fragment Refs are now stable, plus `browser()` in react-dom, Trusted Types support, and Context rendered directly in Server Components. The post lists no deprecations or breaking changes. Behaviour changes: Strict Mode now double-invokes effects during hydration, and `use` in a conditional now logs a warning. READ_PRIMARY (https://react.dev/blog/2026/09/09/react-19-3).
- **GHSA-xqc2-xf4c-x3h3** (critical, 14/10/2026): unauth RCE in React Server Components (react-server-dom-webpack/-parcel/-turbopack 19.3.0 and lower ranges). Patched in 19.3.1. **Our version is not affected.** The advisory says only "extremely rare" typed-array payloads trigger it. READ_PRIMARY.
- **GHSA-h3gv-c5rc-p453** (high, 14/10/2026): DoS in Server Functions. Patched in 19.3.1, so we are not affected. READ_PRIMARY (summary and range only).
- Next.js ships its own compiled copy of react-server-dom. I did not open node_modules/next/dist/compiled to confirm that 16.4.2's copy includes the 19.3.1 fix. **UNVERIFIED**, although 16.4.1 shipped the same day as the matching Next RCE fix.
- **Action:** none.

## typescript 6.0.3 (latest 7.0.2)

- TS 7.0 (08/07/2026) is the Go native port, with typical full builds 8-12x faster. **It ships no API**; a new API is expected in 7.1. New defaults: `strict: true`, `module: esnext`, `types: []`, `rootDir: ./`. `baseUrl`, `moduleResolution node/node10/classic`, `target: es5`, `downlevelIteration` and the AMD/UMD/System modules are now hard errors. For tools such as typescript-eslint, the post recommends running 6.0 side by side through `typescript@npm:@typescript/typescript6` with `@typescript/native` for 7.0. READ_PRIMARY (devblogs post).
- Repo exposure: tsconfig.json uses `target: ES6` (line 5), `strict: true` (7), `module: esnext` (10), `moduleResolution: bundler` (11) and `paths` (21). It has no `baseUrl`, so none of the removed options appear. A blocker is that @typescript-eslint/parser 8.72.0 has peer `typescript >=4.8.4 <6.1.0` (npm view), so it cannot use TS 7 directly. READ_PRIMARY. Whether Next 16.4's type-check step supports TS 7 is **UNVERIFIED**; the TS post does not mention Next.js.
- No GitHub security advisories are published for microsoft/TypeScript (empty API list). READ_PRIMARY.
- **Action:** plan. Stay on 6.0.3. Trial TS 7 `tsc --noEmit` side by side in CI only after confirming Next and typescript-eslint support it.

## tailwindcss 4.3.3

- Up to date: 4.3.3 is latest and was released 16/07/2026. tailwindlabs/tailwindcss has no published GitHub security advisories. READ_PRIMARY.
- I did not read the changes between 4.3.0 and 4.3.3 in detail (Not checked).
- **Action:** none.

## eslint 9.39.5 (latest 10.13.0)

- **ESLint v9.x "reached end-of-life on 2026-08-06 and is no longer maintained."** Its last release was v9.39.5, which is what we run. v10.x is the supported line (first released 06/02/2026, EOL TBD). READ_PRIMARY (https://eslint.org/version-support/).
- v10 breaking changes: drops Node below 20.19.0; config lookup now starts from each linted file's directory instead of the cwd; `eslint:recommended` is updated; eslintrc support is fully removed; `eslint-env` comments are now errors. **SNIPPET_ONLY** (I did not read the v10 blog or migration guide).
- Compatibility: eslint-config-next 16.4.2 has peer `eslint >=9.0.0`, and the 16.4.0-canary.61 notes say "eslint-config-next: support ESLint 10 (#99628)". @typescript-eslint/parser 8.72.0 has peer `eslint ^8.57.0 || ^9.0.0 || ^10.0.0`. READ_PRIMARY. The repo lints with an explicit `-c config/eslint.config.mjs` (package.json:79), so the v10 config-lookup change probably has little effect. That is I/UNVERIFIED until it is tried.
- No security advisories are published for eslint/eslint (empty API list). READ_PRIMARY. EOL means future fixes will not reach v9.
- **Action:** plan soon (weeks, not now). Move to eslint 10.x on a branch, run lint at `--max-warnings 851`, and compare the warning count.

## Node.js 22.22.3 (production runtime: Dockerfile:17 `node:22.22.3-bookworm-slim`; CI uses .nvmrc)

- Schedule (nodejs/Release schedule.json): v20 reached **EOL 30/04/2026**. v22 has been in maintenance since 21/10/2025, with EOL 30/04/2027. v24 is LTS, entering maintenance 20/10/2026 with EOL 30/04/2028. v26 becomes LTS on 28/10/2026. package.json `engines: "20.x || 22.x"` still allows an EOL line. READ_PRIMARY.
- **22.23.0 (18/06/2026, security):** 2 High fixes, CVE-2026-48933 (WebCrypto AES DoS) and CVE-2026-48618 (TLS wildcard-depth auth bypass), plus 6 Medium fixes, including CVE-2026-48934 (TLS session-reuse host verification bypass), CVE-2026-48619 (http2 client memory growth) and CVE-2026-48928 (SNI mTLS bypass), plus OpenSSL 3.5.7. READ_PRIMARY (https://nodejs.org/en/blog/vulnerability/june-2026-security-releases).
- **22.23.2 (29/07/2026, security):** 3 High fixes, CVE-2026-56846 (HTTP/2 memory exhaustion), CVE-2026-56848 (HTTP/2 heap use-after-free) and CVE-2026-58043 (permission model). The Medium and Low fixes include CVE-2026-58040 (incomplete fix for -48934), CVE-2026-58044 (request smuggling through header limits) and CVE-2026-58042 (dns DoS). READ_PRIMARY (https://nodejs.org/en/blog/vulnerability/july-2026-security-releases).
- **Our version is affected.** 22.22.3 is older than both security releases. The production container runs it (Dockerfile:17, built in .github/workflows/deploy-production.yml:93), and the outbound TLS/HTTP client fixes apply to any server that calls external APIs. Whether the container's front proxy terminates HTTP/2 before Node is **UNVERIFIED**.
- **Action: upgrade now.** Bump .nvmrc and the Dockerfile base image to node 22.23.3 (or the newest 22.x) with a fresh digest. Then plan the next major before 22's EOL on 30/04/2027. Node 24 entered maintenance on 20/10/2026 and 26 becomes Active LTS on 28/10/2026, so choose the target line after that date. Also drop `20.x` from engines. The 16.4 blog notes one quirk: on Node >= 24.13.1, the experimental Turbopack worker-threads strategy falls back to child processes. It is not a blocker.

## Not checked

- What is actually deployed: the running production image's Next and Node versions and the live headers. Nothing here proves runtime state.
- Next.js advisories older than the 25 newest returned by the API (early 2026 and before), and npm `audit` for transitive deps.
- The full ESLint v10 migration guide, and the Tailwind 4.3.x changelog.
- Whether Next 16.4 supports TypeScript 7 for `next build` type-checking.
- The bundled react-server-dom version inside next/dist/compiled.
- The nodejs.org security releases list after 29/07/2026. Index.json marks 22.23.3 (23/09/2026) as non-security; I read nothing newer than that.
- Vercel BotID, Supabase, Prisma and other non-framework dependencies (out of scope).
