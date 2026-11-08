---
title: RestoreAssist stack — latest docs check, 21/10/2026 (index)
type: source
status: working-interpretation
project: restoreassist
retrieved: 2026-10-21
created: 2026-10-21
---

# RestoreAssist stack — latest docs check (21/10/2026)

Four research notes, each from primary sources (official docs, release notes, advisories), with an evidence class on every claim (READ_PRIMARY / SNIPPET_ONLY / UNVERIFIED). These are working interpretations, not accepted knowledge. Repo checked read-only at the RA-8043 fix branches (based on main e29e57c1).

- [[framework]]: Next.js, React, TypeScript, Tailwind, ESLint, Node
- [[data-auth]]: Prisma, next-auth/Auth.js, Supabase, pg, zod, and tenant isolation
- [[payments-mobile]]: Stripe Connect Express, Stripe SDKs, Capacitor plus Apple, Xero
- [[ai-tooling]]: Anthropic/OpenAI/AI SDKs, model retirements, Claude Code, Codex, Vitest, Playwright

## Actions found (priority order)

1. **Security, now:** Node 22.22.3 in production misses two Node security releases (5 High, including a TLS auth bypass). Bump .nvmrc and the Dockerfile to 22.23.3. (framework)
2. **Broken calls, now:** two retired model IDs are still in live code: `gpt-4-turbo-preview` (lib/ai-provider.ts:378, shut down 26/03/2026) and `gemini-3.1-flash-image-preview` (lib/margot-image-gen.ts:17, shut down 25/06/2026). Four other Gemini IDs are not on Google's models page. (ai-tooling)
3. **Founder decision:** under Stripe Connect Express the platform (RestoreAssist), not the firm, carries dispute and negative-balance losses. That contradicts the FD-22 rationale. Express account types are also marked deprecated in favour of controller properties. No Connect code exists yet, so it can change freely. (payments-mobile)
4. **Defence in depth:** Postgres RLS policies exist in 22 migrations, but the app connects as the table owner with no FORCE ROW LEVEL SECURITY, so RLS does not back up app-level tenancy today (comment-sourced; live role unchecked). The best-sourced pattern is a non-owner role, FORCE RLS, per-request `set_config` and an audited bypass client. (data-auth)
5. **This sprint:** pin next-auth `^4.24.15` (lockfile already has it), Prisma 7.10.1 across client, CLI and adapter (never `prisma@latest`, which is an 8.0 RC), and `@ai-sdk/react` 3.0.315 to remove a duplicate AI SDK 7 copy.
6. **Planned upgrades:** Stripe node 23 + API `2026-09-30.endive` (remove `payment_method_types` in 5 places first); Xero `accounting.transactions` scope replaced by 13/09/2027 (reconnect flow); move the phone app off Capacitor `server.url` (Capacitor says "not intended for production"; Apple 4.2 risk); ESLint 10 (v9 end of life 06/08/2026); drop Node 20 from `engines` (end of life 30/04/2026), which unblocks openai 7, AI SDK 7 and Vitest 5.
7. **No action:** Next.js 16.4.2 and React 19.3.1 are the latest and patched; Tailwind, supabase-js, pg, Capacitor 8.5.3, Codex 0.163.0 and Playwright 1.64.1 are current.

## Limits
Deployed versions, the production DB role and production env vars were not inspected. Quotes passed through a fetch summariser unless the note says the page was read in full. Recheck before adopting any tool.
