"""Independent checks of pairing, risk sets, indexing and residual terms."""
import csv
from pathlib import Path
from statistics import mean, stdev
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import analyze_emergency_study as study


def rows(name):
    with (ROOT / f"reports/emergency-{name}-v1.csv").open(newline="") as stream:
        return list(csv.DictReader(stream))


class EmergencyStudyTests(unittest.TestCase):
    def test_ratio_is_pooled_and_paired(self):
        ratio = study.rate([0, 1, 2], [0, 1, 3])
        self.assertEqual(ratio[0], .75)
        self.assertEqual(study.contrast(ratio, ratio)[2:], (0, 0, 0, 0))
        with self.assertRaises(ValueError):
            study.rate([0], [0])

    def test_nonmonotone_and_boundary_crossings(self):
        self.assertEqual(study.crossings([0., 1., 0.], 0.), [(0., 0., 0.), (.2, .2, .2)])
        self.assertEqual(study.crossings([0., 1., 0.], .5), [(0., .1, .05), (.1, .2, .15)])
        self.assertFalse(study.crossings([1., 1.], 0.))

    def test_replication_level_intervals(self):
        data = rows("replications")
        self.assertEqual({(int(r["seed"]), int(r["run"])) for r in data},
                         {(seed, run) for seed in study.SEEDS for run in range(60)})
        self.assertEqual(len(data), 780)
        grid = rows("score-grid")
        self.assertEqual(len(grid), 7 * 36 * 3)
        for r in grid:
            key = r["setting"]
            if r["mode"] != "live" or key not in study.DETAILS:
                continue
            differences = [float(b[r["arm"] + "_" + key]) - float(b["current_" + key]) for b in data]
            self.assertAlmostEqual(mean(differences), float(r["difference"]), places=8)
            self.assertAlmostEqual(stdev(differences) / len(differences)**.5, float(r["mc_se"]), places=8)
            self.assertAlmostEqual(mean(differences) - 1.96 * stdev(differences) / len(differences)**.5,
                                   float(r["lower95"]), places=8)

    def test_accounting_and_routing(self):
        accounting = rows("accounting")
        for arm in study.ARMS[1:]:
            d = {r["component"]: float(r["difference"]) for r in accounting if r["arm"] == arm}
            self.assertAlmostEqual(d["full"], d["directNet"] + d["laterNet"] + d["shadowSurcharge"]
                                   + d["grantIncrement"] + d["pressureAndIncidence"], places=8)
        values = {(r["arm"], r["outcome"]): float(r["alternative"]) for r in rows("outcomes")
                  if r["environment"] == "weighted" and r["setting"] == study.FULL}
        for arm in study.ARMS[1:]:
            self.assertAlmostEqual(values[arm, "relief"], values[arm, "reliefOnly"] + values[arm, "both"])
            self.assertAlmostEqual(values[arm, "accelerated"], values[arm, "acceleratedOnly"] + values[arm, "both"])
            self.assertAlmostEqual(values[arm, "relief"], values[arm, "requests"] * values[arm, "requestRelief"]
                                   + values[arm, "outsideRelief"])
        self.assertEqual(values["restraint_rule", "relief"], 0)
        self.assertGreater(values["restraint_rule", "acceleratedOnly"], 0)
        self.assertGreater(values["written_rule", "reliefOnly"], 0)
        self.assertEqual(values["automatic_rule", "relief"], values["automatic_rule", "affirmed"])
        self.assertEqual(values["automatic_rule", "reversed"], 0)

    def test_fixed_history_penalty_thresholds(self):
        self.assertEqual(study.penalty_threshold([1, 1], [0, 0], 0, .18)[0], "flat")
        self.assertEqual(study.penalty_threshold([1, 1], [-1, -1], 0, .18)[0], "outside")
        # Correlated intercepts and slopes have a deterministic root in both blocks.
        status, root, se, *_ = study.penalty_threshold([.1, .2], [-1, -2], 0, .18)
        self.assertEqual(status, "within")
        self.assertAlmostEqual(root, .1)
        self.assertAlmostEqual(se, 0.)
        accounting = {(r["arm"], r["component"]): float(r["difference"]) for r in rows("accounting")}
        for r in rows("penalty-thresholds"):
            a, b, bound = map(float, [r["intercept"], r["slope"], r["maximum"]])
            end = "withoutLater" if r["varied"] == "shadowSurcharge" else "withoutLaterOrShadow"
            self.assertAlmostEqual(a + b * bound, accounting[r["arm"], end], places=8)
            if r["location"] == "within":
                root = float(r["penalty"])
                self.assertLessEqual(0., root)
                self.assertLessEqual(root, bound)
                self.assertAlmostEqual(a + b * root, float(r["target"]), places=8)
            else:
                self.assertFalse(r["penalty"])
