# Linear GraphQL API

Sources: https://linear.app/developers/graphql · https://linear.app/developers/rate-limiting · https://linear.app/developers/pagination · https://linear.app/developers/webhooks · https://linear.app/developers/sdk · https://linear.app/docs/delete-archive-issues · schema: https://raw.githubusercontent.com/linear/linear/master/packages/sdk/src/schema.graphql
Fetched: 23/10/2026
What this is for: reading and ranking Linear work, staying under rate limits, and archiving stale items safely.

## Auth
- Endpoint: `https://api.linear.app/graphql`
- Personal API key: `Authorization: <API_KEY>` (no `Bearer`).
- OAuth2 token: `Authorization: Bearer <ACCESS_TOKEN>`.
- Agents should use OAuth with `actor=app` (see linear-agents.md) so actions show as the app, not a person.

## Rate limits (exact)
| Auth | Requests/hour | Complexity points/hour |
|---|---|---|
| API key | 2,500 per user (shared across that user's keys) | 3,000,000 per user |
| OAuth app | 5,000 per user or app user | 2,000,000 per user or app user |
| Unauthenticated | 600 per IP | 100,000 per IP |
- Single query max: 10,000 points, always rejected above.
- Complexity: property 0.1, object 1, connection multiplies children by `first`/`last` (default 50), round up.
- Headers: `X-RateLimit-Requests-Limit|Remaining|Reset`, `X-Complexity`, `X-RateLimit-Complexity-Limit|Remaining|Reset`, per-endpoint `X-RateLimit-Endpoint-*`.
- Exceeded: HTTP 400 with `errors[].extensions.code = "RATELIMITED"`.
- Design: one poller per workspace (not per machine), webhooks first, small `first:` values, request only fields you use.

## Pagination and filtering
- Relay: `first`/`after`, `last`/`before`; `pageInfo { hasNextPage endCursor }`. Default 50. Max page size NOT FOUND (pagination page silent).
- `orderBy: updatedAt` (default `createdAt`).
- `includeArchived: true` to see archived items (hidden by default).
- `DateComparator`: `eq neq gt gte lt lte in nin` on `DateTimeOrDuration` (ISO date or ISO-8601 duration, so `-P30D` style relative values are accepted by type; UNVERIFIED exact duration syntax).
```graphql
query Stale($cursor: String) {
  issues(first: 50, after: $cursor, orderBy: updatedAt,
         filter: { updatedAt: { lt: "2026-07-25T00:00:00Z" },
                   state: { type: { nin: ["completed", "canceled"] } } }) {
    nodes { id identifier title updatedAt priority state { type name }
            assignee { id } delegate { id } project { id name } }
    pageInfo { hasNextPage endCursor }
  }
}
```

## Core fields (from schema)
- Issue: `id identifier number title description priority priorityLabel estimate state team project projectMilestone cycle parent children labels assignee delegate creator createdAt updatedAt startedAt completedAt canceledAt dueDate archivedAt autoArchivedAt autoClosedAt trashed branchName url agentSessions snoozedUntilAt slaBreachesAt`.
- Project: `id name slugId status state health healthUpdatedAt lead members teams progress startDate targetDate startedAt completedAt canceledAt archivedAt autoArchivedAt trashed lastUpdate projectUpdates initiatives updatedAt url`.
- `IssueUpdateInput` has `assigneeId`, `delegateId`, `stateId`.
- Cycle and Initiative: have `*Archive` mutations (`cycleArchive`, `initiativeArchive`, `initiativeUnarchive`, `initiativeDelete`).

## Archive vs delete vs trash (gotcha-heavy)
| Mutation | Schema doc |
|---|---|
| `issueArchive(id, trash: Boolean)` | "Archives an issue." `trash` = "Whether to trash the issue." |
| `issueUnarchive(id)` | restore |
| `issueDelete(id, permanentlyDelete)` | "Deletes (trashes) an issue." `permanentlyDelete` skips "the grace period of 30 days. Available only to admins!" |
| `projectArchive(id, trash)` | `@deprecated(reason: "Deprecated in favor of projectDelete.")` |
| `projectDelete(id)` | "Deletes (trashes) a project. The project can be restored later with projectUnarchive." |
| `projectUnarchive(id)` | restore |
- Help centre: deleted issues sit in archives 30 days, then are permanently removed. In the app, archiving is automatic only (closed issues after a team-set period; projects/cycles once completed X months and all issues archived).
- For a "never delete" policy: issues -> `issueArchive` with `trash` omitted/false. Projects -> the only non-deprecated API path is `projectDelete` (trash, restorable). Safer: set the project's status to completed/canceled and let auto-archive run, or flag for a human. NEVER call `issueDelete` or `projectDelete`. Enforce with a PreToolUse deny rule on those mutation names.
- UNVERIFIED: project trash retention window (third-party guides say 14 days; no official page found).

## Webhooks
- Resources: issues, issue attachments, comments, issue labels, reactions, projects, project updates, documents, initiatives, initiative updates, cycles, customers, customer requests, users; plus Issue SLA, OAuthApp revoked; agent apps also get `AgentSessionEvent`, `PermissionChange`.
- Payload: `action` (`create|update|remove`), `type`, `actor`, `createdAt`, `data`, `url`, `updatedFrom`, `webhookTimestamp`, `organizationId`, `webhookId`.
- Headers: `Linear-Signature` = hex HMAC-SHA256 of the raw body with the signing secret; `Linear-Delivery` (UUID, use for idempotency); `Linear-Event`.
- Verify: timing-safe compare on raw body; reject if `webhookTimestamp` older than 1 minute.
- Delivery: public HTTPS, must return 200 within 5 s; retries after 1 min, 1 h, 6 h; may be disabled if it keeps failing.
- Create: `webhookCreate(input: {url, teamId | allPublicTeams: true, resourceTypes})`; admin or OAuth `admin` scope only. `webhookRotateSecret` exists.

## SDK
- `npm install @linear/sdk`; `new LinearClient({ apiKey })` or `new LinearClient({ accessToken })`.
- UNVERIFIED from docs page: `fetchNext()` / `rawRequest` helpers (not on the SDK page fetched).

## Linear MCP
See linear-agents.md.
