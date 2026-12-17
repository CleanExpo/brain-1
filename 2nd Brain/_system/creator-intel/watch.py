"""List videos each creator published after the last capture. Free: public RSS only, no Exa.

Usage: py -3 watch.py [--offline FEED_DIR]   exit 0 = nothing new, 1 = new videos, 2 = error
"""
import json, re, sys, html, urllib.request, pathlib

HERE = pathlib.Path(__file__).parent

def parse_feed(xml):
    out = []
    for e in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        out.append({"id": re.search(r"<yt:videoId>(.*?)</yt:videoId>", e).group(1),
                    "title": html.unescape(re.search(r"<title>(.*?)</title>", e).group(1)),
                    "published": re.search(r"<published>(.*?)</published>", e).group(1)[:10]})
    return out

def new_videos(creator, feed, floor=None):
    # floor = the fixed date tracking began (creators.json "tracking_since"). It never moves,
    # so a video skipped by the per-run read cap stays listed until it is read (seen_ids).
    # latest_video is only a fallback for registries without a floor: as a moving cursor it
    # silently dropped every unread video older than the newest one read (114 on 15/12/2026).
    seen = {u.rsplit("=", 1)[1] for u in creator.get("capture_targets", [])}
    seen |= set(creator.get("seen_ids", []))
    since = floor or creator.get("latest_video") or "0000"
    return [v for v in feed if v["id"] not in seen and v["published"] >= since
            and "#short" not in v["title"].lower()]

def fetch(cid, offline):
    if offline:
        return (pathlib.Path(offline) / f"{cid}.xml").read_text(encoding="utf-8")
    req = urllib.request.Request(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}",
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "ignore")

def main(argv):
    offline = argv[argv.index("--offline") + 1] if "--offline" in argv else None
    reg = json.loads((HERE / "creators.json").read_text(encoding="utf-8"))
    found, errors = 0, 0
    for c in reg["creators"]:
        try:
            vids = new_videos(c, parse_feed(fetch(c["channel_id"], offline)), reg.get("tracking_since"))
        except Exception as ex:
            errors += 1
            print(f"ERROR {c['handle']}: {type(ex).__name__}: {ex}")
            continue
        for v in vids:
            found += 1
            print(f"NEW {c['handle']} {v['published']} https://www.youtube.com/watch?v={v['id']} {v['title']}")
    print(f"{found} new videos, {errors} feeds failed, {len(reg['creators'])} creators checked")
    return 2 if errors else (1 if found else 0)

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
