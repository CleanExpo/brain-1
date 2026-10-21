"""Restoration World library wave 1: the new knowledge domains and the two design sketches exist and are linked.

Usage: python scripts/check_rw_wave1.py [--control]
  - each DOMAINS folder under Wiki/knowledge/ has _domain.md (with "## Open gaps") and index.md, and the Academy index
    (Wiki/knowledge/index.md) and README.md name it;
  - Sketches/08-rw-knowledge-pipeline.md has the PIPELINE headings, Sketches/09-rw-apprenticeship-4-years.md the
    APPRENTICESHIP headings, and Sketches/index.md links both.
--control: runs the same checks on a scratch copy with one defect planted per rule and fails unless each is reported.
Exit 0 = pass, 1 = a check failed.
"""
import os
import shutil
import sys
import tempfile

DOMAINS = ["electrical-solar", "plumbing-gas", "whs-chemicals", "insurance-claims", "property-management",
           "occupant-welfare", "game-design", "training-recognition"]
SKETCHES = {
    "Sketches/08-rw-knowledge-pipeline.md": ["## Discover", "## Store", "## Recall", "## Skills", "## Hooks",
                                             "## Game export", "## Rabbit holes"],
    "Sketches/09-rw-apprenticeship-4-years.md": ["## Year 1", "## Year 2", "## Year 3", "## Year 4",
                                                 "## Football Manager layers", "## Two trades", "## Rabbit holes"],
}


def read(root, rel):
    p = os.path.join(root, rel)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None


def problems(root):
    out = []
    index, readme = read(root, "Wiki/knowledge/index.md") or "", read(root, "Wiki/knowledge/README.md") or ""
    for d in DOMAINS:
        dom = read(root, f"Wiki/knowledge/{d}/_domain.md")
        if dom is None or "## Open gaps" not in dom:
            out.append(f"{d}: no _domain.md with an Open gaps section")
        if read(root, f"Wiki/knowledge/{d}/index.md") is None:
            out.append(f"{d}: no index.md")
        if f"{d}/" not in index:
            out.append(f"{d}: not in the Academy index")
        if f"`{d}/`" not in readme:
            out.append(f"{d}: not in the README domain list")
    sk_index = read(root, "Sketches/index.md") or ""
    for rel, heads in SKETCHES.items():
        text = read(root, rel)
        if text is None:
            out.append(f"{rel}: missing")
            continue
        for h in heads:
            if f"\n{h}" not in text:
                out.append(f"{rel}: no '{h}' section")
        stem = os.path.basename(rel)[:-3]
        if f"[[{stem}]]" not in sk_index and f"({stem}.md)" not in sk_index:
            out.append(f"{rel}: not linked from Sketches/index.md")
    return out


def control():
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        for rel in ["Wiki/knowledge/index.md", "Wiki/knowledge/README.md", "Sketches/index.md"] + list(SKETCHES) + \
                [f"Wiki/knowledge/{d}/{f}" for d in DOMAINS for f in ("_domain.md", "index.md")]:
            if os.path.exists(rel):
                os.makedirs(os.path.join(tmp, os.path.dirname(rel)), exist_ok=True)
                shutil.copy(rel, os.path.join(tmp, rel))
        if problems(tmp):
            return ["control baseline: the scratch copy already fails; run the plain check first"]
        cases = [
            ("domain without _domain.md", lambda: os.remove(os.path.join(tmp, "Wiki/knowledge/plumbing-gas/_domain.md")),
             "plumbing-gas: no _domain.md"),
            ("Year 3 missing", lambda: rewrite(tmp, "Sketches/09-rw-apprenticeship-4-years.md", "\n## Year 3", "\n## Yr 3"),
             "no '## Year 3'"),
            ("Hooks missing", lambda: rewrite(tmp, "Sketches/08-rw-knowledge-pipeline.md", "\n## Hooks", "\n## Hook ideas"),
             "no '## Hooks'"),
            ("domain left out of the Academy index",
             lambda: rewrite(tmp, "Wiki/knowledge/index.md", "insurance-claims/", "insurance/"), "insurance-claims: not in"),
        ]
        for label, plant, needle in cases:
            plant()
            found = any(needle in x for x in problems(tmp))
            print(f"control {label}: {'caught' if found else 'NOT CAUGHT'}")
            if not found:
                bad.append(f"control not caught: {label}")
    return bad


def rewrite(root, rel, a, b):
    p = os.path.join(root, rel)
    t = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(t.replace(a, b))


if __name__ == "__main__":
    found = problems(".")
    if "--control" in sys.argv and not found:
        found += control()
    for x in found:
        print("FAIL:", x)
    print(f"RW WAVE 1 CHECK: {'PASS' if not found else 'FAIL'} ({len(found)} problems)")
    sys.exit(0 if not found else 1)
