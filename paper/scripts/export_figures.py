#!/usr/bin/env python3
"""Build standalone figure files for journal submission packages."""

from __future__ import annotations

import shutil
import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXPORT_DIR = ROOT / "paper" / "figure-exports"
BUILD_DIR = EXPORT_DIR / "build"
TOOL_DIRS = [
    Path("/Library/TeX/texbin"),
    Path("/opt/homebrew/bin"),
    Path("/usr/local/bin"),
]

FIGURES = [
    (
        "score_credits",
        "How direct credits change mean disruption",
        "Across 780 paired simulations, larger credits produce more negative differences. "
        "All three rules retain reductions at zero credits. Writing alone approaches zero. "
        "The shaded band spans minus 0.010 to plus 0.010. Generated from simulation data with AI-assisted code.",
    ),
    (
        "model_flow",
        "Simulation state-transition flowchart",
        "Potential disputes are screened before review. An emergency procedure may provide relief or accelerate review. Decisions affect later cases. AI-assisted model diagram.",
    ),
    (
        "domain_claimant_success",
        "Domain-specific claimant-success delta heatmap",
        "Signed changes in claimant credit relative to the current-like design by legal domain. The original index gives a stay alone full credit only on the shadow route. AI-assisted plot of simulation data.",
    ),
    (
        "conflict_confidence_tradeoff",
        "Process-legitimacy and constitutional-conflict tradeoff",
        "The current-like design has conflict 0.511 and process legitimacy 0.345. The three emergency packages have less conflict and higher process legitimacy. AI-assisted plot of simulation data.",
    ),
    (
        "emergency_profile",
        "Emergency-review and process-legitimacy profile",
        "For each package the bars show irregularity, risk and process legitimacy. All three emergency packages have lower irregularity than the comparator. AI-assisted plot of simulation data.",
    ),
]


def wrapper(stem: str, title: str, description: str) -> str:
    return rf"""\documentclass[11pt]{{article}}
\usepackage[margin=0.12in,paperwidth=6.85in,paperheight=4.75in]{{geometry}}
\usepackage{{hyperref}}
\hypersetup{{pdftitle={{{title}}},pdfsubject={{{description}}},pdfauthor={{}},pdflang={{en-US}}}}
\IfFileExists{{accsupp.sty}}{{\usepackage{{accsupp}}}}{{%
  \newcommand{{\BeginAccSupp}}[1]{{}}\newcommand{{\EndAccSupp}}[1]{{}}}}
\usepackage{{xcolor}}
\usepackage{{graphicx}}
\ifdefined\pdfinfoomitdate\pdfinfoomitdate=1\fi
\ifdefined\pdfsuppressptexinfo\pdfsuppressptexinfo=-1\fi
\ifdefined\pdftrailerid\pdftrailerid{{}}\fi
\pagestyle{{empty}}
\begin{{document}}
\vspace*{{\fill}}
\noindent\BeginAccSupp{{method=escape,ActualText={{{description}}}}}%
\resizebox{{\linewidth}}{{!}}{{\input{{../figures/{stem}}}}}%
\EndAccSupp{{}}\par
\vspace*{{\fill}}
\end{{document}}
"""


def tool_env() -> dict[str, str]:
    env = os.environ.copy()
    prefix = ":".join(str(directory) for directory in TOOL_DIRS if directory.exists())
    if prefix:
        env["PATH"] = prefix + ":" + env.get("PATH", "")
    return env


def run(command: list[str], cwd: Path) -> None:
    subprocess.run(command, cwd=cwd, check=True, env=tool_env())


def tool_path(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    for directory in TOOL_DIRS:
        candidate = directory / name
        if candidate.exists():
            return str(candidate)
    return None


def main() -> None:
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    latexmk = tool_path("latexmk")
    pdftoppm = tool_path("pdftoppm")
    if not latexmk:
        raise SystemExit("latexmk is required to export standalone figure PDFs")

    (EXPORT_DIR / "descriptions.md").write_text("# Figure descriptions\n\n" + "\n\n".join(
        f"## {title}\n\n[{stem}.pdf]({stem}.pdf)\n\n{description}" for stem, title, description in FIGURES
    ) + "\n")
    for stem, title, description in FIGURES:
        tex_path = EXPORT_DIR / f"{stem}.tex"
        tex_path.write_text(wrapper(stem, title, description))
        run(
            [
                latexmk,
                "-pdf",
                "-interaction=nonstopmode",
                "-halt-on-error",
                "-outdir=build",
                tex_path.name,
            ],
            EXPORT_DIR,
        )
        pdf_path = BUILD_DIR / f"{stem}.pdf"
        final_pdf = EXPORT_DIR / f"{stem}.pdf"
        shutil.copyfile(pdf_path, final_pdf)
        if pdftoppm:
            run(
                [
                    pdftoppm,
                    "-png",
                    "-r",
                    "600",
                    "-singlefile",
                    final_pdf.name,
                    stem,
                ],
                EXPORT_DIR,
            )


if __name__ == "__main__":
    main()
