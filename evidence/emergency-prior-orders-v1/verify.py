"""Check the source locators against the proposed draw without coding outcomes."""
import argparse
import csv
import hashlib
import io
import re
import subprocess
import zipfile
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
DATA = "data/benchmarks/emergency-followup-v1/"
FILES = {
    "reports/emergency-request-index-v1.csv": "28c56fb57c20743596ea254363211b606a367c43616dd7bbc029f35bcc3ab949",
    DATA + "sample.csv": "1fd4ebcf80bcbf29551cbc1f07307f51d1d204790a92adbfb5087a6c29595722",
    DATA + "filings.csv": "16a0142bb802cdc6f190cbf79c16dd9cd81009ae42e19318fa56bc80230011d7",
    DATA + "source-register.csv": "7bfd601c1ed61e2127333d1f683db8bf7c21b6f50e64f80a3753d08c5f4799e9",
    DATA + "lower-order-locators.csv": "6181df1916e93d437f4ab5bfc0096e4734c0e3b8aef1a6f73aa2dcdf6be6193b",
}
FILING_ROLES = {"application", "lower_attachment", "other_appendix"}


def check(condition, note):
    if not condition:
        raise ValueError(note)


def rows(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"))))


def inputs(packet):
    def read(name):
        if packet:
            with zipfile.ZipFile(packet) as archive:
                return archive.read(name)
        return (HERE.parents[1] / name).read_bytes()

    result = {}
    for name, digest in FILES.items():
        data = read(name)
        check(hashlib.sha256(data).hexdigest() == digest, name)
        result[Path(name).stem] = rows(data)
    return result


def source_file(cache, row):
    role = row["sourceRole"]
    d = row["docket"]
    if role in FILING_ROLES:
        return cache / "dockets" / "filings" / f"{d}-{role}-0.pdf"
    if role == "ikome-panel":
        return cache / "documents" / "ikome-panel.pdf"
    name = {
        "related-application": "23A1146.pdf",
        "related-appendix": "23-7791.pdf",
        "recap-442369871": "24A1231-order.txt",
    }.get(role, d + ".pdf")
    return cache / "dockets" / "comparison-appendix" / name


def verify_source(cache, row):
    file = source_file(cache, row)
    data = file.read_bytes()
    if row["sourceRole"] == "recap-442369871":
        text = data.decode("utf-8").rstrip("\n")
        data = text.encode("utf-8")
        pages = len(text.rstrip("\f").split("\f"))
    else:
        info = subprocess.check_output(["pdfinfo", str(file)]).decode("utf-8", errors="replace")
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
    check(hashlib.sha256(data).hexdigest() == row["sha256"], file.name)
    check(pages == int(row["pageCount"]), file.name + " pages")


def verify(packet=None, cache=None):
    data = inputs(packet)
    index = {}
    for record in data["emergency-request-index-v1"]:
        key = record["docket"]
        fields = tuple(record[k] for k in ("request", "proposedTier", "filed", "proposedDay"))
        check(index.setdefault(key, fields) == fields, key + " repeated action")
    draw = {r["docket"] for r in data["sample"]}
    grants = {r["docket"] for r in data["lower-order-locators"]}
    check(len(draw) == len(grants) == 30 and draw.isdisjoint(grants), "draw")
    check("24-1177" in grants and "23-7791" not in draw | grants, "related matters")
    filings = {(r["docket"], r["role"]): r for r in data["filings"] if r["item"] == "0"}
    ikome = next(r for r in data["source-register"] if r["sourceID"] == "ikome-panel")
    leads = rows((HERE / "locators.csv").read_bytes())
    court, sources, locations = set(), {}, set()
    for r in leads:
        d, role, url = r["docket"], r["sourceRole"], r["url"]
        check(tuple(r[k] for k in ("request", "tier", "submitted", "indexDay")) == index[d], d)
        check(d in draw | {"24-1177"}, d + " outside scope")
        start, end = [int(r["pages"].split("-")[i]) for i in (0, -1)]
        check(1 <= start <= end <= int(r["pageCount"]), d + " pages")
        location = d, url, r["pages"]
        check(location not in locations, d + " duplicate")
        locations.add(location)
        check(date.fromisoformat(r["documentDay"]) <= date.fromisoformat(r["indexDay"])
              < date.fromisoformat(r["checkedUTC"]), d + " dates")
        check(r["limitation"] and r["reference"] and r["issuer"], d + " limits")
        check(r["kind"] in {"court", "party", "candidate", "notice", "context"}, d + " kind")
        check(re.fullmatch("[0-9a-f]{64}", r["sha256"]), d + " hash")
        text = role == "recap-442369871"
        basis = "recap_text_utf8_no_terminal_lf" if text else "file_bytes"
        check(r["hashBasis"] == basis and urlsplit(url).scheme == "https", d + " source")
        if role in FILING_ROLES:
            f = filings[d, role]
            check((url, r["sha256"], r["pageCount"], r["entryDay"]) ==
                  (f["url"], f["sha256"], f["pages"], f["submitted"]), d + " filing")
        if role == "ikome-panel":
            check((url, r["sha256"], r["documentDay"]) ==
                  (ikome["url"], ikome["sha256"], ikome["date"]), d + " panel")
        elif text:
            check(d == "24A1231" and url.startswith("https://www.courtlistener.com/docket/70474581/28/"),
                  d + " RECAP")
        else:
            source = r["sourceDocket"]
            check(url.startswith(f"https://www.supremecourt.gov/DocketPDF/{source[:2]}/{source}/"),
                  d + " docket")
            check(date.fromisoformat(r["entryDay"]) <= date.fromisoformat(r["indexDay"]), d + " entry")
            if d != source:
                check((d, source, r["kind"]) == ("23-7792", "23-7791", "candidate"), d + " linkage")
        if r["kind"] == "court":
            court.add(d)
        if cache and url not in sources:
            verify_source(cache, r)
        signature = r["sha256"], r["pageCount"], r["hashBasis"]
        check(sources.setdefault(url, signature) == signature, d + " inconsistent source")
    check((len(leads), len(sources)) == (48, 34), "inventory")
    check({r["docket"] for r in leads} == draw | {"24-1177"}, "coverage")
    check(court == (draw - {"23-7792", "24A1107"}) | {"24-1177"}, "court locators")
    print(f"{len(leads)} locators in {len(sources)} sources. "
          f"Court documents for {len(draw & court)}/30 comparison matters. "
          "Two additional orders for one existing grant matter.")
    print("Verified source bytes and page counts." if cache else "Checked metadata only.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    packet = HERE / "emergency-protocol-review-v1.zip"
    parser.add_argument("--packet", type=Path, default=packet if packet.is_file() else None)
    parser.add_argument("--cache", type=Path, help="Local source snapshot. Requires pdfinfo.")
    args = parser.parse_args()
    verify(args.packet, args.cache)
