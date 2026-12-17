import unittest, official

FEED = """<rss><channel>
<item><title>Voice &amp; more</title><link>https://claude.com/changelog/voice</link><pubDate>Tue, 15 Dec 2026 21:50:01 GMT</pubDate></item>
<item><title>Already seen</title><link>https://claude.com/changelog/seen</link><pubDate>Mon, 14 Dec 2026 10:00:00 GMT</pubDate></item>
<item><title>Before tracking</title><link>https://claude.com/changelog/old</link><pubDate>Mon, 30 Nov 2026 10:00:00 GMT</pubDate></item>
</channel></rss>"""

class T(unittest.TestCase):
    def test_parse_title_date(self):
        i = official.parse(FEED)[0]
        self.assertEqual((i["title"], i["date"]), ("Voice & more", "2026-12-15"))
    def test_only_unseen_since_floor(self):
        st = {"tracking_since": "2026-12-10", "seen": ["https://claude.com/changelog/seen"]}
        self.assertEqual([i["title"] for i in official.new_entries(official.parse(FEED), st)], ["Voice & more"])
    def test_no_state_lists_everything(self):
        self.assertEqual(len(official.new_entries(official.parse(FEED), {})), 3)

if __name__ == "__main__":
    unittest.main()
