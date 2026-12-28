"""Validate the descriptive May 2025 subset without changing any frozen petition fields."""
from __future__ import annotations

import argparse
import csv
from datetime import date, datetime
from hashlib import sha256
import html
import io
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "data/benchmarks"
QUEUE = ROOT / "reports/petition-characteristics-priority-queue-v1.csv"
COHORT = BENCH / "certiorari-docketed-cohort-ot2024.csv"
LINKS = BENCH / "invited-sg-brief-links-ot2024-v1.csv"
CODING = BENCH / "invited-sg-recommendations-may-2025-v1.csv"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def selected_petitions():
    queue = rows(QUEUE)
    invited = [r for r in queue if r["priorityTier"] == "1_cvsg_brief"]
    require(len(invited) == 30 and sum(r["pilotSelected"] == "yes" for r in queue) == 40,
            "Changed invitation or pilot frame")
    cohort = {r["docketNumber"]: r for r in rows(COHORT)
              if r["petitionType"] == "certiorari" and r["cvsgRequested"] == "yes"}
    require(len(cohort) == 20 and set(cohort) == {r["docketNumber"] for r in invited if r["term"] == "OT2024"},
            "Unexpected OT2024 frame")
    return cohort


def iso(value):
    return datetime.strptime(value, "%b %d %Y").date().isoformat()


def link_inventory(directory):
    """Use only the first linked U.S. amicus filing after the invitation on the frozen page."""
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(("term", "docket", "invitation", "filing", "docketUrl", "docketSha256", "briefUrl"))
    for docket, row in sorted(selected_petitions().items()):
        raw = (directory / f"{docket}.html").read_bytes()
        entries = re.findall(r'<td class="ProceedingDate">([^<]+)</td>\s*<td>(.*?)</td>', raw.decode(), re.S)
        invited = None
        for day, body in entries:
            label = html.unescape(body.split("<br")[0])
            if "Solicitor General is invited" in label:
                invited = iso(day)
            if invited and re.match(r"Brief.*amicu[si].*United States.*filed", label, re.I):
                require(invited == row["cvsgDate"], f"Invitation mismatch {docket}")
                link = re.search(r'href=\s*["\x27]?([^"\s\x27<>]+\.pdf)', body, re.I)
                require(link, f"Filing missing its document {docket}")
                writer.writerow(("OT2024", docket, invited, iso(day), row["sourceUrl"],
                                 sha256(raw).hexdigest(), html.unescape(link[1])))
                break
        else:
            raise ValueError(f"No invited filing found for {docket}")
    return out.getvalue().encode()


def verify_pdf(path, rec):
    require(sha256(path.read_bytes()).hexdigest() == rec["briefSha256"], f"New PDF version for {path.stem}")
    body = subprocess.run(["pdftotext", "-layout", str(path), "-"], check=True, capture_output=True).stdout.decode()
    page = body.split("\f")[int(rec["pdfPage"]) - 1]
    require(page.strip().splitlines()[0].strip() == rec["printedPage"], f"Printed page mismatch {path.stem}")
    conclusion = " ".join(page.split("CONCLUSION")[-1].split()).split("Respectfully")[0]
    docket = " in No. " + rec["docket"] if "in No." in conclusion else ""
    expected = {"grant": "granted", "deny": "denied"}[rec["recommendation"]]
    require("CONCLUSION" in page and f"certiorari{docket} should be {expected}." in conclusion,
            f"Check recommendation on conclusion page of {path.stem}")


def verify(raw_dockets=None, pdfs=None):
    cohort = selected_petitions()
    if raw_dockets:
        require(link_inventory(raw_dockets) == LINKS.read_bytes(), "Filing link inventory changed")
    links = rows(LINKS)
    require(len(links) == len(cohort) and {r["docket"] for r in links} == set(cohort), "Missing or repeated links")
    for link in links:
        d = link["docket"]
        row = cohort[d]
        require(row["sgRecommendation"] == "brief filed" and row["cvsgDate"] == link["invitation"] and
                row["sourceUrl"] == link["docketUrl"] and row["term"] == link["term"], f"Frozen field changed: {d}")
        require(date.fromisoformat(link["invitation"]) < date.fromisoformat(link["filing"]) <= date(2026, 7, 26)
                and re.fullmatch("[a-f0-9]{64}", link["docketSha256"]), f"Docket version or date mismatch {d}")
        require(link["briefUrl"].startswith(f"https://www.supremecourt.gov/DocketPDF/24/{d}/"), f"Filing mismatch {d}")
    month = min(link["filing"] for link in links)[:7]
    first = {r["docket"]: r for r in links if r["filing"].startswith(month)}
    coded = rows(CODING)
    require(month == "2025-05" and len(coded) == 5 and {r["docket"] for r in coded} == set(first),
            "Five filed petitions in first month expected")
    for rec in coded:
        d = rec["docket"]
        require(all(rec.get(k) == first[d][k] for k in ("filing", "invitation", "briefUrl", "docketUrl")),
                f"Brief or timing mismatch {d}")
        require(rec["recommendation"] in ("grant", "deny") and rec["reviewState"] == "independent review pending"
                and rec["amicus"] == "United States" and rec["questionScope"] and rec["locator"]
                and re.fullmatch("[a-f0-9]{64}", rec["briefSha256"]), f"Incomplete source coding {d}")
        require(int(rec["pdfPage"]) == 6 + int(rec["printedPage"]), f"Unexpected page offset {d}")
        if pdfs:
            verify_pdf(pdfs / f"{d}.pdf", rec)
    require(len({r["briefSha256"] for r in coded}) == 4, "One brief is shared")
    return {r["docket"]: r for r in coded}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dockets", type=Path, help="Optional directory with original OT2024 docket pages")
    parser.add_argument("--pdfs", type=Path, help="Optional directory with docket-number.pdf files")
    args = parser.parse_args()
    verify(args.dockets, args.pdfs)
    print("Verified 20 filing links and five petition records in four briefs."
          + (" Reconstructed docket inventory." if args.dockets else "")
          + (" Checked source PDF hashes and conclusions." if args.pdfs else ""))
