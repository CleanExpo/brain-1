---
title: Paid creative tools — verified developer access and operating boundaries
type: wiki
updated: 2026-10-20
status: verified-snapshot
verified_at: 2026-10-20T04:19:31.229062+00:00
source_policy: current official documentation plus authenticated read-only connector probes
---

# Paid creative tools — current developer access

This reference supersedes older account, connector-count and API-availability snapshots where they conflict. Recheck entitlement and model metadata before a production batch.

## Creative entitlement snapshot — 03:48 UTC

Snapshot: 2026-10-20 03:48 UTC. Product rows are authenticated connector responses, retained in the entitlement receipt below; official developer links in each following section define route and entitlement boundaries. No provider generation, credit spend, publishing, trial activation or purchase occurred in these probes. The Remotion render used local compute and existing installed dependencies.

| Product | Observed entitlement | Verified connector capability | Remaining proof |
|---|---|---|---|
| Artlist | AI Suite 40K; 33,775 of 40,000 credits; monthly reset; renewal reported 6 November 2026 | Account balance and all five model catalogs respond: image 243, video 337, voice 7, music 15, 3D 19. Current host exposes 26 tools. | No submitted generation; asset licence proof remains per project. |
| Higgsfield | Ultra; 4,945.91 credits; selected private owner workspace; unlimited-trial allowance false | Workspace/balance and full 129-model paginated catalog respond. Current host exposes 143 tools. Free counters include 1 motion-control attempt and 5 influencer sheets. | No submitted generation; website unlimited allowances must not be inferred for automation. |
| HeyGen | Pro subscription; 2,000 premium credits and 3,600 add-on credits; no wallet/usage-based account returned | Current-user and 39 private-avatar-look metadata respond; looks advertise Avatar V/IV/III eligibility. Current host exposes 102 tools. | Generation not submitted; engine eligibility is per look; subscription access does not prove funded API wallet. |
| Remotion | Local source/dependencies present; organisation licensing not established | Existing Remotion 4.0.481 renderer/bundler/CLI produced local 1 second H264 MP4, 320x180, 10 frames, 47,352 bytes; ffprobe independently confirmed. | This was the initial 03:48 route. The later permanent external branded-template proof below supersedes this runtime limitation; no organisation licence entitlement is inferred. |

HeyGen returns premium reset timestamp 2027-10-03T02:39:28Z and null add-on reset. Preserve that observed value; do not reinterpret it as monthly or invent a renewal schedule.

## Artlist developer routes

Official MCP endpoint: https://mcp.artlist.io/mcp . It authenticates the existing Artlist account and spends its existing AI credit pool. Current documentation supports image/video/audio workflows, voice cloning, style kits, model discovery, music/SFX search and status reads. MCP unlimited generation is not supported; catalogue music/SFX licensing/download remains an Artlist web workflow. Current tool schemas include 3D models even though the help article's capability summary does not yet mention 3D; treat live schema availability and model-specific constraints as authoritative for tool calls, without inferring a completed generation.

Primary source, updated 18 October 2026: https://help.artlist.io/hc/en-us/articles/38948588333469-Artlist-MCP-Connect-Claude-ChatGPT-and-VS-Code-to-Artlist

The separate Artlist Enterprise API targets music-catalog search/stream/download, with separately issued application credentials. Existing AI Suite access does not establish Enterprise API credentials or contract entitlement.

Developer docs: https://developer.artlist.io/welcome and https://developer.artlist.io/authentication .

## Higgsfield developer routes

Current official developer landing page uses https://api.higgsfield.ai with Key key-id:secret authentication; model-specific documentation and asynchronous request handling must be checked for each endpoint. This supersedes historical local guidance naming platform.higgsfield.ai as the only base. Existing authenticated hosted MCP access is proven independently of direct-API organisation credentials.

Developer sources: https://higgsfield.ai/higgsfield-api and https://docs.higgsfield.ai/docs .

Website unlimited allowances do not automatically transfer to MCP, CLI or other automation; current official credit documentation explicitly distinguishes these routes. Use returned free-generation counters only with matching model/tool constraints. A failed unlimited-trial flag is not permission to purchase or start a trial.

Credit source: https://higgsfield.ai/creator-hub/help-center/credits/how-credits-work .

Current official help explicitly covers commercial output rights and paid-plan watermark-free downloads. The live account is Ultra; the old local skill's Plus-tier factual unknown is historical. The existing local written-support G0 policy remains a separate policy-reconciliation item, not proof of missing current product rights. Preserve third-party rights, consent and provenance requirements.

Rights source: https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially . Terms: https://higgsfield.ai/terms-of-use-agreement and https://open.higgsfield.ai/terms-of-service .

## HeyGen developer routes

Current developer index distinguishes API-key authentication from OAuth MCP/CLI access. OAuth uses web subscription credits; API keys use a separately funded API account and are recommended by the vendor for production scale. Keep current subscription-funded MCP capability usable; no funded API wallet was verified and no new API purchase is authorised by this audit.

Official developer index: https://developers.heygen.com/llms.txt . API-key/auth guide: https://developers.heygen.com/docs/for-ai-agents.md . MCP reference: https://developers.heygen.com/mcp/overview.md . Current user metadata: https://developers.heygen.com/user-profile.md .

Use live avatar-look supported engine metadata, exact approved script/audio, current model constraints, and the connected tool schema. Avatar browsing and entitlement checks never authorise video creation. Supported surfaces include Avatar V/IV/III, cinematic avatars, VideoAgent, HeyGen Video 1 model clips, speech, translation, lipsync, templates and consent workflows; capability presence is not a successful execution receipt.

Model catalog: https://developers.heygen.com/models.md . Direct model docs: https://developers.heygen.com/docs/models/heygen-video.md .

## Remotion permanent framework route — verified 03:59 UTC

The existing PiDevOps Remotion source now has a verified permanent external worktree at
`/Volumes/Mini Mini 2T Storage/hot/worktrees/pdo-remotion-ready-20261020/remotion-studio`,
HEAD `fe444bda89748f26a9deaac1438dfbbea2df8fab`. Frozen installs from the unchanged existing
lockfiles established Remotion 4.0.459 and the local brand-config dependency. Brand-config
build/typecheck and Remotion typecheck passed; source/manifests/locks and the canonical
internal checkout were not changed.

The existing registered Explainer composition rendered the RestoreAssist brand: H264,
960x540, 30 fps, 30 frames, one second, 198,045 bytes. Independent ffprobe confirms these
values; SHA256 is `a49eac2bb5d91430ec8081eed17d485e7f7e3c736a7da712aeea172b40d3f630`.
The coordinator inspected frame 29 and observed the existing RestoreAssist branding and
legible technical title. This proves that sampled local branded route, not every template
or full programme. No TTS, remote provider calls or credit spend occurred.

Evidence root: `/Volumes/Mini Mini 2T Storage/hot/worktrees/pdo-remotion-ready-20261020/.claude/done/work/w_8a5cd0d4a441/`.
Read task-record.json, checks.json, ffprobe.json, ra-explainer-smoke.mp4 and
ra-explainer-frame29.png. The earlier 4.0.481 scratch smoke remains historical supporting
evidence; use the maintained external worktree for the verified existing framework route.
The old internal checkout still has no installed modules. Existing package warnings remain
in the receipt; no dependency upgrade was disguised as this repair.

Developer references: https://www.remotion.dev/docs/bundler and
https://www.remotion.dev/docs/renderer/render-media . Licensing reference:
https://www.remotion.dev/docs/license/pricing . Technical rendering does not establish the
applicable organisation licence, a complete TTS workflow, creative approval or permission
to publish.

## Claude Code and Cursor accounts — 04:14 UTC identities, 04:19 UTC inference

These later account observations do not refresh the 03:48 creative credit balances above.
All four Claude native identities were independently matched to the selector's expected
email at 04:06 UTC (`claude-accounts/all-four-native-identities.json`):

| Selector | Verified identity | Actual capacity evidence |
|---|---|---|
| phill (existing default) | phill.mcgurk@gmail.com | At 03:52 UTC, standalone execution hit a weekly limit; reset reported 25 October 2026, 7am Australia/Brisbane. Zero inference tokens; review not performed. |
| synthex | support@synthex.social | At 03:54 UTC, standalone execution hit a weekly limit; reset reported 23 October 2026, 1am Australia/Brisbane. Zero inference tokens; review not performed. |
| restoreassist | airestoreassist@gmail.com | At 04:07 UTC, actual subscription-funded inference returned exactly ACCOUNT_READY with exit 0. |
| unite | contact@unite-group.in | At 04:07 UTC, actual subscription-funded inference returned exactly ACCOUNT_READY with exit 0. |

The two successful probes disabled tools, hooks and MCP connections and did not persist
sessions. They establish current trivial inference, not full project configuration or
production throughput. No credential copying, account deletion or API-key fallback occurred.
A native login success or configured email alone is never inference proof. The identity
guard checks expected email after login and before ordinary launcher use. The earlier
`claude-accounts/identity-guard-live-checks.json` directly records a mismatched RestoreAssist
identity blocked with exit 77 and an unverified Unite identity blocked with exit 77;
`claude-accounts/all-four-native-identities.json` records the later corrected four-account
identity pass. These are different observations, not contradictory current identities.

Official Claude references accessed 2026-10-20: https://code.claude.com/docs/en/authentication
and https://code.claude.com/docs/en/settings . The supported multi-account route assigns
separate CLAUDE_CONFIG_DIR directories. Settings/history/plugins and per-account sign-in
state require attention: the settings guide also describes .claude.json as containing
session, MCP configuration and project trust state. Do not duplicate that file or secrets
as a substitute for native login, and verify each profile's required hooks/connectors
separately before project work.

At 04:14 UTC the coordinator verified two native Cursor desktop identities and plans
(`cursor-accounts/two-desktop-account-identities.json`): GitHub account
support@carsi.com.au, Pro+, showed both included pools 100% used and its on-demand cap
reached; phill.mcgurk@gmail.com, Team, showed Cursor-model usage 26% and other-model usage
0%, with reset UI 8 November 2026. At that 04:14 observation no inference had been submitted and no billing setting changed;
visible remaining capacity alone was not an executed request.

At 04:19 UTC a later native request in the isolated Phill desktop returned exactly
`CURSOR_READY`, visibly Completed, using This Mac and model UI Grok 4.7 High. No tool calls
were visible and no billing or quota limit changed
(`cursor-accounts/phill-native-inference-receipt.json`). This proves one native inference
request, not a full project, connector or CLI workflow. No GitHub-account inference is
claimed. The earlier quota percentages and 03:48 creative balances were not refreshed.

The two external desktop processes have separate user-data roots. Preserve their verified
physical mapping even though one historical folder name is misleading: GitHub uses
`/Volumes/Mini Mini 2T Storage/hot/cursor-accounts/phill/user-data`; Phill uses
`/Volumes/Mini Mini 2T Storage/hot/cursor-accounts/phill-intended/user-data`. Original default
user data is preserved. The installed selector validates only read-only cached email
metadata before opening a profile; cached checks are not live server authentication.

Desktop Cursor 3.25.9 and external CLI 2026.10.19-6bbf2c4 are installed. The CLI still uses
one constant credential namespace; CURSOR_CONFIG_DIR separates settings but does not give
two independent CLI logins. Do not copy the desktop profile recipe into a CLI account
wrapper or infer CLI authentication from a desktop sign-in.

Official Cursor references accessed 2026-10-20:
https://cursor.com/docs/cli/reference/authentication and
https://cursor.com/docs/cli/reference/configuration . Vendor support describes separate
desktop --user-data-dir instances at https://forum.cursor.com/t/switch-cursor-accounts/164829/8 .
Read cursor-accounts/desktop-install-receipt.json, post-cutover-verification.json,
candidate-inspection.json and selector-installation-receipt.json for current proof and
limits. No logout/revocation was required to establish the two desktop identities.

## Other existing connectors

The accompanying entitlement receipt lists the currently callable connected products and tool counts observed at the snapshot timestamp. Figma, Canva, Semrush, Firecrawl, Exa, Plaud, Railway, Supabase, Vercel, Google, GitHub, Slack, Coursera and HuggingFace are present, but tool presence alone does not establish a paid plan or the full account entitlement. Root audit connector probes remain the authority for individual service readiness. No billing transactions, credentials or unrelated private content were inspected to infer subscriptions.

## Evidence attachments

- entitlements-and-model-catalogs.json: sanitised balances, model inventories and connected-product counts.
- live-tool-schema-snapshot.json: selected current native declarations for balance/discovery/generation interfaces; no generation invoked.
- remotion-smoke-receipt.json: initial scratch render and independent ffprobe details; permanent branded-route evidence is linked above.
- remotion-smoke.mp4, remotion-smoke-entry.js, remotion-smoke.cjs: reproducible isolated local render.

Evidence root: `/Volumes/Mini Mini 2T Storage/hot/scratch/codex-operational-audit-20261020/paid-tools/`. The first four receipt filenames above are relative to that root. Account receipts named in the “Claude Code and Cursor accounts — 04:14 UTC identities, 04:19 UTC inference” section are relative to the parent operational-audit directory. No raw Sources material was edited or moved; no paid generation or public publication was requested.

Related production playbook: [[artlist-mastery]].


## Native connector and full render follow-up — 2026-10-20 05:48 UTC

This later operational observation updates connection and render readiness only. It does
not refresh every balance, establish commercial licensing, or authorise generation.

Higgsfield, Artlist and HeyGen native OAuth each report Connected in all four separately
authenticated Claude profiles: phill, synthex, restoreassist and unite. Actual native
RestoreAssist model-to-tool reads independently returned Higgsfield balance, Artlist
balance and HeyGen current-user metadata. These prove those account reads, not completed
media generation or inference capacity on the two quota-limited Claude accounts.
Receipts relative to the operational audit root:
`claude-accounts/shared-baseline/higgsfield-native-e2e-receipt.json`,
`claude-accounts/artlist-native/native-e2e-receipt.json` and
`claude-accounts/heygen-native/native-e2e-receipt.json`.

Current official HeyGen connection landing page, fetched successfully on 20 October 2026:
https://www.heygen.com/model-context-protocol . It documents the native endpoint
`https://mcp.heygen.com/mcp/v1/` and Claude Code, Codex and Cursor routes. Some older
HeyGen developer-index URLs above did not fetch successfully in this audit; this does
not prove their permanent removal. Use the current landing page and live schemas first.

RestoreAssist Linear and Composio native read-only workflows passed: Linear returned the
Unite-Group workspace and current user; Composio list-only calls returned active account
connections across nine toolkits. Semrush native OAuth reports Connected, but no report
was executed because report-unit expenditure was outside this health probe. Other Claude
profiles are not thereby proven authenticated to these three servers. See
`claude-accounts/shared-baseline/remaining-mcp-read-verification-receipt.json`.

The permanent external Remotion 4.0.459 project now has its supported Google Chrome for
Testing 149.0.7790.0 mac-arm64 dependency in its external node_modules/.remotion cache.
The vendor-supported CLI route is documented at https://www.remotion.dev/docs/cli/browser .
A copied existing branded Explainer project completed the normal programmatic render and
postrender validation with existing synthetic audio: 1920x1080 H264, 45 frames, video
1.500 seconds, AAC audio 1.557 seconds, 57 ms difference within the 100 ms gate. The
260,516-byte output SHA256 is
`9f82f37112c642c6a3cf1632655854cc100d104adcb9d7fc6faea41df4427875`.
No skipValidate flag, TTS/provider call, source/configuration/version/lockfile change or
commercial entitlement claim was involved. This proves the technical existing-audio
pipeline; full narration, organisation licensing and business creative approval remain
separate requirements. Read
`paid-tools/remotion-readiness-followup/full-programmatic-success-receipt.json`.


## Safe native MCP health probes — ToolSearch correction

A later Unite native Linear call returned the correct workspace, but the model's reply
failed with prompt-too-long. The constrained audit command used `--tools ''`, which
removed builtin ToolSearch; 494 late MCP definitions then became exposed. This identifies
a defect in that audit invocation, not an established defect in ordinary profile startup.
A fresh corrected native session retained ToolSearch and completed both real tool discovery
and the Linear read, then returned Unite-Group successfully. All configured servers remained
enabled; no permanent profile setting was changed.

For narrowly bounded native MCP health probes, retain builtin tool discovery and explicitly
allow the selected read tool. The verified invocation pattern is:

```sh
ENABLE_TOOL_SEARCH=true claude-account unite run \
  -p 'Discover and call only the read-only Linear get_workspace tool; report its workspace name.' \
  --tools ToolSearch \
  --allowedTools 'ToolSearch,mcp__linear-server__get_workspace' \
  --max-turns 5 --output-format json
```

Do not combine a many-server MCP probe with `--tools ''`: disabling all builtins also
removes ToolSearch. Tools without side effects must still be chosen explicitly; discovery
alone does not authorise business writes. Current vendor reference:
https://code.claude.com/docs/en/mcp#configure-tool-search . Original failed and corrected
sessions, actual unique tool-use/result checks and installed-source diagnosis are retained
in `claude-accounts/shared-baseline/unite-context-diagnosis/receipt.json` and
`claude-accounts/shared-baseline/unite-native-workspace-fixed-verification.json` under the
operational audit root. This does not extend weekly quota or prove every tool workflow.
