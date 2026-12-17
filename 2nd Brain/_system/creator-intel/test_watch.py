import unittest, watch

FEED = """<feed><entry><yt:videoId>NEW1</yt:videoId><title>Fresh &amp; new</title><published>2026-12-05T00:00:00</published></entry>
<entry><yt:videoId>OLD1</yt:videoId><title>Already read</title><published>2026-12-02T00:00:00</published></entry>
<entry><yt:videoId>SH1</yt:videoId><title>Quick tip #shorts</title><published>2026-12-06T00:00:00</published></entry>
<entry><yt:videoId>ANCIENT</yt:videoId><title>Old upload</title><published>2026-01-01T00:00:00</published></entry></feed>"""
C = {"handle": "x", "latest_video": "2026-12-02", "capture_targets": ["https://www.youtube.com/watch?v=OLD1"]}

class T(unittest.TestCase):
    def test_parse_unescapes(self):
        self.assertEqual(watch.parse_feed(FEED)[0]["title"], "Fresh & new")
    def test_only_new_long_form(self):
        self.assertEqual([v["id"] for v in watch.new_videos(C, watch.parse_feed(FEED))], ["NEW1"])
    def test_planted_read_video_not_reported(self):
        c = dict(C, seen_ids=["NEW1"])
        self.assertEqual(watch.new_videos(c, watch.parse_feed(FEED)), [])
    def test_no_history_reports_everything_long_form(self):
        ids = [v["id"] for v in watch.new_videos({"handle": "y"}, watch.parse_feed(FEED))]
        self.assertEqual(ids, ["NEW1", "OLD1", "ANCIENT"])

    def test_unread_video_behind_moved_cursor_still_reported(self):
        # A run read only the newest video (cap) and moved latest_video forward.
        # The older unread one, published after tracking began, must come back.
        feed = """<feed><entry><yt:videoId>READ2</yt:videoId><title>Newest, read</title><published>2026-12-12T00:00:00</published></entry>
<entry><yt:videoId>MISSED</yt:videoId><title>Skipped by the cap</title><published>2026-12-08T00:00:00</published></entry>
<entry><yt:videoId>PRE</yt:videoId><title>Before tracking began</title><published>2026-11-20T00:00:00</published></entry></feed>"""
        c = {"handle": "z", "latest_video": "2026-12-12", "seen_ids": ["READ2"]}
        ids = [v["id"] for v in watch.new_videos(c, watch.parse_feed(feed), floor="2026-12-03")]
        self.assertEqual(ids, ["MISSED"])

if __name__ == "__main__":
    unittest.main()
