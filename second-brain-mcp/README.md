# second-brain-mcp

Multi-wiki MCP server for the Unite-Group Second Brain (this Obsidian
vault). **One engine, many scoped wikis, registry-driven** — never fork the
server per wiki.

```
docker build -t second-brain-mcp .      # green build == ALL suites green
docker run --rm second-brain-mcp test   # re-run inside the container
```

## Core model

- **`wikis.toml`** (this directory) declares wikis and configures
  auto-detection. Exactly one wiki has `role = "main"` — for this vault
  that is `unite_group` at `../Wiki`.
- **Auto-detection**: any folder matching `[detect].include_globs`
  (default `Wiki`, `Projects/*/Wiki`, minus `exclude_globs`) becomes a
  wiki with defaults `role = "project"`, `inherits = <main>`, label from
  its parent folder. **A brand-new `Projects/Foo/Wiki` folder gets a
  working `foo_*` MCP scope on next start with zero config changes.**
- **Registry overrides detection**: an entry in `wikis.toml` for the same
  path always wins. Add one only to override role/inheritance/label.
- **Inheritance** (read-only, downward): a project wiki's reads resolve
  over its own pages + the main wiki, own pages winning slug collisions.
  Writes ALWAYS land in the project's own wiki. The main wiki never reads
  project wikis. Every result carries its source scope (`wiki: "alpha"`).
- **Isolation is engine-enforced**, not naming-deep: a scope's write path
  cannot reference another wiki's store, inherited stores are hard
  read-only, and every resolved filesystem path is prefix-checked against
  the wiki root (`ScopeViolation` on traversal). Sibling projects are
  mutually invisible — proven by `tests/test_isolation.py` in both
  runtime modes.

## Two launch modes, same codebase

| Mode | Launch | Tools exposed |
|---|---|---|
| **Namespaced single server** (default) | `python server.py` (or `--all-wikis`) | `unite_group_search`, `alpha_capture`, … every wiki, prefixed per scope |
| **Per-wiki process** (opt-in) | `python server.py --wiki alpha` or `SECOND_BRAIN_WIKI_ID=alpha` | `search`, `capture`, … un-prefixed, ONE wiki (+ its read-only inheritance) |

Use per-wiki processes when you want OS-level isolation or a separate
remote endpoint per project. `python server.py --list-wikis` prints the
resolved registry.

Mode precedence is explicit-beats-implicit: `--wiki` > `--all-wikis` >
`SECOND_BRAIN_WIKI_ID` env > default (all-wikis). An exported env var
never silently overrides an explicit flag — the server warns and ignores
it instead.

Each scope gets the same 10 tools: `capture`, `search`, `find_similar`,
`import_page`, `enhance`, `regenerate`, `deliver`, `health`, `stats`,
`skills`.

## Self-wiring a pulled repo

The vault ships `.mcp.json` at the VAULT ROOT (where MCP clients discover
project config, and where the `second-brain-mcp/server.py` relative path
resolves). Open the vault as your project and the namespaced single
server wires itself — it runs via `uv`, which provisions Python 3.12 and
`fastmcp` on first use.

For a per-wiki process instead, add an entry like:

```json
"second-brain-alpha": {
  "command": "uv",
  "args": ["run", "--python", "3.12", "--with", "fastmcp>=2.0",
           "second-brain-mcp/server.py", "--wiki", "alpha"]
}
```

No `uv`? Any Python ≥ 3.11 with `pip install "fastmcp>=2.0"` works:
`python server.py --all-wikis`.

### Docker

```sh
# Namespaced single server over the real vault:
docker run -i -v /path/to/vault:/vault second-brain-mcp

# Per-wiki process (OS-level isolation), one container per project:
docker run -i -v /path/to/vault:/vault -e SECOND_BRAIN_WIKI_ID=alpha second-brain-mcp

# Inspect what the registry resolves:
docker run --rm -v /path/to/vault:/vault:ro second-brain-mcp list-wikis
```

The entrypoint prefers the MOUNTED vault's
`second-brain-mcp/wikis.toml` over the copy baked into the image, so
registry edits take effect on restart without a rebuild (override with
`SECOND_BRAIN_CONFIG=/path/to/wikis.toml`).

The container runs as uid 1001. On a Linux host where the vault is owned
by another uid, write tools would hit PermissionError through a rw bind
mount — launch with `--user "$(id -u):$(id -g)"` (or set `user:` in
compose) to write as yourself. Docker Desktop on macOS/Windows handles
this transparently.

`docker-compose.yml` carries the same shapes as services.

## Configuration reference (`wikis.toml`)

```toml
[vault]
root = ".."                      # vault root, relative to wikis.toml
                                 # (flag --vault / env SECOND_BRAIN_VAULT win)

[detect]
include_globs = ["Wiki", "Projects/*/Wiki"]
exclude_globs = ["2nd Brain/Wiki"]   # human-curated subtree, not agent-owned

[wikis.unite_group]              # exactly one role = "main"
label = "Unite-Group (main)"
root = "./Wiki"
role = "main"

# [wikis.alpha]                  # optional override for a detected wiki
# root = "./Projects/Alpha/Wiki"
# inherits = ""                  # opt OUT of inheriting main
```

Malformed configs fail loudly at startup: two mains, zero mains, unknown
`inherits` targets, inheritance cycles, missing roots, and tool-unsafe
wiki ids are all `RegistryError`s naming the offender.

## Tests

| Suite | Checks | Covers |
|---|---|---|
| `tests/run_tests.py` | 39 | core engine: slugs, frontmatter, all 10 tools, write boundary |
| `tests/test_multidevice.py` | 10 | two devices, one synced root: no stale caches, atomic writes, collision safety |
| `tests/test_registry.py` | 26 | auto-detect defaults, override precedence, loud config failures, stable ids, overlap rejection |
| `tests/test_inheritance.py` | 15 | read-down/write-local, self-precedence, scope tagging, vault-root propagation |
| `tests/test_isolation.py` | 19 | sibling invisibility in engine + BOTH server modes, symlink boundary, env-vs-flag precedence |
| `tests/test_hardening.py` | 12 | adversarial-review regressions: capture races, enhance safety, unicode, injection |
| `tests/smoke_real_fastmcp.py` | 10 | real stdio MCP handshake, both modes |

`python tests/run_all.py` runs everything — 131 checks (it is the Docker
build gate). CI (`.github/workflows/second-brain-mcp.yml`) enforces the
Docker definition of done, zero-config auto-detection, and real stdio
boot of both runtime modes on every push.
