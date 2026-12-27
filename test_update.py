import unittest
from datetime import datetime, timedelta, timezone

from update import MOSCOW, build_feed, forecast, short_practice


class FeedTest(unittest.TestCase):
    def test_midnight_and_new_year(self):
        for start in ("2026-12-27", "2026-12-31"):
            with self.subTest(start=start):
                before = datetime.fromisoformat(start + "T20:59:59+00:00")
                previous = build_feed(before)
                current = build_feed(before + timedelta(seconds=1))
                key = (before.date() + timedelta(days=1)).isoformat()
                self.assertEqual(previous["date_iso"], start)
                self.assertEqual(current["date_iso"], key)
                self.assertEqual(previous["by_date"][key], current["widget_text"])
                self.assertEqual(len(previous["by_date"]), 7)
                self.assertEqual(previous, build_feed(before.astimezone(MOSCOW)))

    def test_daily_text(self):
        now = datetime(2026, 12, 1, tzinfo=timezone.utc)
        for offset in range(62):
            moment = now + timedelta(days=offset)
            key = moment.date().isoformat()
            with self.subTest(day=key):
                data = build_feed(moment)
                self.assertEqual(data["date_iso"], key)
                self.assertEqual(data["widget_text"], data["by_date"][key])
                self.assertLessEqual(len(data["widget_text"]), 195)
                self.assertTrue(data["widget_text"].startswith(moment.strftime("%d.%m") + " · "))
                for name, value in forecast[key].items():
                    self.assertEqual(data[name], value)
                if key in short_practice:
                    self.assertIn(short_practice[key], data["widget_text"])

    def test_missing_date_never_reuses_previous_forecast(self):
        last = datetime.fromisoformat(max(forecast)).replace(tzinfo=MOSCOW)
        self.assertEqual(list(build_feed(last)["by_date"]), [max(forecast)])
        missing = build_feed(last + timedelta(days=1))
        self.assertIn("пока не подготовлен", missing["widget_text"])
        self.assertEqual(missing["by_date"], {})
