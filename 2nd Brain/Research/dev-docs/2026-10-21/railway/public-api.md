# Railway API reference (docs.railway.com)
Sources: https://docs.railway.com/integrations/api{,/graphql-overview,/manage-variables,/manage-deployments}.md
fetched_at: 2026-10-21T07:16:33Z

---- d_api ----
---
title: Public API
description: Discover the Railway GraphQL Public API.
---
The Railway public API is built with GraphQL and is the same API that powers the Railway dashboard.

Use the Public API to integrate Railway into your CI/CD pipelines and other workflows.

## Understanding GraphQL

New to GraphQL? Start with the [Introduction to GraphQL](/integrations/api/graphql-overview) guide, which explains the core concepts using Railway's API.

For deeper learning, these external resources are helpful:
- [Official Introduction to GraphQL](https://graphql.org/learn/)
- [GraphQL Basics](https://hasura.io/learn/graphql/intro-graphql/introduction/) course by Hasura
- [GraphQL is the better REST](https://www.howtographql.com/basics/1-graphql-is-the-better-rest/)

## Connecting to the public API

To connect to and query the Public API, you will need the endpoint URL and a token for authentication.

### Endpoint

The public API is accessible at the following endpoint:

```bash
https://backboard.railway.com/graphql/v2
```

### Creating a token

To use the API, you will need an API token. There are three types of tokens you can create in the Railway dashboard. If you're building an application that authenticates users, you can also use OAuth.

#### Choosing a token type

| Token Type | Scope | Best For |
|------------|-------|----------|
| Account token | All your resources and workspaces | Personal scripts, local development |
| Workspace token | Single workspace | Team CI/CD, shared automation |
| Project token | Single environment in a project | Deployments, service-specific automation |
| OAuth | User-granted permissions | Third-party apps acting on behalf of users |

#### Account tokens and workspace tokens

You can create an account or workspace token from the [tokens page](https://railway.com/account/tokens) in your account settings.

<Image src="https://res.cloudinary.com/railway/image/upload/v1770147536/docs/new_token_2026_v4yrmw.png"
alt="New token form"
layout="responsive"
width={1674} height={374} quality={80} />

- **Account token** - If you select "No workspace", the token will be tied to your Railway account. This is the broadest scope. The token can perform any API action you're authorized to do across all your resources and workspaces. Do not share this token with anyone else.
- **Workspace token** - Select a specific workspace in the dropdown to create a token scoped to that workspace. A workspace token has access to all the workspace's resources, and cannot be used to access your personal resources or other workspaces on Railway. You can share this token with your teammates.

#### Project token

You can create a project token from the tokens page in your project settings.

Project tokens are scoped to a specific environment within a project and can only be used to authenticate requests to that environment.

#### OAuth access token

If you're building an application that acts on behalf of users, you can use [Login with Railway](/integrations/oauth) to obtain an access token through the OAuth flow. The token's permissions depend on the scopes the user approved.

### Execute a test query

Once you have your token, you can pass it within the Authorization header of your request.

#### Using an account token

You can try the query below in the terminal of your choice. It should return your name and email on Railway:

```bash
curl --request POST \
  --url https://backboard.railway.com/graphql/v2 \
  --header 'Authorization: Bearer <API_TOKEN_GOES_HERE>' \
  --header 'Content-Type: application/json' \
  --data '{"query":"query { me { name email } }"}'
```

**Note:** This query **cannot** be used with a workspace or project token because the data returned is scoped to your personal account.

#### Using a workspace token

If you have a workspace token, you can use it to authenticate requests scoped to that workspace. The query below should return the workspace name and ID:

```bash
curl --request POST \
  --url https://backboard.railway.com/graphql/v2 \
  --header 'Authorization: Bearer <WORKSPACE_TOKEN_GOES_HERE>' \
  --header 'Content-Type: application/json' \
  --data '{"query":"query { workspace(workspaceId: \"<WORKSPACE_ID_GOES_HERE>\") { name id } }"}'
```

**Note:** This query **can** also be used with an account token as long as you are a member of the workspace.

#### Using a project token

If you have a project token, you can use it to authenticate requests to a specific environment within a project. The query below should return the project and environment IDs:

```bash
curl --request POST \
  --url https://backboard.railway.com/graphql/v2 \
  --header 'Project-Access-Token: <PROJECT_TOKEN_GOES_HERE>' \
  --header 'Content-Type: application/json' \
  --data '{"query":"query { projectToken { projectId environmentId } }"}'
```

**Note:** Project tokens use the `Project-Access-Token` header, not the `Authorization: Bearer` header used by account, workspace, and OAuth tokens.

## Viewing the schema

The Railway API supports introspection meaning you can use popular tools like [Postman](https://www.postman.com/) or [Insomnia](https://insomnia.rest/) to connect to the API and query the schema. Simply set up your connection with the endpoint and Authorization token, and fetch the schema.

### API collection file

We also provide a collection file which can be imported into your preferred API client. Click [here](https://gql-collection-server.up.railway.app/railway_graphql_collection.json) to download it.

Once imported, you should only need to add your API token to get connected and start executing queries in the collection.

### GraphiQL playground

Alternatively, you can use the [GraphiQL playground](https://railway.com/graphiql) to view the schema and test your queries.

<Image src="https://res.cloudinary.com/railway/image/upload/v1694611003/rw-graphiql_zs2l28.png" alt="GraphiQL Playground" layout="responsive" width={6568} height={3886} quality={80} />

Make sure to set an Authorization header with an auth token. Click the "Headers" tab at the bottom of the GraphiQL page and enter this json, using your own token:

```json
{ "Authorization": "Bearer <API_TOKEN_GOES_HERE>" }
```

## Rate limits

In order to protect the Railway API from spam and misuse, we have established some basic rate limits. The current limits to the API are:

- **Requests per hour**: 100 RPH for Free customers, 1000 RPH for Hobby customers, 10000 RPH for Pro customers; custom for Enterprise.
- **Requests per second**: 10 RPS for Hobby customers; 50 RPS for Pro customers; custom for Enterprise.

To help you keep track of your usage, Railway sends a few headers with the response on each request.

| Header                | Description                                                                                                                                        |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| RateLimit-Policy      | The limit and window that apply, advertised on every API response — e.g. `"default";q=1000;w=3600` — so you can read the limit before authenticating. |
| X-RateLimit-Limit     | The maximum number of API requests allowed in the current window.                                                                                  |
| X-RateLimit-Remaining | The number of API requests your token can make in the current window.                                                                              |
| X-RateLimit-Reset     | The time at which the current window ends and your remaining requests reset.                                                                       |
| Retry-After           | The amount of time after which you can make another request. This header is only sent once you've used up all your requests in the current window. |

When you exceed the limit the API responds with **HTTP 429**; wait for the `Retry-After` interval before retrying rather than retrying immediately.

## Errors

The API is GraphQL, so it follows the GraphQL error convention rather than HTTP status alone. **Always inspect the `errors` array, not just the status code.**

- **HTTP 200 with an `errors` array** — the request executed but something in it failed, including authorization failures. A query that runs but is denied returns `200`; the failure is in `errors`.
- **HTTP 400** — the request could not be parsed or validated (malformed JSON, an unknown field, a bad variable). `extensions.code` carries the reason.
- **HTTP 429** — you have exceeded the [rate limit](#rate-limits).

Every error object carries a `message`, an `extensions.code`, and a `traceId`. Include the `traceId` when you contact support — it is how we locate the exact request.

```json
{
  "errors": [
    {
      "message": "Cannot query field \"nope\" on type \"Query\".",
      "extensions": {
        "code": "GRAPHQL_VALIDATION_FAILED",
        "traceId": "7992771584715554281"
      }
    }
  ],
  "data": null
}
```

Common `extensions.code` values:

| Code                       | Meaning                                                             | HTTP |
| -------------------------- | ------------------------------------------------------------------- | ---- |
| `GRAPHQL_PARSE_FAILED`     | The query is not valid GraphQL syntax                               | 400  |
| `GRAPHQL_VALIDATION_FAILED`| The query references fields or types that don't exist               | 400  |
| `BAD_USER_INPUT`           | A field or variable failed validation                               | 400  |
| `INTERNAL_SERVER_ERROR`    | An unexpected error, or an authorization denial (message `Not Authorized`) | 200  |

## Retries

- **Reads (queries) are safe to retry** — they have no side effects.
- **Writes (mutations):** retry only on a network error, or a `429`/`5xx` where you did **not** receive a response. If you received a `200`, the mutation ran — retrying may duplicate it. Most Railway mutations are keyed on the resource they act on, so a retry with identical arguments generally converges, but do not assume exactly-once semantics.
- **Back off exponentially**, and honor `Retry-After` on a `429`.
- Carry the `traceId` from a failed response into any support request.

## Versioning and deprecation

Railway's public API is GraphQL, so **the schema is the contract**. New fields and types are added without a version bump — additive changes never break an existing query, so you do not need to pin a version.

Fields being retired are marked `@deprecated` in the schema, with a reason. Introspect with `includeDeprecated: true` to find them:

```graphql
{
  __type(name: "Project") {
    fields(includeDeprecated: true) {
      name
      isDeprecated
      deprecationReason
    }
  }
}
```

Prefer non-deprecated fields. A deprecated field keeps working through its sunset window and is removed only after it has been marked for a meaningful period.

## Tips and tricks

### Resource IDs

While building your queries, if you quickly need to copy resource IDs, you can hit `Cmd/Ctrl + K` within your project and copy the project/service/environment ID.

<Image src="https://res.cloudinary.com/railway/image/upload/v1694616111/rw-cmd-palette_s5yilj.png" alt="Railway Command Palette" height={678} width={1176} quality={80} />

### The network tab

If you're unsure about what query/mutation to use for what you are trying to achieve, you can always do the action in the dashboard and look for the request in the network tab. As we use the same API internally, you can simply grab the name and then look for specific query in the introspected schema.

### External resources

1. The [awesome-graphql](https://github.com/chentsulin/awesome-graphql) repository is a great resource for all things GraphQL with implementations available across a variety of languages.
2. The [GraphQL Discord](https://discord.graphql.org/) is the official Discord channel for graphql.org with a lot of active members and specific help channels.

## Examples

To help you get started, we have provided example queries and mutations organized by resource type:

- [API Cookbook](/integrations/api/api-cookbook) - Quick reference for common operations
- [Manage Projects](/integrations/api/manage-projects) - Create, update, delete projects
- [Manage Services](/integrations/api/manage-services) - Create services, configure settings
- [Manage Deployments](/integrations/api/manage-deployments) - Deploy, rollback, view logs
- [Manage Variables](/integrations/api/manage-variables) - Set and manage environment variables
- [Manage Environments](/integrations/api/manage-environments) - Create and configure environments
- [Manage Domains](/integrations/api/manage-domains) - Add custom domains, configure DNS
- [Manage Volumes](/integrations/api/manage-volumes) - Create volumes, manage backups

## Status and incidents

Current platform status and incident history are published at [status.railway.com](https://status.railway.com), where you can also subscribe to incident notifications.

For how the API behaves under failure in one place — error format, rate-limit headers, retry guidance, and the deprecation policy — see the [Rate limits](#rate-limits), [Errors](#errors), [Retries](#retries), and [Versioning and deprecation](#versioning-and-deprecation) sections above, or the machine-readable summary at [railway.com/api-reliability.md](https://railway.com/api-reliability.md).

## Support

If you run into problems using the API or have any suggestions, feel free to reach out on [Central Station](https://station.railway.com) where the team can help you directly.
---- d_graphql-overview ----
---
title: Introduction to GraphQL
description: Learn what GraphQL is, why Railway uses it, and how to get started.
---
If you've worked with REST APIs, GraphQL might feel unfamiliar at first. This guide explains what GraphQL is, why it exists, and how to start using Railway's API.

## What is GraphQL?

GraphQL is a query language for APIs. Instead of hitting different endpoints to get different pieces of data, you write a query that describes exactly what you want. The server returns nothing more, nothing less.

Here's a simple example. Say you want to fetch a project's name and the names of its services:

```graphql
query project($id: String!) {
  project(id: $id) {
    name
    services {
      edges {
        node {
          name
        }
      }
    }
  }
}
```

Variables:

```json
{
  "id": "your-project-id"
}
```

The response mirrors the shape of your query:

```json
{
  "data": {
    "project": {
      "name": "my-app",
      "services": {
        "edges": [
          { "node": { "name": "api" } },
          { "node": { "name": "postgres" } }
        ]
      }
    }
  }
}
```

If you also wanted `createdAt`, you'd add it to your query. If you don't need something, leave it out.

## How is this different from REST?

With a REST API, you typically have multiple endpoints that return fixed data structures:

```
GET /projects/123           → returns project details
GET /projects/123/services  → returns list of services
GET /services/456           → returns one service's details
```

To get a project with its services, you might need multiple requests, then stitch the data together yourself. Each endpoint returns whatever fields the API designer decided to include.

GraphQL inverts this. There's one endpoint, and you decide what data you need by writing a query.

| REST | GraphQL |
| --- | --- |
| Multiple endpoints | Single endpoint |
| Server decides response shape | Client decides response shape |
| Often requires multiple round-trips | Fetch related data in one request |
| Fixed response structure | Flexible response structure |

## Why does Railway use GraphQL?

**Evolve without versioning.** Adding new fields doesn't break existing queries. Clients only get what they ask for, so new fields are invisible to old clients. No `/v1/`, `/v2/` versioning needed.

**Strongly typed.** Every GraphQL API has a schema that defines valid queries. This means better tooling, auto-generated documentation, and errors caught before runtime.

**Self-documenting.** The schema is always available to explore, which this guide covers below.

## Core concepts

### Queries

Queries read data. They're the GraphQL equivalent of GET requests.

```graphql
query {
  me {
    id
    name
    email
  }
}
```

### Mutations

Mutations change data. They're the equivalent of POST, PUT, or DELETE.

```graphql
mutation projectCreate($input: ProjectCreateInput!) {
  projectCreate(input: $input) {
    id
    name
  }
}
```

Variables:

```json
{
  "input": {
    "name": "my-new-project"
  }
}
```

Notice that mutations also return data. You can ask for fields on the newly created resource in the same request.

### Variables

The mutation example above uses `$input`. Variables are passed separately from the query as JSON. This keeps queries reusable and makes it easier to work with dynamic values.

### The schema

Every GraphQL API is backed by a schema that defines all available types, queries, and mutations. The schema is what makes autocomplete and validation possible.

## Exploring the schema

The best way to discover what's available in Railway's API is through the [GraphiQL playground](https://railway.com/graphiql).

### Using the docs panel

Click the "Docs" button (or press Ctrl/Cmd+Shift+D) to open the documentation explorer. From here you can:

1. **Browse root operations:** Start with `Query` to see all available queries, or `Mutation` for all mutations
2. **Search for types:** Use the search box to find types like `Project`, `Service`, or `Deployment`
3. **Navigate relationships:** Click on any type to see its fields, then click on field types to explore further

### Understanding type signatures

GraphQL types follow consistent patterns:

```graphql
name: String          # Optional string (can be null)
name: String!         # Required string (cannot be null)

services: [Service!]! # Required list of required Service objects
```

The `!` means non-null. When you see `String!`, a value is guaranteed. When you see `String` without `!`, it might be null. For lists, `[Service!]!` means the list itself is required and every item in it is required.

When a field returns an object type like `Service`, you must specify which fields you want from it:

```graphql
services {      # services is [Service!]!
  id            # pick the fields you want
  name
}
```

Input types define what you pass to mutations:

```graphql
input ProjectCreateInput {
  name: String!       # Required field
  description: String # Optional field
}
```

### Finding available fields

Click on any type in GraphiQL's Docs panel to see its fields. For example, click `Project` to see `id`, `name`, `description`, `services`, `environments`, and more. For mutations, click the input type (like `ProjectCreateInput`) to see required and optional fields.

### Pro tip: use autocomplete

In GraphiQL's editor, press Ctrl+Space to trigger autocomplete. It shows all valid fields at your current position in the query, with descriptions.

## Pagination

Railway's API uses Relay-style pagination for lists. Instead of returning a flat array, lists are wrapped in `edges` and `node`:

```graphql
services {
  edges {
    node {
      id
      name
    }
  }
}
```

This structure enables cursor-based pagination for large datasets.

### Paginating through results

For larger lists, use `first` to limit results and `after` to fetch the next page:

```graphql
query deployments($input: DeploymentListInput!, $first: Int, $after: String) {
  deployments(input: $input, first: $first, after: $after) {
    edges {
      node {
        id
        status
        createdAt
      }
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
```

The `pageInfo` object tells you:

- `hasNextPage`: whether more results exist
- `endCursor`: the cursor to pass as `after` to get the next page

## Making your first request

Railway's GraphQL endpoint is:

```
https://backboard.railway.com/graphql/v2
```

A GraphQL request is an HTTP POST with a JSON body containing your query. You can use Railway's [GraphiQL playground](https://railway.com/graphiql) to explore and test queries before writing code, or tools like [Apollo Studio](https://studio.apollographql.com/sandbox/explorer) or [Insomnia](https://insomnia.rest/).

### Using cURL

```bash
curl -X POST https://backboard.railway.com/graphql/v2 \
  -H "Authorization: Bearer $RAILWAY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"query": "query { me { name email } }"}'
```

### Using JavaScript

```javascript
const response = await fetch("https://backboard.railway.com/graphql/v2", {
  method: "POST",
  headers: {
    "Authorization": `Bearer ${process.env.RAILWAY_TOKEN}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    query: `query { me { name email } }`,
  }),
});

const { data, errors } = await response.json();
```

### Using Python

```python
import os
import requests

response = requests.post(
    "https://backboard.railway.com/graphql/v2",
    headers={
        "Authorization": f"Bearer {os.environ['RAILWAY_TOKEN']}",
        "Content-Type": "application/json",
    },
    json={
        "query": "query { me { name email } }",
    },
)

data = response.json()
```

## Tips for getting started

**Start small.** Write a simple query that fetches one thing. Once that works, gradually expand to include related data.

**Read the errors.** GraphQL error messages are specific and helpful. If you misspell a field or pass the wrong type, the error tells you exactly what went wrong and what's valid.

**Think in graphs.** Instead of "what endpoint do I call?", think "what data do I need, and how is it connected?" For example, to get a project with its services and each service's latest deployment status:

```graphql
query project($id: String!) {
  project(id: $id) {
    name
    services {
      edges {
        node {
          name
          serviceInstances {
            edges {
              node {
                latestDeployment {
                  status
                }
              }
            }
          }
        }
      }
    }
  }
}
```

## Next steps

- **[API Cookbook](/integrations/api/api-cookbook):** Copy-paste examples for common operations
- **[Public API Reference](/integrations/api):** Authentication, rate limits, and more
---- d_manage-variables ----
---
title: Manage Variables with the Public API
description: Learn how to manage environment variables via the public GraphQL API.
---
Here are examples to help you manage your environment variables using the Public API.

## Get variables

Fetch variables for a service in an environment:

<GraphQLCodeTabs query={`query variables($projectId: String!, $environmentId: String!, $serviceId: String) {
  variables(
    projectId: $projectId
    environmentId: $environmentId
    serviceId: $serviceId
  )
}`} variables={{ projectId: "project-id", environmentId: "environment-id", serviceId: "service-id" }} />

**Response:**
```json
{
  "data": {
    "variables": {
      "DATABASE_URL": "postgres://...",
      "NODE_ENV": "production",
      "PORT": "3000"
    }
  }
}
```

Omit `serviceId` to get shared variables for an environment instead.

## Get unrendered variables

Get variables with references intact (not resolved):

<GraphQLCodeTabs query={`query variables($projectId: String!, $environmentId: String!, $serviceId: String, $unrendered: Boolean) {
  variables(
    projectId: $projectId
    environmentId: $environmentId
    serviceId: $serviceId
    unrendered: $unrendered
  )
}`} variables={{ projectId: "project-id", environmentId: "environment-id", serviceId: "service-id", unrendered: true }} />

This returns variables like `${{Postgres.DATABASE_URL}}` instead of the resolved value.

## Create or update a variable

Upsert a single variable:

<GraphQLCodeTabs query={`mutation variableUpsert($input: VariableUpsertInput!) {
  variableUpsert(input: $input)
}`} variables={{ input: { projectId: "project-id", environmentId: "environment-id", serviceId: "service-id", name: "API_KEY", value: "secret-key-here" } }}
optionalFields={[
  { name: "input.skipDeploys", type: "Boolean", description: "Don't trigger a redeploy after change", apiDefault: "false" },
]} />

Omit `serviceId` to create a shared variable instead.

## Upsert multiple variables

Update multiple variables at once:

<GraphQLCodeTabs query={`mutation variableCollectionUpsert($input: VariableCollectionUpsertInput!) {
  variableCollectionUpsert(input: $input)
}`} variables={{ input: { projectId: "project-id", environmentId: "environment-id", serviceId: "service-id", variables: { DATABASE_URL: "postgres://...", REDIS_URL: "redis://...", NODE_ENV: "production" } } }}
optionalFields={[
  { name: "input.replace", type: "Boolean", description: "Replace all existing variables (delete any not in the new set)", apiDefault: "false" },
  { name: "input.skipDeploys", type: "Boolean", description: "Don't trigger a redeploy after change", apiDefault: "false" },
]} />

<Banner variant="warning">Using `replace: true` will delete all variables not included in the `variables` object.</Banner>

## Delete a variable

Delete a single variable:

<GraphQLCodeTabs query={`mutation variableDelete($input: VariableDeleteInput!) {
  variableDelete(input: $input)
}`} variables={{ input: { projectId: "project-id", environmentId: "environment-id", serviceId: "service-id", name: "OLD_VARIABLE" } }} />

## Get rendered variables for deployment

Get all variables as they would appear during a deployment (with all references resolved):

<GraphQLCodeTabs query={`query variablesForServiceDeployment($projectId: String!, $environmentId: String!, $serviceId: String!) {
  variablesForServiceDeployment(
    projectId: $projectId
    environmentId: $environmentId
    serviceId: $serviceId
  )
}`} variables={{ projectId: "project-id", environmentId: "environment-id", serviceId: "service-id" }} />

## Variable references

Railway supports referencing variables from other services using the syntax:

```
${{ServiceName.VARIABLE_NAME}}
```

For example, to reference a database URL from a Postgres service:

<GraphQLCodeTabs query={`mutation variableUpsert($input: VariableUpsertInput!) {
  variableUpsert(input: $input)
}`} variables={{ input: { projectId: "project-id", environmentId: "environment-id", serviceId: "service-id", name: "DATABASE_URL", value: "${{Postgres.DATABASE_URL}}" } }} />

## Common patterns

### Copy variables between environments

1. Fetch variables from source environment
2. Upsert to target environment using `variableCollectionUpsert`

### Import from .env file

Parse your `.env` file and use `variableCollectionUpsert` to set all variables at once.

### Rotate secrets

Use `variableUpsert` with `skipDeploys: true` for all services, then trigger deployments manually when ready.
---- d_manage-deployments ----
---
title: Manage Deployments with the Public API
description: Learn how to manage deployments via the public GraphQL API.
---
Here are examples to help you manage your deployments using the Public API.

## List deployments

Get all deployments for a service in an environment:

<GraphQLCodeTabs query={`query deployments($input: DeploymentListInput!, $first: Int) {
  deployments(input: $input, first: $first) {
    edges {
      node {
        id
        status
        createdAt
        url
        staticUrl
      }
    }
  }
}`} variables={{ input: { projectId: "project-id", serviceId: "service-id", environmentId: "environment-id" }, first: 10 }} />

## Get a single deployment

Fetch a deployment by ID:

<GraphQLCodeTabs query={`query deployment($id: String!) {
  deployment(id: $id) {
    id
    status
    createdAt
    url
    staticUrl
    meta
    canRedeploy
    canRollback
  }
}`} variables={{ id: "deployment-id" }} />

## Get latest active deployment

Get the currently running deployment:

<GraphQLCodeTabs query={`query latestDeployment($input: DeploymentListInput!) {
  deployments(input: $input, first: 1) {
    edges {
      node {
        id
        status
        url
        createdAt
      }
    }
  }
}`} variables={{ input: { projectId: "project-id", serviceId: "service-id", environmentId: "environment-id", status: { successfulOnly: true } } }} />

## Get build logs

Fetch build logs for a deployment:

<GraphQLCodeTabs query={`query buildLogs($deploymentId: String!, $limit: Int) {
  buildLogs(deploymentId: $deploymentId, limit: $limit) {
    timestamp
    message
    severity
  }
}`} variables={{ deploymentId: "deployment-id", limit: 500 }} />

## Get runtime logs

Fetch runtime logs for a deployment:

<GraphQLCodeTabs query={`query deploymentLogs($deploymentId: String!, $limit: Int) {
  deploymentLogs(deploymentId: $deploymentId, limit: $limit) {
    timestamp
    message
    severity
  }
}`} variables={{ deploymentId: "deployment-id", limit: 500 }}
optionalFields={[
  { name: "filter", type: "String", description: "Filter logs by text" },
  { name: "startDate", type: "DateTime", description: "Start of time range (ISO 8601)" },
  { name: "endDate", type: "DateTime", description: "End of time range (ISO 8601)" },
]} />

## Get HTTP logs

Fetch HTTP request logs for a deployment:

<GraphQLCodeTabs query={`query httpLogs($deploymentId: String!, $limit: Int) {
  httpLogs(deploymentId: $deploymentId, limit: $limit) {
    timestamp
    requestId
    method
    path
    httpStatus
    totalDuration
    srcIp
  }
}`} variables={{ deploymentId: "deployment-id", limit: 100 }} />

## Trigger a redeploy

Redeploy an existing deployment:

<GraphQLCodeTabs query={`mutation deploymentRedeploy($id: String!) {
  deploymentRedeploy(id: $id) {
    id
    status
  }
}`} variables={{ id: "deployment-id" }} />

## Restart a deployment

Restart a running deployment without rebuilding:

<GraphQLCodeTabs query={`mutation deploymentRestart($id: String!) {
  deploymentRestart(id: $id)
}`} variables={{ id: "deployment-id" }} />

## Rollback to a deployment

Rollback to a previous deployment:

<GraphQLCodeTabs query={`mutation deploymentRollback($id: String!) {
  deploymentRollback(id: $id) {
    id
    status
  }
}`} variables={{ id: "deployment-id" }} />

<Banner variant="info">You can only rollback to deployments that have `canRollback: true`.</Banner>

## Stop a deployment

Stop a running deployment:

<GraphQLCodeTabs query={`mutation deploymentStop($id: String!) {
  deploymentStop(id: $id)
}`} variables={{ id: "deployment-id" }} />

## Cancel a deployment

Cancel a deployment that is building or queued:

<GraphQLCodeTabs query={`mutation deploymentCancel($id: String!) {
  deploymentCancel(id: $id)
}`} variables={{ id: "deployment-id" }} />

## Remove a deployment

Remove a deployment from the history:

<GraphQLCodeTabs query={`mutation deploymentRemove($id: String!) {
  deploymentRemove(id: $id)
}`} variables={{ id: "deployment-id" }} />

## Deploy a specific service in an environment

Trigger a deployment for a specific service:

<GraphQLCodeTabs query={`mutation environmentTriggersDeploy($input: EnvironmentTriggersDeployInput!) {
  environmentTriggersDeploy(input: $input)
}`} variables={{ input: { environmentId: "environment-id", projectId: "project-id", serviceId: "service-id" } }} />

## Deployment statuses

| Status | Description |
|--------|-------------|
| `BUILDING` | Deployment is being built |
| `DEPLOYING` | Deployment is being deployed |
| `SUCCESS` | Deployment is running successfully |
| `FAILED` | Deployment failed to build or deploy |
| `CRASHED` | Deployment crashed after starting |
| `REMOVED` | Deployment was removed |
| `SLEEPING` | Deployment is sleeping (inactive) |
| `SKIPPED` | Deployment was skipped |
| `WAITING` | Deployment is waiting for approval |
| `QUEUED` | Deployment is queued |