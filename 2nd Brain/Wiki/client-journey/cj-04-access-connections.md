---
title: "CJ-04 — Access and connections"
type: framework
stage: "04"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-04 — Access and connections

This stage gets Unite Group the permissions it needs on the client's own accounts (Google Search Console, GA4, Google Business Profile, website CMS, domain/DNS, YouTube, Meta/Instagram, LinkedIn, Google Drive/Dropbox) without anyone chasing by email. Nexus collects the grants; Synthex consumes them to do the work. "Done" for the client means: one link (or one phone call), a few taps per platform signing in with their own login, no passwords shared, and a checklist that turns green. "Done" for us means every required connection for the purchased service is either granted and tested with a real read, or explicitly marked "not applicable" or "client declined", with nothing silently missing. The client keeps ownership of every account; we hold the least access that does the job, and they can revoke it.

## What it looks like

1. **A checklist sized to the service.** After sign-up (CJ-03) the phone shows "Connect your accounts" with only what this service needs. Website redesign: domain/DNS, CMS, Search Console, GA4, Drive/Dropbox for photos. SEO: Search Console, GA4, Google Business Profile. Social: Meta/Instagram, LinkedIn. YouTube: the channel. Each row says why in one line ("so we can see which pages Google already ranks").
2. **"I don't know what I have" is a valid answer.** Nexus pre-detects from CJ-03/Stage B: the site's CMS (generator tag, Shopify/Webflow/Wix fingerprints), the DNS host and registrar (NS records, WHOIS/RDAP), whether GA4/GTM tags are present, the GBP listing. Rows show "We think you use Shopify and your domain is with GoDaddy. Right?"
3. **One tap per platform, two kinds of grant.**
   - **OAuth "Connect" (we get an API token):** client signs in with Google/Meta/LinkedIn/Dropbox, sees the platform's own consent screen, approves. Used where Synthex needs to read data or act via API.
   - **"Add us as a user" (we get a seat on their account):** for platforms where the client should add the Unite Group agency identity as a user/partner (GA4 user, Search Console user, GBP manager, Meta Business partner, Shopify collaborator, WordPress user). A Leadsie-style guided page walks them through it, or we do it via API where the platform allows it.
4. **Live status.** Each row turns green only after Nexus makes a test read (e.g. lists the Search Console property, reads one GA4 report row). "Granted but failing" is shown as amber with the reason, never green.
5. **Gentle automatic nudges.** Missing rows trigger reminders by SMS/email/voice on a schedule, with a direct deep link to just that row. After two nudges the operator queue gets one item, not the client a third email.
6. **Hard cases offered as a call.** DNS changes and registrar access get "Book a 5-minute call" or "Let our voice assistant walk you through it" rather than a form.
7. **Summary and revoke.** The client sees what we hold, at what level, and a "Remove our access" link per platform.

## How to build it

**Two layers, kept separate**
- **Nexus "Access Vault"** (collects, owns custody): per client, per platform: `connection` (platform, account/property id, grant type `oauth|user_seat|api_key|app_password`, scopes or role, granted_by contact, granted_at, last_verified_at, status `pending|granted|failing|revoked|declined|n/a`). OAuth refresh tokens are encrypted at rest (Supabase Vault or KMS), never logged, never shown to models.
- **Synthex** reads through a narrow broker API (`getClientCredential(clientId, platform, purpose)`) that returns a short-lived access token, logs the purpose, and refuses if the service contract does not include that platform.

**Per-platform method (as researched)**
- **GA4:** OAuth (`analytics.readonly`) for reporting; for a user seat, the Admin API supports creating access bindings ("a binding of a user to a set of roles") on an account or property, so if the client grants us admin via OAuth we can add the agency service user ourselves.
- **Search Console:** the API exposes Search Analytics, Sitemaps, Sites and URL Inspection only; there is no method to add users to a property. So: OAuth (`webmasters.readonly` or full) for data, and user-seat access must be added by the client in the UI (guided screen) or obtained by verifying the domain ourselves once we have DNS access.
- **Google Business Profile:** API access is gated: the project needs Google approval via a "Basic API Access" application; the applicant must manage a profile verified and active 60+ days; quota shows 0 QPM until approved (300 QPM once approved). Until approved, use the "add manager" user-seat route.
- **YouTube:** OAuth (`youtube.readonly` for analytics, `youtube.upload`/`youtube` for publishing). Channel manager permissions are added by the client in YouTube Studio.
- **Meta/Instagram:** client adds Unite Group's Business Portfolio as a partner on Page/Instagram/ad assets (partner access request), plus OAuth via our Meta app for publishing; Meta app review applies to publishing permissions.
- **LinkedIn:** page admin role added by the client; organisation posting APIs need LinkedIn Marketing/Community Management API approval.
- **WordPress:** application passwords (WP 5.6+) via the `authorize-application.php` flow so the client approves in their own wp-admin and we receive a revocable credential; or a dedicated Editor user. Never their admin password.
- **Shopify:** collaborator access request (client approves a request code) for staff-level work; a custom/public app via OAuth for API work.
- **Webflow / Wix:** OAuth apps for API access; workspace/site collaborator invite for design work.
- **Domain/DNS:** the riskiest. Prefer "delegated" changes: we send the exact DNS records and the client (or the voice agent guiding them) adds them; or the client adds us as a delegate/account user where the registrar supports it (e.g. GoDaddy delegate access, Cloudflare member). Never take registrar ownership or auth codes.
- **Google Drive / Dropbox (assets):** prefer the narrow Google Drive `drive.file` scope with a Google Picker, so the client picks the exact folder of real photos; full `drive.readonly` is a restricted scope (see below). Dropbox: scoped app with a single app folder or file-request link.

**Google verification cost of scope choice (decides the design)**
- Sensitive scopes need Google verification before any Google account can grant them (typically 3-5 business days, demo video, verified domain, privacy policy).
- Restricted scopes (e.g. full Drive read) need a security assessment by a Google-empanelled assessor at least every 12 months (CASA). Design to avoid restricted scopes: `drive.file` + Picker, `webmasters.readonly`, `analytics.readonly`, `youtube.readonly`.

**Build vs buy for token custody**
- Composio (MIT SDK, hosted auth with "Connect Links", stores and refreshes tokens; already wired into this workstation as an MCP) is the fastest route for agent-side tool calls; but its default managed OAuth apps show Composio's branding and put a third party in the custody chain. Use our own OAuth client IDs ("custom auth config") for client-facing consent.
- Nango (ELv2) or Pipedream Connect for an embedded "connect your accounts" UI with refresh handled. Self-hosting Nango internally is allowed under ELv2; offering it to third parties as a hosted service is not.
- Or build it ourselves on Supabase: the platforms we need are about ten; refresh logic is standard OAuth. The win from a platform is mostly maintained per-provider quirks.

**Events**
- In: `client.signup_completed` with service list.
- Out: `access.requested`, `access.granted`, `access.verified`, `access.failing`, `access.revoked`, `access.complete` (all required rows green or n/a) which unblocks Synthex job intake.
- A nightly job re-verifies every connection with a cheap read and raises `access.failing` (expired refresh token, user removed us, password changed).

**Failure states**
- Client signs into the wrong Google account (common): test read finds no matching property; show "We can see 0 properties for that login; try the account that owns acmecarpet.com.au".
- Refresh token revoked or expired (Google testing-mode apps expire refresh tokens after 7 days): amber row, re-consent link.
- GBP API not yet approved for our project: show the user-seat route, do not fake a connection.
- Client lacks admin on their own account (agency or web developer owns it): generate a forwardable "please grant Unite Group access" message for whoever owns it.

**AI roles:** a detection model reads the site/DNS fingerprints and pre-selects platforms; an assistant answers "where do I find this?" with the exact screens for that platform; no model ever sees tokens or is allowed to change permission levels.

## Who already does it

- **Leadsie** — one link for clients to grant access to Meta, Google (Ads, Analytics, Search Console, Tag Manager, Merchant Center, Business Profile) and more; client signs into their own accounts, no Leadsie account or passwords needed; access remains if the agency cancels. Idea to copy: platform-native grants, not stored passwords, and a reusable per-client link — https://www.leadsie.com/ [VERIFIED]
- **AgencyAccess** — branded single link, dashboard of connected vs missing accounts, "40+ platforms", grants via official platform APIs. Idea to copy: the missing-accounts dashboard as the chase engine — https://www.agencyaccess.co/ [VERIFIED]
- **Content Snare + Leadsie** — Content Snare adds a "Provide account access" field that embeds a Leadsie link, with the client ticking to confirm; shows access collection living inside the broader onboarding checklist — https://contentsnare.com/help/knowledge-base/leadsie/ [VERIFIED]
- **Composio** — per-user connected accounts, hosted Connect Link sign-in so credentials never pass through the app or the model, automatic token refresh; custom auth configs for your own OAuth app — https://docs.composio.dev/docs/authentication [VERIFIED]
- **Nango** — embedded auth handling OAuth, API keys, token refresh, scopes and credential storage for 1,000+ APIs — https://nango.dev/docs/getting-started/intro-to-nango [VERIFIED]
- **Pipedream Connect** — managed auth for end users via Client SDK or Connect Link, with your own or Pipedream's OAuth clients; credentials encrypted at rest — https://pipedream.com/docs/connect [VERIFIED]
- **Paragon** — embedded integration platform with a Connect Portal and pre-built connectors; handles auth and provider changes — https://www.useparagon.com/ [VERIFIED]
- **Merge** — unified API across accounting, CRM, file storage and more; mainly relevant here for its file-storage category (Drive/Dropbox) — https://www.merge.dev/ [VERIFIED]
- **Google Analytics Admin API (access bindings)** — official way to grant a user roles on a GA4 account or property by API — https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1alpha/accounts.accessBindings [VERIFIED]
- **Search Console API** — sites, sitemaps, search analytics and URL inspection only; no user-permission API, so user-seat access must be granted by the client — https://developers.google.com/webmaster-tools/v1/api_reference_index [VERIFIED]
- **Google Business Profile API prerequisites** — Basic API Access application; profile verified and active 60+ days; 0 QPM until approved — https://developers.google.com/my-business/content/prereqs [VERIFIED]
- **Meta Business partner access** — client gives a partner business access to Pages, ad accounts and Instagram from Business Settings (page body not readable in this run) — https://www.facebook.com/business/help/1717412048538897 [UNCONFIRMED]
- **WordPress application passwords** — revocable per-app passwords with an authorize-application flow (page rate-limited in this run) — https://make.wordpress.org/core/2020/11/05/application-passwords-integration-guide/ [UNCONFIRMED]
- **Shopify collaborator accounts** — request-code based collaborator access for partners (page rate-limited in this run) — https://help.shopify.com/en/manual/your-account/users/collaborators [UNCONFIRMED]

## Open-source candidates

- **ComposioHQ/composio** — SDK for connected accounts, auth configs and 1,000+ toolkits; the SDK is MIT but token custody runs on Composio's hosted service, so it is not self-hostable custody — MIT, 30,673 stars, last push 2026-10-21 — https://github.com/ComposioHQ/composio [VERIFIED]
- **NangoHQ/nango** — OAuth/token-refresh broker with connect UI; RISK: Elastic License 2.0 (source-available): may not be offered to third parties as a hosted or managed service; internal use is fine — ELv2 (GitHub reports NOASSERTION), 12,925 stars, last push 2026-10-21 — https://github.com/NangoHQ/nango [VERIFIED]
- **activepieces/activepieces** — workflow automation with ~400 MCP servers/pieces for AI agents; core MIT, "packages/ee" under a separate commercial licence — MIT core + EE (GitHub reports NOASSERTION), 25,158 stars, last push 2026-10-21 — https://github.com/activepieces/activepieces [VERIFIED]
- **n8n-io/n8n** — fair-code automation with 400+ integrations and credential store; RISK: Sustainable Use Licence (not open source), plus ".ee" files under an enterprise licence; check before using it to run client work commercially — Sustainable Use (GitHub reports NOASSERTION), 208,242 stars, last push 2026-10-21 — https://github.com/n8n-io/n8n [VERIFIED]
- **airbytehq/airbyte** — data connectors (GA4, Search Console, Facebook Pages, etc.) for pulling reporting data once access exists; RISK: platform is ELv2 — ELv2 (GitHub reports NOASSERTION), 22,251 stars, last push 2026-10-21 — https://github.com/airbytehq/airbyte [VERIFIED]
- **airbytehq/airbyte-python-cdk** — MIT connector development kit if we only want connector code, not the ELv2 platform — MIT, 27 stars, last push 2026-10-21 — https://github.com/airbytehq/airbyte-python-cdk [VERIFIED]
- **pipedreamhq/pipedream** — open component registry ("Connect APIs, remarkably fast") behind Pipedream Connect; repo licence is mixed (GitHub reports NOASSERTION), check per-component before reuse — NOASSERTION, 11,758 stars, last push 2026-10-21 — https://github.com/pipedreamhq/pipedream [VERIFIED]

## Community signals

- Searches for Reddit threads on agency access onboarding returned only vendor pages; Leadsie's own content claims 13% of first-time GA access requests fail on the first attempt (vendor figure, unverified), which supports the "verify with a real read" design — https://www.leadsie.com/blog/request-access-google-analytics [UNCONFIRMED]
- Developers report widely varying CASA assessment costs for restricted Google scopes (Google-quoted assessor fees vs much higher third-party figures); the consistent message is "avoid restricted scopes if you can" — https://www.nylas.com/blog/google-oauth-app-verification/ [UNCONFIRMED]
- A practitioner write-up warns that routing through a third-party integration layer does not move OAuth verification responsibility off your organisation, and that shared OAuth apps risk one suspension cutting off every customer — https://openwearables.io/blog/google-casa-oauth-verification-health-apps [UNCONFIRMED]
- A developer anecdote on a tier-2 CASA review for Drive restricted scopes reports not being charged, conflicting with published fee ranges; treat costs as unknown until quoted — https://jamescui.substack.com/p/crack-googles-casa-review [UNCONFIRMED]

## What we have
- S OAuth for LinkedIn, Meta, Pinterest, Reddit, Threads, TikTok, X and YouTube, with tokens encrypted (AES-256-GCM). [UNCONFIRMED]
- S Search Console client plus token-refresh crons; S tokenised credential-intake links (`app/api/credential-intake`). [UNCONFIRMED]
- U social OAuth with encrypted `social_channels`; U GSC/GA4 libraries exist but nothing calls them. [UNCONFIRMED]
- Absent: GA4 Data API in Synthex, and any CMS connection (WordPress, Webflow, Shopify) in either repo. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Add a one-link access request covering GSC, GA4, GBP, CMS and DNS. Fill the GA4 Data API and CMS connection gaps. Decide which repo owns tokens (today both store them). [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

The client says "Help me connect my Google stuff." The voice agent (OpenAI Realtime API, ElevenLabs Agents, or Vapi/Retell on a phone number; LiveKit Agents if self-built) cannot do OAuth by voice, so it texts a deep link to exactly one checklist row and stays on the call: "Tap the link, sign in with the Google account that owns acmecarpet.com.au, then tap Allow. I'll wait." It watches the `access.granted` and `access.verified` events and confirms live: "Got it, I can see your Search Console data." For user-seat platforms it narrates the exact screens ("Open Search Console, Settings, Users and permissions, Add user, paste the address I just texted you, choose Full"). For DNS it reads records one at a time and verifies by querying DNS itself before moving on. It never asks for, or accepts, a password or a 2FA code spoken aloud; if the client starts to read one out, it stops them.

## Human checkpoint

- **Client (always):** every grant is the client's own action on the platform's consent screen or user-management page. Authority and identity: cannot and should not be automated; it is what makes the access lawful and revocable.
- **Founder:** chooses which OAuth scopes and platforms we request (drives Google verification, CASA cost, and Meta/LinkedIn app reviews), and approves any paid custody platform (Composio/Nango/Pipedream/Paragon plans). Spend and legal: founder-gated.
- **Operator:** handles stuck rows after automatic nudges, wrong-account confusion, and third-party owners (a previous web developer holds the domain). Could be partly automated later with forwardable request messages, but disputes over account ownership stay human.
- **DNS and registrar changes:** a human (client, or operator on a call with the client) applies them. A wrong DNS change takes the client's site and email offline; do not automate writes to DNS until there is a tested rollback and a pre-change snapshot.
- **Publishing permissions (YouTube upload, Meta/LinkedIn posting, CMS publish):** granting the permission is fine to automate; using it to publish in the client's name stays behind the later approval stage, not this one.

## Sources

1. https://www.leadsie.com/
2. https://www.agencyaccess.co/
3. https://contentsnare.com/help/knowledge-base/leadsie/
4. https://docs.composio.dev/docs/authentication
5. https://nango.dev/docs/getting-started/intro-to-nango
6. https://pipedream.com/docs/connect
7. https://www.useparagon.com/
8. https://www.merge.dev/
9. https://developers.google.com/analytics/devguides/config/admin/v1/rest/v1alpha/accounts.accessBindings
10. https://developers.google.com/webmaster-tools/v1/api_reference_index
11. https://developers.google.com/my-business/content/prereqs
12. https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
13. https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification
14. https://www.facebook.com/business/help/1717412048538897
15. https://make.wordpress.org/core/2020/11/05/application-passwords-integration-guide/
16. https://help.shopify.com/en/manual/your-account/users/collaborators
17. https://github.com/ComposioHQ/composio
18. https://github.com/NangoHQ/nango
19. https://github.com/activepieces/activepieces
20. https://github.com/n8n-io/n8n
21. https://github.com/airbytehq/airbyte
22. https://github.com/airbytehq/airbyte-python-cdk
23. https://github.com/pipedreamhq/pipedream
24. https://www.leadsie.com/blog/request-access-google-analytics
25. https://www.nylas.com/blog/google-oauth-app-verification/
26. https://openwearables.io/blog/google-casa-oauth-verification-health-apps
27. https://jamescui.substack.com/p/crack-googles-casa-review
