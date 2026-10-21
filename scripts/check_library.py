"""Restoration World library check: every knowledge note added since BASE must be a sourced, evidence-graded note that
says where it sits in the 4-year apprenticeship and what it feeds in the game.

Usage: python scripts/check_library.py [--base SHA] [--control] [--urls] [--min-domain N] [--min-total N]

Checks each note added under Wiki/knowledge/ since --base (git diff --diff-filter=A), skipping _domain.md and index.md:
  - frontmatter: title, slug (= file name), domain (= its top folder), source_type, url (http), retrieved (YYYY-MM-DD),
    evidence_grade (A-F + 1-6), jurisdiction (a non-empty list), game (a non-empty list of GAME kinds),
    apprentice_year (1-4), status;
  - sections: "## Key claims" with at least 5 bullets, "## In the game" with at least 2 bullets, "## Links";
  - quotes: no blockquote over 40 words; a note on a standard (source_type standard) quotes nothing, since standard
    text is copyright (own words and clause numbers only);
  - each domain folder holding a new note has _domain.md with an "## Open gaps" section and an index.md that links
    every note in the folder.
--min-domain / --min-total: each domain with new notes holds at least N new notes / at least N new notes in all.
--urls: every new note's frontmatter url answers (2xx, 3xx, or 401/403/405/429 from a live server); 404, 410, DNS
  failure or timeout is dead.
--folder Wiki/knowledge/<domain>[/<sub>]: check every note in that folder instead (committed or not).
--control: plants one defect per rule in a scratch note and fails unless each is reported (and a known-dead URL is
  reported dead when --urls is also given).
Exit 0 = pass, 1 = a check failed, 2 = could not run.
"""
import os
import re
import shutil
import ssl
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

KNOW = "Wiki/knowledge/"
# donectl runs recipes with a system-only PATH, so fall back to Git for Windows' standard location.
GIT = shutil.which("git") or "C:/Program Files/Git/cmd/git.exe"
BASE = "0d60c7737"  # parent of the #37 squash merge on main; 55e040a was lost in that squash
GAME = {"hazard", "decision", "staff-skill", "scenario", "insurance-rule", "client-trait", "curriculum", "equipment",
        "regulation", "business-rule", "building-model"}
REQUIRED = ["title", "slug", "domain", "source_type", "url", "retrieved", "evidence_grade", "jurisdiction", "game",
            "apprentice_year", "status"]
SKIP = {"_domain.md", "index.md"}
DEAD_URL = "https://github.com/CleanExpo/this-repo-does-not-exist-rw-library-control"


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).split("\n"):
        k = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if k:
            v = k.group(2).split(" #")[0].strip()
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
            else:
                v = v.strip("'\"")
            out[k.group(1)] = v
    return out


def section(text, head):
    m = re.search(r"^## " + re.escape(head) + r"[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def note_problems(path, text):
    """Problems with one note, each naming its rule."""
    p = []
    name = os.path.basename(path)
    fm = frontmatter(text)
    if fm is None:
        return [f"{path}: no frontmatter"]
    for k in REQUIRED:
        if k not in fm or fm[k] in ("", []):
            p.append(f"{path}: frontmatter missing {k}")
    if fm.get("slug") and fm["slug"] + ".md" != name:
        p.append(f"{path}: slug {fm['slug']} is not the file name")
    rel = path.replace("\\", "/").split(KNOW, 1)[-1]
    if fm.get("domain") and rel.split("/")[0] != fm["domain"]:
        p.append(f"{path}: domain {fm['domain']} is not its folder {rel.split('/')[0]}")
    if fm.get("url") and not str(fm["url"]).startswith("http"):
        p.append(f"{path}: url is not a web address")
    if fm.get("retrieved") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(fm["retrieved"])):
        p.append(f"{path}: retrieved is not YYYY-MM-DD")
    if fm.get("evidence_grade") and not re.fullmatch(r"[A-F][1-6]", str(fm["evidence_grade"])):
        p.append(f"{path}: evidence_grade {fm['evidence_grade']} is not A1..F6")
    for k in ("jurisdiction", "game"):
        if k in fm and not isinstance(fm[k], list):
            p.append(f"{path}: {k} is not a list")
    if isinstance(fm.get("game"), list):
        bad = [g for g in fm["game"] if g not in GAME]
        if bad:
            p.append(f"{path}: game kinds {bad} not in {sorted(GAME)}")
    if fm.get("apprentice_year") and str(fm["apprentice_year"]) not in ("1", "2", "3", "4"):
        p.append(f"{path}: apprentice_year {fm['apprentice_year']} is not 1-4")
    for head, least in (("Key claims", 5), ("In the game", 2)):
        body = section(text, head)
        n = 0 if body is None else len(re.findall(r"^\s*(?:[-*]|\d+\.)\s+\S", body, re.M))
        if n < least:
            p.append(f"{path}: section '{head}' has {n} bullets, needs {least}")
    if section(text, "Links") is None:
        p.append(f"{path}: no '## Links' section")
    quotes = [ln for ln in text.split("\n") if ln.startswith(">")
              and not re.match(r">\s*\*\*(Source|Evidence grade|Jurisdiction)", ln)]
    for q in quotes:
        if len(q[1:].split()) > 40:
            p.append(f"{path}: quote over 40 words")
            break
    if fm.get("source_type") == "standard" and quotes:
        p.append(f"{path}: quotes a standard (own words and clause numbers only)")
    return p


def folder_problems(folder, names):
    p = []
    dom = os.path.join(folder, "_domain.md")
    if not os.path.exists(dom):
        p.append(f"{folder}: no _domain.md")
    elif section(open(dom, encoding="utf-8").read(), "Open gaps") is None:
        p.append(f"{folder}: _domain.md has no '## Open gaps' section")
    idx = os.path.join(folder, "index.md")
    text = open(idx, encoding="utf-8").read() if os.path.exists(idx) else None
    if text is None:
        p.append(f"{folder}: no index.md")
    else:
        for n in names:
            stem = n[:-3]
            if f"[[{stem}]]" not in text and f"({stem}.md)" not in text and f"[[{stem}|" not in text:
                p.append(f"{folder}: index.md does not link {stem}")
    return p


def url_dead(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (rw-library-check)"})
    ctx = None
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
                return None if r.status < 400 else f"HTTP {r.status}"
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 405, 429):
                return None
            if e.code in (404, 410):
                return f"HTTP {e.code}"
            last = f"HTTP {e.code}"
        except Exception as e:  # DNS failure, timeout, TLS
            last = type(e).__name__
            # An expired or untrusted certificate still means a live server: ask again without certificate checks,
            # and the page counts only if it then answers.
            if isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError) and ctx is None:
                ctx = ssl._create_unverified_context()
                last = "certificate rejected"
    return last


def added_notes(base):
    out = subprocess.run([GIT, "diff", "--name-only", "--diff-filter=A", base, "HEAD", "--", KNOW],
                         capture_output=True, text=True)
    if out.returncode != 0:
        return None
    return [f for f in out.stdout.split("\n") if f.endswith(".md") and os.path.basename(f) not in SKIP]


GOOD = """---
title: "Control"
slug: control-note
domain: control
source_type: guidance
url: "https://www.safeworkaustralia.gov.au/"
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU]
game: [hazard, decision]
apprentice_year: 1
status: draft
---

# Control

## Key claims
- a
- b
- c
- d
- e

## In the game
- x
- y

## Links
- l
"""


def controls(check_urls):
    cases = {
        "missing evidence grade": (GOOD.replace("evidence_grade: B2\n", ""), "missing evidence_grade"),
        "bad grade": (GOOD.replace("B2", "Z9"), "not A1..F6"),
        "no apprentice year": (GOOD.replace("apprentice_year: 1\n", ""), "missing apprentice_year"),
        "year 5": (GOOD.replace("apprentice_year: 1", "apprentice_year: 5"), "not 1-4"),
        "unknown game kind": (GOOD.replace("[hazard, decision]", "[hazard, vibes]"), "game kinds"),
        "four claims": (GOOD.replace("- e\n", ""), "'Key claims' has 4"),
        "no game section": (GOOD.replace("## In the game\n- x\n- y\n", ""), "'In the game' has 0"),
        "slug not file name": (GOOD.replace("slug: control-note", "slug: other"), "not the file name"),
        "long quote": (GOOD.replace("## Links", "> " + "word " * 41 + "\n\n## Links"), "quote over 40"),
        "quoted standard": (GOOD.replace("source_type: guidance", "source_type: standard")
                            .replace("## Links", "> short line\n\n## Links"), "quotes a standard"),
        "no url": (GOOD.replace('url: "https://www.safeworkaustralia.gov.au/"\n', ""), "missing url"),
    }
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        folder = os.path.join(tmp, KNOW, "control")
        os.makedirs(folder)
        path = os.path.join(folder, "control-note.md")
        if note_problems(path, GOOD):
            bad.append("baseline: a correct note was reported: %s" % note_problems(path, GOOD))
        for label, (text, needle) in cases.items():
            found = [x for x in note_problems(path, text) if needle in x]
            print(f"control {label}: {'caught' if found else 'NOT CAUGHT'}")
            if not found:
                bad.append(f"control not caught: {label}")
        open(path, "w", encoding="utf-8").write(GOOD)
        fp = folder_problems(folder, ["control-note.md"])
        print(f"control folder without _domain.md and index.md: {'caught' if len(fp) == 2 else 'NOT CAUGHT'}")
        if len(fp) != 2:
            bad.append("control not caught: folder without _domain.md and index.md")
        open(os.path.join(folder, "_domain.md"), "w", encoding="utf-8").write("# d\n\n## Open gaps\n- g\n")
        open(os.path.join(folder, "index.md"), "w", encoding="utf-8").write("# i\n")
        fp = folder_problems(folder, ["control-note.md"])
        print(f"control index missing a note: {'caught' if any('does not link' in x for x in fp) else 'NOT CAUGHT'}")
        if not any("does not link" in x for x in fp):
            bad.append("control not caught: index missing a note")
    if check_urls:
        dead = url_dead(DEAD_URL)
        print(f"control dead url: {'caught (' + dead + ')' if dead else 'NOT CAUGHT'}")
        if not dead:
            bad.append("control not caught: dead url")
        if url_dead("https://www.safeworkaustralia.gov.au/"):
            bad.append("control baseline: a live url was reported dead")
    return bad


def main(argv):
    base, min_domain, min_total = BASE, 0, 0
    for i, a in enumerate(argv):
        if a == "--base":
            base = argv[i + 1]
        if a == "--min-domain":
            min_domain = int(argv[i + 1])
        if a == "--min-total":
            min_total = int(argv[i + 1])
    notes = added_notes(base)
    if "--folder" in argv:  # an agent checking its own uncommitted folder
        folder = argv[argv.index("--folder") + 1].replace("\\", "/").rstrip("/")
        notes = [folder + "/" + n for n in sorted(os.listdir(folder)) if n.endswith(".md") and n not in SKIP]
    if notes is None:
        print(f"could not list notes added since {base}")
        return 2
    problems = []
    by_folder = {}
    for f in notes:
        problems += note_problems(f, open(f, encoding="utf-8").read().replace("\r\n", "\n"))
        by_folder.setdefault(os.path.dirname(f), []).append(os.path.basename(f))
    by_domain = {}
    for folder, names in by_folder.items():
        problems += folder_problems(folder, [n for n in os.listdir(folder) if n.endswith(".md") and n not in SKIP])
        dom = folder.split(KNOW, 1)[1].split("/")[0]
        by_domain[dom] = by_domain.get(dom, 0) + len(names)
    for dom, n in sorted(by_domain.items()):
        print(f"{dom}: {n} new notes")
        if n < min_domain:
            problems.append(f"{dom}: {n} new notes, needs {min_domain}")
    if len(notes) < min_total:
        problems.append(f"{len(notes)} new notes in all, needs {min_total}")
    if "--urls" in argv:
        for f in notes:
            fm = frontmatter(open(f, encoding="utf-8").read().replace("\r\n", "\n")) or {}
            dead = url_dead(str(fm.get("url", ""))) if str(fm.get("url", "")).startswith("http") else None
            if dead:
                problems.append(f"{f}: url {fm.get('url')} is dead ({dead})")
    if "--control" in argv:
        problems += controls("--urls" in argv)
    for x in problems:
        print("FAIL:", x)
    print(f"LIBRARY CHECK: {'PASS' if not problems else 'FAIL'} ({len(notes)} new notes, {len(problems)} problems)")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
