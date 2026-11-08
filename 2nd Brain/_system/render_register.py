#!/usr/bin/env python3
"""Render the Website Operating System Piece Register.

Reads the JSON the register workflow wrote (register/L*.json, journeys/J*.json,
critic.json, verify/verdicts.json) and renders:
  <out>/website-os-piece-register-<date>.md            hub page
  <out>/website-os-register-L<nn>-<layer>-<date>.md    one page per layer
  <out>/website-os-journey-J<n>-<name>-<date>.md       one page per journey
  <out>/website-os-register.json                       merged machine register
Usage: python3 -I render_register.py <scratch dir> <out dir> [--date YYYY-MM-DD]
Exit 0 on render; the audit script decides pass or fail separately.
"""
import glob
import json
import os
import re
import sys

REQUIRED_TEXT = [
    "name", "lives_at", "purpose", "state", "check",
    "customer_sees_on_failure", "fix_or_owner", "status", "priority",
]
REQUIRED_LIST = ["evidence", "failure_modes"]
VALID_STATUS = {"known", "partial", "unknown"}


def as_list(x):
    if x is None:
        return []
    if isinstance(x, list):
        return [str(i).strip() for i in x if str(i).strip()]
    s = str(x).strip()
    return [s] if s else []


def text(x):
    if x is None:
        return ""
    if isinstance(x, (list, dict)):
        return json.dumps(x, ensure_ascii=False)
    return str(x).strip()


def load_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:  # noqa: BLE001
        return {"_error": f"{path}: {e}"}


def layer_key_from_name(fname):
    m = re.match(r"L(\d\d)-([a-z0-9-]+)\.json$", os.path.basename(fname))
    return (m.group(1), m.group(2)) if m else (None, None)


def title_of(slug):
    return slug.replace("-", " ").capitalize()


def normalise_entry(e, layer_nn):
    n = {}
    n["id"] = text(e.get("id")) or f"L{layer_nn}-unnamed"
    for k in REQUIRED_TEXT:
        n[k] = text(e.get(k))
    for k in REQUIRED_LIST + ["depends_on", "depended_by"]:
        n[k] = as_list(e.get(k))
    n["check_watched_failing"] = bool(e.get("check_watched_failing", False))
    ocp = e.get("on_customer_path", None)
    n["on_customer_path"] = bool(ocp) if ocp is not None else None
    n["status"] = n["status"].lower() if n["status"] else ""
    n["priority"] = n["priority"].upper() if n["priority"] else ""
    n["notes"] = as_list(e.get("notes"))
    return n


def blank_fields(e):
    """The charter's seven fields; a blank on a known or partial entry is a defect."""
    blanks = []
    for k in REQUIRED_TEXT:
        if not e.get(k):
            blanks.append(k)
    for k in REQUIRED_LIST:
        if not e.get(k):
            blanks.append(k)
    if not e.get("depends_on") and not e.get("depended_by"):
        blanks.append("depends_on/depended_by")
    if e.get("on_customer_path") is None:
        blanks.append("on_customer_path")
    if e.get("status") not in VALID_STATUS:
        blanks.append("status(invalid)")
    if e.get("check") and e["check"].strip().upper() == "NONE" and e.get("status") == "known":
        blanks.append("check(NONE but status known)")
    if e.get("evidence") and e.get("status") == "known":
        ev = " ".join(e["evidence"]).lower()
        if "model knowledge" in ev or ev.startswith("lead:") or " lead:" in ev:
            blanks.append("evidence(lead or model knowledge but status known)")
    return blanks


def md_escape(s):
    return s.replace("|", "\\|")


def render_entry(e, contested):
    path_tag = "customer path" if e["on_customer_path"] else ("not on customer path" if e["on_customer_path"] is False else "customer path unknown")
    head = f"### {e['id']}: {e['name'] or 'unnamed'} ({e['priority'] or 'P?'}, {e['status'] or 'status?'}, {path_tag})"
    lines = [head, ""]
    lines.append(f"- Lives at: {e['lives_at'] or 'BLANK'}")
    lines.append(f"- Purpose: {e['purpose'] or 'BLANK'}")
    lines.append(f"- State: {e['state'] or 'BLANK'}")
    if e["evidence"]:
        lines.append("- Evidence:")
        for ev in e["evidence"]:
            lines.append(f"  - {ev}")
    else:
        lines.append("- Evidence: BLANK")
    wf = "watched failing: yes" if e["check_watched_failing"] else "watched failing: no, so not yet a control"
    lines.append(f"- Check: {e['check'] or 'BLANK'} ({wf})")
    lines.append(f"- Failure modes: {'; '.join(e['failure_modes']) if e['failure_modes'] else 'BLANK'}")
    lines.append(f"- Customer sees on failure: {e['customer_sees_on_failure'] or 'BLANK'}")
    lines.append(f"- Fix or owner: {e['fix_or_owner'] or 'BLANK'}")
    lines.append(f"- Depends on: {', '.join(e['depends_on']) if e['depends_on'] else 'none recorded'}; depended by: {', '.join(e['depended_by']) if e['depended_by'] else 'none recorded'}")
    for n in e["notes"]:
        lines.append(f"- Note: {n}")
    c = contested.get(e["id"])
    if c:
        lines.append(f"- CONTESTED by the refuters on {c['date']}: {c['text']}")
    b = blank_fields(e)
    if b and e["status"] != "unknown":
        lines.append(f"- DEFECT: blank or invalid fields: {', '.join(b)}")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    scratch, out = sys.argv[1], sys.argv[2]
    date = "2026-10-24"
    if "--date" in sys.argv:
        date = sys.argv[sys.argv.index("--date") + 1]
    os.makedirs(out, exist_ok=True)

    layers = {}
    errors = []
    for f in sorted(glob.glob(os.path.join(scratch, "register", "L*.json"))):
        nn, slug = layer_key_from_name(f)
        if not nn:
            continue
        data = load_json(f)
        if "_error" in data:
            errors.append(data["_error"])
            continue
        entries = [normalise_entry(e, nn) for e in data.get("entries", []) if isinstance(e, dict)]
        layers[nn] = {
            "nn": nn, "slug": slug, "title": title_of(slug), "file": os.path.basename(f),
            "repo_sha_seen": text(data.get("repo_sha_seen")) or "not probed",
            "entries": entries,
            "unknowns": data.get("unknowns", []) if isinstance(data.get("unknowns"), list) else [],
            "sources_opened": as_list(data.get("sources_opened")),
            "not_looked_at": as_list(data.get("not_looked_at")),
        }

    critic = load_json(os.path.join(scratch, "critic.json")) if os.path.exists(os.path.join(scratch, "critic.json")) else {}
    if "_error" in critic:
        errors.append(critic["_error"])
        critic = {}
    for me in critic.get("missing_entries", []) or []:
        if not isinstance(me, dict):
            continue
        eid = text(me.get("id"))
        m = re.match(r"L(\d\d)-", eid)
        nn = m.group(1) if m else None
        if nn and nn in layers:
            e = normalise_entry(me, nn)
            e["status"] = e["status"] or "unknown"
            e["notes"].append("added by the completeness critic")
            layers[nn]["entries"].append(e)
    mislabelled = {}
    for ml in critic.get("mislabelled", []) or []:
        if isinstance(ml, dict) and ml.get("entry_id"):
            mislabelled[text(ml["entry_id"])] = text(ml.get("correction") or ml.get("reason") or "evidence is a lead or model knowledge")
    for L in layers.values():
        for e in L["entries"]:
            if e["id"] in mislabelled:
                if e["status"] == "known":
                    e["status"] = "partial"
                e["notes"].append(f"critic: {mislabelled[e['id']]}")

    contested = {}
    vpath = os.path.join(scratch, "verify", "verdicts.json")
    verdicts = load_json(vpath) if os.path.exists(vpath) else []
    if isinstance(verdicts, dict) and "_error" in verdicts:
        errors.append(verdicts["_error"])
        verdicts = []
    for v in verdicts if isinstance(verdicts, list) else []:
        if v.get("contested"):
            corr = "; ".join(f"{x.get('evidence','')} Correction: {x.get('correction','')}" for x in v.get("votes", []) if x.get("refuted"))
            contested[text(v.get("entry_id"))] = {"date": date, "text": corr[:900]}
    for L in layers.values():
        for e in L["entries"]:
            if e["id"] in contested and e["status"] == "known":
                e["status"] = "partial"

    journeys = []
    for f in sorted(glob.glob(os.path.join(scratch, "journeys", "J*.json"))):
        data = load_json(f)
        if "_error" in data:
            errors.append(data["_error"])
            continue
        m = re.match(r"J(\d)-([a-z0-9-]+)\.json$", os.path.basename(f))
        journeys.append({"n": m.group(1) if m else "?", "slug": m.group(2) if m else "journey", "data": data, "file": os.path.basename(f)})

    all_ids = {e["id"] for L in layers.values() for e in L["entries"]}

    # per-layer pages
    hub_rows = []
    p0_unknown_on_path = []
    defects = []
    for nn in sorted(layers):
        L = layers[nn]
        page = f"website-os-register-L{nn}-{L['slug']}-{date}"
        known = sum(1 for e in L["entries"] if e["status"] == "known")
        partial = sum(1 for e in L["entries"] if e["status"] == "partial")
        unknown = sum(1 for e in L["entries"] if e["status"] == "unknown")
        uop = [e for e in L["entries"] if e["status"] == "unknown" and e["on_customer_path"]]
        for e in L["entries"]:
            b = blank_fields(e)
            if b and e["status"] != "unknown":
                defects.append((e["id"], b))
            if e["status"] == "unknown" and e["on_customer_path"] and e["priority"] == "P0":
                p0_unknown_on_path.append(e)
        hub_rows.append((nn, L["title"], page, len(L["entries"]), known, partial, unknown, len(uop)))
        lines = [
            "---", "type: wiki", f"updated: {date}", "---", "",
            f"# Website OS Piece Register, layer {nn}: {L['title']} ({date})", "",
            f"Part of [[website-os-piece-register-{date}]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on {date} from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: {L['repo_sha_seen']}). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.", "",
            f"Counts: {len(L['entries'])} pieces; known {known}, partial {partial}, unknown {unknown}; unknown on a customer path {len(uop)}.", "",
            "## Pieces", "",
        ]
        for e in sorted(L["entries"], key=lambda x: (x["priority"] or "P9", x["id"])):
            lines.append(render_entry(e, contested))
        if L["unknowns"]:
            lines += ["## Pieces that should exist but were not found", ""]
            for u in L["unknowns"]:
                if isinstance(u, dict):
                    lines.append(f"- {text(u.get('name'))}: {text(u.get('why_it_should_exist'))} (looked: {text(u.get('where_looked'))})")
                else:
                    lines.append(f"- {text(u)}")
            lines.append("")
        if L["not_looked_at"]:
            lines += ["## Not looked at by this pass", ""] + [f"- {x}" for x in L["not_looked_at"]] + [""]
        if L["sources_opened"]:
            lines += ["## Sources opened", ""] + [f"- {x}" for x in L["sources_opened"]] + [""]
        with open(os.path.join(out, page + ".md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    # journey pages
    jrows = []
    for J in journeys:
        d = J["data"]
        page = f"website-os-journey-J{J['n']}-{J['slug']}-{date}"
        steps = d.get("steps", []) if isinstance(d.get("steps"), list) else []
        unknown_steps = sum(1 for s in steps if text(s.get("status")).lower() == "unknown")
        bad_ids = sorted({p for s in steps for p in as_list(s.get("pieces")) if p not in all_ids})
        jrows.append((J["n"], text(d.get("journey")), page, len(steps), unknown_steps, len(bad_ids)))
        lines = [
            "---", "type: wiki", f"updated: {date}", "---", "",
            f"# Website OS customer journey J{J['n']}: {text(d.get('journey'))} ({date})", "",
            f"Part of [[website-os-piece-register-{date}]]. Every handover is its own step with its own check. A step marked unknown has no piece or no check behind it yet; the purchase it belongs to is shown as coming, not sold, until it is known.", "",
            f"Counts: {len(steps)} steps; unknown {unknown_steps}; piece ids named that do not exist in the register: {len(bad_ids)}.", "",
            "## Steps", "",
        ]
        for s in steps:
            n = text(s.get("n"))
            lines.append(f"### Step {n}: {text(s.get('name'))} ({text(s.get('actor'))}; {text(s.get('status')) or 'status?'})")
            lines.append("")
            lines.append(f"- Pieces: {', '.join(as_list(s.get('pieces'))) or 'none named'}")
            lines.append(f"- Check: {text(s.get('check')) or 'BLANK'}")
            lines.append(f"- Owner: {text(s.get('owner')) or 'BLANK'}")
            lines.append(f"- Customer sees: {text(s.get('customer_sees')) or 'BLANK'}")
            lines.append(f"- Failure path: {text(s.get('failure_path')) or 'BLANK'}")
            lines.append("")
        gaps = d.get("gaps", []) if isinstance(d.get("gaps"), list) else []
        if gaps:
            lines += ["## Gaps (no piece exists yet)", ""]
            for g in gaps:
                if isinstance(g, dict):
                    lines.append(f"- Step {text(g.get('step'))}: {text(g.get('what_is_missing'))}. Proposed piece: {text(g.get('proposed_piece'))}")
                else:
                    lines.append(f"- {text(g)}")
            lines.append("")
        if bad_ids:
            lines += ["## Piece ids named here that the register does not hold", ""] + [f"- {b}" for b in bad_ids] + [""]
        probs = [p for p in (critic.get("journey_step_problems") or []) if J["n"] in text(p)]
        if probs:
            lines += ["## Problems the critic found", ""] + [f"- {text(p)}" for p in probs] + [""]
        with open(os.path.join(out, page + ".md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    # hub
    total = sum(r[3] for r in hub_rows)
    known_t = sum(r[4] for r in hub_rows)
    partial_t = sum(r[5] for r in hub_rows)
    unknown_t = sum(r[6] for r in hub_rows)
    uop_t = sum(r[7] for r in hub_rows)
    hub = [
        "---", "type: wiki", f"updated: {date}", "---", "",
        f"# Website OS Piece Register ({date})", "",
        f"The register the [[website-operating-system-charter-2026-10-24]] calls for: every piece of a Unite-Group website, across eleven layers, with the seven fields, plus the three customer journeys. Website module of [[nexus-os]]. Built on {date} by the register workflow (eleven layer agents, three journey agents, one completeness critic, two refuters per load-bearing claim). State facts on the layer pages are REPLACED when they change; this hub is regenerated by the renderer, never hand-edited.", "",
        "## The rule", "",
        "A piece the system does not know is a defect, not a surprise. The site cannot be called ready while an unknown sits on a customer path. A blank field on a known or partial piece is a defect. A check nobody has watched fail is not yet a control.", "",
        "## Counts", "",
        f"Pieces {total}: known {known_t}, partial {partial_t}, unknown {unknown_t}. Unknown on a customer path: {uop_t}. Blank-field defects: {len(defects)}. Missing layer files: {11 - len(layers)}.", "",
        "| Layer | Pieces | Known | Partial | Unknown | Unknown on customer path | Page |", "|---|---|---|---|---|---|---|",
    ]
    for r in hub_rows:
        hub.append(f"| {r[0]} {r[1]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | [[{r[2]}]] |")
    for nn in [f"{i:02d}" for i in range(1, 12)]:
        if nn not in layers:
            hub.append(f"| {nn} (no file) | 0 | 0 | 0 | 0 | 0 | layer file missing: the agent skipped or died; rerun it |")
    hub += ["", "## Customer journeys", "", "| Journey | Steps | Unknown steps | Bad piece ids | Page |", "|---|---|---|---|---|"]
    for r in jrows:
        hub.append(f"| J{r[0]} {md_escape(r[1])} | {r[3]} | {r[4]} | {r[5]} | [[{r[2]}]] |")
    hub += ["", "## P0 unknowns on a customer path (fix or decide before anything is sold)", ""]
    if p0_unknown_on_path:
        for e in p0_unknown_on_path:
            hub.append(f"- {e['id']}: {e['name']}. {e['state'] or ''} Owner: {e['fix_or_owner'] or 'unassigned'}")
    else:
        hub.append("- none recorded")
    hub += ["", "## Contested claims (a refuter disagreed; the layer page carries the correction)", ""]
    if contested:
        for k, c in contested.items():
            hub.append(f"- {k}: {c['text'][:300]}")
    else:
        hub.append("- none, or verification did not run (see verify/verdicts.json)")
    hub += ["", "## Blank-field defects", ""]
    if defects:
        for d in defects[:200]:
            hub.append(f"- {d[0]}: {', '.join(d[1])}")
        if len(defects) > 200:
            hub.append(f"- and {len(defects) - 200} more; see website-os-register.json")
    else:
        hub.append("- none")
    hub += ["", "## Self-audit", "",
            "Run before any release or any claim of readiness:", "",
            "```", 'python3 -I "$HOME/2nd Brain/2nd Brain/_system/website-os-register-audit.py" "$HOME/2nd Brain/2nd Brain/_system/website-os-register.json"', "```", "",
            "Exit 0 only when no blank field and no unknown on a customer path remain. It was watched failing on purpose on a fixture before first use (see the Outcome note for the run).", ""]
    if errors:
        hub += ["## Files the renderer could not read", ""] + [f"- {x}" for x in errors] + [""]
    with open(os.path.join(out, f"website-os-piece-register-{date}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(hub))

    machine = {
        "written": date,
        "layers": {nn: {"title": L["title"], "repo_sha_seen": L["repo_sha_seen"], "entries": L["entries"], "unknowns": L["unknowns"]} for nn, L in layers.items()},
        "journeys": [{"n": J["n"], "slug": J["slug"], "data": J["data"]} for J in journeys],
        "contested": contested,
        "render_errors": errors,
    }
    with open(os.path.join(out, "website-os-register.json"), "w", encoding="utf-8") as f:
        json.dump(machine, f, ensure_ascii=False, indent=1)
    print(f"rendered layers={len(layers)} journeys={len(journeys)} pieces={total} known={known_t} partial={partial_t} unknown={unknown_t} unknown_on_path={uop_t} defects={len(defects)} errors={len(errors)}")


if __name__ == "__main__":
    main()
