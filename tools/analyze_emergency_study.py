"""Reduce paired court histories. Only the Python standard library is required."""
import argparse
from array import array
import csv
from itertools import groupby, product
from math import fsum, isfinite, sqrt
from pathlib import Path
from statistics import fmean

RUNS, MATTERS = 60, 48
SEEDS = tuple(20260501 + 10000019 * k for k in range(13))
N = len(SEEDS) * RUNS
ARMS = ("current", "writing_only", "written_rule", "automatic_rule", "restraint_rule",
        "written_package", "automatic_package", "restraint_package")
PRIMARY = ARMS[2:5]
FULL, ZERO, LATER = "10_10_10", "0_0_0", "no_later"
DETAILS = (FULL, ZERO, LATER)
DIAGONAL = tuple(f"{i}_{i}_{i}" for i in range(11))
GRID = sorted(set(DIAGONAL) | {f"{r}_{a}_{f}" for r, a, f in product((0, 5, 10), repeat=3)}) + [LATER]
HEADER = ("control", "alternative", "difference", "mc_se", "lower95", "upper95")
# Numerators are sums, even for continuous outcomes. Denominators are counts.
OUTCOMES = {
    **{name: "cases" for name in (
        "requests", "triggered", "relief", "shadow", "accelerated", "both", "reasons", "explanations",
        "disagreements", "reviewed", "invalidations", "affirmed", "reversed", "deferred", "laterCert",
        "claimants", "success", "equalStaySuccess", "protection", "compliance", "noncompliance", "cost",
        "disruption", "acceleratedOnly", "reliefOnly", "laterDisposition", "outsideRelief")},
    **{name: "requests" for name in (
        "requestRelief", "requestAccelerated", "requestBoth", "requestTriggered", "requestReasons",
        "requestReviewed", "requestDisruption", "requestCost", "requestSuccess", "requestNoncompliance",
        "requestCompliance", "requestProtection", "hypotheticalDays7")},
    "successGivenClaim": "claimants", "equalGivenClaim": "claimants", "requestSuccessGivenClaim": "requestClaimants",
    "reliefGivenTrigger": "triggered", "disruptionGivenTrigger": "triggered",
    "reliefOutside": "outside",
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def col(n=N):
    return array("d", [0]) * n


def subtract(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


def interval(estimate, influences):
    n = len(influences)
    mean = fmean(influences)
    se = sqrt(fsum((x - mean) ** 2 for x in influences) / (n * (n - 1)))
    return estimate, se, estimate - 1.96 * se, estimate + 1.96 * se


def paired(control, alternative):
    return fmean(control), fmean(alternative), *interval(
        fmean(alternative) - fmean(control), subtract(alternative, control))


def rate(numerator, denominator):
    # Linearize the ratio AFTER pooling the eight fixed environments within replication.
    mean_d = fmean(denominator)
    check(mean_d > 0, "Undefined risk set")
    q = fmean(numerator) / mean_d
    return q, [(n - q * d) / mean_d for n, d in zip(numerator, denominator, strict=True)]


def contrast(first, second):
    c, ci = first
    t, ti = second
    return c, t, *interval(t - c, subtract(ti, ci))


def save(directory, name, header, rows):
    def formatted(value):
        if isinstance(value, float):
            check(isfinite(value), f"Nonfinite estimate in {name}")
            return f"{0.0 if abs(value) < 5e-10 else value:.9f}"
        return value
    with (directory / f"emergency-{name}-v1.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            check(len(row) == len(header), f"Incorrect columns in {name}")
            writer.writerow(map(formatted, row))


def groups(path, settings, weights):
    seen = set()
    with path.open(newline="") as stream:
        reader = csv.reader(stream)
        names = next(reader)
        required = set(product(ARMS, settings))
        for key, group in groupby(reader, lambda row: tuple(row[:4])):
            seed, env, weight, run = key
            i = SEEDS.index(int(seed)) * RUNS + int(run)
            check(0 <= int(run) < RUNS and (i, env) not in seen, f"Duplicate block {key}")
            seen.add((i, env))
            w = float(weight)
            check(weights.setdefault(env, w) == w and w > 0, "Unstable environment weight")
            rows = list(group)
            check(len(rows) == len(required) and {(r[4], r[5]) for r in rows} == required, f"Incomplete {key}")
            yield i, env, w, names[6:], rows
    check(len(weights) == 8 and len(seen) == N * 8, f"Missing blocks in {path}")


def load_scores(path, weights):
    values = {(arm, setting, mode): col() for arm in ARMS for setting in GRID for mode in ("fixed", "live")}
    for i, _, w, _, rows in groups(path, GRID, weights):
        for row in rows:
            arm, setting = row[4:6]
            fixed, live = float(row[6]), float(row[7])
            check(0 <= fixed <= MATTERS and 0 <= live <= MATTERS, "Out-of-range disruption score")
            check(setting != FULL or fixed == live, "Original weights failed to replay")
            values[arm, setting, "fixed"][i] += w * fixed
            values[arm, setting, "live"][i] += w * live
    normalizer = fsum(weights.values()) * MATTERS
    for series in values.values():
        for i, score in enumerate(series):
            series[i] = score / normalizer
    return values


def read_histories(path, weights):
    by_env = {}
    for i, env, w, names, rows in groups(path, DETAILS, weights):
        group = by_env.setdefault(env, {})
        for row in rows:
            key = tuple(row[4:6])
            d = dict(zip(names, map(float, row[6:]), strict=True))
            check(d["cases"] == MATTERS and d["both"] <= min(d["relief"], d["accelerated"])
                  and 0 <= d["requestRelief"] <= d["requestTriggered"] <= d["requests"]
                  and d["requestRelief"] <= d["relief"] <= d["triggered"] <= MATTERS, "Risk sets disagree")
            d.update(acceleratedOnly=d["accelerated"]-d["both"], reliefOnly=d["relief"]-d["both"],
                     laterDisposition=d["affirmed"]+d["reversed"], successGivenClaim=d["success"],
                     equalGivenClaim=d["equalStaySuccess"], requestSuccessGivenClaim=d["requestSuccess"],
                     reliefGivenTrigger=d["relief"], disruptionGivenTrigger=d["disruption"],
                     hypotheticalDays7=d["requestRelief"]*7, outside=MATTERS-d["requests"],
                     outsideRelief=d["relief"]-d["requestRelief"], reliefOutside=d["relief"]-d["requestRelief"])
            if key not in group:
                group[key] = {name: col() for name in d}
            for name, value in d.items():
                group[key][name][i] = value
    total = fsum(weights.values())
    pooled = {}
    for key, counts in next(iter(by_env.values())).items():
        pooled[key] = {}
        for name in counts:
            columns = [by_env[env][key][name] for env in weights]
            pooled[key][name] = array("d", (sum(x * w for x, w in zip(row, weights.values())) / total
                                            for row in zip(*columns, strict=True)))
    return pooled, by_env


def crossings(points, level):
    result = []
    for i, value in enumerate(points):
        if value == level:
            result.append((i / 10, i / 10, i / 10))
        elif i and (value-level) * (points[i-1]-level) < 0:
            fraction = (level - points[i-1]) / (value - points[i-1])
            result.append(((i-1)/10, i/10, (i-1+fraction)/10))
    return result


def score_reports(out, scores, pooled):
    grid, thresholds, seeds, blocks = [], [], [], []
    half_widths = []
    for arm in ARMS[1:]:
        estimates = {}
        for setting in GRID:
            differences = {}
            for mode in ("fixed", "live"):
                control = scores["current", setting, mode]
                alternative = scores[arm, setting, mode]
                stats = paired(control, alternative)
                estimates[setting, mode] = stats[2]
                grid.append((arm, setting, mode, *stats))
                differences[mode] = subtract(alternative, control)
                if setting in DETAILS:
                    for k, seed in enumerate(SEEDS):
                        sl = slice(RUNS*k, RUNS*(k+1))
                        seeds.append((arm, setting, mode, seed, *paired(control[sl], alternative[sl])))
                    if mode == "live":
                        for key in ("current", arm):
                            series = pooled[key, setting]["disruption"]
                            check(all(abs(v / MATTERS - z) < 1e-12 for v, z in zip(series, scores[key, setting, mode])),
                                  "Inconsistent detailed histories")
                    if arm in PRIMARY and setting != LATER:
                        half_widths.append(1.96*stats[3])
            grid.append((arm, setting, "feedback_gap", *paired(differences["fixed"], differences["live"])))
        for mode in ("fixed", "live"):
            points = [estimates[setting, mode] for setting in DIAGONAL]
            for level in (-0.01, 0.0, 0.01):
                hits = crossings(points, level)
                for lo, hi, estimate in hits or [("", "", "")]:
                    thresholds.append((arm, mode, level, min(points), max(points), len(hits), lo, hi, estimate))
    for k, seed in enumerate(SEEDS):
        for run in range(RUNS):
            blocks.append((seed, run, *(scores[arm, setting, "live"][k*RUNS+run]
                                        for setting in DETAILS for arm in ARMS)))
    save(out, "score-grid", ("arm", "setting", "mode", *HEADER), grid)
    save(out, "thresholds", ("arm", "mode", "level", "minimum", "maximum", "crossings", "low", "high",
                             "linear_fraction"), thresholds)
    save(out, "seed-estimates", ("arm", "setting", "mode", "seed", *HEADER), seeds)
    save(out, "replications", ("seed", "run", *(arm+"_"+s for s in DETAILS for arm in ARMS)), blocks)
    print(f"Maximum primary 95% half-width {max(half_widths):.7f} ({N} paired blocks).")
    check(max(half_widths) <= 0.002, "Precision rule requires the prespecified extension")


def outcome_reports(out, pooled, by_env, weights):
    outcomes = []
    for env, table in [("weighted", pooled), *by_env.items()]:
        for setting in DETAILS:
            for name, denominator in OUTCOMES.items():
                if env != "weighted" and name not in ("disruption", "relief", "accelerated", "requestRelief",
                                                      "compliance", "noncompliance", "cost", "successGivenClaim"):
                    continue
                control = table["current", setting]
                baseline = rate(control[name], control[denominator])
                for arm in ARMS[1:]:
                    alternative = table[arm, setting]
                    estimate = rate(alternative[name], alternative[denominator])
                    outcomes.append((env, setting, name, denominator, arm, *contrast(baseline, estimate)))
    save(out, "outcomes", ("environment", "setting", "outcome", "denominator", "arm", *HEADER), outcomes)
    save(out, "environments", ("environment", "weight", "normalized", "replications", "matters", "requests"),
         [(e, w, w / fsum(weights.values()), N, N * MATTERS,
           int(sum(by_env[e]["current", FULL]["requests"]))) for e, w in weights.items()])


def exposure_threshold(control, alternative, duration=7.0):
    """Break-even days per alternative stay for equal days per eligible request."""
    check(duration > 0 and list(control["requests"]) == list(alternative["requests"]),
          "Exposure comparison requires positive duration and identical block eligibility")
    control_relief, other_relief = control["requestRelief"], alternative["requestRelief"]
    check(fsum(control_relief) > 0, "Baseline exposure must be positive")
    if fsum(other_relief) == 0:
        return "no_stays", "", "", "", ""
    days, influences = rate([duration * n for n in control_relief], other_relief)
    return "finite", *interval(days, influences)


def exposure_report(out, pooled):
    rows = []
    for arm in PRIMARY:
        control, other = pooled["current", FULL], pooled[arm, FULL]
        rows.append((arm, FULL, 7, *exposure_threshold(control, other)))
    save(out, "duration-thresholds",
         ("arm", "setting", "currentDaysPerStay", "status", "equalizingDaysPerStay",
          "mc_se", "lower95", "upper95"), rows)


def penalty_threshold(intercepts, slopes, target, maximum):
    """Fixed histories only. Compute the root and its paired delta-method uncertainty."""
    a, b = fmean(intercepts), fmean(slopes)
    if not b:
        return "flat", "", "", "", ""
    root = (target - a) / b
    if not 0 <= root <= maximum:
        return "outside", "", "", "", ""
    influence = [-(x + root*y - target) / b for x, y in zip(intercepts, slopes, strict=True)]
    return "within", *interval(root, influence)


def accounting(out, scores, pooled):
    # Exploratory fixed-path decomposition. Without discounts or later events, the largest
    # possible raw score is .56+.12+.18+.06=.92, so these two subtractions are exact.
    series = {}
    for arm in ARMS:
        reference = pooled[arm, FULL]
        base = scores[arm, LATER, "fixed"]
        shadow = [0.18 * v / MATTERS for v in reference["shadow"]]
        grant = [0.16 * v / MATTERS for v in reference["relief"]]
        residual = subtract(subtract(base, shadow), grant)
        check(min(residual) >= -1e-12, "Score decomposition out of range")
        series[arm] = {
            "full": scores[arm, FULL, "fixed"],
            "zero": scores[arm, ZERO, "fixed"],
            "withoutLater": base,
            "withoutLaterOrShadow": subtract(base, shadow),
            "pressureAndIncidence": residual,
            "shadowSurcharge": shadow,
            "grantIncrement": grant,
            "laterNet": subtract(scores[arm, ZERO, "fixed"], base),
            "directNet": subtract(scores[arm, FULL, "fixed"], scores[arm, ZERO, "fixed"]),
        }
    rows = [(arm, name, *paired(series["current"][name], values))
            for arm in ARMS[1:] for name, values in series[arm].items()]
    save(out, "accounting", ("arm", "component", *HEADER), rows)
    # Additional, exploratory thresholds. First vary the shadow-stage penalty with the
    # relief increment still present. Then vary relief alone with no shadow-stage term.
    thresholds = []
    for arm in PRIMARY:
        for varied, intercept, maximum in [
                ("shadowSurcharge", "withoutLaterOrShadow", .18),
                ("grantIncrement", "pressureAndIncidence", .16)]:
            a = subtract(series[arm][intercept], series["current"][intercept])
            b = [v / maximum for v in subtract(series[arm][varied], series["current"][varied])]
            for target in (-.010, 0., .010):
                thresholds.append((arm, varied, maximum, target, fmean(a), fmean(b),
                                   *penalty_threshold(a, b, target, maximum)))
    save(out, "penalty-thresholds", ("arm", "varied", "maximum", "target", "intercept", "slope",
                                     "location", "penalty", "mc_se", "lower95", "upper95"), thresholds)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=Path("out/emergency-study"))
    parser.add_argument("--reports", type=Path, default=Path("reports"))
    args = parser.parse_args()
    args.reports.mkdir(exist_ok=True, parents=True)
    weights = {}
    scores = load_scores(args.raw / "scores.csv", weights)
    pooled, by_env = read_histories(args.raw / "histories.csv", weights)
    score_reports(args.reports, scores, pooled)
    outcome_reports(args.reports, pooled, by_env, weights)
    accounting(args.reports, scores, pooled)
    exposure_report(args.reports, pooled)


if __name__ == "__main__":
    main()
