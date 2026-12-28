#!/usr/bin/env python3
"""Lightweight Journal of Law and Courts manuscript checks."""

from __future__ import annotations

import re
import shutil
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import generate_figures
import review_references


ROOT = Path(__file__).resolve().parents[2]
MAIN = ROOT / "paper" / "emergency-review-constitutional-court-design.tex"
TITLE_PAGE = ROOT / "paper" / "title-page.tex"
SUPPLEMENT = ROOT / "paper" / "technical-supplement.tex"
PDF = MAIN.with_suffix(".pdf")
MAX_WORDS = 10_000
REQUIRED_GENERATED = [
    ROOT / "paper" / "figures" / "model_flow.tex",
    ROOT / "paper" / "figures" / "domain_claimant_success.tex",
    ROOT / "paper" / "figures" / "conflict_confidence_tradeoff.tex",
    ROOT / "paper" / "figures" / "emergency_profile.tex",
    ROOT / "paper" / "tables" / "calibration_guardrails.tex",
    ROOT / "paper" / "tables" / "calibration_classification.tex",
    ROOT / "paper" / "tables" / "v2_selected.tex",
    ROOT / "paper" / "tables" / "normative_scores.tex",
    ROOT / "paper" / "tables" / "emergency_walkthrough.tex",
    ROOT / "paper" / "tables" / "campaign_routing.tex",
    ROOT / "paper" / "tables" / "process_legitimacy_robustness.tex",
    ROOT / "paper" / "tables" / "mechanical_emergent.tex",
    ROOT / "paper" / "tables" / "pipeline_diagnostics.tex",
    ROOT / "paper" / "tables" / "calibration_quality.tex",
    ROOT / "paper" / "tables" / "parameter_justification.tex",
    ROOT / "paper" / "tables" / "uncertainty_bands.tex",
    ROOT / "paper" / "tables" / "sensitivity_drivers.tex",
    ROOT / "paper" / "tables" / "benchmark_readiness.tex",
    ROOT / "paper" / "tables" / "mechanism_summary.tex",
    ROOT / "paper" / "tables" / "model_weights.tex",
    ROOT / "paper" / "figures" / "score_credits.tex",
    *(ROOT / "paper" / "tables" / f"{key}.tex" for key in (
        "sampled_prior_uncertainty", "pathway_validation", "metric_semantics", "certiorari_multi_term",
        "procedure_levels", "primary_contrasts", "path_accounting", "other_outcomes", "review_references",
        "version_replay", "case_contrasts", "score_channels", "feedback_outcomes", "seed_ranges", "penalty_roots",
    )),
]

TOOL_DIRS = [
    Path("/Library/TeX/texbin"),
    Path("/opt/homebrew/bin"),
    Path("/usr/local/bin"),
]


def fail(message: str) -> None:
    print(f"JLC format check failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def warn(message: str) -> None:
    print(f"JLC format warning: {message}", file=sys.stderr)


def tool_path(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    for directory in TOOL_DIRS:
        candidate = directory / name
        if candidate.exists():
            return str(candidate)
    return None


def required_tool(name: str) -> str:
    found = tool_path(name)
    if not found:
        fail(f"{name} is required for local paper checks but was not found on PATH")
    return found


def tool_env() -> dict[str, str]:
    env = os.environ.copy()
    prefix = ":".join(str(directory) for directory in TOOL_DIRS if directory.exists())
    if prefix:
        env["PATH"] = prefix + ":" + env.get("PATH", "")
    return env


def strip_latex(source: str) -> str:
    source = re.sub(r"%.*", " ", source)
    source = re.sub(r"\\begin\{[^}]+\}|\\end\{[^}]+\}", " ", source)
    source = re.sub(r"\\[a-zA-Z*]+(?:\[[^\]]*\])?(?:\{[^{}]*\})?", " ", source)
    source = re.sub(r"[{}$^_&~]", " ", source)
    return source


def word_count(source: str) -> int:
    return len(re.findall(r"[A-Za-z][A-Za-z0-9'-]*", strip_latex(source)))


def rendered_word_count(pdf: Path) -> int:
    """Count all rendered tokens, including tables, captions and references."""
    if not pdf.is_file():
        fail(f"rendered word count requires {pdf.name}; run make paper")
    result = subprocess.run(
        [required_tool("pdftotext"), "-layout", str(pdf), "-"],
        check=True, capture_output=True, text=True, env=tool_env(),
    )
    words = len(result.stdout.split())
    if not words:
        fail(f"no text could be extracted from {pdf.name}")
    return words


def check_rendered_word_limit(pdf: Path) -> int:
    words = rendered_word_count(pdf)
    if words > MAX_WORDS:
        fail(f"rendered main manuscript has {words} words, above the {MAX_WORDS}-word limit (including tables and references)")
    return words


def has_cambridge_class() -> bool:
    kpsewhich = tool_path("kpsewhich")
    if not kpsewhich:
        return False
    try:
        result = subprocess.run(
            [kpsewhich, "cup-journal.cls"],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            env=tool_env(),
        )
    except FileNotFoundError:
        return False
    return result.returncode == 0


def check_domain_heatmap_layout() -> None:
    figure = ROOT / "paper" / "figures" / "domain_claimant_success.tex"
    if not figure.exists():
        return
    source = figure.read_text()
    headers = [
        (float(x), float(y), label)
        for x, y, label in re.findall(
            r"\\put\(([0-9.]+),([0-9.]+)\)\{\\makebox\(0,0\)\{\\textbf\{([^}]+)\}\}\}",
            source,
        )
    ]
    cells = [
        (float(x), float(y), float(width), float(height))
        for x, y, width, height in re.findall(
            r"\\put\(([0-9.]+),([0-9.]+)\)\{\\color\{(?:red|black)![0-9]+\}\\rule\{([0-9.]+)mm\}\{([0-9.]+)mm\}\}",
            source,
        )
    ]
    row_labels = [
        (float(x), float(y), label)
        for x, y, label in re.findall(
            r"\\put\(([0-9.]+),([0-9.]+)\)\{\\makebox\(0,0\)\[r\]\{\\color\{(?:red|black)\}([^}]+)\}\}",
            source,
        )
    ]
    if len(headers) != 6 or len(cells) != 48 or len(row_labels) != 8:
        fail("domain claimant-success heatmap has an unexpected generated shape")

    header_y = min(y for _x, y, _label in headers)
    first_row_y = max(y for _x, y, _width, _height in cells)
    cell_height = max(height for _x, y, _width, height in cells if y == first_row_y)
    header_gap = header_y - (first_row_y + cell_height)
    if header_gap < 3.0:
        fail(f"domain heatmap header is too close to first row ({header_gap:.1f}mm gap)")

    first_row_cells = sorted((x, width) for x, y, width, _height in cells if y == first_row_y)
    left_gutter = first_row_cells[0][0] - max(x for x, _y, _label in row_labels)
    if left_gutter < 7.0:
        fail(f"domain heatmap row-label gutter is too narrow ({left_gutter:.1f}mm)")

    cell_gaps = [
        next_x - (x + width)
        for (x, width), (next_x, _next_width) in zip(first_row_cells, first_row_cells[1:])
    ]
    if min(cell_gaps) < 1.2:
        fail(f"domain heatmap column padding is too narrow ({min(cell_gaps):.1f}mm)")

    right_edge = max(x + width for x, _y, width, _height in cells)
    if right_edge > 126.0:
        fail(f"domain heatmap right edge is too close to the figure boundary ({right_edge:.1f}mm)")

    row_centers = sorted({y for _x, y, _label in row_labels}, reverse=True)
    row_gaps = [upper - lower for upper, lower in zip(row_centers, row_centers[1:])]
    if min(row_gaps) < 6.6:
        fail(f"domain heatmap row padding is too narrow ({min(row_gaps):.1f}mm)")


def check_conflict_confidence_axis_labels() -> None:
    figure = ROOT / "paper" / "figures" / "conflict_confidence_tradeoff.tex"
    if not figure.exists():
        return
    source = figure.read_text()
    if "Public confidence $\\uparrow$" in source or "Constitutional conflict $\\downarrow$" in source:
        fail("conflict/confidence figure should spell out metric direction instead of rotating arrow glyphs")
    if "\\rotatebox{90}{\\makebox(0,0){Process legitimacy (higher is better)}}" not in source:
        fail("conflict/confidence figure should use a clear rotated y-axis label outside the tick labels")

    x_label = re.search(
        r"\\put\(([0-9.]+),([0-9.]+)\)\{\\makebox\(0,0\)\{Constitutional conflict \(lower is better\)\}\}",
        source,
    )
    if not x_label:
        fail("conflict/confidence figure is missing the x-axis label")
    x_label_x = float(x_label.group(1))
    x_label_y = float(x_label.group(2))
    if not 64.0 <= x_label_x <= 68.0:
        fail(f"conflict/confidence x-axis label is not centered under the plot ({x_label_x:.1f}mm)")
    if x_label_y > 5.0:
        fail(f"conflict/confidence x-axis label is too close to the tick labels ({x_label_y:.1f}mm)")

    y_label = re.search(
        r"\\put\(([0-9.]+),([0-9.]+)\)\{\\rotatebox\{90\}\{\\makebox\(0,0\)\{Process legitimacy \(higher is better\)\}\}\}",
        source,
    )
    if not y_label:
        fail("conflict/confidence figure is missing the rotated y-axis label coordinates")
    y_label_x = float(y_label.group(1))
    y_label_y = float(y_label.group(2))
    if not 9.0 <= y_label_x <= 13.0:
        fail(f"conflict/confidence y-axis label is not in the left-axis gutter ({y_label_x:.1f}mm)")
    if not 40.0 <= y_label_y <= 46.0:
        fail(f"conflict/confidence y-axis label is not vertically centered ({y_label_y:.1f}mm)")

    random_label = re.search(
        r"\\put\(([0-9.]+),([0-9.]+)\)\{\\makebox\(0,0\)\[l\]\{\\colorbox\{white\}\{\\color\{black\}Random panels\}\}\}",
        source,
    )
    if not random_label:
        fail("conflict/confidence figure is missing the Random panels label")
    random_x = float(random_label.group(1))
    random_y = float(random_label.group(2))
    if not 67.0 <= random_x <= 77.0 or not 55.0 <= random_y <= 60.0:
        fail(f"Random panels label is outside its callout area ({random_x:.1f},{random_y:.1f}mm)")

    # Check actual marker coordinates against the campaign, not just the label margins.
    points = re.findall(r"\\qbezier\(([\d.]+),([\d.]+)\)", source)
    markers = re.findall(r"\\put\(([\d.]+),([\d.]+)\)\{\\color\{[^}]+\}\\rule\{([\d.]+)mm\}\{([\d.]+)mm\}", source)
    designs = generate_figures.SELECTED_SCENARIOS
    if len(points) != len(designs) or len(markers) != len(designs):
        fail("the conflict plot needs one point and leader per selected design")
    campaign = generate_figures.read_weighted_averages()
    for (key, _), point, marker in zip(designs, points, markers, strict=True):
        x, y = map(float, point)
        left, bottom, width, height = map(float, marker)
        expected_x = 24 + 86 * (campaign[key]["constitutionalConflict"] - .45) / .07
        expected_y = 16 + 54 * (campaign[key]["processLegitimacyProxy"] - .30) / .32
        if not (24 <= x <= 110 and 16 <= y <= 70) or max(
                abs(x - expected_x), abs(y - expected_y), abs(left + width/2 - expected_x),
                abs(bottom + height/2 - expected_y)) > .051:
            fail(f"clipped or misplaced conflict/legitimacy point for {key}")


def rendered_conflict_label_boxes() -> list[tuple[str, float, float, float, float]]:
    figure = ROOT / "paper" / "figures" / "conflict_confidence_tradeoff.tex"
    source = figure.read_text()
    latexmk = required_tool("latexmk")
    pdftotext = required_tool("pdftotext")
    with tempfile.TemporaryDirectory(prefix="supreme-figure-check-") as temp_raw:
        temp = Path(temp_raw)
        (temp / "fragment.tex").write_text(source)
        (temp / "figure-check.tex").write_text(
            "\n".join(
                [
                    r"\documentclass{article}",
                    r"\usepackage{xcolor}",
                    r"\usepackage{graphicx}",
                    r"\pagestyle{empty}",
                    r"\begin{document}",
                    r"\input{fragment.tex}",
                    r"\end{document}",
                    "",
                ]
            )
        )
        subprocess.run(
            [latexmk, "-pdf", "-interaction=nonstopmode", "-halt-on-error", "figure-check.tex"],
            cwd=temp,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            env=tool_env(),
            check=True,
        )
        result = subprocess.run(
            [pdftotext, "-bbox", "figure-check.pdf", "-"],
            cwd=temp,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=tool_env(),
            check=True,
        )
    bbox = result.stdout
    page = re.search(r"<page[^>]*width=\"([\d.]+)\"[^>]*height=\"([\d.]+)\"", bbox)
    if not page:
        fail("could not inspect rendered conflict/confidence figure labels")
    page_width = float(page.group(1))
    page_height = float(page.group(2))
    label_words = {
        "Current-like",
        "18-year",
        "terms",
        "Written",
        "reasons",
        "Auto",
        "merits",
        "Restraint",
        "Recusal",
        "enforce",
        "Random",
        "panels",
        "Integrity",
        "pkg",
    }
    boxes: list[tuple[str, float, float, float, float]] = []
    word_pattern = re.compile(
        r"<word[^>]*xMin=\"([\d.]+)\"[^>]*yMin=\"([\d.]+)\"[^>]*xMax=\"([\d.]+)\"[^>]*yMax=\"([\d.]+)\"[^>]*>([^<]+)</word>"
    )
    for match in word_pattern.finditer(bbox):
        text = (
            match.group(5)
            .replace("&amp;", "&")
            .replace("&lt;", "<")
            .replace("&gt;", ">")
        )
        normalized = text.strip().strip(".,;:")
        if normalized not in label_words:
            continue
        left, top, right, bottom = map(float, match.groups()[:4])
        if left < 0.5 or top < 0.5 or right > page_width - 0.5 or bottom > page_height - 0.5:
            fail(f"rendered conflict/confidence label word is clipped: {text}")
        boxes.append((normalized, left, top, right, bottom))
    found = {label for label, *_ in boxes}
    missing = sorted(label_words - found)
    if missing:
        fail("rendered conflict/confidence figure is missing label words: " + ", ".join(missing))
    return boxes


def check_rendered_conflict_label_layout() -> None:
    boxes = rendered_conflict_label_boxes()
    for index, current in enumerate(boxes):
        current_label, left, top, right, bottom = current
        for other_label, other_left, other_top, other_right, other_bottom in boxes[index + 1:]:
            horizontal = min(right, other_right) - max(left, other_left)
            vertical = min(bottom, other_bottom) - max(top, other_top)
            if horizontal > 0.5 and vertical > 0.5:
                fail(
                    "rendered conflict/confidence label words overlap: "
                    f"{current_label} and {other_label}"
                )


def main() -> None:
    strict_submission = "--strict-submission" in sys.argv
    require_cambridge_class = "--require-cambridge-class" in sys.argv
    source = MAIN.read_text()
    title_page = TITLE_PAGE.read_text() if TITLE_PAGE.exists() else ""
    if not SUPPLEMENT.exists():
        fail("anonymous technical supplement source is missing")
    supplement = SUPPLEMENT.read_text()
    supplemental_tables = ["normative_scores", "pipeline_diagnostics", "mechanical_emergent", "model_weights"]
    positions = [supplement.find(f"\\input{{tables/{name}}}") for name in supplemental_tables]
    if any(position < 0 for position in positions) or positions != sorted(positions):
        fail("technical supplement must retain Tables S1-S4 in the documented order")
    for number in range(1, 5):
        if f"Table~S{number}" not in source:
            fail(f"main manuscript must refer to technical supplement Table S{number}")

    required_snippets = [
        ("official JLC class option", "journal=jlc"),
        ("research article template option", "manuscript=research-article"),
        ("anonymous review mode", "\\anonymoustrue"),
        ("data availability statement", "Data Availability Statement"),
        ("funding statement", "Funding Statement"),
        ("competing interests declaration", "Competing Interests"),
        ("AI assistance statement", "AI Assistance Statement"),
        ("author-date fallback", "\\usepackage[authoryear,round]{natbib}"),
        ("hidden hyperlink borders", "\\hypersetup{hidelinks}"),
        ("U.S. scope", "Emergency Relief at the U.S. Supreme Court"),
        ("double-spaced case notes", r"\setlength{\baselineskip}{\dimexpr\f@size pt*2\relax}"),
        ("theory section", r"\section{Why the evidence permits competing expectations}"),
        ("simulation section", r"\section{Design of the simulation}"),
        ("observed scope", r"\section{What can an application history establish?}"),
        ("simulation boundary", "No record represents the vote of an actual Justice."),
        ("prediction boundary", "I therefore make no prediction claim."),
        ("causal boundary", "cannot identify the effect of granting relief"),
        ("procedural event table", "tables/procedure_levels"),
        ("corrected primary table", "tables/primary_contrasts"),
        ("fixed-history table", "tables/path_accounting"),
        ("separate outcomes", "tables/other_outcomes"),
        ("sensitivity figure", "figures/score_credits"),
        ("numerical claim ledger", "paper/emergency-estimates.csv"),
        ("offline author-date bibliography", "tables/review_references"),
        ("source audit", "paper/source-audit.csv"),
    ]
    for label, snippet in required_snippets:
        if snippet not in source:
            fail(f"missing {label}: {snippet}")

    if require_cambridge_class and not has_cambridge_class():
        fail("official Cambridge cup-journal.cls is not available on this TeX installation")

    article = source + "\n" + supplement
    title = re.search(r"\\title\{([^\n]+)\}", source)
    abstract = re.search(r"\\begin\{abstract\}\s*(.*?)\s*\\end\{abstract\}", source, re.S)
    if not title or title.group(0) not in supplement or not abstract:
        fail("article and supplement must share the study title and the article needs an abstract")
    if title_page and (title.group(0) not in title_page or abstract.group(1) not in title_page):
        fail("separate title page must use the current title and abstract")
    if abstract.group(1) not in (ROOT / "paper/abstract-variants.md").read_text():
        fail("the submission abstract differs from the article")
    if (ROOT / "paper/tables/review_references.tex").read_text() != review_references.generate():
        fail("offline bibliography is stale")
    for generated in REQUIRED_GENERATED:
        if not generated.exists():
            fail(f"missing generated manuscript fragment: {generated.relative_to(ROOT)}")
        ref = generated.relative_to(ROOT / "paper").with_suffix("").as_posix()
        if article.count(r"\input{" + ref + "}") != 1:
            fail(f"each required fragment needs one placement: {ref}")
    data_index = source.find("Data Availability Statement")
    bibliography_index = source.find(r"\printbibliography")
    if data_index < 0 or data_index > bibliography_index:
        fail("Data Availability Statement must appear before the reference list")

    generated_source = "\n".join(path.read_text() for path in REQUIRED_GENERATED)
    combined_source = article + "\n" + generated_source
    if "Jacob Anderson" in combined_source or "github.com/Jacoba" in combined_source:
        fail("anonymous manuscript or supplement contains identifying author or repository text")
    exhibits = re.findall(r"\\begin\{(figure|table)\}(.*?)\\end\{\1\}", combined_source, re.S)
    figure_count = sum(kind == "figure" for kind, _ in exhibits)
    labels = set()
    for kind, body in exhibits:
        label = re.search(r"\\label\{((?:fig|tab):[^}]+)\}", body)
        if not label or label[1] in labels or r"\ref{" + label[1] + "}" not in article:
            fail(f"each {kind} needs a unique label and a text reference: {label[1] if label else 'missing'}")
        labels.add(label[1])
        if not re.search(r"\\Description\{[^}]+\}", body):
            fail(f"missing text alternative for {label[1]}")
        if kind == "figure" and ("ActualText=" not in body or "AI-assisted" not in body):
            fail(f"missing figure replacement text or tool disclosure for {label[1]}")
    if figure_count != 5 or len(exhibits) - figure_count != 30:
        fail("expected one main and four additional figures, four main and 26 supplemental tables")

    check_domain_heatmap_layout()
    check_conflict_confidence_axis_labels()
    check_rendered_conflict_label_layout()

    words = word_count(source)
    if words < 3_000:
        warn(f"main manuscript source-prose estimate is only {words} words; review exposition")
    rendered_words = None
    if strict_submission or "--rendered-word-count" in sys.argv:
        rendered_words = check_rendered_word_limit(PDF)

    if strict_submission and not TITLE_PAGE.exists():
        fail("strict submission check requires a separate non-anonymous title page")
    if TITLE_PAGE.exists():
        if "Competing interests:" not in title_page:
            fail("title page must include the explicit competing interests declaration")
        if "Author Name" in title_page or "author@example.com" in title_page:
            message = "title page still contains placeholder author fields for non-anonymous submission"
            if strict_submission:
                fail(message)
            warn(message)

    length = f"{rendered_words} rendered main-PDF words including tables and references" if rendered_words is not None else f"{words} source-prose words estimated; rendered length not yet checked"
    print(f"JLC format check passed ({length}, {figure_count} figures).")


if __name__ == "__main__":
    main()
