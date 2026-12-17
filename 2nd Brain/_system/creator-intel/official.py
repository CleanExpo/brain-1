"""List new official Anthropic changelog entries since the last run. Free: public RSS only.

Usage: py -3 official.py [--offline FILE] [--mark]
  --mark  record the listed entries as seen (run after they are written into the refresh note)
exit 0 = nothing new, 1 = new entries, 2 = error
"""
import json, re, sys, html, urllib.request, pathlib, email.utils

HERE = pathlib.Path(__file__).parent
FEED = "https://claude.com/changelog/rss.xml"
STATE = HERE / "official-seen.json"

def parse(xml):
    out = []
    for it in re.findall(r"<item>(.*?)</item>", xml, re.S):
        link = re.search(r"<link>(.*?)</link>", it).group(1).strip()
        title = html.unescape(re.search(r"<title>(.*?)</title>", it, re.S).group(1).strip())
        when = email.utils.parsedate_to_datetime(re.search(r"<pubDate>(.*?)</pubDate>", it).group(1)).date().isoformat()
        out.append({"link": link, "title": title, "date": when})
    return out

def new_entries(items, state):
    seen = set(state.get("seen", []))
    since = state.get("tracking_since", "0000")
    return [i for i in items if i["link"] not in seen and i["date"] >= since]

def main(argv):
    try:
        if "--offline" in argv:
            xml = pathlib.Path(argv[argv.index("--offline") + 1]).read_text(encoding="utf-8")
        else:
            req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                xml = r.read().decode("utf-8", "ignore")
        items = parse(xml)
        if not items:
            raise ValueError("feed parsed to 0 entries")
    except Exception as ex:
        print(f"ERROR changelog feed: {type(ex).__name__}: {ex}")
        return 2
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    new = new_entries(items, state)
    for i in new:
        print(f"NEW {i['date']} {i['link']} {i['title']}")
    print(f"{len(new)} new changelog entries, {len(items)} in feed")
    if "--mark" in argv and new:
        state["seen"] = sorted(set(state.get("seen", [])) | {i["link"] for i in new})
        STATE.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    return 1 if new else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
