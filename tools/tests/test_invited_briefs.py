"""Check the five exploratory recommendations without depending on the raw cache."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import invited_briefs as briefs


class InvitedBriefTests(unittest.TestCase):
    def test_filing_and_recommendation_have_separate_denominators(self):
        coded = briefs.verify()
        self.assertEqual({k: r["recommendation"] for k, r in coded.items()}, {
            "24-171": "grant", "24-181": "deny", "24-277": "deny", "24-345": "grant", "24-350": "grant",
        })
        self.assertEqual(coded["24-171"]["briefSha256"], coded["24-181"]["briefSha256"])
        self.assertEqual(coded["24-171"]["litigation"], coded["24-181"]["litigation"])
        self.assertNotEqual(coded["24-171"]["briefUrl"], coded["24-181"]["briefUrl"])
        self.assertFalse(any(r["priorityTier"] == "1_cvsg_brief" and r["pilotSelected"] == "yes"
                             for r in briefs.rows(briefs.QUEUE)))

    def test_later_merits_brief_cannot_substitute_for_invited_filing(self):
        original = briefs.rows

        def later_file(path):
            items = original(path)
            if path == briefs.CODING:
                next(row for row in items if row["docket"] == "24-345")["filing"] = "2025-09-03"
            return items

        with patch.object(briefs, "rows", side_effect=later_file), self.assertRaisesRegex(ValueError, "timing"):
            briefs.verify()
