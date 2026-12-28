"""Export a versioned consumer contract without revising the upstream fixture or any consumer."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from emergency_replay.replay import INPUT, SOURCE, fingerprint, digest, CAMPAIGN

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
MANIFEST = REPORTS / "cumulative-emergency-v1.json"
CROSSWALK = REPORTS / "cumulative-emergency-outcomes-v1.csv"
META = REPORTS / "constitutional-review-campaign-v2-manifest.json"
CONTRACT = ROOT / "docs/cumulative-emergency-v1.md"
SCHEMA = "us-scotus-relief-v1"
MODEL_REVISION = "0328271b96b86b138e02c4ed709f62085401a2d9"
COLUMNS = ("schema", "dataset", "field", "unit", "denominator", "construct", "interpretation")
MATTER = "all generated matters"
REQUEST = "explicit stay, injunction or vacatur requests"
TRIGGERED = "triggered emergency procedures"
STAY = "generated EMERGENCY_STAY_APPLICATION docket only"
CAMPAIGN_DEFINITIONS = [
    ("emergencyOrderRate", "share", MATTER, "triggered procedure", "Includes nonrelief stages"),
    ("emergencyStayDocketRate", "share", MATTER, "generated stay docket", "Distinct from explicit requests"),
    ("emergencyGrantRate", "share", MATTER, "operative stay", "Acceleration alone formerly counted"),
    ("temporaryStayRate", "share", MATTER, "operative stay", "Same event as corrected grant. No administrative state"),
    ("emergencyGrantConditionalRate", "share", TRIGGERED, "operative stay", "Post-treatment denominator"),
    ("emergencyGrantPerEmergencyStayDocket", "share", STAY, "within-docket grant", "Old numerator spanned dockets"),
    ("shadowReliefRate", "share", MATTER, "shadow stay", "Subset of grants"),
    ("reasonedEmergencyOrderRate", "share", MATTER, "modeled reasoned procedure", "No actual opinion text"),
    ("meritsAccelerationRate", "share", MATTER, "accelerated scheduling", "No guarantee of relief or judgment"),
    ("meritsAccelerationPerEmergencyStayDocket", "share", STAY, "within-docket scheduling",
     "Old numerator spanned dockets"),
    ("expiredEmergencyOrderRate", "share", MATTER, "expiry flag", "No observed time at risk"),
    ("meritsReviewRate", "share", MATTER, "same-matter merits flag", "Separate from later event labels"),
    ("invalidationRate", "share", MATTER, "invalidation", "Separate from later reversal"),
    ("emergencyDownstreamEffect", "index", MATTER, "disruption", "Lower favorable by construction. Includes credits"),
    ("emergencyLegitimacyRisk", "index", MATTER, "modeled risk", "Not survey data"),
    ("administrativeCost", "index", MATTER, "resource burden", "Not dollars"),
    ("governmentNoncomplianceRate", "share", MATTER, "generated noncompliance", "Model-dependent event"),
    ("lowerCourtCompliance", "index", MATTER, "generated lower-court response", "Not observed compliance"),
    ("rightsClaimantSuccess", "index", MATTER, "claimant credit", "Full stay credit for shadow path only"),
    ("emergencyRightsClaimantSuccess", "index", "claimants with emergency procedure", "claimant credit",
     "Selected denominator"),
]
PAIRED = [
    ("requestRelief", "share", REQUEST, "operative stay", "Fixed pre-rule denominator"),
    ("requestAccelerated", "share", REQUEST, "accelerated scheduling", "Can coincide with relief"),
    ("requestBoth", "share", REQUEST, "both events", "Intersection"),
    ("requestDisruption", "index", REQUEST, "disruption", "Separate from primary all-matter measure"),
    ("hypotheticalDays7", "stipulated days", REQUEST, "7 times relief rate", "Assumption only"),
    ("disruption", "index", MATTER, "disruption", "Primary endpoint. Conditional on selected weights"),
    ("laterDisposition", "share", MATTER, "later affirm or reverse label", "Automatic branch structurally affirms"),
    ("laterCert", "share", MATTER, "later certiorari label", "No merits disposition implied"),
    ("deferred", "share", MATTER, "deferred argument label", "No merits disposition implied"),
    ("successGivenClaim", "index", "rights burden at least 0.45", "claimant credit", "Original convention"),
    ("equalGivenClaim", "index", "rights burden at least 0.45", "claimant credit", "All stays recredited equally"),
]
OBSERVED = [
    ("reliefGranted", "source code", "source order record", "source classification",
     "Repeated records and nonbinary labels retained"),
    ("reviewFlag", "screening lead", "application repeated on source rows", "possible discrepancy",
     "Requires independent confirmation"),
    ("proposedDay", "date", "application repeated on source rows", "candidate index date",
     "Not the date of observed conduct"),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rows(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def crosswalk():
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(COLUMNS)
    for scope, definitions in (("campaign-v2", CAMPAIGN_DEFINITIONS), ("paired-v1", PAIRED),
                               ("request-index-v1", OBSERVED)):
        for row in definitions:
            writer.writerow((SCHEMA, scope, *row))
    return buffer.getvalue().encode()


def build():
    meta = json.loads(META.read_text())
    require(meta["legislativeInput"] == INPUT.as_posix() and meta["legislativeInputSha256"] == digest(ROOT / INPUT)
            == "554c92f6be3c1ccfc7b2635d6588b790101b6be1d50badc5b537b97c0851fcbe", "Wrong fixture")
    for artifact in meta["artifacts"]:
        require(digest(ROOT / artifact["path"]) == artifact["sha256"], "Campaign checksum")
    campaign = rows(REPORTS / CAMPAIGN)
    pairs = {(r["caseKey"], r["scenarioKey"]) for r in campaign}
    require(len(campaign) == len(pairs) == 540 and len({a for a, _ in pairs}) == 20
            and len({b for _, b in pairs}) == 27, "Incomplete or duplicated campaign")
    require(digest(REPORTS / CAMPAIGN) == "00a72c30ba1fe623c043d8e7c4cd8d3d71b8f0281aafe1dda4aee2064a0f497a",
            "Changed campaign. Version the contract.")
    for r in campaign:
        require(all(0 <= float(r[k]) <= 1 for k, *_ in CAMPAIGN_DEFINITIONS)
                and r["temporaryStayRate"] == r["emergencyGrantRate"]
                and float(r["emergencyGrantRate"]) <= float(r["emergencyOrderRate"])
                and int(r["totalCases"]) == 5120, "Invalid rate, grant or denominator")
    studies = [REPORTS / f"emergency-{k}-v1.csv" for k in
               ("environments", "replications", "outcomes", "score-grid", "accounting", "thresholds",
                "seed-estimates", "penalty-thresholds", "duration-thresholds", "historical-replay", "coverage", "request-index")]
    env, reps, outcomes = map(rows, studies[:3])
    seeds = sorted({int(r["seed"]) for r in reps})
    matters = sum(int(x["matters"]) for x in env)
    requests = sum(int(x["requests"]) for x in env)
    require(len(env) == 8 and len(reps) == len({(r["seed"], r["run"]) for r in reps}) == 780
            and seeds == [20260501 + k * 10000019 for k in range(13)], "Incompatible block grid")
    require({r[0] for r in PAIRED} <= {x["outcome"] for x in outcomes}, "Missing paired endpoint")
    data_review = ROOT / "data/review/emergency-followup-v1/manifest.json"
    review = json.loads(data_review.read_text())
    index = rows(studies[-1])
    require(len(index) == review["sourceRows"] == 241 and len({r["request"] for r in index}) == 227
            and {r[0] for r in OBSERVED} <= set(index[0]), "Request coverage")
    evidence = [ROOT / p for p in review["inputs"]]
    extras = [ROOT / INPUT, ROOT / INPUT.parent / "source-provenance.csv", META, CONTRACT, data_review,
              *(ROOT / x["path"] for x in meta["artifacts"]), *studies, *evidence,
              *(ROOT / "docs" / f"emergency-{s}.md" for s in ("version-audit", "analysis-plan-v1", "paired-study"))]
    files = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in extras}
    files[CROSSWALK.relative_to(ROOT).as_posix()] = crosswalk()
    manifest = dict(schema=SCHEMA, computationRevision=MODEL_REVISION, javaTreeSha256=fingerprint(ROOT / SOURCE),
                    oldGrantRevision="aefa464", reliefFixRevision="97a80d7", input=meta["legislativeInput"],
                    campaign=dict(key=["caseKey", "scenarioKey"], designs=27, environments=20, rows=len(pairs),
                                  replications=80, mattersPerRun=64, seed=20260501, roundedDecimals=3,
                                  unit="simulation aggregate", paired=False),
                    study=dict(arms=8, seeds=seeds, environments=8, blocks=len(reps), mattersPerArm=matters,
                               explicitRequestsPerArm=requests, excludedFromRequestDenominator=matters - requests,
                               interval="paired 95% Monte Carlo", paired=True),
                    evidence=dict(records=len(index), applications=review["frame"],
                                  sourceGrantRecords=sum(r["reliefGranted"] == "1" for r in index),
                                  sourceGrantMatters=len({r["request"] for r in index if r["reliefGranted"] == "1"}),
                                  proposed=review["selected"], provisionalGroups=review["candidateGroups"],
                                  approvedFollowupLabels=0, status=review["status"]),
                    sha256={name: hashlib.sha256(b).hexdigest() for name, b in sorted(files.items())})
    files[MANIFEST.relative_to(ROOT).as_posix()] = (json.dumps(manifest, indent=2) + "\n").encode()
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--archive", action="store_true")
    args = parser.parse_args()
    files = build()
    for path in (CROSSWALK, MANIFEST):
        data = files[path.relative_to(ROOT).as_posix()]
        if args.check:
            require(path.read_bytes() == data, "Stale " + path.name)
        else:
            path.write_bytes(data)
    if args.archive:
        name = ROOT / "dist/cumulative-emergency-v1.zip"
        name.parent.mkdir(exist_ok=True)
        with ZipFile(name, "w", ZIP_DEFLATED) as z:
            for path in sorted(files):
                z.writestr(path, files[path])
        with ZipFile(name) as z:
            require(set(z.namelist()) == set(files) and all(z.read(n) == files[n] for n in files),
                    "Inconsistent export")
        print(name.name, digest(name))
    print("Verified Cumulative v1 campaign, outcome definitions, paired study, coverage and hashes.")


if __name__ == "__main__":
    main()
