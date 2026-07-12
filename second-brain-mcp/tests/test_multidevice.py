"""Multi-device suite — exactly 10 checks.

Simulates two devices (two independent WikiStore instances over one synced
root): no warm-cache staleness, collision-safe concurrent writes, atomic
writes that never leave partial pages, and index stability.
"""

from __future__ import annotations

import os

from _util import check, summary, make_vault  # noqa: E402
from store import WikiStore  # noqa: E402


def main() -> None:
    vault = make_vault()
    dev_a = WikiStore(vault / "Wiki", vault_root=vault)
    dev_b = WikiStore(vault / "Wiki", vault_root=vault)

    # 1. No stale cache: B sees A's new page with no refresh step.
    cap = dev_a.capture("Site 12 drying log", title="Site 12 Drying Log")
    check("device B sees device A's capture immediately",
          dev_b.get(cap["page_id"]) is not None)

    # 2. Concurrent same-title captures never overwrite each other.
    a_page = dev_a.capture("A's version", title="Shared Title")
    b_page = dev_b.capture("B's version", title="Shared Title")
    check("same-title captures get distinct ids",
          a_page["page_id"] != b_page["page_id"])

    # 3. Both bodies survived intact.
    check("neither concurrent write clobbered the other",
          "A's version" in dev_b.get(a_page["page_id"]).body
          and "B's version" in dev_a.get(b_page["page_id"]).body)

    # 4. Atomic writes leave no tmp litter.
    check("no orphan tmp files after writes",
          not list((vault / "Wiki").rglob("*.tmp")))

    # 5. A crashed writer's tmp file is never indexed as a page.
    litter = vault / "Wiki" / "inbox" / ".crashed-note.md.999.tmp"
    litter.write_text("partial", encoding="utf-8")
    before = {p.page_id for p in dev_b.pages()}
    check("crashed-writer tmp file is not a page",
          not any("crashed-note" in pid for pid in before))

    # 6. health() flags the orphan tmp so a human can clean up.
    check("health flags orphan tmp litter",
          any("tmp" in prob for prob in dev_a.health()["problems"]))
    litter.unlink()

    # 7. Externally-synced edit (file changed on disk) is visible at once.
    page = dev_a.get(cap["page_id"])
    page.path.write_text(page.path.read_text(encoding="utf-8")
                         .replace("drying log", "drying log UPDATED"), encoding="utf-8")
    check("external sync edit visible without restart",
          "UPDATED" in dev_b.get(cap["page_id"]).body)

    # 8. Deletion on one device disappears from the other's search.
    dev_a.get(b_page["page_id"]).path.unlink()
    check("deletion on A invisible to B's search",
          all(h["page_id"] != b_page["page_id"] for h in dev_b.search("version")))

    # 9. Both devices regenerate concurrently: index stays consistent.
    ra = dev_a.regenerate()
    rb = dev_b.regenerate()
    index = dev_a.get("index")
    check("concurrent regenerate converges on a valid index",
          index is not None and ra["pages_indexed"] == rb["pages_indexed"])

    # 10. Index never lists itself (regeneration is stable, not additive).
    check("index excludes itself", "[[index]]" not in index.body)

    summary("test_multidevice", expected_checks=10)


if __name__ == "__main__":
    main()
