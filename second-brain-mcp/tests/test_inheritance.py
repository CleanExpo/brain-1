"""Inheritance suite: read-down flow, self-precedence, write-local guarantee."""

from __future__ import annotations

from _util import check, summary, make_vault, tree_fingerprint  # noqa: E402
from registry import load_registry  # noqa: E402
from scope import ScopedStore  # noqa: E402


def main() -> None:
    vault = make_vault()
    scopes = load_registry(vault / "second-brain-mcp")
    main_store = ScopedStore(scopes["unite_group"], scopes, vault_root=vault)
    alpha = ScopedStore(scopes["alpha"], scopes, vault_root=vault)

    # --- project reads its own + main ------------------------------------ #
    hits = alpha.search("restoration playbook")
    check("project search reaches inherited main pages",
          any(h["page_id"] == "restoration-playbook" and h["wiki"] == "unite_group"
              for h in hits))
    hits_own = alpha.search("moisture sensor rollout")
    check("project search still finds its own pages",
          any(h["page_id"] == "alpha-scope" and h["wiki"] == "alpha" for h in hits_own))
    check("every search hit is tagged with a source wiki",
          all("wiki" in h for h in hits + hits_own))

    # --- self-precedence on slug collisions -------------------------------- #
    collision = [h for h in alpha.search("brand voice") if h["page_id"] == "brand-voice"]
    check("slug collision resolves to the project's own page",
          collision and collision[0]["wiki"] == "alpha"
          and "Alpha" in collision[0]["title"])
    main_view = [h for h in main_store.search("brand voice") if h["page_id"] == "brand-voice"]
    check("main scope still sees its own page for the same slug",
          main_view and main_view[0]["wiki"] == "unite_group")

    # --- find_similar crosses the read scope, tagged ------------------------ #
    sim = alpha.find_similar("alpha-scope")
    check("find_similar can surface inherited pages",
          any(s["wiki"] == "unite_group" for s in sim))

    # --- stats/health expose the chain --------------------------------------- #
    health = alpha.health()
    check("health reports the read chain", health["reads"] == ["alpha", "unite_group"])
    check("stats reports inherited scopes",
          [s["wiki"] for s in alpha.stats()["inherited"]] == ["unite_group"])

    # --- writes NEVER touch the inherited parent ------------------------------ #
    main_before = tree_fingerprint(scopes["unite_group"].root)
    alpha.capture("Alpha field note about drying standards")
    alpha.import_page("# Imported\nBody", title="Alpha Import")
    alpha.enhance("alpha-scope")
    alpha.regenerate()
    alpha.deliver("alpha-scope")
    check("five project writes leave main wiki byte-identical",
          tree_fingerprint(scopes["unite_group"].root) == main_before)
    check("project writes landed in the project root",
          alpha.own.get("inbox/alpha-field-note-about-drying-standards") is not None
          or any("alpha-field-note" in p.page_id for p in alpha.own.pages()))

    # --- enhance reads down, writes locally ------------------------------------ #
    enhanced = alpha.own.get("alpha-scope")
    check("enhance may cite inherited pages in the local write",
          "## Related" in enhanced.body)

    # --- main never reads project pages ------------------------------------------ #
    check("main search never returns project pages",
          all(h["wiki"] == "unite_group" for h in main_store.search("kestrel osprey scope moisture")))
    check("main cannot see alpha's secret detail",
          not any("kestrel" in h["snippet"].lower()
                  for h in main_store.search("kestrel")))
    check("main health reads only itself", main_store.health()["reads"] == ["unite_group"])

    # --- vault root propagates to project scopes (skills-lock.json) --------- #
    # No explicit vault_root anywhere: the registry-stamped root must reach
    # project stores, not degrade to the store's root-parent guess.
    scopes_default = load_registry(vault / "second-brain-mcp")
    alpha_default = ScopedStore(scopes_default["alpha"], scopes_default)
    check("project wiki skills() finds vault skills-lock.json by default",
          "wiki-ingest" in alpha_default.skills()["skills"])

    summary("test_inheritance")


if __name__ == "__main__":
    main()
