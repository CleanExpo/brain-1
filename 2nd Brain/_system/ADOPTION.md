# Second-Brain Adoption Kit

Everything a machine needs to put a knowledge base (CARSI, RestoreAssist, CCW-ERP,
MARGOT knowledge bots, any future project brain) under the estate
[[../Wiki/second-brain-standard|Second-Brain Standard]]. This folder travels with the
brain-1 repo — clone it and the kit is on the machine.

## What's in the kit

| File | What it does |
|---|---|
| `okf-index.py` | Generates one `index.md` per folder (one line per file, name + description). Idempotent; preserves hand-authored indexes lacking the `okf:generated` marker. Copy of the canonical script in `Unite-Group/apps/workspace/scripts/` — if they diverge, upstream wins. |
| `brain.js` | Deterministic retrieval + drift lint + benchmark. `find` scores every index line WITHOUT opening files, opens the single best file, returns the answering section. Zero dependencies, needs only Node. |
| `brain-bench.json` | The prove-it gate format: real questions + the file each must resolve to. |

## Adoption steps (any repo, any machine)

```bash
# 1. Index the knowledge tree (docs/, kb/, wherever the markdown lives)
python3 okf-index.py <path-to-knowledge-tree>

# 2. Lint — the index must never lie
node brain.js check --root <path-to-knowledge-tree>     # exit 0 required

# 3. Smoke — deterministic retrieval works
node brain.js find "<a real question>" --root <path-to-knowledge-tree>

# 4. Prove it — write 5 real questions into a brain-bench.json for the project,
#    with expect_file_contains per question; all must PASS before the brain is "done"

# 5. Route it — add to the repo's CLAUDE.md:
#    "Check the index first, open files second: node brain.js find --root <tree>.
#     On a miss: Grep, then ADD THE MISSING INDEX LINE."
```

The four non-negotiables (full doctrine in the wiki page): OKF index layer · every new
fact gets a file AND an index line in the same step · deterministic retrieval before
the model · rerunnable prove-it benchmark.

## Paste-ready starter prompt (for the machine building the bot)

> Clone github.com/CleanExpo/brain-1 and read `2nd Brain/_system/ADOPTION.md` and
> `2nd Brain/Wiki/second-brain-standard.md`. Apply the standard to this project's
> knowledge tree: run okf-index.py over it, get `brain.js check --root` to exit 0,
> write a project brain-bench.json with 5 real questions from THIS workspace, and
> keep optimising until `brain.js bench` passes 5/5 with one file opened per
> question. Before building anything, ask me at least 3 questions about how this
> knowledge base will actually be queried.

## Margot semantic tier

The kit covers the deterministic tier only. Corpus wiring (Gemini file-search store,
`margot-align` sync) stays centralised — per-project stores are cut only when a
project needs isolation (client-facing data). See the wiki standard §"Margot
Intelligence's role per project".
