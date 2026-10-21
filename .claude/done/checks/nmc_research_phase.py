#!/usr/bin/env python3
"""Done check for the Nexus Mission Control research phase (work w_a4d6fc248d4e).

Usage: nmc_research_phase.py pages|vendors|consolidation|recall|hub
Exit 0 only when the named criterion holds. Written before the research ran.
"""
import json
import os
import re
import subprocess
import sys

VAULT = os.path.expanduser("~/2nd Brain/2nd Brain")
AREA = os.path.join(VAULT, "Wiki", "nexus-mission-control")
VENDOR = os.path.join(VAULT, "Wiki", "vendor-docs")

PAGES = [
    "01-market-idea-to-live-products.md",
    "02-orchestration-multi-machine.md",
    "03-model-fabric.md",
    "04-token-economy.md",
    "05-knowledge-second-brain.md",
    "06-quality-gates-live-proof.md",
    "07-safety-governance.md",
    "08-telemetry-cost.md",
    "09-founder-cockpit-ux.md",
    "10-contrarian-delete-list.md",
]
NEW_VENDORS = {"deepseek.md": "deepseek.com", "xai.md": "x.ai", "mistral.md": "mistral.ai"}
DUPLICATES = ["mission control", "intake", "decompos", "task queue", "model rout",
              "review runner", "kill switch", "docs fetch"]

# question -> filename substring the single best hit must come from
QUESTIONS = {
    "which products already sell idea to live autonomous coding": "01-market",
    "how do Devin and Factory compare to our pipeline": "01-market",
    "build vs adopt for multi-machine agent scheduling": "02-orchestration",
    "Temporal or Inngest or Vercel Workflow for our mesh": "02-orchestration",
    "which model vendors and context limits for the model fabric": "03-model-fabric",
    "subscription vs API terms for using Claude and Codex in a harness": "03-model-fabric",
    "how much does prompt caching save on tokens": "04-token-economy",
    "token economy batch API and small model triage savings": "04-token-economy",
    "best practice for agent docs retrieval llms.txt versus RAG": "05-knowledge",
    "second brain retrieval one section at a time": "05-knowledge",
    "how to prove a change is live before marking done": "06-quality-gates",
    "smoke test by deployed commit SHA and canary": "06-quality-gates",
    "autonomy levels and kill switch for agents": "07-safety",
    "one tap founder approval for merge and deploy": "07-safety",
    "per machine per model spend tracking and quota APIs": "08-telemetry",
    "cost telemetry dashboard for agent runs": "08-telemetry",
    "what should the one box founder cockpit look like": "09-founder-cockpit",
    "what would make Mission Control fail and what to delete": "10-contrarian",
    "which duplicate implementation survives consolidation": "11-consolidation",
    "DeepSeek developer docs models and pricing": "deepseek",
}


def words(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def check_pages():
    bad = []
    for p in PAGES:
        path = os.path.join(AREA, p)
        if not os.path.isfile(path):
            bad.append(p + ": missing"); continue
        t = words(path)
        urls = set(re.findall(r"https?://[^\s)\]>\"']+", t))
        if not t.startswith("---") or not re.search(r"^updated:\s*2026-", t, re.M):
            bad.append(p + ": no frontmatter updated: date")
        if len(urls) < 5:
            bad.append("%s: %d distinct source URLs (<5)" % (p, len(urls)))
        if len(t.split()) < 400:
            bad.append("%s: %d words (<400)" % (p, len(t.split())))
    return bad


def check_vendors():
    bad = []
    for f, domain in NEW_VENDORS.items():
        path = os.path.join(VENDOR, f)
        if not os.path.isfile(path):
            bad.append(f + ": missing"); continue
        t = words(path)
        n = len(set(u for u in re.findall(r"https?://[^\s)\]>\"']+", t) if domain in u))
        if n < 3:
            bad.append("%s: %d official %s URLs (<3)" % (f, n, domain))
        if not re.search(r"^updated:\s*2026-", t, re.M):
            bad.append(f + ": no updated: date")
    return bad


def check_consolidation():
    path = os.path.join(AREA, "11-consolidation-recommendations.md")
    if not os.path.isfile(path):
        return ["11-consolidation-recommendations.md missing"]
    t = words(path).lower()
    return ["no row for duplicate: " + d for d in DUPLICATES if d not in t]


def check_hub():
    path = os.path.join(AREA, "index.md")
    if not os.path.isfile(path):
        return ["area index.md missing"]
    t = words(path)
    want = PAGES + ["11-consolidation-recommendations.md", "12-canonical-brain-tree.md"]
    bad = [p + ": not in area index" for p in want if p[:-3] not in t]
    wiki_index = words(os.path.join(VAULT, "Wiki", "index.md"))
    if "nexus-mission-control/index" not in wiki_index:
        bad.append("Wiki/index.md does not link nexus-mission-control/index")
    return bad


def check_recall():
    bad = []
    brain = os.path.join(VAULT, "_system", "brain.js")
    for q, want in QUESTIONS.items():
        r = subprocess.run(["node", brain, "find", q, "--json"], capture_output=True, text=True, timeout=60)
        hit = ""
        try:
            hit = json.loads(r.stdout).get("file") or ""
        except Exception:
            hit = "<unparseable rc=%d>" % r.returncode
        if want not in hit:
            bad.append("%r -> %s (want *%s*)" % (q, hit, want))
    print("recall %d/%d" % (len(QUESTIONS) - len(bad), len(QUESTIONS)))
    return bad


if __name__ == "__main__":
    fn = {"pages": check_pages, "vendors": check_vendors, "consolidation": check_consolidation,
          "recall": check_recall, "hub": check_hub}[sys.argv[1]]
    problems = fn()
    for p in problems:
        print("FAIL", p)
    print("PASS" if not problems else "%d problem(s)" % len(problems))
    sys.exit(1 if problems else 0)
