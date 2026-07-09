"""WikiStore — the single-wiki storage engine.

One WikiStore is bound to exactly one wiki root directory. Every write it
performs is structurally confined to that root: all destination paths are
resolved and checked against the root prefix before any byte is written
(the "agents own one subtree" boundary from the Brain-1 doctrine).

Multi-device safety: writes are atomic (tmp file + os.replace on the same
filesystem), reads never rely on a warm in-memory index (every operation
rescans the tree), and slug collisions from concurrent writers resolve by
numeric suffixing instead of overwriting.
"""

from __future__ import annotations

import json
import os
import re
import time
import unicodedata
from pathlib import Path

# Folders/files inside a wiki root that are never treated as pages.
_IGNORED_DIRS = {".git", ".obsidian", ".trash", "_deliver"}


class ScopeViolation(Exception):
    """Raised when an operation would touch a path outside its wiki root."""


class ReadOnlyStore(Exception):
    """Raised when a write is attempted on a read-only (inherited) store."""


def slugify(text: str) -> str:
    """Filesystem- and tool-name-safe slug: lowercase kebab-case ASCII."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "untitled"


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse a simple `key: value` YAML frontmatter block.

    Returns (frontmatter dict, body). Tolerant: a malformed block is
    treated as body text rather than raising — health() reports it instead.
    """
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta: dict = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if key:
            if value.startswith("[") and value.endswith("]"):
                items = [v.strip().strip("'\"") for v in value[1:-1].split(",")]
                meta[key] = [v for v in items if v]
            else:
                meta[key] = value.strip("'\"")
    return meta, text[end + 5 :]


def render_frontmatter(meta: dict) -> str:
    lines = ["---"]
    for key, value in meta.items():
        if isinstance(value, list):
            lines.append(f"{key}: [{', '.join(str(v) for v in value)}]")
        else:
            lines.append(f"{key}: {value}")
    lines.append("---")
    return "\n".join(lines) + "\n"


_WORD_RE = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> list[str]:
    return _WORD_RE.findall(text.lower())


class Page:
    """A parsed wiki page. `page_id` is the POSIX relpath without `.md`."""

    __slots__ = ("page_id", "path", "meta", "body", "mtime")

    def __init__(self, page_id: str, path: Path, meta: dict, body: str, mtime: float):
        self.page_id = page_id
        self.path = path
        self.meta = meta
        self.body = body
        self.mtime = mtime

    @property
    def title(self) -> str:
        return self.meta.get("title") or self.path.stem.replace("-", " ").title()

    def summary(self) -> dict:
        return {
            "page_id": self.page_id,
            "title": self.title,
            "tags": self.meta.get("tags", []),
        }


class WikiStore:
    """Storage engine for one wiki root. See module docstring for contract."""

    def __init__(self, root: str | os.PathLike, *, readonly: bool = False,
                 vault_root: str | os.PathLike | None = None):
        self.root = Path(root).resolve()
        self.readonly = readonly
        # vault_root is only used by skills() to locate skills-lock.json.
        self.vault_root = Path(vault_root).resolve() if vault_root else self.root.parent

    # ------------------------------------------------------------------ #
    # Boundary enforcement                                                #
    # ------------------------------------------------------------------ #

    def _inside_root(self, candidate: Path) -> Path:
        """Resolve `candidate` and prove it lives inside this wiki root."""
        resolved = candidate.resolve()
        if not resolved.is_relative_to(self.root):
            raise ScopeViolation(
                f"path {resolved} escapes wiki root {self.root}"
            )
        return resolved

    def _guard_write(self) -> None:
        if self.readonly:
            raise ReadOnlyStore(f"store at {self.root} is read-only (inherited scope)")

    def _atomic_write(self, dest: Path, content: str) -> Path:
        """Atomic write: tmp file in the same dir + os.replace."""
        self._guard_write()
        dest = self._inside_root(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
        tmp.write_text(content, encoding="utf-8")
        os.replace(tmp, dest)  # atomic on the same filesystem
        return dest

    # ------------------------------------------------------------------ #
    # Reading                                                             #
    # ------------------------------------------------------------------ #

    def _page_files(self) -> list[Path]:
        if not self.root.is_dir():
            return []
        files = []
        for path in sorted(self.root.rglob("*.md")):
            rel_parts = path.relative_to(self.root).parts
            if any(part in _IGNORED_DIRS or part.startswith(".") for part in rel_parts):
                continue
            files.append(path)
        return files

    def pages(self) -> list[Page]:
        """Rescan the tree — never serves from a warm cache (multi-device)."""
        result = []
        for path in self._page_files():
            try:
                text = path.read_text(encoding="utf-8")
                mtime = path.stat().st_mtime
            except OSError:
                continue  # racing writer/deleter on another device
            meta, body = parse_frontmatter(text)
            page_id = path.relative_to(self.root).with_suffix("").as_posix()
            result.append(Page(page_id, path, meta, body, mtime))
        return result

    def get(self, page_id: str) -> Page | None:
        path = self._inside_root(self.root / f"{page_id}.md")
        if not path.is_file():
            return None
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        return Page(page_id, path, meta, body, path.stat().st_mtime)

    def search(self, query: str, limit: int = 10) -> list[dict]:
        """Rank pages by term frequency, with a title-match boost."""
        terms = _tokens(query)
        if not terms:
            return []
        hits = []
        for page in self.pages():
            body_tokens = _tokens(page.body)
            title_tokens = _tokens(page.title)
            score = 0.0
            for term in terms:
                score += body_tokens.count(term)
                score += 5.0 * title_tokens.count(term)
            if score > 0:
                snippet = self._snippet(page.body, terms)
                hits.append(
                    {"page_id": page.page_id, "title": page.title,
                     "score": round(score, 2), "snippet": snippet}
                )
        hits.sort(key=lambda h: (-h["score"], h["page_id"]))
        return hits[:limit]

    @staticmethod
    def _snippet(body: str, terms: list[str], width: int = 160) -> str:
        lower = body.lower()
        pos = min((lower.find(t) for t in terms if lower.find(t) != -1), default=0)
        start = max(0, pos - width // 4)
        return " ".join(body[start : start + width].split())

    def find_similar(self, page_id_or_text: str, limit: int = 5) -> list[dict]:
        """Jaccard similarity over token sets vs every other page."""
        reference = self.get(page_id_or_text) if self.get_safe(page_id_or_text) else None
        if reference is not None:
            ref_tokens = set(_tokens(reference.title + " " + reference.body))
            skip_id = reference.page_id
        else:
            ref_tokens = set(_tokens(page_id_or_text))
            skip_id = None
        if not ref_tokens:
            return []
        scored = []
        for page in self.pages():
            if page.page_id == skip_id:
                continue
            tokens = set(_tokens(page.title + " " + page.body))
            if not tokens:
                continue
            jaccard = len(ref_tokens & tokens) / len(ref_tokens | tokens)
            if jaccard > 0:
                scored.append(
                    {"page_id": page.page_id, "title": page.title,
                     "similarity": round(jaccard, 4)}
                )
        scored.sort(key=lambda s: (-s["similarity"], s["page_id"]))
        return scored[:limit]

    def get_safe(self, page_id: str) -> bool:
        """True if page_id resolves to an existing page WITHOUT raising."""
        try:
            return (self.root / f"{page_id}.md").resolve().is_relative_to(self.root) \
                and (self.root / f"{page_id}.md").resolve().is_file()
        except OSError:
            return False

    # ------------------------------------------------------------------ #
    # Writing                                                             #
    # ------------------------------------------------------------------ #

    def _unique_dest(self, folder: str, slug: str) -> tuple[str, Path]:
        """Collision-safe destination: suffix -2, -3… (concurrent writers)."""
        base = self._inside_root(self.root / folder) if folder else self.root
        candidate, n = slug, 1
        while (base / f"{candidate}.md").exists():
            n += 1
            candidate = f"{slug}-{n}"
        rel = f"{folder}/{candidate}" if folder else candidate
        return rel, base / f"{candidate}.md"

    def capture(self, text: str, title: str | None = None) -> dict:
        """Create a note in the wiki inbox from raw captured text."""
        self._guard_write()
        title = title or (text.strip().splitlines() or ["Untitled"])[0][:80]
        slug = slugify(title)
        page_id, dest = self._unique_dest("inbox", slug)
        meta = {
            "title": title,
            "created": time.strftime("%Y-%m-%d"),
            "source": "capture",
        }
        self._atomic_write(dest, render_frontmatter(meta) + "\n" + text.strip() + "\n")
        return {"page_id": page_id, "title": title, "path": str(dest)}

    def import_page(self, content: str, title: str, folder: str = "imported") -> dict:
        """Import external markdown as a page under `folder`."""
        self._guard_write()
        slug = slugify(title)
        page_id, dest = self._unique_dest(folder, slug)
        meta_in, body = parse_frontmatter(content)
        meta = {
            "title": meta_in.get("title", title),
            "created": time.strftime("%Y-%m-%d"),
            "source": meta_in.get("source", "import"),
        }
        if "tags" in meta_in:
            meta["tags"] = meta_in["tags"]
        self._atomic_write(dest, render_frontmatter(meta) + "\n" + body.strip() + "\n")
        return {"page_id": page_id, "title": meta["title"], "path": str(dest)}

    def enhance(self, page_id: str, related_provider=None) -> dict:
        """Deterministic enhancement: refresh a '## Related' wikilink section.

        `related_provider` lets a scoped caller supply similar pages from a
        wider READ scope (own + inherited) while the write stays local.
        Idempotent: the section is replaced, not appended twice.
        """
        self._guard_write()
        page = self.get(page_id)
        if page is None:
            return {"error": f"page not found: {page_id}", "page_id": page_id}
        related = (related_provider or self.find_similar)(page_id)
        body = re.sub(r"\n## Related\n(?:.*\n?)*\Z", "", page.body).rstrip("\n")
        if related:
            links = "\n".join(f"- [[{r['page_id']}]] ({r.get('wiki', 'self')})"
                              for r in related[:3])
            body = f"{body}\n\n## Related\n{links}\n"
        else:
            body += "\n"
        self._atomic_write(page.path, render_frontmatter(page.meta) + body)
        return {"page_id": page_id, "related_count": min(len(related), 3)}

    def regenerate(self) -> dict:
        """Rebuild index.md — a grouped listing of every page in this wiki."""
        self._guard_write()
        pages = [p for p in self.pages() if p.page_id != "index"]
        groups: dict[str, list[Page]] = {}
        for page in pages:
            folder = page.page_id.rsplit("/", 1)[0] if "/" in page.page_id else "."
            groups.setdefault(folder, []).append(page)
        lines = ["# Index", "", f"_{len(pages)} pages. Auto-generated — do not edit._", ""]
        for folder in sorted(groups):
            lines.append(f"## {folder if folder != '.' else 'root'}")
            for page in sorted(groups[folder], key=lambda p: p.page_id):
                lines.append(f"- [[{page.page_id}]] — {page.title}")
            lines.append("")
        self._atomic_write(self.root / "index.md", "\n".join(lines))
        return {"pages_indexed": len(pages)}

    def deliver(self, page_id: str) -> dict:
        """Export a page to the wiki's _deliver/ staging folder."""
        self._guard_write()
        page = self.get(page_id)
        if page is None:
            return {"error": f"page not found: {page_id}", "page_id": page_id}
        dest = self.root / "_deliver" / f"{page.path.stem}.md"
        # _deliver is inside the root, so the boundary check still applies.
        dest = self._inside_root(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
        tmp.write_text(render_frontmatter(page.meta) + page.body, encoding="utf-8")
        os.replace(tmp, dest)
        return {"page_id": page_id, "delivered_to": str(dest), "content": page.body}

    # ------------------------------------------------------------------ #
    # Introspection                                                       #
    # ------------------------------------------------------------------ #

    def health(self) -> dict:
        problems = []
        if not self.root.is_dir():
            problems.append(f"wiki root missing: {self.root}")
        elif not self.readonly and not os.access(self.root, os.W_OK):
            problems.append(f"wiki root not writable: {self.root}")
        tmp_litter = [str(p) for p in self.root.rglob(".*.tmp")] if self.root.is_dir() else []
        if tmp_litter:
            problems.append(f"{len(tmp_litter)} orphan tmp files (crashed writer?)")
        frontmatter_errors = 0
        for path in self._page_files():
            text = path.read_text(encoding="utf-8", errors="replace")
            if text.startswith("---\n") and text.find("\n---\n", 4) == -1:
                frontmatter_errors += 1
        if frontmatter_errors:
            problems.append(f"{frontmatter_errors} pages with unterminated frontmatter")
        return {
            "ok": not problems,
            "problems": problems,
            "root": str(self.root),
            "readonly": self.readonly,
        }

    def stats(self) -> dict:
        pages = self.pages()
        folders = sorted({p.page_id.rsplit("/", 1)[0] for p in pages if "/" in p.page_id})
        return {
            "pages": len(pages),
            "words": sum(len(_tokens(p.body)) for p in pages),
            "folders": folders,
            "last_modified": max((p.mtime for p in pages), default=0.0),
            "root": str(self.root),
        }

    def skills(self) -> dict:
        """List vault skills from skills-lock.json (vault root), if present."""
        lock = self.vault_root / "skills-lock.json"
        if not lock.is_file():
            return {"skills": [], "source": None}
        try:
            data = json.loads(lock.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as exc:
            return {"skills": [], "source": str(lock), "error": str(exc)}
        if isinstance(data, dict):
            names = sorted(data.get("skills", data).keys()) \
                if isinstance(data.get("skills", data), dict) else data.get("skills", [])
        else:
            names = data
        return {"skills": names, "source": str(lock)}
