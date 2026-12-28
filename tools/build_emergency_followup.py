"""Reconcile the frozen frame, reproduce the proposed draw and generate empty review sheets offline."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from datetime import date, timedelta
from fractions import Fraction
import hashlib
import io
import json
from math import sqrt
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
DATA = ROOT / "data/benchmarks/emergency-followup-v1"
REVIEW = ROOT / "data/review/emergency-followup-v1"
PROTOCOL = ROOT / "docs/emergency-followup-protocol-v1.md"
QUEUE = REPORTS / "emergency-implementation-priority-queue-v1.csv"
SEED = "scotus-emergency-comparison-v1|2026-12-03|30"


def read(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def indexed(rows, key):
    result = {row[key]: row for row in rows}
    require(len(rows) == len(result) and "" not in result, "Duplicate or missing " + key)
    return result


def as_csv(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def allocate(counts, seats, minimum):
    quotas = {key: Fraction(seats * count, sum(counts.values())) for key, count in counts.items()}
    allocated = dict.fromkeys(counts, minimum)
    for _ in range(seats - sum(allocated.values())):
        key = min(counts, key=lambda key: (allocated[key] - quotas[key], key))
        allocated[key] += 1
    return allocated, quotas


def reproduce(queue):
    seed = SEED
    eligible_tier = "2_denied_or_nonbinary_matter"
    sample_size = 30
    strata = defaultdict(list)

    for matter in queue:
        if matter["priorityTier"] != eligible_tier:
            continue
        # min preserves original event order for same-day entries.
        initial = min(json.loads(matter["orderEvents"]), key=lambda event: event["dispositionDate"])
        application = initial["applicationClass"].casefold()
        stratum_class = application if application in {"stay", "injunction", "vacate"} else "other"
        strata[matter["term"], stratum_class].append((matter, initial))

    population = sum(map(len, strata.values()))

    term_counts = Counter()
    for (term, _), group in strata.items():
        term_counts[term] += len(group)
    term_seats, term_quotas = allocate(term_counts, sample_size, 0)
    allocation = []
    selected = []
    for term in sorted(term_seats):
        class_counts = {cls: len(group) for (t, cls), group in strata.items() if t == term}
        class_seats, class_quotas = allocate(class_counts, term_seats[term], 1)
        for cls in sorted(class_seats):
            count = class_counts[cls]
            seats = class_seats[cls]
            allocation.append({
                "term": term, "initial_class": cls, "eligible_n": count, "sample_n": seats,
                "term_sample_n": term_seats[term], "term_proportional_quota": str(term_quotas[term]),
                "class_proportional_quota": str(class_quotas[cls]),
                "sampling_fraction": f"{seats}/{count}", "sampling_fraction_decimal": f"{seats / count:.8f}",
            })
            ranked = []
            for matter, initial in strata[term, cls]:
                digest = hashlib.sha256(f"{seed}|{term}|{cls}|{matter['docketNumber']}".encode()).hexdigest()
                ranked.append((digest, matter["docketNumber"], matter, initial))
            for rank, (digest, docket, matter, initial) in enumerate(sorted(ranked)[:seats], start=1):
                day0 = date.fromisoformat(initial["dispositionDate"])
                selected.append({
                    "term": term, "initial_class": cls, "docket": docket, "queue_anchor_date": str(day0),
                    "queue_disposition": initial["dispositionType"],
                    "queue_day30": str(day0 + timedelta(days=30)), "queue_day180": str(day0 + timedelta(days=180)),
                    "source_docket_url": matter["sourceUrl"], "source_record_ids": matter["sourceRecordIds"],
                    "stratum_rank": rank, "selection_sha256": digest,
                })

    require(as_csv(selected) == as_csv(read(DATA / "sample.csv")), "Draw differs from prior freeze")
    require(as_csv(allocation) == as_csv(read(DATA / "strata.csv")), "Strata differ from prior freeze")
    return {r["docket"] for r in selected}, {
        (r["term"], r["initial_class"]): r["sampling_fraction"] for r in allocation
    }


def source_checks():
    freeze = json.loads((DATA / "sample-freeze.json").read_text())
    require(freeze["seed"] == SEED and digest(QUEUE) == freeze["queue_sha256"] ==
            "61f36c564d9aa769c66a62f102505c03e0e1a1d8fd93ba6220adbabc46dd3afe", "Wrong queue or seed")
    for name in ("sample", "strata"):
        require(digest(DATA / (name + ".csv")) == freeze[name + "_sha256"], "Changed " + name)
    require(digest(DATA / "holdout-specification.md") ==
            "183792ad874a80b2980b028763d9c22c6f0e2f9963dfee272028259b9cc0ad79", "Changed reservation")
    queue = read(QUEUE)
    sample, rates = reproduce(queue)
    dockets = indexed(read(DATA / "dockets.csv"), "docket")
    dates = indexed(read(DATA / "date-links.csv"), "docket")
    require(len(queue) == 227 and set(indexed(queue, "docketNumber")) == set(dockets) == set(dates),
            "Incorrect docket set")
    require(len(indexed(list(dates.values()), "application")) == 227, "Repeated request")
    grants = {r["docketNumber"] for r in queue if r["priorityTier"] == "1_granted_matter"}
    require(len(grants) == len(sample) == 30 and not grants & sample, "Unexpected allocation")
    selected = grants | sample
    filings = read(DATA / "filings.csv")
    require({r["docket"] for r in filings} == selected, "Filing slot outside sample")
    files = {f"{r['docket']}-{r['role']}-{r['item']}": r for r in filings if r["status"] == "pdf_readable"}
    screens = indexed(read(DATA / "extraction.csv"), "file")
    require(len(files) == 84 and set(files) == set(screens), "Missing filing")
    for name, row in files.items():
        screen = screens[name]
        require(int(row["pages"]) == int(screen["pages"]) and row["application"] == dates[row["docket"]]["application"]
                and row["submitted"] == dates[row["docket"]]["submitted"], "Filing identification error")
        require((int(screen["first12chars"]) < 160) == (screen["embeddedText"] == "sparse")
                == bool(int(screen["firstPageOCRchars"] or "0")), "Readability screen inconsistent")
    refs = indexed(read(DATA / "source-register.csv"), "sourceID")
    for row in [*refs.values(), *files.values(), *dockets.values()]:
        require(re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) and row["url"].startswith("https://")
                and row["retrievedUTC"] >= row.get("date", ""), "Invalid source metadata")
    aliases = {}
    for row in read(DATA / "lower-order-locators.csv"):
        key = row["docket"]
        require(aliases.setdefault(key, row["litigation"]) == row["litigation"], "Conflicting group")
        source = row["source"]
        if source in refs:
            require(refs[source]["docket"] == key, "Unmatched lower source")
        else:
            filekey = source.replace("/", "-") if "/" in source else key + "-" + source
            require(filekey in files and 1 <= int(row["pages"].split("-")[0]) <=
                    int(row["pages"].split("-")[-1]) <= int(files[filekey]["pages"]), "Invalid page locator")
    require(set(aliases) == grants, "Grant source coverage changed")
    for event in history(read(DATA / "procedure-examples.csv")).values():
        ref = event["source"]
        if ref == "docket":
            require(dates[event["docket"]]["application"] == event["request"], "Unlinked application")
        else:
            require(refs[ref]["date"] == event["date"], "Source date mismatch for " + ref)
    return queue, sample, rates, dockets, dates, grants, files, screens, aliases


def history(events):
    """Check procedural examples. An interval is closed only by an explicit successor in this file."""
    seen = {}
    for row in events:
        name, parent = row["event"], row["supersedes"]
        require(name not in seen, "Repeated event")
        if parent:
            prev = seen.get(parent)
            require(prev and prev["request"] == row["request"] and "through" not in prev,
                    "Unresolved supersession")
            require(date.fromisoformat(prev["date"]) <= date.fromisoformat(row["date"]), "Reversed dates")
            prev["through"] = row["date"]
        if row["stage"] == "administrative":
            require(row["formal"] == "open" and row["interimEffect"] == "administrative",
                    "An administrative stay cannot resolve relief")
        if row["formal"] in ("denied", "denied_moot"):
            require(row["interimEffect"] == "none", "Denial recoded as relief")
        if row["meritsStep"] == "judgment":
            require(row["stage"] == "judgment", "A hearing or cert grant is not a merits disposition")
        seen[name] = dict(row)
    return seen


def groups(dockets, aliases):
    """Generate candidate linkage keys only. Preserve separate applications and all constituent suits."""
    keys = {}
    for d, row in dockets.items():
        numbers = re.sub(r"\bNo\.\s*|\s+", "", row["lowerNumbers"], flags=re.I)
        if not (numbers and row["lowerCourt"]):
            keys[d] = "unresolved-" + d
        else:
            pair = row["lowerCourt"] + "|" + numbers
            keys[d] = "caption-" + hashlib.sha256(pair.encode()).hexdigest()[:16]
    lookup = {}
    for d, key in aliases.items():
        require(lookup.setdefault(keys[d], key) == key, "Review conflicting lower identifiers")
    return {d: lookup.get(key, key) for d, key in keys.items()}


def screen(docket, events):
    # Documentary flags on the index date only. No blanket cleanup of the underlying study.
    exceptions = {
        "23-939": "dismissed_moot_mandate_withheld", "23A449": "dismissed_moot",
        "24A1107": "denied_moot", "24A1143": "denied_moot", "24A790": "denied_moot",
        "24A164": "partial", "25A103": "partial", "24A949": "partial_deadline_review",
        "25A312": "deferred", "23A763": "grant_with_exception",
    }
    if docket in exceptions:
        return exceptions[docket]
    if len({e["applicationClass"] for e in events}) > 1:
        return "denial_and_administrative_vacatur_review"
    return "source_" + events[0]["dispositionType"].casefold()


def index(queue, sample, rates, dockets, dates, grants, aliases):
    keys = groups(dockets, aliases)
    events, matters = [], []
    for item in queue:
        d = item["docketNumber"]
        source = json.loads(item["orderEvents"])
        link = dates[d]
        current = dockets[d]
        require(link["docketSha256"] == current["sha256"] and current["status"] == "retrieved"
                and link["submitted"] <= link["docketDate"] and int(link["entriesOnDate"]) > 0,
                "Unresolved docket linkage")
        require(set(r["dispositionDate"] for r in source) == {link["queueDate"]}
                and item["sourceRecordIds"].split(";") == [r["sourceRecordId"] for r in source]
                and int(item["sourceRowCount"]) == len(source) and not item["externalSourceUrl"], "Queue altered")
        require((d in grants) == any(r["reliefGranted"] == "1" for r in source), "Grant tier inconsistent")
        cls = source[0]["applicationClass"].casefold()
        pi = "1" if d in grants else rates[item["term"], cls]
        date0 = date.fromisoformat(link["docketDate"])
        common = dict(term=item["term"], docket=d, request=link["application"], provisionalGroup=keys[d],
                      initialClass=cls, filed=link["submitted"], resubmissions=link["resubmissions"],
                      sourceDay=link["queueDate"], proposedDay=link["docketDate"],
                      elapsedFromSubmission=(date0 - date.fromisoformat(link["submitted"])).days,
                      reviewFlag=screen(d, source), pi=pi,
                      proposedTier="grant" if d in grants else "draw" if d in sample else "outside_draw",
                      sourceRows=len(source), url=current["url"], docketSha256=current["sha256"])
        events.extend(dict(**common, **row) for row in source)
        if d in grants | sample:
            matters.append(common)
    require(len(indexed(events, "sourceRecordId")) == 241 and sum(x["reliefGranted"] == "1" for x in events) == 31,
            "Source denominator changed")
    require(len(matters) == 60 and sum(Fraction(1, 1) / Fraction(x["pi"]) for x in matters) == 227,
            "Weights do not recover frame")
    return events, matters


def bounded_rate(values):
    """Tuples are (group, weight, 0/1/None). Bounds use the entire at-risk denominator."""
    require(values and all(w > 0 and y in (0, 1, None) for _, w, y in values), "Bad binary observation")
    total = sum(w for _, w, _ in values)
    lower = sum(w for _, w, y in values if y == 1) / total
    upper = 1 - sum(w for _, w, y in values if y == 0) / total
    if any(y is None for _, _, y in values):
        return lower, upper, None
    by_group = defaultdict(float)
    for group, w, y in values:
        by_group[group] += w * (y - lower)
    n = len(by_group)
    se = sqrt(n / (n - 1) * sum(x * x for x in by_group.values())) / total if n > 1 else None
    return lower, lower, se


def coverage(matters, files, screens):
    main = {r["docket"] for r in files.values() if r["role"] == "application"}
    rich = {r["docket"] for name, r in files.items()
            if r["role"] == "application" and screens[name]["embeddedText"] == "yes"}
    lower = {r["docket"] for r in files.values() if r["role"] == "lower_attachment"}
    cases = {"application_link": main, "application_text_screen": rich, "separate_lower_link": lower}
    rows = []
    for subset in ("grant", "draw", "combined"):
        group = [m for m in matters if subset in ("combined", m["proposedTier"])]
        for measure, present in cases.items():
            values = [(m["provisionalGroup"], 1 / float(Fraction(m["pi"])), int(m["docket"] in present))
                      for m in group]
            p, _, se = bounded_rate(values)
            rows.append(dict(sourceTier=subset, coverage=measure, n=len(group), linked=sum(v[2] for v in values),
                             groups=len({v[0] for v in values}), sumWeights=round(sum(v[1] for v in values)),
                             weightedRate=f"{p:.6f}", groupSE=f"{se:.6f}",
                             lower95=f"{max(0, p - 1.96 * se):.6f}", upper95=f"{min(1, p + 1.96 * se):.6f}"))
    return rows


def forms(matters):
    templates = {}
    for stage, fields in [
        ("horizons", "verifiedDay0 eligibility exclusionReason verifiedGroup boundActor scope legalStatus changeByH "
         "firstChangeDate daysToChange changeEvent implementation conductEvent observationThrough censorDate "
         "missingReason lastSearchDate disputed"),
        ("events", "eventID request group linkedProceeding dateTime precision issuer stage formal interimEffect "
         "meritsStep courtReason separateWriting voteNote actor obligation scope action effectiveFrom endExclusive "
         "endReason supersedes documentDate availableOn sourceUrl locator retrievedUTC sha256 hashBasis "
         "version correctedBy ambiguity"),
        ("attempts", "request group searchedUTC sourceScope searchString url result limitation nextSource"),
        ("adjudication", "request horizon eventID field readerA readerB ruling evidence reason date"),
    ]:
        blank = dict.fromkeys(fields.split(), "")
        if stage == "horizons":
            rows = [dict(docket=m["docket"], request=m["request"], url=m["url"], candidateDay0=m["proposedDay"],
                         horizon=h, candidateEnd=date.fromisoformat(m["proposedDay"]) + timedelta(days=h), **blank)
                    for m in matters for h in (30, 180)]
            for reader in ("a", "b"):
                templates[f"reader-{reader}.csv"] = as_csv(rows)
        else:
            templates[f"{stage}.csv"] = as_csv([blank])
    return templates


def products():
    queue, sample, rates, dockets, dates, grants, files, screens, aliases = source_checks()
    rows, selected = index(queue, sample, rates, dockets, dates, grants, aliases)
    output = {REPORTS / "emergency-request-index-v1.csv": as_csv(rows),
              REPORTS / "emergency-coverage-v1.csv": as_csv(coverage(selected, files, screens))}
    output.update({REVIEW / name: content for name, content in forms(selected).items()})
    inputs = sorted(p for p in DATA.iterdir() if p.is_file() and not p.name.startswith(".")) + [QUEUE, PROTOCOL]
    manifest = dict(schema="emergency-followup-v1", status="approval_pending_no_horizon_labels",
                    sourceRows=len(rows), frame=len(queue), selected=len(selected),
                    candidateGroups=len(set(x["provisionalGroup"] for x in selected)),
                    inputs={str(p.relative_to(ROOT)): digest(p) for p in inputs},
                    outputs={str(p.relative_to(ROOT)): hashlib.sha256(content).hexdigest()
                             for p, content in output.items()})
    output[REVIEW / "manifest.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    return output, inputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--packet", action="store_true")
    args = parser.parse_args()
    output, inputs = products()
    for path, content in output.items():
        if args.check:
            require(path.is_file() and path.read_bytes() == content, "Stale " + str(path.relative_to(ROOT)))
        else:
            if path.parent == REVIEW and path.suffix == ".csv" and path.exists() and path.read_bytes() != content:
                raise ValueError("Preserve existing forms. Version changed templates separately.")
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(content)
    if args.packet:
        archive = ROOT / "dist/emergency-protocol-review-v1.zip"
        archive.parent.mkdir(exist_ok=True)
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as out:
            for path in sorted([*inputs, *output, Path(__file__).resolve()]):
                require(not path.is_symlink(), "Unexpected link")
                out.write(path, path.relative_to(ROOT))
        with zipfile.ZipFile(archive) as check:
            require(check.testzip() is None, "Review package damaged")
        print(archive.name, digest(archive))
    print("Verified source frame, proposed draw, evidence registers and unfilled review sheets.")


if __name__ == "__main__":
    main()
