import runpy
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills"
metrics = runpy.run_path(str(ROOT / "paid-media-performance-optimization/scripts/metrics.py"))["metrics"]
check = runpy.run_path(str(ROOT / "marketing-conversion-tracking/scripts/check_events.py"))["check"]


class PaidMarketing(unittest.TestCase):
    def test_linkedin_crm(self):
        report = runpy.run_path(str(ROOT / "linkedin-ads-management/scripts/reconcile.py"))["report"]
        forms = [("c", "ad", "r1", "a"), ("c", "ad", "r2", "b"), ("other", "ad", "r3", "x")]
        stages = [("a", "MQL"), ("b", "MQL"), ("a", "SQL"), ("x", "SQL")]
        wins = [("a", "d1", 200000), ("x", "d2", 70000)]
        result = report("c", 50000, forms * 2, stages * 2, wins * 2)
        self.assertEqual(result, dict(responses=2, leads=2, mql=2, sql=1, wins=1,
                                      revenue_minor=200000, cpl_minor="25000.00", roas="4.00"))
        with self.assertRaisesRegex(ValueError, "conflicting deal"):
            report("c", 50000, forms, stages, wins + [("a", "d1", 1)])
        with self.assertRaisesRegex(ValueError, "conflicting form"):
            report("c", 50000, forms + [("c", "ad", "r1", "b")], stages, wins)
        empty = report("c", 0, [], [], [])
        self.assertIsNone(empty["roas"])
        self.assertIsNone(empty["cpl_minor"])

    def test_metrics(self):
        self.assertEqual(metrics("500", 200, 20, "2000", "800", 10),
                         dict(CPC="2.50", CPA="25.00", ROAS="4.00", CAC="80.00"))
        self.assertEqual(metrics("0", 0, 0, "0", None, 0), dict.fromkeys(["CPC", "CPA", "ROAS", "CAC"]))
        self.assertIsNone(metrics("500", conversions=20, customers=10)["CAC"])
        self.assertEqual(metrics("1.005", clicks=1)["CPC"], "1.01")
        for invalid in ("-1", "NaN", "Infinity"):
            with self.assertRaises(ValueError):
                metrics(invalid)

    def test_deduplication(self):
        event = dict(dataset="demo", name="Purchase", id="a", currency="BRL",
                     minor_units=1000, consent=True, confirmed=True)
        events = [dict(event, source="browser"), dict(event, source="server"),
                  dict(event, consent=False), dict(event, confirmed=False), dict(event, dataset="other")]
        self.assertEqual(check(events), dict(unique=2, duplicates=1, blocked=2))
        for changes in (dict(id=""), dict(currency="EUR"), dict(minor_units=2000)):
            with self.assertRaises(ValueError):
                check([event, dict(event, **changes)])


if __name__ == "__main__":
    unittest.main()
