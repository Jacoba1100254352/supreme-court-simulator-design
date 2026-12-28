#!/usr/bin/env python3
"""Generate lightweight LaTeX figure and table fragments from report outputs.

The fragments use only standard LaTeX picture primitives plus xcolor, so the
paper remains portable across the local fallback build and the Cambridge
template path.
"""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CAMPAIGN_CSV = ROOT / "reports" / "constitutional-review-campaign-v2.csv"
CALIBRATION_CSV = ROOT / "reports" / "calibration-baseline.csv"
SWEEP_CSV = ROOT / "reports" / "parameter-sweep-v4.csv"
SWEEP_DRIVERS_CSV = ROOT / "reports" / "parameter-sweep-drivers-v4.csv"
PRIOR_UNCERTAINTY_CSV = ROOT / "reports" / "prior-uncertainty-v1.csv"
PATHWAY_DASHBOARD_CSV = ROOT / "reports" / "pathway-validation-dashboard-v1.csv"
METRIC_SEMANTICS_CSV = ROOT / "reports" / "metric-semantics-v1.csv"
MECHANISM_CSV = ROOT / "reports" / "mechanism-ablation-v2.csv"
BENCHMARK_READINESS_CSV = ROOT / "reports" / "benchmark-readiness-v1.csv"
CERTIORARI_MULTI_TERM_BENCHMARK_CSV = (
    ROOT / "reports" / "certiorari-multi-term-benchmark-v1.csv"
)
FIGURE_DIR = ROOT / "paper" / "figures"
TABLE_DIR = ROOT / "paper" / "tables"

SELECTED_SCENARIOS = [
    ("current-us-like", "Current-like"),
    ("term-limited-balanced", "18-year terms"),
    ("mandatory-written-emergency-reasoning", "Written reasons"),
    ("automatic-merits-follow-up", "Auto merits"),
    ("emergency-restraint-court", "Restraint"),
    ("strong-recusal-enforcement", "Recusal enforce."),
    ("randomized-merits-panels", "Random panels"),
    ("emergency-integrity-package", "Integrity pkg."),
]

FIELDS = [
    "emergencyOrderRate", "emergencyGrantRate", "shadowReliefRate", "meritsReviewRate",
    "emergencyGrantConditionalRate", "emergencyGrantPerEmergencyStayDocket",
    "meritsAccelerationPerEmergencyStayDocket",
    "admissionRate",
    "certiorariAdmissionRate",
    "courtRequestedResponseRate",
    "cvsgRequestRate",
    "paidCfrRequestRate",
    "ifpCfrRequestRate",
    "directionalScore",
    "rightsPriorityScore",
    "emergencyRestraintScore",
    "democraticResponsivenessPriorityScore",
    "legalStabilityPriorityScore",
    "lowConflictScore",
    "administrativeFeasibilityScore",
    "emergencyProcessIrregularity",
    "processLegitimacyProxy",
    "legalStability",
    "rightsProtection",
    "partisanAlignment",
    "shadowDocketAbuse",
    "emergencyLegitimacyRisk",
    "legitimacy",
    "constitutionalConflict",
    "democraticResponsiveness",
    "administrativeCost",
    "publicConfidence",
    "lowerCourtSplitDepth",
    "genuineLowerCourtSplitRate",
    "lowerCourtIdeologicalDrift",
    "lowerCourtResistanceRisk",
    "eliteAcceptance",
    "forumShoppingPressure",
    "preReviewSettlementPressure",
    "settledBeforeReviewRate",
    "strategicPlaintiffSelection",
    "repeatPlayerAdvantage",
    "repeatPlayerLearning",
    "emergencyIncentiveLearning",
    "complianceLearning",
    "barCapital",
    "claimStrength",
    "vehicleQuality",
    "governmentNoncomplianceRate",
    "enforcementCapacity",
    "emergencyOpportunism",
    "recusalIncentivePressure",
    "reasonedEmergencyOrderRate",
    "meritsAccelerationRate",
    "constitutionalRemandRate",
    "publicInterestFilteredRate",
    "precedentDurability",
    "emergencyDownstreamEffect",
    "lowerCourtCompliance",
    "rightsClaimantSuccess",
    "emergencyRightsClaimantSuccess",
    "rightsDomainClaimantSuccess",
    "structuralDomainClaimantSuccess",
    "electionDomainClaimantSuccess",
    "executivePowerDomainClaimantSuccess",
    "administrativeDomainClaimantSuccess",
    "economicDomainClaimantSuccess",
]


def fmt(value: float) -> str:
    return f"{value:.1f}"


def tex_escape(value: str) -> str:
    return (
        value.replace("\\", "\\textbackslash{}")
        .replace("&", "\\&")
        .replace("%", "\\%")
        .replace("$", "\\$")
        .replace("#", "\\#")
        .replace("_", "\\_")
        .replace("{", "\\{")
        .replace("}", "\\}")
    )


def humanize_identifier(value: str) -> str:
    """Convert generated metric keys into journal-table labels that can wrap."""
    spaced = value.replace("_", " ")
    spaced = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", spaced)
    spaced = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", spaced)
    spaced = spaced.replace("PP", "percentage points")
    spaced = spaced.replace("QPC", "QPC")
    return " ".join(spaced.split()).lower()


def fmt3(value: float) -> str:
    return f"{value:.3f}"


def clamp01(value: float) -> float:
    return max(0.0, min(1.0, value))


def read_weighted_averages() -> dict[str, dict[str, float]]:
    totals: dict[str, defaultdict[str, float]] = defaultdict(lambda: defaultdict(float))
    weights: dict[str, float] = defaultdict(float)
    with CAMPAIGN_CSV.open(newline="") as handle:
        for row in csv.DictReader(handle):
            key = row["scenarioKey"]
            weight = float(row.get("caseWeight") or 1.0)
            weights[key] += weight
            for field in FIELDS:
                # V2 has an explicit schema. Zero is substantive, and a missing column is a build error.
                totals[key][field] += float(row[field]) * weight
    return {
        key: {field: totals[key][field] / weights[key] for field in FIELDS}
        for key in totals
    }


def write_model_flow() -> None:
    lines = [
        "% Auto-generated by paper/scripts/generate_figures.py",
        "\\begingroup",
        "\\setlength{\\unitlength}{1mm}",
        "\\begin{picture}(128,82)",
        "\\scriptsize",
        "\\put(3,62){\\framebox(22,9){Potential cases}}",
        "\\put(28,62){\\framebox(22,9){Access path}}",
        "\\put(53,62){\\framebox(24,9){Admission screen}}",
        "\\put(6,43){\\framebox(20,8){Screen out}}",
        "\\put(31,43){\\framebox(20,8){Settlement}}",
        "\\put(56,43){\\framebox(22,8){\\shortstack{Emergency\\\\route}}}",
        "\\put(83,43){\\framebox(20,8){Merits route}}",
        "\\put(106,43){\\framebox(18,8){Decision}}",
        "\\put(48,24){\\framebox(36,8){Post-decision response}}",
        "\\put(4,6){\\framebox(18,8){Rights}}",
        "\\put(24,6){\\framebox(23,8){\\shortstack{Emergency\\\\effects}}}",
        "\\put(49,6){\\framebox(22,8){Lower courts}}",
        "\\put(73,6){\\framebox(20,8){Noncompliance}}",
        "\\put(95,6){\\framebox(14,8){Conflict}}",
        "\\put(111,6){\\framebox(13,8){Cost}}",
        "\\put(25,66.5){\\vector(1,0){3}}",
        "\\put(50,66.5){\\vector(1,0){3}}",
        "\\put(65,62){\\line(0,-1){5}}",
        "\\put(16,57){\\line(1,0){77}}",
        "\\put(16,57){\\vector(0,-1){6}}",
        "\\put(41,57){\\vector(0,-1){6}}",
        "\\put(67,57){\\vector(0,-1){6}}",
        "\\put(93,57){\\vector(0,-1){6}}",
        "\\put(78,47){\\vector(1,0){5}}",
        "\\put(103,47){\\vector(1,0){3}}",
        "\\put(115,43){\\line(0,-1){15}}",
        "\\put(115,28){\\vector(-1,0){31}}",
        "\\put(67,43){\\vector(0,-1){11}}",
        "\\put(66,24){\\line(0,-1){6}}",
        "\\put(13,18){\\line(1,0){104.5}}",
        "\\put(13,18){\\vector(0,-1){4}}",
        "\\put(35.5,18){\\vector(0,-1){4}}",
        "\\put(60,18){\\vector(0,-1){4}}",
        "\\put(83,18){\\vector(0,-1){4}}",
        "\\put(102,18){\\vector(0,-1){4}}",
        "\\put(117.5,18){\\vector(0,-1){4}}",
        "\\tiny",
        "\\put(6,74){\\makebox(0,0)[l]{A rule may change relief, scheduling or both after the same admission draw.}}",
        "\\end{picture}",
        "\\endgroup",
        "",
    ]
    (FIGURE_DIR / "model_flow.tex").write_text("\n".join(lines))


def write_conflict_confidence_tradeoff(averages: dict[str, dict[str, float]]) -> None:
    left, bottom, width, height = 24.0, 16.0, 86.0, 54.0
    x_min, x_max = 0.45, 0.52
    y_min, y_max = 0.30, 0.62
    label_positions = {
        "current-us-like": (92.0, 29.5, "c"),
        "term-limited-balanced": (46.0, 41.0, "r"),
        "mandatory-written-emergency-reasoning": (68.0, 40.0, "l"),
        "automatic-merits-follow-up": (45.0, 56.0, "r"),
        "emergency-restraint-court": (70.0, 66.0, "l"),
        "strong-recusal-enforcement": (70.0, 49.5, "l"),
        "randomized-merits-panels": (70.0, 57.0, "l"),
        "emergency-integrity-package": (45.0, 66.0, "r"),
    }
    lines = [
        "% Auto-generated by paper/scripts/generate_figures.py",
        "\\begingroup",
        "\\setlength{\\unitlength}{1mm}",
        "\\setlength{\\fboxsep}{0.45pt}",
        "\\begin{picture}(128,84)",
        "\\scriptsize",
    ]
    for tick in (0.45, 0.46, 0.47, 0.48, 0.49, 0.50, 0.51, 0.52):
        x = left + ((tick - x_min) / (x_max - x_min)) * width
        lines.extend([
            f"\\put({fmt(x)},{fmt(bottom)}){{\\color{{black!15}}\\line(0,1){{{fmt(height)}}}}}",
            f"\\put({fmt(x)},{fmt(bottom - 3.2)}){{\\makebox(0,0){{{tick:.2f}}}}}",
        ])
    for tick in (0.30, 0.36, 0.42, 0.48, 0.54, 0.60):
        y = bottom + ((tick - y_min) / (y_max - y_min)) * height
        lines.extend([
            f"\\put({fmt(left)},{fmt(y)}){{\\color{{black!15}}\\line(1,0){{{fmt(width)}}}}}",
            f"\\put({fmt(left - 4.0)},{fmt(y)}){{\\makebox(0,0)[r]{{{tick:.2f}}}}}",
        ])
    lines.extend([
        f"\\put({fmt(left)},{fmt(bottom)}){{\\line(1,0){{{fmt(width)}}}}}",
        f"\\put({fmt(left)},{fmt(bottom)}){{\\line(0,1){{{fmt(height)}}}}}",
    ])
    for key, label in SELECTED_SCENARIOS:
        values = averages[key]
        x = left + ((values["constitutionalConflict"] - x_min) / (x_max - x_min)) * width
        y = bottom + ((values["publicConfidence"] - y_min) / (y_max - y_min)) * height
        if not (left <= x <= left + width and bottom <= y <= bottom + height):
            raise ValueError(f"Conflict or legitimacy point outside axes for {key}. Recompute the limits.")
        shade = 42 + round(clamp01(values["emergencyProcessIrregularity"] / 0.32) * 55)
        color = "red!65!black" if key == "current-us-like" else f"black!{shade}"
        marker = 2.4 if key == "current-us-like" else 1.8
        if key in ("term-limited-balanced", "mandatory-written-emergency-reasoning"):
            marker = 0.6  # Almost coincident reported means. Preserve the true coordinates.
        label_x, label_y, anchor = label_positions[key]
        label_color = "red!65!black" if key == "current-us-like" else "black"
        if anchor == "r":
            leader_x = label_x + 2.2
        elif anchor == "l":
            leader_x = label_x - 2.2
        else:
            leader_x = label_x
        leader_mid_x = (x + leader_x) / 2.0
        leader_mid_y = (y + label_y) / 2.0
        lines.extend([
            f"\\qbezier({fmt(x)},{fmt(y)})({fmt(leader_mid_x)},{fmt(leader_mid_y)})({fmt(leader_x)},{fmt(label_y)})",
            f"\\put({fmt(x - marker / 2.0)},{fmt(y - marker / 2.0)}){{\\color{{{color}}}\\rule{{{marker:.1f}mm}}{{{marker:.1f}mm}}}}",
            f"\\put({fmt(label_x)},{fmt(label_y)}){{\\makebox(0,0)[{anchor}]{{\\colorbox{{white}}{{\\color{{{label_color}}}{label}}}}}}}",
        ])
    lines.extend([
        f"\\put({fmt(left + width / 2.0)},{fmt(3.8)}){{\\makebox(0,0){{Constitutional conflict (lower is better)}}}}",
        f"\\put(11.0,{fmt(bottom + height / 2.0)}){{\\rotatebox{{90}}{{\\makebox(0,0){{Process legitimacy (higher is better)}}}}}}",
        "\\tiny",
        "\\put(45.0,77.0){\\makebox(0,0)[l]{Darker gray indicates greater irregularity. The current-like design is in red.}}",
        "\\end{picture}",
        "\\endgroup",
        "",
    ])
    (FIGURE_DIR / "conflict_confidence_tradeoff.tex").write_text("\n".join(lines))


def write_emergency_profile(averages: dict[str, dict[str, float]]) -> None:
    left_label, left_axis, scale = 45.0, 50.0, 70.0
    top, row_gap, bar_gap = 66.0, 7.2, 1.65
    metrics = [
        ("emergencyProcessIrregularity", "Emerg. irregularity", "black!75"),
        ("emergencyLegitimacyRisk", "Emerg. legit. risk", "black!45"),
        ("processLegitimacyProxy", "Process legit.", "black!18"),
    ]
    lines = [
        "% Auto-generated by paper/scripts/generate_figures.py",
        "\\begingroup",
        "\\setlength{\\unitlength}{1mm}",
        "\\begin{picture}(128,80)",
        "\\scriptsize",
    ]
    for tick in (0.0, 0.2, 0.4, 0.6):
        x = left_axis + tick * scale
        lines.extend([
            f"\\put({fmt(x)},{fmt(8.0)}){{\\color{{black!15}}\\line(0,1){{62.0}}}}",
            f"\\put({fmt(x)},{fmt(4.7)}){{\\makebox(0,0){{{tick:.1f}}}}}",
        ])
    for row_index, (key, label) in enumerate(SELECTED_SCENARIOS):
        values = averages[key]
        y = top - row_index * row_gap
        label_color = "red" if key == "current-us-like" else "black"
        lines.append(f"\\put({fmt(left_label)},{fmt(y)}){{\\makebox(0,0)[r]{{\\color{{{label_color}}}{label}}}}}")
        for metric_index, (field, _metric_label, color) in enumerate(metrics):
            bar_color = ("red!80", "red!55", "red!25")[metric_index] if key == "current-us-like" else color
            bar_y = y + (1 - metric_index) * bar_gap
            value = max(0.0, averages[key][field])
            bar_width = max(value * scale, 0.35)
            lines.append(
                f"\\put({fmt(left_axis)},{fmt(bar_y)}){{\\color{{{bar_color}}}\\rule{{{bar_width:.1f}mm}}{{1.1mm}}}}"
            )
            lines.append(
                f"\\put({fmt(min(left_axis + bar_width + 1.2, 122.0))},{fmt(bar_y + 0.55)})"
                f"{{\\makebox(0,0)[l]{{\\tiny {value:.2f}}}}}"
            )
    legend_positions = [
        (30.0, 74.0, metrics[0][1], metrics[0][2]),
        (79.0, 74.0, metrics[1][1], metrics[1][2]),
        (30.0, 70.2, metrics[2][1], metrics[2][2]),
    ]
    for x, y, label, color in legend_positions:
        lines.extend([
            f"\\put({fmt(x)},{fmt(y)}){{\\color{{{color}}}\\rule{{5.0mm}}{{1.8mm}}}}",
            f"\\put({fmt(x + 7.0)},{fmt(y + 0.3)}){{\\makebox(0,0)[l]{{{label}}}}}",
        ])
    lines.extend([
        "\\put(76.0,1.0){\\makebox(0,0){Raw normalized simulation average}}",
        "\\end{picture}",
        "\\endgroup",
        "",
    ])
    (FIGURE_DIR / "emergency_profile.tex").write_text("\n".join(lines))


def heat_color(value: float, scale_max: float, current: bool = False) -> tuple[str, str]:
    shade = 8 + round(clamp01(value / scale_max) * 72)
    color = f"red!{shade}" if current else f"black!{shade}"
    text = "white" if shade >= 54 else "black"
    return color, text


def delta_heat_color(value: float, scale_max: float) -> tuple[str, str]:
    shade = 7 + round(clamp01(abs(value) / scale_max) * 70)
    if abs(value) < 0.005:
        return "black!5", "black"
    color = f"black!{shade}" if value > 0 else f"red!{shade}"
    text = "white" if shade >= 52 else "black"
    return color, text


def write_domain_claimant_success(averages: dict[str, dict[str, float]]) -> None:
    columns = [
        ("rightsDomainClaimantSuccess", "Rights"),
        ("structuralDomainClaimantSuccess", "Struct."),
        ("electionDomainClaimantSuccess", "Elect."),
        ("executivePowerDomainClaimantSuccess", "Exec."),
        ("administrativeDomainClaimantSuccess", "Admin."),
        ("economicDomainClaimantSuccess", "Econ."),
    ]
    left_label = 43.0
    left = 51.0
    top = 58.0
    cell_step = 12.4
    cell_w = 10.8
    cell_h = 5.2
    row_gap = 7.0
    header_y = 68.0
    lines = [
        "% Auto-generated by paper/scripts/generate_figures.py",
        "\\begingroup",
        "\\setlength{\\unitlength}{1mm}",
        "\\begin{picture}(128,72)",
        "\\scriptsize",
    ]
    baseline = averages["current-us-like"]
    for col_index, (_field, label) in enumerate(columns):
        x = left + col_index * cell_step
        lines.append(f"\\put({fmt(x + cell_w / 2.0)},{fmt(header_y)}){{\\makebox(0,0){{\\textbf{{{label}}}}}}}")
    for row_index, (key, label) in enumerate(SELECTED_SCENARIOS):
        values = averages[key]
        y = top - row_index * row_gap
        label_color = "red" if key == "current-us-like" else "black"
        lines.append(f"\\put({fmt(left_label)},{fmt(y + cell_h / 2.0)}){{\\makebox(0,0)[r]{{\\color{{{label_color}}}{label}}}}}")
        for col_index, (field, _label) in enumerate(columns):
            value = values[field] - baseline[field]
            x = left + col_index * cell_step
            fill, text = delta_heat_color(value, 0.30)
            lines.extend([
                f"\\put({fmt(x)},{fmt(y)}){{\\color{{{fill}}}\\rule{{{fmt(cell_w)}mm}}{{{fmt(cell_h)}mm}}}}",
                f"\\put({fmt(x + cell_w / 2.0)},{fmt(y + cell_h / 2.0)}){{\\makebox(0,0){{\\color{{{text}}}{value:+.2f}}}}}",
            ])
    lines.extend([
        "\\put(72.0,4.0){\\makebox(0,0){Change from current-like claimant success; black is higher, red is lower.}}",
        "\\end{picture}",
        "\\endgroup",
        "",
    ])
    (FIGURE_DIR / "domain_claimant_success.tex").write_text("\n".join(lines))


PACKAGE_COLUMNS = [
    ("current-us-like", "Current"),
    ("mandatory-written-emergency-reasoning", "Written"),
    ("automatic-merits-follow-up", "Auto."),
    ("emergency-restraint-court", "Restraint"),
]


def campaign_table(name, label, caption, description, records, columns, fields, note):
    """Keep one column per design and give each row its own denominator label."""
    header = "Measure & " + " & ".join(tex_escape(short) for _, short in columns)
    lines = [
        "% Generated by generate_figures.py",
        r"\begin{table}[htbp]", r"\centering", r"\caption{" + caption + "}",
        r"\label{tab:" + label + "}", r"\Description{" + description + "}",
        r"\footnotesize\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.1}",
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}l" + "r" * len(columns) + "@{}}",
        r"\toprule", header + r" \\", r"\midrule",
    ]
    for field, title in fields:
        values = [fmt3(float(records[key][field])) for key, _ in columns]
        lines.append(tex_escape(title) + " & " + " & ".join(values) + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular*}", r"\par\smallskip",
                  r"\begin{minipage}{\linewidth}\footnotesize\raggedright " + note + r"\end{minipage}",
                  r"\end{table}", ""])
    (TABLE_DIR / (name + ".tex")).write_text("\n".join(lines))


def write_selected_campaign_table(averages: dict[str, dict[str, float]]) -> None:
    campaign_table(
        "v2_selected", "v2-selected", "Selected outcomes in the broad campaign",
        "Weighted levels for current-like and alternative packages. Measures include score components.",
        averages, PACKAGE_COLUMNS + [("strong-recusal-enforcement", "Recusal"),
                                     ("randomized-merits-panels", "Panels"),
                                     ("emergency-integrity-package", "Integrity")],
        [("rightsProtection", "Rights protection"), ("emergencyProcessIrregularity", "Irregularity"),
         ("emergencyDownstreamEffect", "Disruption"), ("processLegitimacyProxy", "Process legitimacy"),
         ("lowerCourtCompliance", "Lower-court response"), ("administrativeCost", "Administrative cost")],
        "Weighted means of indices across 20 environments. Columns give whole designs in the historical "
        "campaign. The scores share components. The paired experiment uses a separate set of streams.",
    )


def compact_table(name, caption, description, headers, rows, widths=(), note=""):
    """Use wrapping columns for narrative comparisons. Never scale the font to fit long headings."""
    if widths:
        if len(widths) != len(headers) or sum(widths) > .95:
            raise ValueError(name)
        columns = "".join(r">{\raggedright\arraybackslash}p{" + str(w) + r"\linewidth}" for w in widths)
    else:
        columns = "l" + "r" * (len(headers) - 1)
    lines = [
        r"\begin{table}[htbp]", r"\centering", r"\caption{" + caption + "}",
        r"\label{tab:" + name.replace("_", "-") + "}", r"\Description{" + description + "}",
        r"\footnotesize\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.13}",
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}" + columns + "@{}}",
        r"\toprule", " & ".join(headers) + r" \\", r"\midrule",
    ]
    for row in rows:
        if len(row) != len(headers):
            raise ValueError(name)
        lines.append(" & ".join(tex_escape(x) for x in row) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular*}"]
    if note:
        lines += [r"\par\smallskip\begin{minipage}{\linewidth}\footnotesize\raggedright "
                  + note + r"\end{minipage}"]
    (TABLE_DIR / (name + ".tex")).write_text("\n".join(lines + [r"\end{table}", ""]))


SHORT_NAMES = dict(SELECTED_SCENARIOS) | {
    "constitutional-remand": "Remand", "supermajority-review": "60 percent",
    "public-interest-litigation-filter": "Interest filter", "judicial-electorate-selection": "Electorate",
    "remand-override-window-package": "Remand and override",
}


def write_normative_scores_table(averages: dict[str, dict[str, float]]) -> None:
    selected = [
        ("current-us-like", "Current-like"),
        ("term-limited-balanced", "18-year terms"),
        ("mandatory-written-emergency-reasoning", "Written reasons"),
        ("automatic-merits-follow-up", "Auto merits"),
        ("emergency-restraint-court", "Restraint"),
        ("strong-recusal-enforcement", "Recusal enforce."),
        ("judicial-electorate-selection", "Judicial electorate"),
        ("randomized-merits-panels", "Random panels"),
        ("emergency-integrity-package", "Integrity package"),
        ("constitutional-remand", "Constitutional remand"),
        ("public-interest-litigation-filter", "Public-interest filter"),
    ]
    fields = [
        ("rightsPriorityScore", "Rights priority"),
        ("emergencyRestraintScore", "Emergency restraint"),
        ("democraticResponsivenessPriorityScore", "Democratic response"),
        ("legalStabilityPriorityScore", "Legal stability"),
        ("lowConflictScore", "Low conflict"),
        ("administrativeFeasibilityScore", "Admin feasibility"),
    ]
    compact_table(
        "normative_scores", "How priorities change the scores of selected packages",
        "The current-like court has a lower restraint score than the three emergency packages.",
        ["Design", "Rights", "Restraint", "Democracy", "Stability", "Low conflict", "Feasibility"],
        [[label, *[fmt3(averages[key][field]) for field, _ in fields]] for key, label in selected],
    )


def write_emergency_walkthrough_table() -> None:
    with CAMPAIGN_CSV.open(newline="") as handle:
        rows = {r["scenarioKey"]: r for r in csv.DictReader(handle)
                if r["caseKey"] == "emergency-application-flood"}
    campaign_table(
        "emergency_walkthrough", "emergency-walkthrough", "Application surge in the broad campaign",
        "The restraint package accelerates every triggered matter and awards no stays.",
        rows, PACKAGE_COLUMNS,
        [("emergencyOrderRate", "Procedure triggered"), ("emergencyGrantRate", "Interim relief"),
         ("meritsAccelerationRate", "Acceleration"), ("reasonedEmergencyOrderRate", "Reasoned procedure"),
         ("meritsReviewRate", "Merits flag"), ("emergencyProcessIrregularity", "Irregularity"),
         ("emergencyDownstreamEffect", "Disruption"), ("rightsClaimantSuccess", "Claimant credit"),
         ("lowerCourtCompliance", "Lower-court response"), ("administrativeCost", "Administrative cost")],
        "The first five rows give fractions of all 5,120 generated matters per design. The remaining rows "
        "give mean index values in the same environment. These are package levels at original credits.",
    )


def write_mechanical_emergent_table() -> None:
    rows = [
        ("Interim relief", "A stay changes interim status. Scheduling alone never sets the grant flag.",
         "Count each event and their overlap before interpreting a grant rate."),
        ("Irregularity", "The route, reasons and acceleration directly change this index.",
         "Its reduction can follow from the definition of a rule."),
        ("Disruption", "The original score charges the shadow route, stays and reversal. It rewards reasons, "
         "speed, automatic status and most later events.", "Compare fixed histories and behavioral runs. "
         "Zeroing the three procedural credits retains the other terms."),
        ("Claimant credit", "The original index treats only shadow stays as independently sufficient for "
         "full protection.", "Test equal stay credit on the same events and retain the claimant denominator."),
        ("Noncompliance", "A separate draw depends on conflict. Conflict depends on disruption.",
         "The draw can change with score weights even when the immediate remedy does not."),
        ("Cost", "Workload and design-specific resource assumptions both enter cost.",
         "Compare writing alone, a rule substitution and the entire package."),
    ]
    lines = [
        r"\begin{table}[htbp]", r"\centering", r"\caption{What a change in each outcome can establish}",
        r"\label{tab:mechanical-emergent}",
        r"\Description{The scoring rules and the feedback equations link the six outcomes.}",
        r"\small\renewcommand{\arraystretch}{1.22}",
        r"\begin{tabular}{@{}>{\raggedright\arraybackslash}p{.19\linewidth}"
        r">{\raggedright\arraybackslash}p{.38\linewidth}>{\raggedright\arraybackslash}p{.36\linewidth}@{}}",
        r"\toprule", r"Outcome & Model definition & Interpretation \\", r"\midrule",
        *[" & ".join(tex_escape(cell) for cell in row) + r" \\" for row in rows],
        r"\bottomrule", r"\end{tabular}", r"\end{table}", "",
    ]
    (TABLE_DIR / "mechanical_emergent.tex").write_text("\n".join(lines))


def write_campaign_routing_table(averages: dict[str, dict[str, float]]) -> None:
    campaign_table(
        "campaign_routing", "campaign-routing", "Relief and scheduling across 20 environments",
        "Relief and acceleration have separate denominators in the lower rows. The restraint design grants no stays.",
        averages, PACKAGE_COLUMNS,
        [("emergencyOrderRate", "Procedure per matter"), ("emergencyGrantRate", "Relief per matter"),
         ("shadowReliefRate", "Shadow relief per matter"), ("meritsAccelerationRate", "Acceleration per matter"),
         ("reasonedEmergencyOrderRate", "Reasoned procedure per matter"),
         ("meritsReviewRate", "Merits flag per matter"),
         ("emergencyGrantConditionalRate", "Relief per triggered procedure"),
         ("emergencyGrantPerEmergencyStayDocket", "Relief per stay-docket matter"),
         ("meritsAccelerationPerEmergencyStayDocket", "Acceleration per stay-docket matter")],
        "Each cell averages the reported within-environment rates using the original campaign weights. "
        "The last two rows restrict both counts to the generated stay docket. It differs from the explicit "
        "request population in the paired study.",
    )


def write_process_legitimacy_robustness_table(averages: dict[str, dict[str, float]]) -> None:
    selected = [
        ("current-us-like", "Current-like"),
        ("mandatory-written-emergency-reasoning", "Written reasons"),
        ("automatic-merits-follow-up", "Auto merits"),
        ("emergency-restraint-court", "Restraint"),
        ("strong-recusal-enforcement", "Recusal enforce."),
        ("emergency-integrity-package", "Integrity package"),
    ]
    rows = []
    for key, label in selected:
        v = averages[key]
        reported = v["processLegitimacyProxy"]
        alternative = (v["lowerCourtCompliance"] + v["eliteAcceptance"] + 3.0 -
                       v["governmentNoncomplianceRate"] - v["constitutionalConflict"] - v["administrativeCost"]) / 5
        adjustments = [reported + c * v[k] for c, k in (
            (.24, "emergencyProcessIrregularity"), (.12, "emergencyProcessIrregularity"),
            (.18, "emergencyLegitimacyRisk"), (.32, "partisanAlignment"))]
        rows.append([label, fmt3(reported), *[fmt3(clamp01(x)) for x in adjustments], fmt3(alternative)])
    compact_table(
        "process_legitimacy_robustness", "Aggregate adjustments to process legitimacy",
        "Each middle column restores a different penalty to the aggregate score.",
        ["Design", "Original", "Irregularity", "Half", "Risk", "Alignment", "Alternative"], rows,
        note="The alternative averages response, acceptance, compliance, low conflict and low cost.",
    )


def write_litigation_pipeline_table(averages: dict[str, dict[str, float]]) -> None:
    campaign_table(
        "pipeline_diagnostics", "pipeline-diagnostics", "Generated disputes, screening and subsequent responses",
        "Case attributes are common across campaign packages. The lower rows reflect design-specific outcomes.",
        averages, PACKAGE_COLUMNS + [("strong-recusal-enforcement", "Recusal"), ("randomized-merits-panels", "Panels")],
        [("certiorariAdmissionRate", "Certiorari admission"),
         ("courtRequestedResponseRate", "Court requests response"), ("cvsgRequestRate", "Court invites SG views"),
         ("barCapital", "Counsel resources"), ("claimStrength", "Claim strength"), ("vehicleQuality", "Vehicle quality"),
         ("genuineLowerCourtSplitRate", "Genuine lower-court split"), ("lowerCourtSplitDepth", "Split depth"),
         ("lowerCourtResistanceRisk", "Resistance risk"), ("forumShoppingPressure", "Forum shopping"),
         ("settledBeforeReviewRate", "Pre-review settlement"), ("strategicPlaintiffSelection", "Plaintiff selection"),
         ("repeatPlayerAdvantage", "Repeat-player advantage"), ("enforcementCapacity", "Enforcement capacity"),
         ("emergencyOpportunism", "Emergency opportunism"), ("recusalIncentivePressure", "Recusal pressure"),
         ("governmentNoncomplianceRate", "Government noncompliance"),
         ("emergencyDownstreamEffect", "Disruption"), ("precedentDurability", "Precedent durability")],
        "Weighted campaign means. The certiorari row uses the simulated certiorari path. "
        "An invitation for the views of the Solicitor General (SG) conveys no recommendation.",
    )


def read_calibration_rows() -> list[dict[str, str]]:
    with CALIBRATION_CSV.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_calibration_guardrails() -> None:
    selected = [
        ("current-merits-transfer", "Merits transfer"),
        ("current-paid-cfr-stage", "Paid CFR stage"),
        ("current-ifp-cfr-stage", "IFP CFR stage"),
        ("current-invalidation", "Invalidation"),
        ("current-emergency-applications", "Stay-docket share"),
        ("current-shadow-abuse", "Emerg. irregularity"),
        ("commission-partisan-alignment", "Partisan alignment"),
        ("emergency-restraint-shadow", "Irregularity"),
    ]
    rows_by_key = {row["targetKey"]: row for row in read_calibration_rows()}
    rows = []
    for key, label in selected:
        r = rows_by_key[key]
        design = {"current-us-like": "Current", "emergency-restraint-court": "Restraint",
                  "nonpartisan-commission": "Commission"}[r["scenarioKey"]]
        basis = "Internal" if r["rangeBasis"] == "fallback" else "Source range"
        rows.append([label, design, r["observed"], r["min"], r["max"], basis,
                     "Within" if r["pass"] == "true" else "Review"])
    compact_table(
        "calibration_guardrails", "Selected ranges in the calibration report",
        "The emergency and commission checks have internal bounds without matching source observations.",
        ["Measure", "Design", "Simulated", "Lower", "Upper", "Basis", "Check"], rows,
        note="CFR denotes a call for a response. IFP denotes an in forma pauperis petition. "
        "Source ranges can include a model tolerance.",
    )


def write_calibration_classification_table() -> None:
    rows = read_calibration_rows()
    counts: dict[str, dict[str, int]] = defaultdict(lambda: {"total": 0, "pass": 0})
    for row in rows:
        guardrail_class = row["guardrailClass"].replace("_", " ")
        counts[guardrail_class]["total"] += 1
        counts[guardrail_class]["pass"] += 1 if row["pass"] == "true" else 0
    lines = [
        "% Auto-generated by paper/scripts/generate_figures.py",
        "\\begin{table}[hbt!]",
        "\\centering",
        "\\caption{Calibration-use classification summary}",
        "\\label{tab:calibration-classification}",
        "\\Description{Table counting calibration guardrails by intended validation use and pass status.}",
        "\\footnotesize",
        "\\begin{tabular}{>{\\raggedright\\arraybackslash}p{1.85in}rr>{\\raggedright\\arraybackslash}p{2.35in}}",
        "\\toprule",
        "Guardrail use & Rows & Within range & Interpretation \\\\",
        "\\midrule",
    ]
    interpretations = {
        "strict validation": "closest to source-denominator checks",
        "loose calibration": "broad plausibility range",
        "proxy sanity check": "indirect comparison",
        "mechanism sanity check": "internal range only",
        "model prior check": "documents a coding prior",
    }
    for guardrail_class, values in sorted(counts.items()):
        lines.append(
            f"{tex_escape(guardrail_class)} & {values['total']} & {values['pass']} & "
            f"{tex_escape(interpretations.get(guardrail_class, 'context row'))} \\\\"
        )
    lines.extend([
        "\\bottomrule",
        "\\end{tabular}",
        "\\end{table}",
        "",
    ])
    (TABLE_DIR / "calibration_classification.tex").write_text("\n".join(lines))


def write_calibration_quality_table() -> None:
    selected = [
        "docket-rights",
        "docket-admin-law",
        "current-merits-transfer",
        "current-invalidation",
        "current-emergency-applications",
        "current-shadow-abuse",
        "current-recusal",
        "emergency-restraint-shadow",
    ]
    rows_by_key = {row["targetKey"]: row for row in read_calibration_rows()}

    labels = ["Rights share", "Administrative law", "Merits transfer", "Invalidation", "Stay-docket share",
              "Open irregularity", "Recusal", "Restraint irregularity"]
    lines = [
        r"\begin{table}[htbp]", r"\centering", r"\caption{Source support for selected range checks}",
        r"\label{tab:calibration-quality}",
        r"\Description{Rows with no observations have no empirical median or distance.}",
        r"\footnotesize\setlength{\tabcolsep}{3pt}",
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lrrrrrr@{}}",
        r"\toprule", r"Check & Simulated & Lower & Upper & Source rows & Median & Distance \\",
        r"\midrule",
    ]
    for key, label in zip(selected, labels, strict=True):
        row = rows_by_key[key]
        observed = float(row["observed"])
        n = int(row["sourceObservations"])
        if bool(row["sourceMedian"]) != bool(n):
            raise ValueError("Median without observations or missing source median for " + key)
        median = row["sourceMedian"] if n else ""
        distance = fmt3(abs(observed - float(median))) if n else ""
        lines.append(" & ".join([label, fmt3(observed), row["min"], row["max"], str(n),
                                 median, distance]) + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular*}", r"\par\smallskip",
                  r"\begin{minipage}{\linewidth}\footnotesize\raggedright Lower and upper are check bounds. "
                  r"Distance is the absolute difference from a reported source median. Blank cells denote "
                  r"internal bounds without observations. Rows count inputs to a range, which can be term "
                  r"summaries rather than individual cases.\end{minipage}", r"\end{table}", ""])
    (TABLE_DIR / "calibration_quality.tex").write_text("\n".join(lines))


def write_parameter_justification_table() -> None:
    rows = [
        (
            "Admission weights",
            "Certiorari and intake source-register patterns plus model priors",
            "No",
            "partial",
            "overfits cert-like processes if comparative access paths are under-calibrated",
        ),
        (
            "Emergency irregularity",
            "Specified procedural penalties",
            "No",
            "score audit",
            "headline movement can be partly mechanical",
        ),
        (
            "Process legitimacy",
            "Procedural-legitimacy theory and process-visibility coding",
            "No",
            "penalty ablations",
            "can inherit emergency-irregularity and partisan-alignment penalties",
        ),
        (
            "Rights and claimant success",
            "Legal-domain profiles and rights-burden coding",
            "No",
            "domain heatmap",
            "claimant success is not identical to rights protection",
        ),
        (
            "Compliance and conflict",
            "Implementation literature, lower-court behavior, proxy rows",
            "No",
            "partial",
            "denominator matches remain weak",
        ),
        (
            "Administrative cost",
            "Institutional-complexity and docket-processing design prior",
            "No",
            "mechanism contrasts",
            "can understate real institutional capacity constraints",
        ),
        (
            "Override/remand behavior",
            "Weak-form and comparative constitutional-design literature",
            "No",
            "partial",
            "cross-jurisdiction comparisons are not direct validation targets",
        ),
    ]
    if any(row[2] != "No" for row in rows):
        raise ValueError("Revise parameter estimation note")
    compact_table("parameter_justification", "Evidence and assumptions behind parameter choices",
                  "These parameter families use assumptions with varying empirical support.",
                  ["Family", "Basis", "Check", "Limitation"],
                  [[name, source, check, risk] for name, source, _, check, risk in rows],
                  (.20, .27, .16, .30), "None of these coefficients is estimated in this exercise.")


def read_sweep_rows() -> dict[str, dict[str, str]]:
    with SWEEP_CSV.open(newline="") as handle:
        return {row["scenarioKey"]: row for row in csv.DictReader(handle)}


def read_sweep_driver_rows() -> list[dict[str, str]]:
    with SWEEP_DRIVERS_CSV.open(newline="") as handle:
        return list(csv.DictReader(handle))


def read_prior_uncertainty_rows() -> list[dict[str, str]]:
    with PRIOR_UNCERTAINTY_CSV.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_sampled_prior_uncertainty_table() -> None:
    selected = {
        "term-limited-balanced",
        "mandatory-written-emergency-reasoning",
        "automatic-merits-follow-up",
        "emergency-restraint-court",
        "current-us-like",
        "strong-recusal-enforcement",
        "judicial-electorate-selection",
        "randomized-merits-panels",
        "constitutional-remand",
    }
    rows = [row for row in read_prior_uncertainty_rows() if row["scenarioKey"] in selected]
    rows.sort(key=lambda row: float(row["directionalP50"]), reverse=True)
    def band(r, field):
        return " / ".join(r[field + suffix] for suffix in ("P05", "P50", "P95"))
    compact_table(
        "sampled_prior_uncertainty", "Results across 32 sampled world profiles",
        "Each cell shows the fifth, fiftieth and ninety-fifth percentiles of one simulated outcome.",
        ["Design", "Directional score", "Disruption", "Noncompliance"],
        [[SHORT_NAMES[r["scenarioKey"]], band(r, "directional"), band(r, "emergencyDownstream"),
          band(r, "governmentNoncompliance")] for r in rows],
        note="The full report also gives rights protection, irregularity, lower-court response and conflict.",
    )


def write_uncertainty_bands(averages: dict[str, dict[str, float]]) -> None:
    sweep = read_sweep_rows()
    selected = [
        ("term-limited-balanced", "18-year terms"),
        ("mandatory-written-emergency-reasoning", "Written emergency reasons"),
        ("automatic-merits-follow-up", "Emergency merits follow-up"),
        ("emergency-restraint-court", "Restraint"),
        ("current-us-like", "Current-like"),
        ("strong-recusal-enforcement", "Strong recusal enforcement"),
        ("judicial-electorate-selection", "Judicial electorate selection"),
        ("constitutional-remand", "Constitutional remand"),
    ]
    lines = [
        "% Auto-generated by paper/scripts/generate_figures.py",
        "\\begin{table}[hbt!]",
        "\\centering",
        "\\caption{Simulation scores and uncertainty bands for selected designs}",
        "\\label{tab:uncertainty-bands}",
        "\\Description{Table comparing simulation averages with named-prior uncertainty bands for directional score, emergency irregularity, and constitutional conflict.}",
        "\\footnotesize",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{>{\\raggedright\\arraybackslash}p{1.65in}rrrr}",
        "\\toprule",
        "Scenario & Avg. score & Score 5/50/95 & Irregularity 5/50/95 & Conflict 5/50/95 \\\\",
        "\\midrule",
    ]
    for key, label in selected:
        row = sweep[key]
        lines.append(
            f"{tex_escape(label)} & {fmt3(averages[key]['directionalScore'])} & "
            f"{float(row['directionalP05']):.3f}/{float(row['directionalMedian']):.3f}/{float(row['directionalP95']):.3f} & "
            f"{float(row['shadowDocketAbuseP05']):.3f}/{float(row['shadowDocketAbuseMedian']):.3f}/{float(row['shadowDocketAbuseP95']):.3f} & "
            f"{float(row['constitutionalConflictP05']):.3f}/{float(row['constitutionalConflictMedian']):.3f}/{float(row['constitutionalConflictP95']):.3f} \\\\"
        )
    lines.extend([
        "\\bottomrule",
        "\\end{tabular}",
        "}%",
        "\\end{table}",
        "",
    ])
    (TABLE_DIR / "uncertainty_bands.tex").write_text("\n".join(lines))


def write_sensitivity_drivers_table() -> None:
    selected_priors = {
        "baseline",
        "high-emergency-share",
        "high-rights-risk",
        "high-conflict",
        "weak-mandate",
        "imported-legislative-family",
    }
    rows = []
    per_prior: dict[str, int] = defaultdict(int)
    for row in read_sweep_driver_rows():
        if row["priorKey"] not in selected_priors or per_prior[row["priorKey"]] >= 2:
            continue
        rows.append(row)
        per_prior[row["priorKey"]] += 1
    names = {"baseline": "Baseline", "high-emergency-share": "High emergency share",
             "high-rights-risk": "High rights risk", "high-conflict": "High conflict",
             "weak-mandate": "Weak mandate", "imported-legislative-family": "Imported legislation"}
    compact_table(
        "sensitivity_drivers", "Two high-scoring designs under each selected profile",
        "Changing the prior profiles changes the identity of the highest scoring packages.",
        ["Profile", "Design", "Score", "Rights", "Irregularity", "Disruption", "Noncompliance"],
        [[names[r["priorKey"]], SHORT_NAMES[r["scenarioKey"]], r["directionalScore"], r["rightsProtection"],
          r["shadowDocketAbuse"], r["emergencyDownstreamEffect"], r["governmentNoncomplianceRate"]] for r in rows],
        note="The score orders designs using the directional composite. The 60 percent design requires "
        "that vote share to invalidate a law. The full sweep contains all profiles and outcomes.",
    )


def read_pathway_dashboard_rows() -> list[dict[str, str]]:
    with PATHWAY_DASHBOARD_CSV.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_pathway_validation_table() -> None:
    selected = [
        ("certiorari", "paidCertPetitionShare"),
        ("certiorari", "paidCfrRequestRate"),
        ("certiorari", "certiorariAdmissionRate"),
        ("emergency", "emergencyStayDocketRate"),
        ("emergency", "emergencyGrantConditionalRate"),
        ("complaint_referral", "admissionRate"),
        ("lower_court_compliance", "lowerCourtCompliance"),
        ("lower_court_compliance", "governmentNoncomplianceRate"),
        ("complaint_referral", "constitutionalRemandRate"),
        ("override_remand", "overrideAttemptRate"),
    ]
    by_key = {(row["pathway"], row["simulatorMetric"]): row for row in read_pathway_dashboard_rows()}
    rows = [by_key[key] for key in selected]
    compact_table(
        "pathway_validation", "What is being compared in the dashboard?",
        "Source and model denominators often differ even if the metric names match.",
        ["Measured concept", "Current", "Source field", "Compatibility"],
        [[r["construct"], r["currentLikeValue"], humanize_identifier(r["sourceMetric"]),
          r["denominatorCompatibility"].replace("_", " ")] for r in rows],
        (.28, .11, .32, .23),
        "Current gives the simulated campaign value. The final two columns describe the comparator.",
    )


def read_metric_semantics_rows() -> list[dict[str, str]]:
    with METRIC_SEMANTICS_CSV.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_metric_semantics_table() -> None:
    selected = [
        "paidCertPetitionShare",
        "certiorariAdmissionRate",
        "emergencyGrantConditionalRate",
        "admissionRate",
        "lowerCourtCompliance",
        "governmentNoncomplianceRate",
        "overrideRate",
        "directionalScore",
        "rightsClaimantSuccess",
        "emergencyRightsClaimantSuccess",
        "emergencyProcessIrregularity",
        "processLegitimacyProxy",
        "constitutionalConflict",
    ]
    by_metric = {row["metric"]: row for row in read_metric_semantics_rows()}
    compact_table(
        "metric_semantics", "Interpretation of selected output fields",
        "The grant rate conditions on procedures and the response measure is a synthetic index.",
        ["Measure", "Use", "Interpretation"],
        [[humanize_identifier(m), by_metric[m]["empiricalUse"].replace("_", " "),
          by_metric[m]["manuscriptInterpretation"]] for m in selected],
        (.25, .20, .49),
    )


def read_benchmark_readiness_rows() -> list[dict[str, str]]:
    with BENCHMARK_READINESS_CSV.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_benchmark_readiness_table() -> None:
    rows = []
    all_rows = read_benchmark_readiness_rows()
    per_pathway: dict[str, int] = defaultdict(int)
    selected_keys = set()
    for row in all_rows:
        if row["pathway"] in per_pathway:
            continue
        rows.append(row)
        per_pathway[row["pathway"]] += 1
        selected_keys.add((row["pathway"], row["simulatorMetric"]))
    for row in all_rows:
        if len(rows) >= 8:
            break
        key = (row["pathway"], row["simulatorMetric"])
        if key in selected_keys or per_pathway[row["pathway"]] >= 2:
            continue
        rows.append(row)
        per_pathway[row["pathway"]] += 1
        selected_keys.add(key)
    rows.sort(key=lambda row: int(row["priorityRank"]))

    compact_table(
        "benchmark_readiness", "Evidence still needed for selected comparisons",
        "The application data need links among requests, dispositions and later legal position.",
        ["Rank", "Construct", "Evidence needed"],
        [[r["priorityRank"], r["construct"], r["requiredEvidence"]] for r in rows],
        (.08, .27, .59),
        "Rank refers to the existing acquisition queue. It has no interpretation as an effect size.",
    )


def write_certiorari_multi_term_table() -> None:
    with CERTIORARI_MULTI_TERM_BENCHMARK_CSV.open(newline="") as handle:
        by_metric = {
            row["metric"]: row
            for row in csv.DictReader(handle)
        }
    labels = [
        ("paidPetitionShare", "Paid share of paid/IFP intake"),
        ("cfrRate_paid", "Court-requested response, paid"),
        ("cfrRate_ifp", "Court-requested response, IFP"),
        ("cvsgRequestRate", "CVSG request"),
        ("certStageAmicusPresenceRate", "Cert-stage amicus presence"),
        ("relistRate", "Relist presence"),
        (
            "certiorariGrantRate_docketedCohort",
            "Grant or GVR among resolved certiorari petitions",
        ),
    ]
    missing = [metric for metric, _label in labels if metric not in by_metric]
    if missing:
        raise SystemExit(
            "Multi-term certiorari table is missing metrics: "
            + ", ".join(missing)
        )
    first_term = by_metric[labels[0][0]]["firstTerm"]
    latest_term = by_metric[labels[0][0]]["latestTerm"]
    lines = [
        "% Auto-generated by paper/scripts/generate_figures.py",
        "\\begin{table}[hbt!]",
        "\\centering",
        (
            "\\caption{Official-docket certiorari-stage benchmarks across "
            f"{tex_escape(first_term)} and {tex_escape(latest_term)}}}"
        ),
        "\\label{tab:certiorari-multi-term}",
        (
            "\\Description{Table comparing paid intake share, "
            "court-requested response, CVSG, amicus, relist, and grant or "
            "GVR rates in two official Supreme Court docketed-intake cohorts.}"
        ),
        "\\small",
        "\\setlength{\\tabcolsep}{4pt}",
        "\\begin{tabular}{>{\\raggedright\\arraybackslash}p{2.35in}rrrr}",
        "\\toprule",
        (
            f"Measure & {tex_escape(first_term)} & "
            f"{tex_escape(latest_term)} & $\\Delta$ pp & Pooled \\\\"
        ),
        "\\midrule",
    ]
    for metric, label in labels:
        row = by_metric[metric]
        first = 100 * float(row["firstValue"])
        latest = 100 * float(row["latestValue"])
        change = 100 * float(row["absoluteChange"])
        pooled = 100 * float(row["pooledValue"])
        lines.append(
            f"{tex_escape(label)} & {first:.2f}\\% & {latest:.2f}\\% & "
            f"{change:+.2f} & {pooled:.2f}\\% \\\\"
        )
    lines.extend(
        [
            "\\bottomrule",
            "\\end{tabular}",
            (
                "\\par\\footnotesize Each term is an independently enumerated "
                "paid/IFP published-statistics snapshot cohort. Pooled rates "
                "sum term numerators and denominators. The comparison is "
                "descriptive, excludes undocketed submissions, and is not "
                "limited to constitutional-review petitions. The grant/GVR "
                "row excludes three OT2024 petitions still pending or held "
                "as of the snapshot. The OT2024 "
                "manifest separately discloses same-cutoff-date dockets above "
                "the Journal count-defined ranges."
            ),
            "\\end{table}",
            "",
        ]
    )
    (TABLE_DIR / "certiorari_multi_term.tex").write_text("\n".join(lines))


def read_mechanism_rows() -> list[dict[str, str]]:
    with MECHANISM_CSV.open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_mechanism_summary() -> None:
    fields = [
        "deltaDirectional",
        "deltaRightsProtection",
        "deltaShadowDocketAbuse",
        "deltaLowerCourtCompliance",
        "deltaLowerCourtResistanceRisk",
        "deltaEnforcementCapacity",
        "deltaGovernmentNoncomplianceRate",
        "deltaEmergencyOpportunism",
        "deltaEmergencyDownstreamEffect",
        "deltaPrecedentDurability",
        "deltaAdministrativeCost",
    ]
    selected = [
        "emergency-restraint",
        "written-emergency-reasoning",
        "automatic-merits-follow-up",
        "strong-recusal-enforcement",
        "randomized-merits-panels",
        "constitutional-remand",
        "public-interest-filter",
        "judicial-electorate-selection",
        "override-window",
        "jurisdiction-stripping-constraints",
        "emergency-integrity-bundle",
        "remand-override-window-bundle",
        "panel-jurisdiction-safeguards",
        "council-concrete-hybrid",
    ]
    totals: dict[str, defaultdict[str, float]] = defaultdict(lambda: defaultdict(float))
    weights: dict[str, float] = defaultdict(float)
    names: dict[str, str] = {}
    for row in read_mechanism_rows():
        key = row["mechanismKey"]
        names[key] = row["mechanism"]
        weight = float(row.get("caseWeight") or 1.0)
        weights[key] += weight
        for field in fields:
            totals[key][field] += float(row[field]) * weight

    def average(key: str, field: str) -> float:
        return totals[key][field] / weights[key]

    columns = [
        ("deltaShadowDocketAbuse", "Irregularity"), ("deltaEmergencyDownstreamEffect", "Disruption"),
        ("deltaRightsProtection", "Rights"), ("deltaLowerCourtCompliance", "Response"),
        ("deltaAdministrativeCost", "Cost"),
    ]
    lines = [
        r"\begin{table}[htbp]", r"\centering", r"\caption{Historical design contrasts in eight environments}",
        r"\label{tab:mechanism-summary}",
        r"\Description{Mean differences between catalog design pairs. Each pair has its own world seed and positions.}",
        r"\footnotesize\setlength{\tabcolsep}{2pt}\renewcommand{\arraystretch}{1.1}",
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lrrrrr@{}}", r"\toprule",
        "Design comparison & " + " & ".join(title for _, title in columns) + r" \\", r"\midrule",
    ]
    for key in selected:
        cells = " & ".join("$" + f"{average(key, field):+.4f}" + "$" for field, _ in columns)
        lines.append(tex_escape(names[key]) + " & " + cells + r" \\")
    lines.extend([r"\bottomrule", r"\end{tabular*}", r"\par\smallskip",
                  r"\begin{minipage}{\linewidth}\footnotesize\raggedright Variant minus base. Values average "
                  r"the eight rounded input rows for each pair. These contrasts use the original streams. "
                  r"Several institutional features can change within a pair.\end{minipage}",
                  r"\end{table}", ""])
    (TABLE_DIR / "mechanism_summary.tex").write_text("\n".join(lines))


def main() -> None:
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    averages = read_weighted_averages()
    write_model_flow()
    write_conflict_confidence_tradeoff(averages)
    write_emergency_profile(averages)
    write_domain_claimant_success(averages)
    write_selected_campaign_table(averages)
    write_normative_scores_table(averages)
    write_emergency_walkthrough_table()
    write_campaign_routing_table(averages)
    write_process_legitimacy_robustness_table(averages)
    write_mechanical_emergent_table()
    write_litigation_pipeline_table(averages)
    write_calibration_guardrails()
    write_calibration_classification_table()
    write_calibration_quality_table()
    write_parameter_justification_table()
    write_uncertainty_bands(averages)
    write_sampled_prior_uncertainty_table()
    write_sensitivity_drivers_table()
    write_pathway_validation_table()
    write_metric_semantics_table()
    write_benchmark_readiness_table()
    write_certiorari_multi_term_table()
    write_mechanism_summary()


if __name__ == "__main__":
    main()
