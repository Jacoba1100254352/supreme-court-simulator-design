"""Independent row-level verification of manuscript precision and denominators."""
import csv
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "paper/scripts"))
import emergency_exhibits as exhibits


def data(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


class ExhibitTests(unittest.TestCase):
    def test_exhibits_match_estimates(self):
        for path, content in exhibits.build().items():
            self.assertEqual(path.read_bytes(), content.encode())

    def test_ledger_anchors_and_intervals(self):
        cache = {}
        seen = set()
        for r in data(ROOT / "paper/emergency-estimates.csv"):
            self.assertNotIn(r["estimateID"], seen)
            seen.add(r["estimateID"])
            path = ROOT / r["source"]
            if path not in cache:
                cache[path] = data(path)
            source = cache[path][int(r["csvRecord"]) - 1]
            if r["exhibit"] == "version":
                self.assertEqual(r["difference"], source["downstream"])
                self.assertFalse(r["mcSE"])
                continue
            self.assertEqual(r["arm"], source["arm"])
            self.assertEqual(r["denominator"], source.get("denominator", "cases"))
            self.assertEqual(r["setting"], source.get("setting", "full path"))
            self.assertEqual(r["endpoint"], source.get("outcome", source.get("component", "disruption")))
            for k in ("control", "alternative", "difference", "lower95", "upper95"):
                self.assertEqual(r[k], source[k])
            d = float(r["difference"])
            self.assertAlmostEqual(float(r["alternative"]) - float(r["control"]), d, places=8)
            self.assertAlmostEqual(d - 1.96*float(r["mcSE"]), float(r["lower95"]), places=8)
            self.assertAlmostEqual(d + 1.96*float(r["mcSE"]), float(r["upper95"]), places=8)
        self.assertGreater(len(seen), 100)
