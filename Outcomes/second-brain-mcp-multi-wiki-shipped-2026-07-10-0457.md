# second-brain-mcp Multi-Wiki MCP Engine Shipped — 2026-07-10 04:57 AEST

## Scope

Phill asked for a multi-wiki MCP architecture for the Unite-Group Second
Brain: one engine serving many scoped wikis from a registry, read-down
inheritance from a main wiki, hard sibling isolation, and two runtime
modes. The referenced "existing tested engine" existed nowhere (this
repo's full history, Pi-Dev-Ops, all ~60 CleanExpo repos searched), so
the engine was scaffolded from scratch to the spec's exact contract
(39/10/smoke suites green FIRST), then the multi-wiki layer built on top.

Merged to main: PR #19 (`a4a7219`), 5 commits.

## What shipped

- `second-brain-mcp/` — store.py (WikiStore: atomic writes, path-prefix
  write boundary), registry.py (wikis.toml + zero-config auto-detection,
  inode-keyed override precedence, loud config failures), scope.py
  (ScopedStore: reads [self]+inherited with self-precedence, writes
  locked to self, every result scope-tagged), server.py (FastMCP; default
  `--all-wikis` namespaced tools `{wiki}_{tool}`; `--wiki <id>` /
  `SECOND_BRAIN_WIKI_ID` per-process mode with un-prefixed tools).
- 10 tools per scope: capture, search, find_similar, import_page,
  enhance, regenerate, deliver, health, stats, skills.
- `wikis.toml`: `unite_group` = main at `./Wiki`; `2nd Brain/Wiki`
  excluded (human-curated subtree — operator decision 2026-07-10).
- `Projects/Foo/Wiki` committed as living zero-config proof: folder alone
  yields a working 10-tool `foo_*` scope inheriting unite_group.
- `.mcp.json` at vault root (self-wires via uv), Dockerfile (build stage
  runs all suites), entrypoint (prefers mounted vault's wikis.toml),
  compose, README.

## Verification

- 131 checks / 7 suites green locally (uv Python 3.12) and inside Docker
  in CI: core 39, multidevice 10, registry 26, inheritance 15,
  isolation 19, hardening 12, real-fastmcp stdio smoke 10.
- Ultracode adversarial review: 32 agents, refute-by-default → 21 unique
  confirmed defects, all fixed with regressions. Critical: capture TOCTOU
  (30 racing captures → 2 files; now O_CREAT|O_EXCL reservation → 30/30).
  Also: enhance() eating content below its Related heading, symlinked .md
  leaking out-of-scope content into search, unstable auto-detected wiki
  ids silently re-binding scopes.
- CI (`.github/workflows/second-brain-mcp.yml`): docker build gate,
  in-container suite re-run, real-vault registry, zero-config detection,
  real MCP initialize over stdio for BOTH modes. Green on branch (push +
  PR) and on main post-merge (run 29042404178). One CI flake found and
  fixed: printf|docker closed stdin before the server answered
  tools/list — pipe now held open like a real client.

## Notes / constraints

- This Mac has no container runtime (no Docker Desktop/colima/podman);
  Docker DoD is enforced by CI, local verification via uv venv running
  the identical suite commands.
- Remote branch `claude/second-brain-mcp-docker-01db1b` deleted after
  merge; worktree retains the local copy.
- Next likely steps: real project wikis under `Projects/<Name>/Wiki`
  (zero config needed), optional per-wiki containers for OS-level
  isolation, pointing Pi-CEO's BRAIN1_WIKI_DIR flows at scoped wikis.
