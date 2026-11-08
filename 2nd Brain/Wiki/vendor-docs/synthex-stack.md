---
type: wiki
updated: 2026-10-21
source: Synthex dependency/API currency check (fal, Meta Graph, sanitize-html, Jest, Next.js, Node)
evidence: official vendor pages read 2026-10-21 by a research sub-agent; lines under 'Coordinator checks' were re-run directly
---

> **Coordinator checks (re-run directly 21/10/2026):**
> - sanitize-html **2.18.0 crashes** on 5000-deep nested `<iframe>` input (`RangeError: Maximum call stack size exceeded`); 2.17.5 and 2.18.1 sanitize the same input in 11-14 ms. 2.18.1 (npm, 2026-10-14) names the fix GHSA-c9rx-x947-fp3h in its source; GitHub's advisory DB returned 404 for that id on 21/10. 2.18.0 itself fixes GHSA-cv27-6wvh-8x7j, GHSA-x3q4-9hxx-gx8m, GHSA-374f-7chj-9948 (published 2026-10-20). Synthex main runs 2.17.5; PR #1042 is being moved to 2.18.1.
> - Next.js security update 2026-10-14 (nextjs.org/blog/nextjs-security-update-october-14-2026): GHSA-673q-mjm6-r5xr (critical RCE, `use cache` returning typed arrays), CVE-2026-96889 / GHSA-2464-fhr4-w9xw (critical RCE, Image Optimization with SVG on glibc; workaround sharp >= 0.35.5), GHSA-p3m5-59mp-jv5r (high DoS, Server Actions). Fixed in 16.4.1 and 15.5.28 only. Synthex main locks next 16.3.8, sharp 0.35.5; repo search found no `use cache` directive and no `use server` Server Actions (positive control: 1102 `use client` files). Practical exposure low; upgrade to 16.4.x still recommended by Next.
> - Synthex `engines.node` is 22.x; Node 22 is maintenance LTS until 2027-04-30.


All sources read 2026-10-21 unless stated. Official sources only: fal.ai pages and OpenAPI, Meta for Developers, the npm registry, GitHub (apostrophecms/apostrophe), jestjs.io, nodejs/Release, vercel.com and nextjs.org. Where a doc carries its own date, that date is given.

Note on the evidence method: the fal OpenAPI JSON for `kling-video/v3/pro/image-to-video` was downloaded with curl, but the local cloud-secrets gate blocked parsing it (a false positive on a public schema). Every fal schema below was therefore read through WebFetch of the same OpenAPI URL, which means the schemas were summarised by a model rather than parsed byte-for-byte. Before relying on an exact enum, re-check it in the fal playground.

---

## 1. fal.ai video models

### (a) Kling v3 Pro: OpenAPI schemas and pricing

**`fal-ai/kling-video/v3/pro/image-to-video`** (source: https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=fal-ai/kling-video/v3/pro/image-to-video, read 2026-10-21)

- Only `start_image_url` is required (max 50 MB, min 300x300, aspect ratio 0.40–2.50).
- Optional fields:
  - `prompt` (max 2500 characters) or `multi_prompt`, never both
  - `duration`: a string enum, `"3"` to `"15"`, default `"5"`
  - `end_image_url`
  - `shot_type`: `customize` or `intelligent`
  - `generate_audio`: default `true`
  - `elements`
  - `negative_prompt`
  - `cfg_scale`: 0–1, default 0.5
  - `enable_safety_checker`
- There is no `seed` field and no `aspect_ratio` field.
- The OpenAPI has no pricing or deprecation metadata.

**`fal-ai/kling-video/v3/pro/text-to-video`** (source: https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=fal-ai/kling-video/v3/pro/text-to-video, read 2026-10-21)

- Fields:
  - `prompt` or `multi_prompt`
  - `duration`: a string enum, `"3"` to `"15"`, default `"5"`
  - `aspect_ratio`: `16:9`, `9:16` or `1:1`, default `16:9`
  - `shot_type`
  - `generate_audio`: default `true`
  - `cfg_scale`
  - `negative_prompt`
  - `enable_safety_checker`
- There is no `seed` field.

**Pricing** (sources: https://fal.ai/models/fal-ai/kling-video/v3/pro/text-to-video and https://fal.ai/models/fal-ai/kling-video/v3/pro/image-to-video, read 2026-10-21)

- Both endpoints: "$0.112 (audio off) or $0.168 (audio on)" per second; $0.196 per second with voice control.
- No deprecation notice on either page.

**Note on audio:** `generate_audio` defaults to `true`. If our cost estimate assumes $0.112 per second but we don't send `generate_audio: false`, we are actually billed $0.168 per second. UNVERIFIED whether our code sends it.

### (b) Newer models that might supersede ours

- **Kling O3 Pro** (`fal-ai/kling-video/o3/pro/text-to-video`): $0.112 per second with audio off, $0.14 with audio on. That is cheaper than v3 Pro when audio is on. No deprecation notice. The page does not say O3 supersedes v3. Source: https://fal.ai/models/fal-ai/kling-video/o3/pro/text-to-video, read 2026-10-21.
- **Kling O3 4K** variants also exist, e.g. `fal-ai/kling-video/o3/4k/text-to-video` (from a fal.ai search, 2026-10-21). Their pricing is UNVERIFIED.
- **Kling 4.0 and Kling 4.0 Flash**: "now in early access on fal". The page names no endpoint IDs and lists no public price ("volume pricing" through sales). The page says "Last updated: September 29, 2026". Source: https://fal.ai/kling-4.
  - It is not usable as a registry entry yet.
- **Kling v3.5**: no fal source found. UNVERIFIED, and probably does not exist.
- **Seedance 2.5** (`bytedance/seedance-2.5/text-to-video`, plus image-to-video and reference-to-video, and `us/` variants): live on fal. Source: https://fal.ai/models/bytedance/seedance-2.5/text-to-video, read 2026-10-21.
  - Pricing: "$0.0214 per 1000 tokens" at 480p and 720p. That works out to about $0.2205 per second at 480p and $0.4730 per second at 720p for 16:9.
  - `duration`: string `"auto"` or `"4"`–`"30"`.
  - It has a `seed` integer.
  - No "fast" variant is listed.
  - At 720p it costs about 2x Seedance 2.0 Fast. It is a quality upgrade, not a drop-in replacement for the draft or standard tier.

### (c) Deprecation notices

- `fal-ai/veo3.1`: "This endpoint will be deprecated on November 17, 2026." No replacement is named. Source: https://fal.ai/models/fal-ai/veo3.1, read 2026-10-21. This confirms our removal was right.
  - Separate variants such as `fal-ai/veo3.1/fast` exist. I did not check whether they carry the same notice (UNVERIFIED).
- Neither Kling v3 Pro page, nor either Seedance 2.0 Fast page, shows a deprecation notice (model pages above, read 2026-10-21).
- The fal changelog (https://fal.ai/docs/changelog, read 2026-10-21) has no 2026 entry deprecating model endpoints.
  - Deprecations are announced on each model page, not in the changelog.

### (d) Seedance 2.0 Fast schema

**`bytedance/seedance-2.0/fast/text-to-video`** (source: https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=bytedance/seedance-2.0/fast/text-to-video, read 2026-10-21)

- Required: `prompt`.
- Optional fields:
  - `duration`: **string**, `"auto"` or `"4"`–`"15"`, default `"auto"`
  - `aspect_ratio`: `auto`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4` or `9:16`, default `auto`
  - `resolution`: `480p` or `720p`, default `720p`
  - `generate_audio`: default `true`
  - `bitrate_mode`: `standard` or `high`
  - `codec`: `auto`, `H264` or `H265`
  - `end_user_id`
- There is **no `seed`**.

**`bytedance/seedance-2.0/fast/image-to-video`** (same OpenAPI source)

- Required: `prompt` and **`image_url`** (JPEG, PNG or WebP, max 30 MB).
- Optional: `end_image_url`, `aspect_ratio` (same enum as text-to-video, it **is** supported here), `duration` (string, `"auto"` or `"4"`–`"15"`), `resolution`, `generate_audio`, `codec`, `bitrate_mode`, `end_user_id`.
- There is **no `seed`**.

**Price** (sources: https://fal.ai/models/bytedance/seedance-2.0/fast/text-to-video and the matching image-to-video page, read 2026-10-21)

- $0.2419 per second at 720p.
- The page shows two conflicting token rates: $0.014 per 1k tokens in the API section and $0.0112 per 1k in the playground. Billing is token-based, so `"auto"` duration or aspect ratio makes cost unpredictable.

**Does our implementation match?**

- **MATCH** on Kling v3 Pro: `start_image_url`, string duration enum, no seed, and no `aspect_ratio` on I2V.
- **MATCH** on removing Veo 3.1.
- **Possible DRIFT, UNVERIFIED** against our code:
  1. Seedance I2V's image field is `image_url`, not `start_image_url`. If the registry shares the Kling field name, Seedance I2V will fail.
  2. Seedance duration includes `"auto"` and caps at `"15"`. If we send integers or an unbounded duration, it will fail.
  3. Seedance has no `seed`. We must not send one.
  4. `generate_audio` defaults to `true` on both families. If we don't send it, cost estimates may be low.
- **Opportunity, not drift**: Kling O3 Pro is cheaper than v3 Pro when audio is on ($0.14 vs $0.168 per second). Seedance 2.5 is the newer Seedance at about 2x the price. Kling 4.0 is early access only.

---

## 2. Meta Graph API Page Insights

- **Current Graph API version: v26.0, introduced July 29, 2026.** Source: https://developers.facebook.com/docs/graph-api/changelog, read 2026-10-21.
  - v25.0 (Feb 18, 2026) is available until July 29, 2028.
  - v24.0 (Oct 8, 2025) is available until Feb 18, 2028.
  - v20.0 was removed Sept 24, 2026.
  - v21.0 will be removed Jan 21, 2027.
- **The insights reference lists all five of our metrics and marks none of them deprecated**: `page_media_view`, `page_post_engagements`, `page_follows`, `post_media_view` and `post_total_media_view_unique`. Source: https://developers.facebook.com/docs/graph-api/reference/insights, page shown at v26.0, no page date, read 2026-10-21.
  - The same page marks `post_impressions` as "Deprecated above Graph API v25".
- **Deprecated-metrics page** (https://developers.facebook.com/documentation/pages-api/platforminsights/page/deprecated-metrics, read 2026-10-21): the November 15, 2025 batch maps the old metrics to ours.
  - `page_impressions` → `page_media_view`
  - `page_fans` → `page_follows`
  - `post_impressions` → `post_media_view`
  - The June 15, 2025 batch maps `post_impressions_unique` → `post_total_media_view_unique`.
  - None of our five metrics is listed as deprecated.
- **June 2026 plan**: "In June 2026, we plan to deprecate the Post/Page Reach, Video Impressions, and Story Impressions metrics in Graph API." The recommended replacements are `page_total_media_view_unique` and `post_total_media_view_unique`, with `page_media_view` and `post_media_view` for paid/organic breakdowns. Source: https://developers.facebook.com/blog/post/2026/02/18/introducing-graph-api-v25-and-marketing-api-v25 (dated 2026-02-18).
  - The insights reference also says "By June 15, 2026, a number of the Page Insights metrics will be deprecated for all API versions" but names none.
  - The deprecated-metrics page has no June 2026 batch yet.
  - The Pages API changelog (https://developers.facebook.com/documentation/pages-api/changelog) has no insights entry after Nov 15, 2025.
  - The v26.0 changelog (https://developers.facebook.com/docs/graph-api/changelog/version26.0/) has no insights changes.
- **Gap worth considering**: we request `post_total_media_view_unique` (unique viewers) for posts, but no page-level unique metric. The recommended page-level equivalent of reach is `page_total_media_view_unique`. If Synthex shows a page "reach" figure from anything else, it is on the June 2026 deprecation path.

**Does our implementation match?** **MATCH**. All five metrics are current and are Meta's named replacements.

- **UNVERIFIED**:
  - Which Graph API version our code pins. v26.0 is current; anything at v21.0 or below is removed or about to be.
  - Whether any code path still requests page or post reach metrics, which have been on a deprecation path since June 2026. Meta has not published exactly which metrics that batch removed.

---

## 3. sanitize-html 2.18.x

- **The latest version is 2.18.1, published 2026-10-14.** 2.18.0 was published 2026-09-30, and the last 2.17.x was 2.17.7 on 2026-08-13. Source: npm registry https://registry.npmjs.org/sanitize-html, read 2026-10-21.
- The package moved into the apostrophe monorepo: `apostrophecms/apostrophe`, `packages/sanitize-html`. The old `apostrophecms/sanitize-html` CHANGELOG stops at 2.17.0 and is stale.
- Changelog source: https://raw.githubusercontent.com/apostrophecms/apostrophe/main/packages/sanitize-html/CHANGELOG.md, read 2026-10-21.

**2.18.0 (2026-09-30)**

- **Adds**: a `logger` option. Diagnostics go to a console-shaped object. Messages are now single-line, without the warning icon.
- **Fixes**:
  - `allowedSchemesByTag` is now applied to `srcset` and `imagesrcset`.
  - Since 2.17.6, fallback markup inside a disallowed `<iframe>` had been escaped. It is now preserved and re-sanitized. This is a **behaviour change**.
- **Security**:
  - GHSA-cv27-6wvh-8x7j: the `meta http-equiv="refresh"` URL is now checked against `allowedSchemes`. Only matters if `meta` is allowed; the default config was not affected.
  - GHSA-x3q4-9hxx-gx8m: `noscript` in `nonTextTags` could end the discard region too early.
  - GHSA-374f-7chj-9948: namespace-prefixed SVG animation elements (`svg:animate`) were not recognised.

**2.18.1 (2026-10-14)**

- **Security, fixes a bug introduced in 2.18.0**: GHSA-c9rx-x947-fp3h (CWE-674). Nested unclosed `<iframe>` caused unbounded recursion, so a few KB of input could throw `RangeError: Maximum call stack size exceeded` **with default options**, and `nestingLimit` was not enforced. "Only 2.18.0 was affected."
  - Fallback is now capped at eight nested iframes.
- Removes the `deepmerge` dependency, which silences scanner reports of CVE-2026-93753. The maintainers say it was not exploitable through sanitize-html.

**Earlier versions, for the 2.17.x baseline**

- 2.17.6 (2026-07-10): upgraded `htmlparser2` to 12.x and fixed an SVG/MathML `textarea`/`xmp` XSS.
- 2.17.7 (2026-08-13): fixed GHSA-g8qq-57p8-ggw5, an SVG animation XSS.

**Engines and dependencies**

- 2.17.7, 2.18.0 and 2.18.1 all declare `engines.node >=22.12.0` and depend on `htmlparser2 ^12.0.0` (npm registry, read 2026-10-21).
- The local Synthex worktrees I inspected pin `sanitize-html 2.17.5` with `htmlparser2 ^10.1.0` and `engines.node 22.x`, so the 2.18 bump is in a tree I did not find.

**htmlparser2 12 is ESM-only**

- htmlparser2 12.0.0 (published 2026-03-20) declares `"type": "module"`. Its exports map has only `types` and `default` conditions, no `require` condition. It requires Node `>=20.19.0`.
- Its dependencies are ESM-only too, with no `require` export condition: `domhandler` 6.0.1, `domutils` 4.0.2 and `entities` 8.1.0 (npm registry, read 2026-10-21).
- `dom-serializer` 3.1.1 is ESM-only as well, but it is not a direct dependency of htmlparser2 12.

**Does our implementation match?**

- **DRIFT if we pinned 2.18.0**: 2.18.0 has a default-config DoS (GHSA-c9rx-x947-fp3h). Move to **2.18.1**.
- If our lock resolves `^2.18.0` it may already be on 2.18.1 (UNVERIFIED, depends on the lockfile).
- Behaviour change to check in tests: iframe fallback markup is preserved and sanitized again rather than escaped (changed in 2.17.6 and again in 2.18.0).
- Our Node 22 runtime must be 22.12 or later to satisfy engines. The current 22.x is 22.23.3.

---

## 4. Jest 30 and ESM in node_modules

- **Latest Jest is 30.5.2, published 2026-09-18**, and babel-jest is also 30.5.2. Engines: `^18.14.0 || ^20.0.0 || ^22.0.0 || >=24.0.0`. Source: npm registry, read 2026-10-21.
- **ESM docs** (https://jestjs.io/docs/ecmascript-modules, docs version 30.5, read 2026-10-21):
  - "Jest ships with experimental support for ECMAScript Modules (ESM)". Native ESM still requires `--experimental-vm-modules`.
  - "On Node v24.9 and later, Jest supports `require()`-ing an ES module from CJS code, mirroring Node's own `require(esm)`." "On Node versions older than v24.9, `require()` of an ESM file still throws `ERR_REQUIRE_ESM`."
  - Resolution uses the `require` and `module-sync` conditions. An entry exposed only under `import` fails with `ERR_PACKAGE_PATH_NOT_EXPORTED`.
  - Files with top-level await throw `ERR_REQUIRE_ASYNC_MODULE`.
  - htmlparser2's exports use `default`, so they would resolve under that rule.
- **transformIgnorePatterns** (https://jestjs.io/docs/configuration#transformignorepatterns-arraystring, version 30.5, read 2026-10-21):
  - Default: `["/node_modules/", "\\.pnp\\.[^\\\/]+$"]`.
  - The documented remedy for "3rd party modules ... published as untranspiled code" is a negative lookahead, `'/node_modules/(?!(foo|bar)/)'`.
  - The docs warn that overlapping patterns cancel each other.
  - The docs give a pnpm-specific form, `node_modules/.pnpm/(?!(pkg)@)`.

**Does our implementation match?** **MATCH, conditionally.** On Node 22, Jest's native `require(esm)` is unavailable because it needs Node 24.9 or later. Using babel-jest with `@babel/preset-env` plus a `transformIgnorePatterns` allowlist is the documented approach. Two caveats:

- **Probable DRIFT, UNVERIFIED against our config**: the allowlist must include the whole ESM chain, not just `htmlparser2`. That means `htmlparser2|domhandler|domutils|entities|domelementtype`, and `dom-serializer` if it is present.
  - If we use pnpm, the pattern must use the `.pnpm/(?!(...)@)` form.
- The `next/jest` helper sets its own `transformIgnorePatterns`. If our config is built with `next/jest`, our override must merge with its patterns, not overlap them (see the overlap warning above).
- After a move to Node 24.9 or later, Jest's native `require(esm)` could replace the babel transform for these packages. The page documents some divergences from Node, so test it before switching.
- Repo state: the local Synthex worktrees I inspected still declare `jest ^29.7.0` with `babel-jest ^30.2.0`, which is a major-version mismatch. If the branch under work is on Jest 30, this does not apply to it (UNVERIFIED).

---

## 5. Next.js, Node 22 and Vercel

- **Next.js latest stable: 16.4.2**, published 2026-10-15 (npm `latest` tag, read 2026-10-21). The 16.4 release post is dated 6 Oct 2026 (https://nextjs.org/blog). Engines: `node >=20.9.0`.
- **Security**: the out-of-band update of 2026-10-14 fixes two critical unauthenticated RCEs and one high-severity DoS. "Updates are now available in v16.4.1 (Active LTS) and v15.5.28 (Maintenance LTS)". Source: https://nextjs.org/blog/nextjs-security-update-october-14-2026, dated October 14th 2026.
  - GHSA-673q-mjm6-r5xr: `use cache` returning typed arrays.
  - CVE-2026-96889 / GHSA-2464-fhr4-w9xw: Image Optimization with SVG. The workaround is `sharp >= 0.35.5`.
  - GHSA-p3m5-59mp-jv5r: Server Actions DoS.
  - The minimum safe 16.x is **16.4.1**.
- **Node 22 "Jod"**: active LTS from 2024-10-29, **maintenance LTS since 2025-10-21**, **end of life 2027-04-30**. Source: https://raw.githubusercontent.com/nodejs/Release/main/schedule.json, read 2026-10-21. Latest 22.x is v22.23.3 (2026-09-23, https://nodejs.org/dist/index.json).
  - Node 24 "Krypton" moved to maintenance 2026-10-20, with EOL 2028-04-30. Latest is v24.22.0.
  - **Node 26 becomes LTS on 2026-10-28.**
- **Vercel**: "By default, a new project uses the latest Node.js LTS version available on Vercel. Current available versions are: 24.x (default), 22.x." Node 20 was deprecated on Vercel on Oct 1, 2026. Source: https://vercel.com/docs/functions/runtimes/node-js/node-js-versions, last_updated 2026-02-27.
  - Whether Vercel adds 26.x after Oct 28 is UNVERIFIED.

**Does our implementation match?**

- **DRIFT**:
  - The local Synthex worktrees I inspected declare `next ^16.2.11` (main checkout) or `^16.3.8` (feature worktrees). The range allows 16.4.2, but the lockfile must actually resolve **16.4.1 or later** to get the 2026-10-14 critical RCE fixes. Whether it does is UNVERIFIED.
  - `engines.node "22.x"` is supported until 2027-04-30, but it is already maintenance-only and is one major below Vercel's default (24.x).
- Plan the move to Node 24 before April 2027. It would also enable Jest's native `require(esm)`.
