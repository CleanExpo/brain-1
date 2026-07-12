# Compound Development Loop Field Test - Unite-Group

Date: 2026-06-16

## Test Prompt

Use the current project portfolio to find one business-moving issue, solve it in code, and verify it.

## Project Chosen

Unite-Group CRM / Command Center.

Reason: this repo was clean, operationally central, and already had the Hermes control panel plus capability-intake API needed to prove the loop inside the business operating surface.

## Gap Found

The system could create CRM approval tasks for researched capabilities, but the command-center panel did not expose those research-driven tasks as a dedicated decision lane.

That meant ideas from the compound-development-loop could enter the CRM without becoming obvious operator decisions.

## Enhancement Shipped

Added a CRM-backed "Compound loop / Capability decisions" queue to the Hermes control panel.

The control-panel API now extracts top approval-required tasks tagged with capability-scout, idea-expansion, strategic-expansion, hermes-intake, or compound-development-loop.

The panel now renders those tasks with title, approval count, owner, CRM task id, Obsidian path, priority/status, and compact tags.

## Verification

- `npm run test:all -- tests/integration/api/control-panel.test.ts tests/unit/components/command-center/HermesControlPanel.test.tsx --runInBand`
- `npm run type-check`
- `npm run build`

All passed.

Build warnings were pre-existing environment/tooling warnings: missing integration tokens, Sentry auth token absent for sourcemaps, deprecated Next middleware convention, and one Turbopack NFT trace warning from `next.config.js` via the Telegram approval callback route.

## Business Result

The loop now has a live operational proving ground:

1. Research finds a capability or advanced pattern.
2. The system files it into Unite CRM as an approval-required task.
3. Hermes surfaces it in the Command Center.
4. Phill can decide whether it should become production work.

## Deeper Autonomous Pass

Additional issues found and fixed:

### Unite-Group

- Capability decisions were visible, but not operator-ranked. A newer low-priority idea could appear above an older urgent one.
- Capability decisions did not show freshness, making stale approvals harder to spot.
- Capability intake depended on exact tag casing and did not guarantee downstream routing tags.
- Kanban sync treated urgent work as lower priority than high-priority work and depended on exact tag/status casing.

Fixes:

- Sort capability decisions by priority first, then recency.
- Render each decision's last-updated date in the Hermes control panel.
- Normalize capability-intake tags and always add capability type, Hermes lane, and hermes-intake tags.
- Normalize Kanban sync tags/status and map urgent CRM tasks to the highest Kanban priority.

Verification:

- `npm run test:all -- tests/integration/api/control-panel.test.ts tests/unit/components/command-center/HermesControlPanel.test.tsx src/app/api/command-center/control-panel/__tests__/capability-intake-post.test.ts tests/integration/api/control-panel-kanban-sync.test.ts --runInBand`
- `npm run type-check`
- `npm run build`

All passed.

### CCW-CRM

Issue found:

The Quote Copilot API accepted model output too directly. The UI checked readiness before prompting quote creation, but the API returned raw `action`, `suggestions`, and `quote_preview` values from the model. This could let malformed model output overstate readiness, show too many actions, or carry an incorrect quote total.

Fix:

- Normalize quote suggestions and cap them at four.
- Normalize quote previews server-side.
- Recompute totals from line items.
- Only return `action: create_quote` when customer, products, positive total, and model readiness all agree.
- Avoid logging raw OpenAI error bodies.

Verification:

- `npm run test -- src/app/api/ai/copilot/quote/__tests__/route.test.ts`
- `npm run type-check`
- `npm run build`

All passed.

## Autonomy Boundary

Repos with active unrelated work were left untouched: RestoreAssist, Synthex, DR-NRPG, Unite-Hub, and carsi.
