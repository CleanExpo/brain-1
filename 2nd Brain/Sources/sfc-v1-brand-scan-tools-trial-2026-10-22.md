---
title: "Brand-scan tools for per-client DESIGN.md: licences and a trial on carsi.com.au"
source: "https://github.com/dembrandt/dembrandt"
captured: "2026-10-22"
credibility: tier-2
publisher: "Tool maintainers' own repositories (GitHub licence API) plus our own trial run"
topic_tags: [sfc-v1, website-redesign, brand-persona, design-tokens, licences]
tags: [clippings, source-ingest]
---

# Brand-scan tools for per-client DESIGN.md: licences and a trial on carsi.com.au

Answers SFC v1 research item 3.2 for [[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.2 (brand profile: "design tokens extracted into a per-client `DESIGN.md` … licences to be confirmed before use").
Repos and versions: dembrandt 0.39.2 (commit 4deb835); google-labs-code/design.md commit 6e5da53, CLI `@google/design.md` 0.4.0; pbakaus/impeccable commit 21168cb, npm 4.7.0; Leonxlnx/taste-skill commit 6010f91. Trial target: https://carsi.com.au (our own site), 22/10/2026. Licence ids were reopened by the coordinating session through `gh api repos/<repo>/license`. Trial outputs stayed in the session scratchpad and are not committed here.

## Findings
- [VERIFIED] dembrandt licence: MIT (GitHub licence API, https://github.com/dembrandt/dembrandt). Copyright line "Copyright (c) 2025 thevangelist" was read by a subagent [UNCONFIRMED for the exact holder string].
- [VERIFIED] google-labs-code/design.md licence: Apache-2.0 (GitHub licence API, https://github.com/google-labs-code/design.md). The subagent reports the LICENSE copyright line is the unfilled template, source headers say "Copyright 2026 Google LLC", the npm package has no licence field, and the format is labelled alpha [UNCONFIRMED, not reopened].
- [VERIFIED] impeccable licence: Apache-2.0 (GitHub licence API, https://github.com/pbakaus/impeccable). The subagent reports a NOTICE.md crediting ehmo/platform-design-skills (MIT) that must travel with any redistribution, an installer that can add Claude Code hooks, and opt-out usage telemetry [UNCONFIRMED, not reopened].
- [VERIFIED] taste-skill licence: MIT (GitHub licence API, https://github.com/Leonxlnx/taste-skill).
- [UNCONFIRMED] The locally installed `~/.claude/skills/impeccable` is version 3.9.1 with no LICENSE or NOTICE file in the folder (subagent report); an older copy of the Apache-2.0 upstream [INFERENCE].
- [VERIFIED] dembrandt ran on carsi.com.au and produced a raw JSON, a W3C token file and an auto DESIGN.md; the raw output contains primary #146fc2, accent #b65f00, and the fonts Outfit and Plus Jakarta Sans (coordinator re-read the output files).
- [VERIFIED] dembrandt's auto DESIGN.md is not usable as-is: it contains the nonsense radius "3.35544e+07" and the barely used surface colour #FFF8EF (coordinator grep of the file).
- [UNCONFIRMED] dembrandt silently downloaded about 276 MiB of Chromium into the shared Playwright cache on first run (subagent report).
- [UNCONFIRMED] The `@google/design.md` 0.4.0 linter passed a hand-written sample DESIGN.md for CARSI and also passed dembrandt's flawed one, but failed a planted broken token reference and warned on a 1:1 contrast pair (subagent report). So it checks structure and contrast, not whether the values are true to the brand [INFERENCE].
- [VERIFIED] `impeccable detect --json` audited the live site with no install and no API key and returned 115 findings (coordinator re-read the JSON array length). The subagent reports the largest groups as 48 interactive texts under 11px and 31 low-contrast texts [UNCONFIRMED breakdown].
- [UNCONFIRMED] taste-skill can review an existing page and has a `--keep palette,type` option to hold a brand, but it pulls photos from open archives (subagent read its README; not run, because running it would execute untrusted code).

## What this means for SFC v1
- [INFERENCE] All four licences (MIT, Apache-2.0) allow commercial use with notice-keeping; none blocks the plan (from the licence findings).
- [INFERENCE] Proposed pipeline: dembrandt for raw tokens → an agent curates them into a per-client DESIGN.md in the google-labs-code format → lint with `@google/design.md` pinned → `impeccable detect` before and after the redesign as an objective audit. A human or the client still confirms the brand persona and voice; none of these tools writes it.
- [INFERENCE] Use taste-skill only as a rules reference: its open-archive photos conflict with Synthex's real-images-only rule.
- [INFERENCE] Pin dembrandt's version and pre-install its browser in the scan worker, so a first run does not download a browser unannounced.
- Not checked: the licences of fonts a client site uses (Outfit, Plus Jakarta Sans), dembrandt's multi-page crawl, and impeccable's extract/document commands.

> CARSI tokens found by dembrandt: primary #146fc2, accent #b65f00, headings Outfit, body Plus Jakarta Sans (our own trial output, 22/10/2026).
