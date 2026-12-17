"""Resolve YouTube channels to channel id, name, X handle and latest videos (public pages and feeds only)."""
import json, re, sys, urllib.request, html
HANDLES = """rileybrownai duncanrogoff Chase-H-AI brevinandkd aiDotEngineer BenAI92 AILABS-393 TheNextNewThingAI DavidOndrej intheworldofai leonvanzyl nateherk mattpocockuk theo RobShocks julia-rosenberg betterstack ZacharyLLM ColeMedin wearenocode JulianGoldieSEO NetworkChuck nickvasiles austin.marchese airevolutionx Convology Corbin_Brown EricWTech channel:UCfJT_eYDTmDE-ovKaxVE1ig AlexFinnOfficial aiadvantage affiliatemarketingdude buildinpublic AhrefsCom jonocatliff ambitious1z neilpatel nicksaraev NateBJones RoboNuggets indydevdan""".split()
UA = {"User-Agent": "Mozilla/5.0", "Accept-Language": "en-AU,en;q=0.9"}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
        return r.read().decode("utf-8", "ignore")
out = []
for h in HANDLES:
    url = f"https://www.youtube.com/channel/{h[8:]}" if h.startswith("channel:") else f"https://www.youtube.com/@{h}"
    rec = {"handle": h, "url": url}
    try:
        page = get(url)
        m = re.search(r'<meta itemprop="identifier" content="(UC[\w-]{22})"', page) or re.search(r'"externalId":"(UC[\w-]{22})"', page)
        rec["channel_id"] = m.group(1) if m else None
        n = re.search(r'<meta property="og:title" content="([^"]*)"', page)
        rec["name"] = html.unescape(n.group(1)) if n else None
        xs = re.findall(r'(?:x|twitter)\.com(?:%2F|\?/)([A-Za-z0-9_]{2,15})', page)
        bad = {"intent", "share", "home", "i", "search", "hashtag", "YouTube", "youtube", "TeamYouTube"}
        rec["x_candidates"] = sorted({x for x in xs if x not in bad})
        subs = re.search(r'"(\d[\d.,]*[KMB]?) subscribers"', page)
        rec["subscribers_text"] = subs.group(1) if subs else None
        if rec["channel_id"]:
            feed = get(f"https://www.youtube.com/feeds/videos.xml?channel_id={rec['channel_id']}")
            vids = []
            for e in re.findall(r"<entry>(.*?)</entry>", feed, re.S):
                vids.append({"id": re.search(r"<yt:videoId>(.*?)</yt:videoId>", e).group(1),
                             "title": html.unescape(re.search(r"<title>(.*?)</title>", e).group(1)),
                             "published": re.search(r"<published>(.*?)</published>", e).group(1)[:10]})
            rec["videos"] = vids
    except Exception as ex:
        rec["error"] = f"{type(ex).__name__}: {ex}"
    out.append(rec)
    print(h, rec.get("channel_id"), rec.get("name"), rec.get("x_candidates"), len(rec.get("videos", [])), rec.get("error", ""), file=sys.stderr)
json.dump({"read": sys.argv[1], "creators": out}, open("creators-raw.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
