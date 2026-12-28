"""Reproduce the three emergency-rule sensitivity comparisons using a local checkout."""
import argparse
import csv
import io
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

VARIANTS = (
    "mandatory-written-emergency-reasoning",
    "automatic-merits-follow-up",
    "emergency-restraint-court",
)
SEEDS = tuple(20260501 + 10000019 * index for index in range(13))


def compile_probes(project, work):
    classes, neutral = work / "classes", work / "neutral"
    classes.mkdir()
    neutral.mkdir()
    source_dir = project / "src/main/java"
    sources = sorted(str(path.relative_to(project)) for path in source_dir.rglob("*.java"))
    subprocess.run(["javac", "--release", "21", "-d", str(classes), *sources],
                   check=True, cwd=project)
    subprocess.run(["javac", "--release", "21", "-cp", str(classes), "-d", str(classes),
                    str(Path(__file__).with_name("ResearchProbe.java").resolve())], check=True)

    original = source_dir / "constitutionalreview/institution/ConstitutionalReviewProcess.java"
    text = original.read_text()
    start = text.index("private double emergencyDownstreamEffect(")
    end = text.index("private boolean governmentNoncompliance(", start)
    function = text[start:end]
    replacements = {
        "(emergencyProcedure.reasonedOrder() ? 0.08 : 0.0)": "0.0",
        "(emergencyProcedure.meritsAccelerated() ? 0.10 : 0.0)": "0.0",
        "effect -= 0.08;": "effect -= 0.0;",
    }
    for expression, replacement in replacements.items():
        if function.count(expression) != 1:
            raise ValueError("Expected a unique credit in the downstream function: " + expression)
        function = function.replace(expression, replacement)
    altered = work / original.name
    altered.write_text(text[:start] + function + text[end:])
    subprocess.run(["javac", "--release", "21", "-cp", str(classes), "-d", str(neutral),
                    str(altered)], check=True)
    return {"current": str(classes), "zero": os.pathsep.join([str(neutral), str(classes)])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--output", type=Path, default=Path("reproduced-results.csv"))
    parser.add_argument("--paper-seed-only", action="store_true")
    args = parser.parse_args()
    project = args.project.resolve()
    seeds = SEEDS[:1] if args.paper_seed_only else SEEDS

    with TemporaryDirectory() as directory:
        paths = compile_probes(project, Path(directory))

        def simulate(job):
            variant, seed, mode = job
            command = ["java", "-cp", paths[mode], "constitutionalreview.experiment.ResearchProbe",
                       str(seed), variant]
            run = subprocess.run(command, cwd=project, check=True, capture_output=True, text=True)
            return [dict(variant=variant, seed=seed, mode=mode, **row)
                    for row in csv.DictReader(io.StringIO(run.stdout))]

        jobs = [(variant, seed, mode) for variant in VARIANTS for seed in seeds
                for mode in ("current", "zero")]
        with ThreadPoolExecutor(max_workers=2) as workers:
            results = [row for group in workers.map(simulate, jobs) for row in group]
    with args.output.open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved {len(results)} comparisons to {args.output}")


if __name__ == "__main__":
    main()
