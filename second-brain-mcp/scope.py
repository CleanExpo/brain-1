"""ScopedStore — one wiki's isolated view of the world.

Reads resolve over [self] + inherited chain (self wins on page-id
collisions); writes are structurally incapable of leaving self:

- Write methods only ever reference `self.own` — there is no code path
  from a write to an inherited store.
- Inherited stores are constructed with readonly=True, so even a future
  bug that reached one would raise ReadOnlyStore before touching disk.
- WikiStore itself re-checks every resolved path against its root prefix
  (defense in depth against `../` traversal in page ids).

Every returned item is tagged with the wiki scope it came from
(`wiki: "<id>"`) so results are traceable and never silently cross scopes.
"""

from __future__ import annotations

from store import WikiStore
from registry import WikiScope


class ScopedStore:
    """The engine-level enforcement point for wiki scope isolation."""

    def __init__(self, scope: WikiScope, all_scopes: dict[str, WikiScope],
                 vault_root=None):
        self.id = scope.id
        self.label = scope.label
        self.scope = scope
        # The registry stamps the resolved vault root on every scope; an
        # explicit argument overrides, but None must NOT degrade to the
        # store's root-parent guess (wrong for Projects/*/Wiki wikis).
        vault_root = vault_root or scope.vault_root
        self.own = WikiStore(scope.root, vault_root=vault_root)
        # chain[0] is self; parents are read-only by construction.
        self.inherited: list[tuple[str, WikiStore]] = [
            (wid, WikiStore(all_scopes[wid].root, readonly=True, vault_root=vault_root))
            for wid in scope.chain[1:]
        ]

    # ------------------------------------------------------------------ #
    # Reads: [self] + inherited, self-precedence, every item tagged      #
    # ------------------------------------------------------------------ #

    def _read_stores(self) -> list[tuple[str, WikiStore]]:
        return [(self.id, self.own), *self.inherited]

    def search(self, query: str, limit: int = 10) -> list[dict]:
        merged: dict[str, dict] = {}
        for wid, store in self._read_stores():
            for hit in store.search(query, limit=limit):
                hit["wiki"] = wid
                # Self comes first, so an existing key means self already
                # claimed this page_id — own pages win slug collisions.
                merged.setdefault(hit["page_id"], hit)
        hits = sorted(merged.values(), key=lambda h: (-h["score"], h["page_id"]))
        return hits[:limit]

    def find_similar(self, page_id_or_text: str, limit: int = 5) -> list[dict]:
        # Resolve the reference ONCE across the read scope: if the argument
        # names a page in self or an inherited wiki, compare against that
        # page's content; otherwise treat the argument as free text.
        query, skip = page_id_or_text, None
        for wid, store in self._read_stores():
            if store.get_safe(page_id_or_text):
                page = store.get(page_id_or_text)
                query = f"{page.title} {page.body}"
                skip = (wid, page.page_id)
                break
        merged: dict[str, dict] = {}
        for wid, store in self._read_stores():
            for hit in store.find_similar(query, limit=limit + 1):
                if (wid, hit["page_id"]) == skip:
                    continue  # the reference page itself
                hit["wiki"] = wid
                merged.setdefault(hit["page_id"], hit)
        hits = sorted(merged.values(), key=lambda h: (-h["similarity"], h["page_id"]))
        return hits[:limit]

    def health(self) -> dict:
        own = self.own.health()
        own["wiki"] = self.id
        own["reads"] = [wid for wid, _ in self._read_stores()]
        own["inherited"] = [
            dict(store.health(), wiki=wid) for wid, store in self.inherited
        ]
        own["ok"] = own["ok"] and all(h["ok"] for h in own["inherited"])
        return own

    def stats(self) -> dict:
        own = self.own.stats()
        own["wiki"] = self.id
        own["inherited"] = [
            dict(store.stats(), wiki=wid) for wid, store in self.inherited
        ]
        return own

    def skills(self) -> dict:
        result = self.own.skills()
        result["wiki"] = self.id
        return result

    # ------------------------------------------------------------------ #
    # Writes: self.own ONLY — no inherited store is ever referenced      #
    # ------------------------------------------------------------------ #

    def capture(self, text: str, title: str | None = None) -> dict:
        return dict(self.own.capture(text, title), wiki=self.id)

    def import_page(self, content: str, title: str, folder: str = "imported") -> dict:
        return dict(self.own.import_page(content, title, folder), wiki=self.id)

    def enhance(self, page_id: str) -> dict:
        # Related pages come from the full READ scope (own + inherited),
        # but the write lands in own — the clearest demonstration of the
        # read-down / write-local contract.
        return dict(self.own.enhance(page_id, related_provider=self.find_similar),
                    wiki=self.id)

    def regenerate(self) -> dict:
        return dict(self.own.regenerate(), wiki=self.id)

    def deliver(self, page_id: str) -> dict:
        return dict(self.own.deliver(page_id), wiki=self.id)
