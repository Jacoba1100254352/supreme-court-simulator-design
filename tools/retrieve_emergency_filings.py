"""Optional retrieval of official applications and attached lower orders. No outcomes are scored."""
import argparse
import csv
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
import time
from urllib.parse import urlsplit

from retrieve_emergency_dockets import ROOT, QUEUE, parse

SOURCES = ROOT / "data/benchmarks/emergency-followup-v1"


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def save(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def docket_match(row, folder):
    docket = row["docketNumber"]
    data = (folder / (docket + ".html")).read_bytes()
    head, entries = parse(data, docket)
    source_dates = {ev["dispositionDate"] for ev in json.loads(row["orderEvents"])}
    if len(source_dates) != 1:
        raise ValueError("Review dates separately")
    day = next(iter(source_dates))
    # Retain both the source value and the correction verified in the April 4 miscellaneous order.
    corrected = "2024-04-04" if docket == "23-7136" and day == "2024-04-02" else day
    relevant = [(dt, text, links) for dt, text, links in entries if dt == corrected]
    if not relevant:
        raise ValueError(f"Review docket date for {docket}")
    pattern = r"\b\d\dA\d+\b"
    ids = {k for _, text, _ in relevant for k in re.findall(pattern, text)}
    if "A" in docket:
        ids = {docket}
    if not ids:
        ids = set(re.findall(pattern, head.get("Linked with", "")))
    if len(ids) != 1:
        raise ValueError("Application number requires review")
    application = next(iter(ids))
    initial = [(dt, text, links) for dt, text, links in entries
               if application in text and "application" in text.lower() and "submit" in text.lower()
               and not re.search(r"extend|refile", text, re.I)]
    if len(initial) != 1 or initial[0][0] > corrected:
        raise ValueError(f"Review filing date for {docket}")
    when, _, links = initial[0]
    refilings = [dt for dt, text, _ in entries if application in text and dt <= corrected
                 and re.search("refiled", text, re.I)]
    return dict(docket=docket, application=application, submitted=when, resubmissions="|".join(refilings),
                queueDate=day, docketDate=corrected, entriesOnDate=len(relevant),
                dateBasis="order_and_docket_correction" if day != corrected else "same_day_entry",
                docketSha256=sha256(data).hexdigest()), links


def get_pdf(path, url):
    if urlsplit(url).netloc != "www.supremecourt.gov" or not url.startswith("https://"):
        return "noncourt_link", "", ""
    if not path.exists():
        if shutil.disk_usage(path.parent).free < 3 * 2**30:
            raise SystemExit("Low free space. Preserve completed local files.")
        time.sleep(.65)
        cp = subprocess.run(["curl", "--fail", "--silent", "--location", "--proto", "=https",
                             "--max-time", "60", "--max-filesize", str(192 * 2**20), url], capture_output=True)
        if cp.returncode:
            return f"curl_{cp.returncode}", "", ""
        if b"%PDF-" not in cp.stdout[:1000]:
            return "not_pdf", "", ""
        path.write_bytes(cp.stdout)
    info = subprocess.run(["pdfinfo", path], capture_output=True, text=True)
    pages = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
    return ("pdf_readable" if pages else "pdf_unparsed", pages[1] if pages else "", sha256(path.read_bytes()).hexdigest())


def extraction(path):
    """A readability screen, not an inference about words on any particular page."""
    pages = subprocess.run(["pdftotext", "-layout", path, "-"], check=True, capture_output=True).stdout
    pages = pages.decode(errors="replace").split("\f")
    if not pages[-1].strip():
        pages.pop()
    first = sum(len("".join(page.split())) for page in pages[:12])
    ocr = ""
    if first < 160:
        image = subprocess.run(["pdftoppm", "-scale-to", "1670", "-gray", "-singlefile", "-png", path],
                               check=True, capture_output=True).stdout
        text = subprocess.run(["tesseract", "stdin", "stdout"], input=image,
                              check=True, capture_output=True).stdout.decode(errors="replace")
        ocr = len("".join(text.split()))
    return dict(file=path.stem, pages=len(pages), first12chars=first,
                embeddedText="yes" if first >= 160 else "sparse", firstPageOCRchars=ocr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=ROOT / "out" / "emergency-source-refresh")
    parser.add_argument("--extraction", action="store_true", help="Screen embedded text and OCR sparse covers")
    args = parser.parse_args()
    folder = args.snapshot.resolve()
    if not any(folder.is_relative_to(ROOT / part) for part in ("out", "dist")):
        parser.error("Use an ignored out/ or dist/ subdirectory")
    documents = folder / "filings"
    documents.mkdir(parents=True, exist_ok=True)
    proposed = {row["docket"] for row in read(SOURCES / "sample.csv")}
    candidates, sources = [], []
    for row in read(QUEUE):
        match, links = docket_match(row, folder)
        candidates.append(match)
        docket = match["docket"]
        if not (row["priorityTier"].startswith("1_") or docket in proposed):
            continue
        for kind, label in (("application", "Main Document"), ("lower_attachment", "Lower Court Orders/Opinions"),
                            ("other_appendix", "Other")):
            urls = [url for name, url in links if name == label]
            if kind == "other_appendix":
                urls = [u for u in urls if re.search(r"(?i)(?:/\d+_addendum|appendix|appx|temporary%20injunction|death%20warrant)", u)
                        and "report%20and" not in u.lower()]
                if not urls:
                    continue
            for i, url in enumerate(urls or [""]):
                path = documents / f"{docket}-{kind}-{i}.pdf"
                status, pages, digest = get_pdf(path, url) if url else ("no_separate_link", "", "")
                sources.append(dict(docket=docket, application=match["application"], submitted=match["submitted"],
                                    role=kind, item=i, url=url, status=status, pages=pages, sha256=digest,
                                    retrievedUTC=datetime.now(timezone.utc).date().isoformat()))
        if len(sources) % 20 == 0:
            print(len(sources), "file slots", flush=True)
    save(folder / "filings.csv", sources)
    save(folder / "date-links.csv", candidates)
    if args.extraction:
        files = sorted(documents / f"{r['docket']}-{r['role']}-{r['item']}.pdf" for r in sources
                       if r["status"] == "pdf_readable")
        save(folder / "extraction.csv", [extraction(path) for path in files])


if __name__ == "__main__":
    main()
