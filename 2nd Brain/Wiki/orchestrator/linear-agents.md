# Linear Agents (agent sessions, delegation) and Linear MCP

Sources: https://linear.app/developers/agents · https://linear.app/developers/agent-interaction · https://linear.app/docs/mcp · schema: https://raw.githubusercontent.com/linear/linear/master/packages/sdk/src/schema.graphql
Fetched: 23/10/2026
What this is for: using Linear's native delegate/agent-session model as the single source of "who owns this issue", so two Claude sessions never work the same issue.

## Model in one paragraph
An agent is an OAuth app installed with `actor=app`. Humans (or the orchestrator) delegate an issue to it. Delegation sets `Issue.delegate`, not `assignee`: "humans keep ownership while the agent acts on their behalf." Linear opens an `AgentSession` and sends an `AgentSessionEvent` webhook. The agent reports progress as `AgentActivity` records; Linear derives the session status from the last activity.

## Install / auth
- OAuth2 with `actor=app` in the authorize URL; workspace-scoped, needs admin to install. `actor=app` apps cannot also request `admin` scope (so they cannot create webhooks themselves; set webhooks in the app config).
- Scopes: `app:assignable` (can be delegate on issues, project member), `app:mentionable` (can be @mentioned). Also `customer:read|write`, `initiative:read|write`, plus normal `read`/`write`.
- Each workspace gives the app its own user ID: query `viewer { id }` and store with the token.
- Enable webhook category "Agent session events" (and "Permission changes" for `PermissionChange`).

## Triggers
- Mention of the app, or delegation of an issue to it -> session starts automatically.
- Proactive: `agentSessionCreateOnIssue`, `agentSessionCreateOnComment`.
- Orchestrator use: delegate by `issueUpdate(id, input: { delegateId: <appUserId> })` (`delegateId` exists on `IssueUpdateInput`). UNVERIFIED: whether an API-set delegate fires the same `created` event as a UI delegation (docs say "delegated", not by which path).

## AgentSessionEvent webhook
- Actions: `created` (new session from mention/delegation), `prompted` (user follow-up, text in `agentActivity.body`).
- Payload highlights: `agentSession` (with `issue`, `comment`), `promptContext` (pre-formatted string of issue, comments, guidance), `previousComments`, `guidance` (workspace/team instructions).
- Must return HTTP within 5 s (webhook rule).
- 10-second rule: after `created`, emit an activity (typically `thought`) or set `externalUrls` within 10 seconds, "or the session is marked unresponsive". Do the ack in the webhook handler, then queue the real work.

## AgentSession (schema)
Fields: `id status type issue comment sourceComment appUser creator activities plan externalUrls externalLink externalLinks pullRequests summary context startedAt endedAt dismissedAt dismissedBy archivedAt createdAt updatedAt url codingHarness modelSelection workspaceDiff`.
`AgentSessionStatus` enum: `pending active awaitingInput complete error stale stopping`.
UNVERIFIED: the inactivity period after which a session becomes `stale`, and whether it can recover (not on the pages fetched).

## AgentActivity
`AgentActivityType` enum: `thought elicitation action response error prompt`.
| Type | Content fields | Who |
|---|---|---|
| thought | `body` | agent |
| elicitation | `body` (ask human) -> status `awaitingInput` | agent |
| action | `action`, `parameter`, optional `result` | agent |
| response | `body` (final) -> `complete` | agent |
| error | `body` -> `error` | agent |
| prompt | user follow-up; agents cannot create | human |
- `ephemeral: true` allowed on `thought`/`action` only (replaced by the next activity).
- `AgentActivitySignal` enum: `auth continue select stop`. Treat `stop` as a kill signal for the worker. Signal semantics beyond names: UNVERIFIED (separate page not fetched).

## Mutations
- `agentActivityCreate` (emit activity).
- `agentSessionUpdate`: `externalUrls` (whole array) or `addedExternalUrls`/`removedExternalUrls`; `plan` (array of `{content, status: pending|inProgress|completed|canceled}`, replace whole plan; technology preview).
- Put the worker's machine, Claude `session_id`, and branch/PR URL in `externalUrls` so humans see who holds the issue.

## How this maps to the orchestrator
- One issue -> one delegate -> one AgentSession -> one Claude session. Linear itself enforces a single delegate field, which is a visible claim but NOT an atomic lock: two orchestrator instances could both write `delegateId`. Keep the authoritative lease in Postgres (see claiming-and-leases.md) and mirror it to Linear.
- Use `prompted` events to route human follow-ups to the same Claude session (`--resume <session_id>`).
- On rate-limit pause (account budget exhausted), emit a `thought` like "paused until <resetsAt>" so the session does not look dead.

## Linear MCP server
- URL: `https://mcp.linear.app/mcp` (Streamable HTTP, read-write); `https://mcp.linear.app/mcp/readonly`; `https://mcp.linear.app/sse` deprecated.
- Auth: OAuth 2.1 with dynamic client registration, or `Authorization: Bearer <OAuth token or API key>`. Read-only via `read` scope or a Read-only API key.
- Claude Code: `claude mcp add --transport http linear-server https://mcp.linear.app/mcp` then `/mcp` to auth.
- Tools (as exposed in this estate's `linear-server`): `list_issues`, `get_issue`, `save_issue`, `list_projects`, `get_project`, `save_project`, `list_cycles`, `list_initiatives`, `save_comment`, `list_comments`, `get_status_updates`, `search_documentation`, diff/review tools, label retire/restore. Note there is no archive tool in that list; archiving needs the GraphQL API.
- Rate limits for MCP: NOT FOUND (MCP page silent). Assume it draws on the same per-user GraphQL limits: UNVERIFIED.
- For workers: give them the readonly MCP endpoint; keep writes (delegate, archive, state changes) in the orchestrator.
