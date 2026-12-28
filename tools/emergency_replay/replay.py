"""Offline replay of the two historical versions used in the score audit."""
import csv
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INPUT = Path("data/external/legislative/simulation-campaign-v21-paper.csv")
SOURCE = Path("src/main/java")
CAMPAIGN = "constitutional-review-campaign-v2.csv"
DIAGNOSTIC = "mechanism-ablation-v2.csv"
PROBE = "historical-probe.csv"


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def fingerprint(directory):
    manifest = {p.relative_to(directory).as_posix(): digest(p) for p in sorted(directory.rglob("*.java"))}
    return hashlib.sha256(json.dumps(manifest, sort_keys=True).encode("ascii")).hexdigest()


def restore(directory, spec):
    # Edits use half-open, zero-based source line intervals in descending order.
    for name, edits in spec["changes"].items():
        path = directory / name
        if not path.resolve().is_relative_to(directory.resolve()) or path.suffix != ".java":
            raise ValueError("Invalid historical source path")
        if edits is None:
            path.unlink()
            continue
        lines = path.read_text().splitlines(keepends=True) if path.exists() else []
        for start, end, replacement in edits:
            lines[start:end] = replacement.splitlines(keepends=True)
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes("".join(lines).encode("utf-8"))
    if fingerprint(directory) != spec["java_sha256"]:
        raise ValueError("Historical source reconstruction differs from frozen Java files")


def main():
    reference = json.loads((HERE / "versions.json").read_text())
    if digest(ROOT / INPUT) != reference["input_sha256"]:
        raise ValueError("The legislative fixture has changed")
    records = []
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        (work / INPUT).parent.mkdir(parents=True)
        shutil.copyfile(ROOT / INPUT, work / INPUT)
        shutil.copytree(ROOT / SOURCE, work / SOURCE, ignore=shutil.ignore_patterns("*.class"))
        # The original package-private main is callable from this separate driver even on JDK 21.
        launcher = work / "Launch.java"
        launcher.write_text("package constitutionalreview; public class Launch {"
                            "public static void main(String[] argv){Main.main(argv);}}")
        for phase in ("relief_fix", "original"):
            spec = reference[phase]
            restore(work / SOURCE, spec)
            classes = work / phase
            classes.mkdir()
            subprocess.run(["javac", "--release", "21", "-d", classes, launcher,
                            *sorted((work / SOURCE).rglob("*.java"))], cwd=work, check=True)
            for flags, runs, matters in ((["--campaign", "v2"], 80, 64), (["--mechanism-ablation"], 60, 48)):
                subprocess.run(["java", "-Xmx768m", "-cp", classes, "constitutionalreview.Launch", *flags,
                                "--runs", str(runs), "--cases", str(matters), "--seed", "20260501",
                                "--output-dir", phase, "--legislative-input", INPUT],
                               cwd=work, check=True, stdout=subprocess.DEVNULL)
            subprocess.run([sys.executable, HERE / "reproduce.py", work, "--output", classes / PROBE], check=True)
            for filename in (CAMPAIGN, DIAGNOSTIC, PROBE):
                if digest(classes / filename) != spec[filename]:
                    raise ValueError(f"{phase}: {filename} did not reproduce")
            with (classes / PROBE).open(newline="") as stream:
                records.extend(dict(phase=phase, **r) for r in csv.DictReader(stream))
            print(f"{phase} Java tree, campaign, ablations and 390 probe rows match their frozen fingerprints.")
    with (ROOT / "reports/emergency-historical-replay-v1.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


if __name__ == "__main__":
    main()
