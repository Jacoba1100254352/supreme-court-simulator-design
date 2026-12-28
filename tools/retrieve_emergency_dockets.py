"""Optional public-source refresh. Save only a new local snapshot under ignored out/."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
import subprocess
import time
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / "reports/emergency-implementation-priority-queue-v1.csv"
BASE = "https://www.supremecourt.gov/docket/docketfiles/html/public/"


def plain(text):
    return " ".join(unescape(re.sub("<[^>]*>", " ", text)).split())


def parse(data, docket):
    html = data.decode("utf-8", errors="replace")
    if not re.search(r"Docket for\s+" + re.escape(docket) + r"(?:\s|<|$)", html, re.I):
        raise ValueError("unexpected docket")
    header = {}
    for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>", html.split('id="proceedings"')[0], re.S):
        cells = [plain(t) for t in re.findall(r"<td\b[^>]*>(.*?)</td>", row, re.S)]
        if len(cells) == 2 and cells[0].endswith(":"):
            header[cells[0][:-1]] = cells[1]
    entries = []
    for day, body in re.findall(r'<td class="ProceedingDate">(.*?)</td>\s*<td>(.*?)</td>', html, re.S):
        when = datetime.strptime(plain(day), "%b %d %Y").date().isoformat()
        links = [(plain(label), urljoin(BASE, unescape(url))) for url, label in
                 re.findall(r'<a\s+href\s*=\s*["\']?([^"\'\s>]+)["\']?[^>]*>(.*?)</a>', body, re.S)]
        entries.append((when, plain(body.split('<span class="documentlinks">')[0]), links))
    if not entries or "Title" not in header:
        raise ValueError("no usable proceeding table")
    return header, entries


def retrieve(url, dest):
    if dest.exists():
        return dest.read_bytes()
    if urlsplit(url).netloc != "www.supremecourt.gov" or not url.startswith("https://"):
        raise ValueError("unexpected court URL")
    time.sleep(.65)
    result = subprocess.run(["curl", "--proto", "=https", "--fail", "--silent", "--show-error",
                             "--max-time", "28", "--location", url], capture_output=True, check=True)
    return result.stdout


def capture(docket, source, folder):
    dest = folder / (docket + ".html")
    record = folder / (docket + ".json")
    if record.is_file():
        saved = json.loads(record.read_text())
        if dest.is_file() and sha256(dest.read_bytes()).hexdigest() == saved["sha256"]:
            return saved
    row = dict(docket=docket, url=source, retrievedUTC=datetime.now(timezone.utc).date().isoformat(), status="unavailable",
               sha256="", docketed="", lowerCourt="", lowerNumbers="", linked="", entryCount="",
               firstEntry="", lastEntry="")
    for url in dict.fromkeys([source, BASE+docket.lower()+".html", BASE+docket+".html"]):
        try:
            data = retrieve(url, dest)
            header, entries = parse(data, docket)
        except (subprocess.CalledProcessError, ValueError):
            continue
        dest.write_bytes(data)
        row.update(url=url, retrievedUTC=datetime.now(timezone.utc).date().isoformat(), status="retrieved",
                   sha256=sha256(data).hexdigest(), docketed=header.get("Docketed", ""),
                   lowerCourt=header.get("Lower Ct", ""), lowerNumbers=header.get("Case Numbers", ""),
                   linked=header.get("Linked with", ""), entryCount=len(entries),
                   firstEntry=min(e[0] for e in entries), lastEntry=max(e[0] for e in entries))
        record.write_text(json.dumps(row, indent=2)+"\n")
        break
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=ROOT / "out" / "emergency-source-refresh")
    args = parser.parse_args()
    folder = args.snapshot.resolve()
    if not any(folder.is_relative_to(ROOT / part) for part in ("out", "dist")):
        parser.error("Use an ignored out/ or dist/ subdirectory")
    folder.mkdir(parents=True, exist_ok=True)
    with QUEUE.open(newline="") as stream:
        queue = list(csv.DictReader(stream))
    rows = []
    for i, row in enumerate(queue, 1):
        key = row["docketNumber"]
        if not re.fullmatch(r"[0-9]+[A-][0-9]+", key):
            raise ValueError("Unexpected docket identifier")
        rows.append(capture(key, row["sourceUrl"], folder))
        if not i % 20 or rows[-1]["status"] != "retrieved":
            print(i, key, rows[-1]["status"], flush=True)
    with (folder / "dockets.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(sum(r["status"] == "retrieved" for r in rows), "of", len(rows), "dockets parsed")


if __name__ == "__main__":
    main()
