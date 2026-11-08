---
type: knowledge
title: Mobile-operation spine — unite-mac-mini verified state and the vault-divergence blocker (28/07/2026)
created: 2026-07-28
updated: 2026-07-28
tags: [hermes-agent, mobile-operation, tailscale, mac-mini, second-brain]
---

# Mobile-operation spine — verified state, 28 July 2026

Founder decision (2026-07-28): the always-on host for fully-mobile operation is the
**Mac Mini on Tailscale**, not a VPS. This page records what was verified on it that day
and the one blocker found. Design reference is the pair of migrated transcripts
[[hermes-use-cases-alex-finn-2026-07-24]] and [[hermes-use-cases-ai-abs-2026-07-24]];
governance envelope is
[[hermes-source-intake-operating-opportunities-for-unite-group-24-07-2026]].

## Verified present (checked live over Tailscale, 2026-07-28)

| Component | Evidence |
|---|---|
| Always-on host | `unite-mac-mini` / `Phills-Mac-mini.local`, tailnet `100.107.147.59`, **active**, `up 3 days, 20 hrs` |
| Remote access | SSH key auth as `phill-mac` via `~/.ssh/config` alias `mini-ts` / `unite-mac-mini`, `IdentityFile ~/.ssh/nexus_ed25519` |
| Agent runtime | Hermes at `/Users/phill-mac/.hermes`; `ai.hermes.gateway` LaunchAgent loaded and running; second profile gateway `ai.hermes.gateway-empire` also registered |
| Inbound mobile channel | `~/.hermes/channel_directory.json` registers a **Telegram DM** (Phill McGurk), `updated_at 2026-07-28T10:31` |
| Vault on host | `/Users/phill-mac/2nd Brain`, git remote `CleanExpo/brain-1` |
| Background work | `com.hermes.empire.cron-tick`, `ai.nightshift.work`, `ai.nightshift.checks`, `com.unite-group.mesh-heartbeat`, `com.unite-group.overnight-mesh-supervisor` |

This is already the shape the transcripts describe: phone as thin client, always-on host
holding the vault, Telegram as the inbound channel. The spine is not missing — it exists.

## Browser automation on the Mini (installed 2026-07-28)

Playwright `1.62.0` installed globally (`npm install -g playwright`, CLI at
`~/.local/bin/playwright`, library at `~/.local/lib/node_modules`). Chromium `1234`
downloaded to match. Google Chrome `150.0.7871.187` was already installed at
`/Applications`, so Playwright's `channel: 'chrome'` drives the real browser.

Verified by launching both headless and rendering a page — bundled Chromium reported
`151.0.7922.34`, Chrome channel reported `150.0.7871.187`, both rendered. The re-runnable
probe lives at `~/.hermes/tools/playwright-probe/probe.js` on the Mini.

**Path gotcha, recorded because it produced a wrong finding once.** On macOS Playwright
caches browsers in `~/Library/Caches/ms-playwright`, **not** `~/.cache/ms-playwright`
(the Linux path). Checking the Linux path on a Mac returns empty and reads as "no browsers
installed" when several are. Chromium builds 1223 and 1228 were already present before this
install; only the driver package was genuinely missing.

Ad-hoc `require('playwright')` needs `NODE_PATH=$(npm root -g)`; the `playwright` CLI itself
needs nothing, and `~/.local/bin` is already on the Hermes gateway's PATH.

Still absent and not remotely installable: macOS computer use, which needs Screen Recording
and Accessibility granted interactively at the Mini's own screen.

## Max-plan roster change — the Mini gets stranded on 2026-07-31

Founder statement, 2026-07-28. Three Max plans are being kept: `phill.mcgurk@gmail.com`,
`support@synthex.social`, `connect@unite-group.in`. `airestoreassist@gmail.com` is being
**cancelled on 2026-07-31**.

That is the account the Mac Mini's Claude Code CLI is signed in as. The Mini is the always-on
host for mobile operation, so when the plan ends the mobile path through it stops, and the
Chrome pin set to its matching `Profile 5` becomes wrong at the same moment.

**Recommended move before 31 July:** re-sign the Mini to `phill.mcgurk@gmail.com`. On the Mini
that is `Profile 1`, the only keeper account there that already has the Claude extension
installed — `support@synthex.social` sits in `Profile 4` with no extension, and the
`unite-group.in` profile has no Google account recorded. Repin Chrome to `Profile 1` at the
same time.

Two discrepancies to resolve with Phill rather than guess: this MacBook is signed in as
`spprtcarsi@gmail.com` ("Max CARSI"), which appears in neither list; and he wrote
`connect@unite-group.in` while Chrome records `contact@unite-group.in`.

## Chrome-extension / Claude-account misalignment (root cause, 2026-07-28)

Symptom reported by the founder: "if Chrome is not on the same plan as Claude, it is not
picking up." Cause confirmed. The Claude-in-Chrome extension registers under the account
held by the **Chrome profile's claude.ai session**, and a CLI session only sees extensions
registered to *its* account (`~/.claude.json → oauthAccount.emailAddress`). With several Max
plans and several Chrome profiles these drift apart.

Measured on the Mini: CLI account `airestoreassist@gmail.com`, but
`~/.claude/chrome-align.json` pinned `Profile 1`, whose Google account is
`phill.mcgurk@gmail.com`. The profile that matches the CLI is `Profile 5` — and it already
has the Claude extension (`fcoeoabg…`) installed. Pin corrected to `Profile 5`; the previous
value is backed up beside it.

The MacBook had no pin file at all, yet `list_connected_browsers` returned one local macOS
browser, so it was aligned by luck rather than by contract. Pinned to `Profile 2`
(`spprtcarsi@gmail.com`, matching its CLI) so it cannot drift.

**The structural issue, and why a single pin is not enough.** The pin is one constant per
machine, but the active Claude account is a variable — the founder switches between Max
plans. One Chrome profile cannot serve two Max accounts, because the extension binds to that
profile's claude.ai session. Multi-plan operation therefore needs **one Chrome profile per Max
account**, with the pin selected *by* the currently signed-in CLI account rather than fixed.
That is the piece to build into Mission Control, on top of the account detection added to
`apps/empire/src/lib/mission-control/provider-usage.ts` on 2026-07-28.

**Caveat on the evidence.** Chrome's `user_name` field is the profile's *Google* account. The
claude.ai session is separate, so a profile signed into Google as X may hold a claude.ai
session for Y. Profile mapping is a strong signal, not proof; proving it requires opening
claude.ai inside the pinned profile, which is an operator action — agents must not handle
sign-in.

### Built into Mission Control (2026-07-28)

`apps/empire/src/lib/mission-control/chrome-alignment.ts` resolves the Chrome profile *from*
the active Claude account, so switching Max plans moves the recommendation instead of
breaking the binding. Surfaced on `/api/command-center/provider-usage` as `chromeAlignment`
and rendered as a row in the provider cockpit.

Resolution order:

1. **Operator-asserted map** — `accounts` in `~/.claude/chrome-align.json`, e.g.
   `{"profileDir": "Profile 5", "accounts": {"airestoreassist@gmail.com": "Profile 5"}}`.
   Reported as `confidence: "asserted"`.
2. **Google-account match** on the profile. Reported as `confidence: "inferred"` and labelled
   in the UI as *not* the claude.ai session.

A profile without the Claude extension (`fcoeoabgfenejglbffodgkkbkcdhcgfn`) is never
recommended — matching is on the store id, not the manifest name, because other extensions
carry "Claude" in their titles and would false-positive (MaxAI does, in Mini `Profile 1`).

Statuses: `aligned`, `misaligned`, `unpinned`, `unresolved`, `signed_out`. Replaying the
Mini's pre-fix inputs through the resolver returns `misaligned` with the correct explanation,
so the detector reproduces the fault that caused the reported symptom.

**The `accounts` map is deliberately left empty.** Writing it would report `asserted`
confidence for a mapping only ever inferred from Google accounts. It is Phill's to fill in
once he has confirmed each profile's claude.ai session.

## The blocker: the vault does not sync between machines

`com.unite.estate-sync` runs every 900s but its `REPO` is `$HOME/.claude` — the **skills
library**, not the vault. Nothing propagates the Obsidian vault between the MacBook and
the Mini.

Measured divergence on 2026-07-28:

- MacBook vault `HEAD` = `d29fb0f`, **3 ahead / 11 behind** `origin/main` (`2c0f150`).
- Mini vault `HEAD` = `617741e`, a local merge commit that **does not exist** on the MacBook
  (`git cat-file -t 617741e` → `fatal: Not a valid object name`).
- Mini working tree carries 81 uncommitted paths.

**Consequence.** Anything Phill asks Hermes from his phone is answered against the Mini's
copy of the vault. Work done on the MacBook — including the 2026-07-24 Hermes transcripts
migrated into `Wiki/sources/` on 2026-07-28 — is invisible to it. Mobile operation is only
as good as the vault the host can read, so this must be reconciled before the phone becomes
the primary control surface.

## Recommended next action

Reconcile through `origin/main` rather than machine-to-machine: land the MacBook's
outstanding vault work, bring both machines onto a common commit, then add a vault-sync
routine modelled on `estate-sync` (fetch, rebase, fail closed on tracked deletions).
Reconciliation touches a large uncommitted working tree on both machines and is not a
routine agent action — it needs founder direction on what to keep.

Do **not** solve this by giving the phone direct vault access. The transcripts' own pattern,
and the estate's ratified governance, both keep the phone as a thin client: intent in,
artifacts out, drafts rather than autonomous sends, and Unite CRM/Mission Control as the
operational interface rather than a second command centre.
