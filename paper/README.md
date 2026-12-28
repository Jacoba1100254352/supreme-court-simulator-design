# Emergency Relief at the U.S. Supreme Court: Which Simulated Benefits Survive Changes in Scoring?

The [anonymous article](emergency-review-constitutional-court-design.pdf) asks which model conclusions depend on the grant definition or scoring weights. Edit [the LaTeX source](emergency-review-constitutional-court-design.tex). The [supplement](technical-supplement.pdf) and [its source](technical-supplement.tex) document the formulas, historical replay, paired uncertainty, additional designs and source audit.

| Material | Use |
| --- | --- |
| [Claim-to-source table](source-audit.csv) | Follow each material claim to its unit, evidence, uncertainty and limitations. A checked link records a project audit, with independent judgments still pending. |
| [Numerical ledger](emergency-estimates.csv) | Each ID has an endpoint, denominator, design, credit setting, run mode and one-based record after the source header. Historical cells do not have paired block intervals. |
| [Literature search](../docs/emergency-literature-search.md) | Population, design, finding, relevance, direct sources and verification limits for each article reference. |
| [Figure descriptions](figure-exports/descriptions.md) | Vector PDFs and high-resolution PNGs accompany the in-text exhibits. The main figure is `score_credits`. |
| [Abstracts](abstract-variants.md) | Current article text and short form. Author metadata stays in the separate title page in the full checkout. |

Use `make paper` from the project root for an anonymous build from saved outputs. Use `make paper-strict-check` in the full checkout for the title page and rendered length. The author-date review copy uses `natbib` with a bibliography generated from `references.bib`. The publisher branch selects `journal=jlc` and `manuscript=research-article` when `cup-journal.cls` is available. The class and publisher logo are external to this package. See the [submission checks](../docs/jlc-submission-checklist.md).

The [replication guide](../REPLICATION.md) covers the primary 780-block experiment, the 20-environment campaign, the two historical programs and the separate source inventories. Opening a file or verifying a hash does not validate a legal interpretation.
