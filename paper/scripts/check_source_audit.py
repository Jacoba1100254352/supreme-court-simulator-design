#!/usr/bin/env python3
"""Check structural traceability from manuscript claims to declared source anchors.

This checker verifies identifiers, paths, bibliography keys, manuscript sections,
and declared review status. Substantive row counts, hashes, and cohort semantics
are validated separately by verify_paper_artifacts.py.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MAIN = ROOT / "paper" / "emergency-review-constitutional-court-design.tex"
SUPPLEMENT = ROOT / "paper" / "technical-supplement.tex"
ESTIMATES = ROOT / "paper" / "emergency-estimates.csv"
BIB = ROOT / "paper" / "references.bib"
AUDIT = ROOT / "paper" / "source-audit.csv"
CALIBRATION_PROVENANCE = ROOT / "data" / "calibration" / "provenance-manifest.csv"
LEGISLATIVE_PROVENANCE = ROOT / "data" / "external" / "legislative" / "source-provenance.csv"

REQUIRED_SECTIONS = {
    "What does an emergency order change?", "Why the evidence permits competing expectations",
    "Design of the simulation", "Results", "What can an application history establish?", "Implications",
    "Reading the outcomes", "Paired experiment and historical reconstruction", "Additional campaign results",
    "Calibration and evidence boundaries", "What the docket audit can support", "Reproduction and research assistance",
}


def fail(message: str) -> None:
    print(f"Source traceability check failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def bib_keys() -> set[str]:
    return set(re.findall(r"@\w+\{([^,]+),", BIB.read_text()))


def cited_keys(source: str) -> set[str]:
    keys: set[str] = set()
    for group in re.findall(r"\\jlcite\{([^}]+)\}", source):
        keys.update(key.strip() for key in group.split(",") if key.strip())
    return keys


def main() -> None:
    if not AUDIT.exists():
        fail("paper/source-audit.csv is missing")
    if not CALIBRATION_PROVENANCE.exists():
        fail("data/calibration/provenance-manifest.csv is missing")
    if not LEGISLATIVE_PROVENANCE.exists():
        fail("data/external/legislative/source-provenance.csv is missing")
    documents = {"Article": MAIN.read_text(), "Supplement": SUPPLEMENT.read_text()}
    existing_bib_keys = bib_keys()
    manuscript_citations = cited_keys(documents["Article"])
    audited_citations, linked_estimates = set(), set()
    with ESTIMATES.open(newline="") as handle:
        identifiers = [r["estimateID"] for r in csv.DictReader(handle)]
    if not identifiers or len(identifiers) != len(set(identifiers)):
        fail("missing or duplicated estimate IDs")
    if manuscript_citations != existing_bib_keys:
        fail("article and bibliography differ: " + ", ".join(sorted(existing_bib_keys ^ manuscript_citations)))

    rows = list(csv.DictReader(AUDIT.open(newline="")))
    if len(rows) < 12:
        fail("source traceability inventory should cover at least twelve material manuscript claims")

    sections = set()
    claim_ids = set()
    for row in rows:
        claim_id = row.get("claimId", "").strip()
        if not claim_id:
            fail("source traceability row is missing claimId")
        if claim_id in claim_ids:
            fail(f"duplicate claimId {claim_id}")
        claim_ids.add(claim_id)

        for field in ("manuscriptSection", "document", "manuscriptClaim", "evidencePath", "evidenceDetail",
                      "units", "uncertainty", "notes"):
            if not row.get(field, "").strip():
                fail(f"{claim_id} missing {field}")
        source = documents.get(row["document"], "")
        bounds = row["estimateRange"]
        if bounds:
            match = re.fullmatch(r"E(\d{4})-E(\d{4})", bounds)
            if not match or int(match[1]) > int(match[2]):
                fail(f"{claim_id} has invalid estimate range {bounds}")
            linked_estimates.update(f"E{i:04d}" for i in range(int(match[1]), int(match[2])+1))
        section = row.get("manuscriptSection", "").strip()
        sections.add(section)
        if section and f"\\section{{{section}}}" not in source and f"\\section*{{{section}}}" not in source:
            fail(f"source traceability section is not present in manuscript: {section}")

        evidence_path = row.get("evidencePath", "").strip()
        if evidence_path:
            path = ROOT / evidence_path
            if not path.is_file() or ROOT not in path.resolve().parents:
                fail(f"{claim_id} evidence path does not exist: {evidence_path}")

        citation_field = row.get("citationKeys", "").strip()
        for key in [item.strip() for item in citation_field.split(";") if item.strip()]:
            audited_citations.add(key)
            if key not in existing_bib_keys:
                fail(f"{claim_id} cites missing bibliography key: {key}")
            if key not in manuscript_citations:
                fail(f"{claim_id} cites key not used in manuscript text: {key}")

        status = row.get("status", "").strip()
        if status != "checked":
            fail(f"{claim_id} status must be checked, not {status!r}")

    if audited_citations != manuscript_citations:
        fail("literature claims do not account for every citation")
    if linked_estimates != set(identifiers):
        fail("claim table and numerical estimate IDs differ")
    missing_sections = REQUIRED_SECTIONS - sections
    if missing_sections:
        fail("source traceability inventory is missing sections: " + ", ".join(sorted(missing_sections)))

    by_claim = {row["claimId"]: row for row in rows}
    for claim_id, expected_path, required_terms in (
        (
            "C19",
            "data/benchmarks/lower-court-environmental-treatment-events-v1.csv",
            ("published", "pending expert review", "nonrandom"),
        ),
        (
            "C20",
            "data/benchmarks/environmental-practical-implementation-events-v1.csv",
            ("purposive", "not compliance probabilities"),
        ),
    ):
        row = by_claim.get(claim_id)
        if row is None:
            fail(f"source traceability inventory is missing {claim_id}")
        if row.get("evidencePath", "").strip() != expected_path:
            fail(f"{claim_id} does not point to the expected generated data")
        combined = " ".join(row.values()).lower()
        for term in required_terms:
            if term.lower() not in combined:
                fail(f"{claim_id} omits required boundary language: {term}")

    provenance_rows = list(csv.DictReader(CALIBRATION_PROVENANCE.open(newline="")))
    provenance_keys = {row.get("datasetKey", "").strip() for row in provenance_rows}
    for key in {
        "scdb-modern-2025-01",
        "shadow-docket-v2-0",
        "scotus-certiorari-docketed-cohort-ot2023",
        "masood-kassow-songer-2019-precedent-treatment",
        "black-epstein-recusal",
        "supreme-court-synthesis",
        "supreme-court-research-2026",
    }:
        if key not in provenance_keys:
            fail(f"calibration provenance is missing datasetKey {key}")

    legislative_rows = list(csv.DictReader(LEGISLATIVE_PROVENANCE.open(newline="")))
    if "paper-legislative-profile" not in {row.get("datasetKey", "").strip() for row in legislative_rows}:
        fail("legislative provenance is missing paper-legislative-profile")

    print(
        f"Source traceability check passed ({len(rows)} claims, {len(identifiers)} estimates, "
        f"{len(manuscript_citations)} references; "
        "substantive artifact checks run separately)."
    )


if __name__ == "__main__":
    main()
