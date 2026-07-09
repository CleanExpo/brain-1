"""Registry suite: auto-detection, override precedence, loud config failures."""

from __future__ import annotations

from pathlib import Path

from _util import check, summary, make_vault  # noqa: E402
from registry import RegistryError, load_registry, wiki_id_from  # noqa: E402


def write_config(vault: Path, body: str) -> Path:
    project = vault / "second-brain-mcp"
    (project / "wikis.toml").write_text(body, encoding="utf-8")
    return project

BASE = (
    '[vault]\nroot = ".."\n\n'
    '[detect]\ninclude_globs = ["Wiki", "Projects/*/Wiki"]\n'
    'exclude_globs = ["2nd Brain/Wiki"]\n\n'
)
MAIN = '[wikis.unite_group]\nlabel = "Unite-Group (main)"\nroot = "./Wiki"\nrole = "main"\n'


def main() -> None:
    # --- auto-detection with sensible defaults -------------------------- #
    vault = make_vault()
    project = vault / "second-brain-mcp"
    scopes = load_registry(project)

    check("main declared in registry", scopes["unite_group"].role == "main")
    check("main listed first", next(iter(scopes)) == "unite_group")
    check("Projects/*/Wiki auto-detected", {"alpha", "beta"} <= set(scopes))
    check("auto-detected wiki defaults to role=project",
          scopes["alpha"].role == "project")
    check("auto-detected wiki defaults to inheriting main",
          scopes["alpha"].inherits == "unite_group")
    check("auto-detected label derives from parent folder",
          scopes["alpha"].label == "Alpha")
    check("auto-detected origin recorded", scopes["alpha"].origin == "detected")
    check("read chain resolves [self, main]",
          scopes["beta"].chain == ["beta", "unite_group"])
    check("excluded glob keeps human subtree out",
          all("2nd Brain" not in str(s.root) for s in scopes.values()))

    # --- zero-config new wiki: THE hard requirement ---------------------- #
    (vault / "Projects" / "Foo" / "Wiki").mkdir(parents=True)
    scopes2 = load_registry(project)
    check("brand-new Projects/Foo/Wiki appears with zero config",
          "foo" in scopes2 and scopes2["foo"].role == "project"
          and scopes2["foo"].inherits == "unite_group")

    # --- registry entry overrides auto-detected defaults ------------------ #
    write_config(vault, BASE + MAIN +
                 '[wikis.alpha]\nlabel = "Project Alpha (standalone)"\n'
                 'root = "./Projects/Alpha/Wiki"\nrole = "project"\ninherits = ""\n')
    scopes3 = load_registry(project)
    check("registry override wins over auto-detection",
          scopes3["alpha"].label == "Project Alpha (standalone)"
          and scopes3["alpha"].origin == "registry")
    check("inherits='' opts out of inheritance",
          scopes3["alpha"].inherits is None and scopes3["alpha"].chain == ["alpha"])
    check("non-overridden sibling keeps defaults",
          scopes3["beta"].inherits == "unite_group")

    # --- loud failures ----------------------------------------------------- #
    write_config(vault, BASE + MAIN +
                 '[wikis.rogue]\nroot = "./Projects/Alpha/Wiki"\nrole = "main"\n')
    try:
        load_registry(project)
        check("two mains rejected", False)
    except RegistryError as exc:
        check("two mains rejected", "multiple" in str(exc)
              and "unite_group" in str(exc) and "rogue" in str(exc))

    write_config(vault, BASE +
                 '[wikis.unite_group]\nroot = "./Wiki"\nrole = "project"\n')
    try:
        load_registry(project)
        check("zero mains rejected", False)
    except RegistryError as exc:
        check("zero mains rejected", "main" in str(exc))

    write_config(vault, BASE + MAIN +
                 '[wikis.alpha]\nroot = "./Projects/Alpha/Wiki"\ninherits = "ghost"\n')
    try:
        load_registry(project)
        check("missing inherit target rejected", False)
    except RegistryError as exc:
        check("missing inherit target rejected", "ghost" in str(exc))

    write_config(vault, BASE + MAIN +
                 '[wikis.alpha]\nroot = "./Projects/Alpha/Wiki"\ninherits = "beta"\n'
                 '[wikis.beta]\nroot = "./Projects/Beta/Wiki"\ninherits = "alpha"\n')
    try:
        load_registry(project)
        check("inheritance cycle rejected", False)
    except RegistryError as exc:
        check("inheritance cycle rejected", "cycle" in str(exc))

    write_config(vault, BASE + MAIN +
                 '[wikis.ghost_root]\nroot = "./No/Such/Dir"\n')
    try:
        load_registry(project)
        check("missing wiki root rejected", False)
    except RegistryError as exc:
        check("missing wiki root rejected", "does not exist" in str(exc))

    write_config(vault, BASE + MAIN + '[wikis.BadId]\nroot = "./Wiki"\n')
    try:
        load_registry(project)
        check("tool-unsafe wiki id rejected", False)
    except RegistryError as exc:
        check("tool-unsafe wiki id rejected", "BadId" in str(exc))

    # --- id derivation ------------------------------------------------------ #
    check("wiki id folds punctuation/case", wiki_id_from("Café-Wiki 2!") == "cafe_wiki_2")
    check("wiki id never starts with digit", wiki_id_from("42nd Brain")[0].isalpha())

    # --- hardening: role typos fail loudly, naming the value ----------------- #
    write_config(vault, BASE + '[wikis.unite_group]\nroot = "./Wiki"\nrole = "Main"\n')
    try:
        load_registry(project)
        check("role typo rejected with the offending value named", False)
    except RegistryError as exc:
        check("role typo rejected with the offending value named",
              "Main" in str(exc) and "unite_group" in str(exc))

    # --- hardening: overlapping/nested wiki roots are rejected ---------------- #
    write_config(vault, BASE + MAIN +
                 '[wikis.alpha_parent]\nroot = "./Projects/Alpha"\n')
    try:
        load_registry(project)
        check("nested wiki roots rejected", False)
    except RegistryError as exc:
        check("nested wiki roots rejected", "overlap" in str(exc))

    # --- hardening: registry override wins even via a non-identical path ------ #
    write_config(vault, BASE + MAIN +
                 '[wikis.alpha]\nroot = "./Projects/Alpha/../Alpha/Wiki"\n'
                 'label = "Dotted Path Alpha"\n')
    scopes5 = load_registry(project)
    check("registry override matches detection by inode, not path string",
          scopes5["alpha"].origin == "registry"
          and sum(1 for s in scopes5.values()
                  if s.root == scopes5["alpha"].root) == 1)

    # --- hardening: colliding short ids -> stable path-derived ids or loud --- #
    write_config(vault, BASE + MAIN)
    (vault / "Areas" / "Beta" / "Wiki").mkdir(parents=True)
    conf = ('[vault]\nroot = ".."\n\n'
            '[detect]\ninclude_globs = ["Wiki", "Projects/*/Wiki", "Areas/*/Wiki"]\n'
            'exclude_globs = ["2nd Brain/Wiki"]\n\n' + MAIN)
    write_config(vault, conf)
    scopes6 = load_registry(project)
    check("short-id collision falls back to stable path-derived ids",
          "projects_beta_wiki" in scopes6 and "areas_beta_wiki" in scopes6
          and "beta" not in scopes6)
    check("uncontested sibling keeps its short id", "alpha" in scopes6)

    summary("test_registry")


if __name__ == "__main__":
    main()
