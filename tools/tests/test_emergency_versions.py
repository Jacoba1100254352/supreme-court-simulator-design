"""Regression checks for historical replay, grant definitions and unmatched source units."""
import csv
from collections import Counter
from hashlib import sha256
import io
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/emergency_replay"))
import replay


def records(name):
    with (ROOT / "reports" / (name + ".csv")).open(newline="") as stream:
        return list(csv.DictReader(stream))


class EmergencyVersionTests(unittest.TestCase):
    def test_historical_sources_and_probe_fingerprints(self):
        spec = json.loads((replay.HERE / "versions.json").read_text())
        self.assertEqual(replay.digest(ROOT / replay.INPUT), spec["input_sha256"])
        table = records("emergency-historical-replay-v1")
        self.assertEqual(Counter(row["phase"] for row in table), Counter(original=390, relief_fix=390))
        with TemporaryDirectory() as work:
            src = Path(work) / "java"
            shutil.copytree(ROOT / replay.SOURCE, src)
            for phase in ("relief_fix", "original"):
                replay.restore(src, spec[phase])
                output = io.StringIO(newline="")
                writer = csv.DictWriter(output, fieldnames=list(table[0])[1:], extrasaction="ignore")
                writer.writeheader()
                writer.writerows(r for r in table if r["phase"] == phase)
                self.assertEqual(sha256(output.getvalue().encode()).hexdigest(), spec[phase][replay.PROBE])

    def test_campaign_denominators(self):
        data = records("constitutional-review-campaign-v2")
        self.assertEqual(len({(r["caseKey"], r["scenarioKey"]) for r in data}), 540)
        for row in data:
            self.assertEqual(row["emergencyGrantRate"], row["temporaryStayRate"])
            for name in ("emergencyGrantPerEmergencyStayDocket", "meritsAccelerationPerEmergencyStayDocket",
                         "emergencyGrantConditionalRate"):
                self.assertTrue(0 <= float(row[name]) <= 1)
            if row["scenarioKey"] == "emergency-restraint-court":
                self.assertEqual(float(row["emergencyGrantRate"]), 0)
                self.assertEqual(row["meritsAccelerationRate"], row["emergencyOrderRate"])

    def test_missing_endpoints_are_not_comparisons(self):
        dashboard = {r["simulatorMetric"]: r for r in records("pathway-validation-dashboard-v1")}
        for key in ("emergencyDownstreamEffect", "reasonedEmergencyOrderRate",
                    "meritsAccelerationPerEmergencyStayDocket", "emergencyOrderRate"):
            row = dashboard[key]
            self.assertEqual(row["validationUse"], "simulation_only")
            for field in ("sourceMetric", "sourceRange", "sourceTerms", "sourceKeys"):
                self.assertEqual(row[field], "")
        self.assertEqual(dashboard["emergencyGrantConditionalRate"]["denominatorCompatibility"],
                         "denominator_mismatch")
        calibration = [r for r in records("calibration-baseline") if r["sourceKey"] == "model-emergency-fallback"]
        self.assertEqual(len(calibration), 7)
        for r in records("calibration-baseline"):
            self.assertEqual(r["sourceMedian"] == "", r["sourceObservations"] == "0")
        self.assertTrue(all(r["sourceObservations"] == "0" and r["rangeBasis"] == "fallback" for r in calibration))
