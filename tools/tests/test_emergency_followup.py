"""Procedural ordering and coverage checks. Never assign follow-up outcomes to the proposed sample."""
import csv
from datetime import date
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import build_emergency_followup as audit


class SourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = audit.read(audit.DATA / "procedure-examples.csv")
        cls.events = audit.history(cls.rows)

    def test_calendar_relief_and_decision_are_separate(self):
        stay = self.events["texas-stay"]
        self.assertEqual((stay["formal"], stay["interimEffect"]), ("denied", "none"))
        self.assertIn("calendar", stay["meritsStep"])
        self.assertEqual(self.events["texas-merits"]["meritsStep"], "judgment")
        wire = self.events["wire"]
        self.assertEqual((wire["interimEffect"], wire["meritsStep"]), ("vacatur", "none"))
        self.assertEqual(self.events["deferred"]["formal"], "open")
        self.assertEqual(self.events["partial"]["interimEffect"], "limited_stay")
        self.assertEqual(self.events["deadline"]["interimEffect"], "uncertain")
        self.assertEqual(self.events["mandate"]["formal"], "dismissed_moot")
        self.assertEqual(self.events["mandate"]["interimEffect"], "mandate_withheld")
        self.assertEqual(self.events["moot"]["formal"], "denied_moot")

    def test_administrative_and_substantive_clocks(self):
        def days(name):
            row = self.events[name]
            return (date.fromisoformat(row["through"]) - date.fromisoformat(row["date"])).days
        self.assertEqual(sum(days(k) for k in ("admin1", "admin2", "admin3")), 15)
        self.assertEqual(self.events["admin-end"]["formal"], "denied")
        self.assertEqual(days("idaho-stay"), 174)
        self.assertEqual(self.events["idaho-dig"]["meritsStep"], "dismissed_improvidently_granted")
        self.assertNotIn("through", self.events["wire"])
        with self.assertRaises(ValueError):
            audit.history([*self.rows, dict(self.events["wire"], event="bad", supersedes="dvd")])
        with self.assertRaises(ValueError):
            audit.history([dict(self.events["admin1"], formal="granted")])
        with self.assertRaises(ValueError):
            audit.history([dict(self.events["texas-stay"], interimEffect="stay")])

    def test_writing_is_not_automatically_court_reasoning(self):
        for name, expected in (("dvd", "none_stated"), ("dvd-scope", "explained"),
                               ("bare-cite", "bare_citation"), ("ssa", "standard_and_conclusion")):
            self.assertEqual(self.events[name]["separateWriting"], "yes")
            self.assertEqual(self.events[name]["courtReason"], expected)
        self.assertEqual(self.events["wire"]["voteNote"], "yes")
        self.assertEqual(self.events["wire"]["separateWriting"], "no")

    def test_linkage_and_blanks(self):
        products, _ = audit.products()
        for file, content in products.items():
            self.assertEqual(file.read_bytes(), content)
        for r in ("a", "b"):
            rows = audit.read(audit.REVIEW / f"reader-{r}.csv")
            self.assertEqual(len({(x["request"], x["horizon"]) for x in rows}), 120)
            for row in rows:
                self.assertFalse(any(v for k, v in list(row.items())[6:]))
        by_id = audit.read(audit.REPORTS / "emergency-request-index-v1.csv")
        self.assertEqual(sum(r["sourceDay"] == r["proposedDay"] for r in by_id), 240)
        by_docket = {r["docket"]: r for r in by_id}
        for d1, d2 in (("24A1059", "25A326"), ("23A1002", "23A994"), ("23A814", "23A815")):
            self.assertNotEqual(by_docket[d1]["request"], by_docket[d2]["request"])
            self.assertEqual(by_docket[d1]["provisionalGroup"], by_docket[d2]["provisionalGroup"])
        self.assertEqual(by_docket["23-7136"]["proposedDay"], "2024-04-04")
        self.assertEqual(len({r["request"] for r in by_id if r["docket"] == "23-411"}), 1)
        self.assertEqual(sum(1 for x in by_docket.values() if x["reviewFlag"].startswith("partial")), 3)

    def test_bounds_and_dependence(self):
        self.assertEqual(audit.bounded_rate([("a", 4, None)]), (0, 1, None))
        self.assertEqual(audit.bounded_rate([("a", 2, 1), ("b", 1, 0), ("b", 1, None)]), (.5, .75, None))
        self.assertEqual(audit.bounded_rate([("a", 1, 0), ("a", 1, 0), ("b", 2, 1)]), (.5, .5, .5))
        with self.assertRaises(ValueError):
            audit.bounded_rate([])
