# Reproduce the emergency review study

The [article](paper/emergency-review-constitutional-court-design.tex) compares U.S. Supreme Court emergency rules on synthetic matters. The [paired study](docs/emergency-paired-study.md), [historical replay](docs/emergency-version-audit.md) and [public docket inventory](docs/emergency-followup-protocol-v1.md) have different units. The source inventory supplies no outcome labels for the simulation.

## Requirements

Use a JDK with `javac` (21 tested), Python 3.10 or newer, `make`, TeX Live with `latexmk`, pdfLaTeX and TikZ, and Poppler with `pdfinfo`, `pdftotext` and `pdftoppm`. Estimation uses the Java and Python standard libraries. The anonymous review build includes a bibliography rendered from the BibTeX entries. An optional publisher-class build also needs the Cambridge class, logo, fonts, Biber and Chicago author-date packages. The class and logo are not redistributed here.

## From an extracted archive

Work in a new directory at the level of the Makefile. Use the combined anonymous ZIP or extract both anonymous parts together. The checks use frozen normalized data and require no downloads. Run targets serially because some regenerate shared files.

```sh
make test campaign-v0 campaign-v1 campaign-v2 diagnostics
make emergency-replay expert-review-check paper
```

For the full archive, substitute `paper-strict-check` for `paper` to check the separate title page too. For a quick document rebuild from frozen results use `make paper`. The anonymous edition omits identifying metadata, title-page source and the two package builders.

| Question | Rebuild | Compare |
| --- | --- | --- |
| Does the relief correction change the old result? | `make emergency-replay` | `reports/emergency-historical-replay-v1.csv`. Reverse edits reconstruct the two earlier Java trees in temporary directories, check their hashes and run the original contrasts. |
| How do credits, procedural changes and later events interact? | `make paired-emergency` | `reports/emergency-outcomes-v1.csv`, `emergency-score-grid-v1.csv`, `emergency-seed-estimates-v1.csv` and `emergency-environments-v1.csv` under `reports/`. |
| What happens in the larger design catalog? | `make campaign` | `reports/constitutional-review-campaign-v2.csv`. The 27 designs and 20 environments use 80 runs of 64 matters at the original campaign seed. |
| What supports the paper? | `make paper` | `paper/source-audit.csv` links claims to evidence. `paper/emergency-estimates.csv` identifies each numerical row, unit and interval. Generated fragments live in `paper/tables` and `paper/figures`. |
| What could an empirical study measure? | `make emergency-followup-check` | Verify docket links, source hashes, sample probabilities, provisional groups, timing examples and blank reader forms. Retrieval is a separate operation. |
| Which outcomes can a downstream project use? | `make cumulative-emergency` | `reports/cumulative-emergency-v1.json` and the [crosswalk](docs/cumulative-emergency-v1.md) identify the outcome version, input digests, exposure and limitations. |

The paired experiment uses starting seeds `20260501 + 10000019 × k` for `k = 0,…,12`. Each seed contributes 60 blocks of eight environments with 48 matters each. A block joins the same run across environments and arms. The [specification](docs/emergency-analysis-plan-v1.md) gives weights, precision and prior exposure. Monte Carlo intervals reflect variation across these 780 blocks conditional on the model.

## Verify the delivered archives

Run `make replication-check` in the full checkout. It builds the analysis, checks the manuscript, generates both packages and verifies their member lists and hashes. Separate temporary extractions rerun tests, all campaigns, diagnostics, historical replay, expert packet checks and the paper. The full archive also rebuilds its own package. The checker compares report CSVs, the numerical ledger, descriptions, TeX tables, figures and export wrappers byte for byte. PDF metadata and elapsed run time are outside that comparison. The two split archives must reconstruct the combined anonymous file set. The anonymous build itself cannot recreate identifying files.

## Expert Legal Coding Packet

`make expert-review-packet` regenerates the data-quality report, coverage and acquisition queues, source-linked case cards and separate ZIPs for reviewer A, reviewer B and the coordinator. `make expert-review-check` checks the generated artifacts against current frozen inputs without overwriting them. Read `docs/expert-legal-coding-protocol.md` before distributing a packet. Reader ZIPs omit machine labels and the coordinator key. Return files belong in ignored private storage; regenerated templates always remain blank.

The 16-row packet has no completed human reviews. The return validator requires two distinct declared human readers, evidence locators and an independent adjudicator before reporting completed legal coding; it never supplies methods signoff or modifies empirical source rows. `reports/review-data-quality-v1.md` distinguishes actual characteristics from placeholders for both terms, and `docs/evidence-acquisition-priorities.md` specifies the remaining source and human decisions. The companion notebook is `notebooks/review-data-quality.ipynb`.

## Fixed input

The paper uses the following legislative-output file.

```sh
PAPER_LEGISLATIVE_INPUT="data/external/legislative/simulation-campaign-v21-paper.csv"
```

The default fixture is included in the repository and documented in `data/external/legislative/source-provenance.csv`. Set `PAPER_LEGISLATIVE_INPUT=/path/to/other.csv` to reproduce the paper against another legislative simulator output. Set `PAPER_ARGS=` only for a synthetic-only diagnostic run; doing so will no longer match the committed paper manifests.

## Package for Review or Deposit

The review set includes the main article and `paper/technical-supplement.pdf` with Tables S1 through S26. `make paper` rebuilds both PDFs, checks their logs and freshness, and enforces the main article's 10,000-word ceiling on all rendered text, including tables and references. Both full and combined anonymous archives include the supplement source and PDF; the split anonymous supplement archive carries these companion files.

Create a blinded archive for anonymous review after the checks pass:

```sh
make anonymous-submission-package
```

The target rebuilds the paper and writes:

- `dist/constitutional-review-anonymous-submission.zip`
- `dist/constitutional-review-anonymous-manuscript.zip`
- `dist/constitutional-review-anonymous-supplement.zip`
- `dist/anonymous-submission-manifest.json`
- `dist/emergency-methods-review-v1.zip`, with the request, 12 supporting files and the combined anonymous archive. The checker verifies each reading copy and the nested archive byte for byte. Prepare this packet for the methods reader only. Obtain authorization before distribution.

The anonymous archives include a manuscript-only upload package and a separate anonymous supplement package. The combined archive includes the anonymous manuscript, simulator source, normalized calibration inputs, frozen legislative-output fixtures, generated reports, paper source, generated figure/table fragments, standalone figure exports, paper scripts, documentation, `paper/source-audit.csv`, and manifest hashes. It excludes author-identifying citation metadata, public repository metadata, raw third-party source archives, build directories, class files, and non-anonymous author metadata. A package scan fails if author strings, local home-directory paths, or GitHub repository URLs remain in the staged files.

Create a full non-anonymous archive for acceptance-stage review or deposit:

```sh
make replication-package
```

The target rebuilds the paper, verifies report manifests and substantive data invariants, checks claim-to-source traceability, exports standalone figures, and writes:

- `dist/constitutional-review-replication.zip`
- `dist/replication-package-manifest.json`

The archive includes source code, tests, normalized calibration inputs, frozen legislative-output fixtures, generated reports, paper source, generated figure/table fragments, standalone figure exports, paper scripts, documentation, `paper/source-audit.csv`, source-provenance manifests, and manifest hashes. It intentionally excludes build directories, class files, macOS metadata files, and raw third-party source archives that are not committed.

The full replication package may include non-anonymous metadata and should not be uploaded as the anonymous manuscript package unless the journal permits author-identifying supplemental material at that stage.

## Refresh Normalized Calibration Sources

Raw third-party archives are intentionally not committed. To rebuild the normalized calibration tables from refreshed downloads, place the raw files under `data/raw/calibration/` and run:

```sh
make raw-source-refresh
```

The wrapper searches for a SCDB case-centered zip, an optional shadow-docket zip, an optional Deep Research synthesis report, and an optional manually prepared Harvard Law Review statistics summary. You can also pass exact paths:

```sh
make raw-source-refresh ARGS="--scdb-case-zip /path/to/SCDB_2025_01_caseCentered_Citation.csv.zip --shadow-zip /path/to/shadow_docket_database_v2-0_data_files.zip --deep-research-report /path/to/deep-research-report5.md"
```

The refresh writes `dist/calibration-source-refresh-manifest.json` with input names, hashes, generated output hashes, and notes about which sources were automatically transformed versus manually summarized.

## Refresh Lower-Court Precedent-Treatment Evidence

The public Masood, Kassow, and Songer replication release can be downloaded, checksum-verified, and reduced with:

```sh
make lower-court-precedent-benchmark
```

To force a live refresh and record the extraction date:

```sh
make lower-court-precedent-benchmark ARGS="--refresh --extraction-date 2026-07-26"
```

The target verifies the Harvard Dataverse version, CC0 license, released-file checksums, DDI dimensions, row counts, source-term counts, and published-model row count. It writes the 876-row precedent benchmark and manifest under `data/benchmarks/`, 60 term-pooled context rows under `data/calibration/`, and the aggregate summary under `reports/`. Downloaded metadata, Stata data, tab export, replication code, and DDI are cached only under ignored `data/raw/lower-court-precedent-treatment/`.

The source unit is one formally argued Supreme Court precedent, with aggregate Shepard's lower-court treatment counts through 2016. The 223 source-flagged constitutional-issue precedents supply a direct aggregate doctrinal-uptake slice. The release does not contain individual lower-court treatment events, treatment dates, lower-court identifiers, exposed but non-citing or ignored cases, remedy fidelity, or practical implementation. Its shares are therefore proxy context, not denominator-matched validation of the synthetic case-average `lowerCourtCompliance` score.

## Refresh Environmental Treatment and Practical-Implementation Evidence

Rebuild the five-decision event-level and practical environmental cohort with:

```sh
make environmental-implementation-cohort
```

To force a live refresh of CourtListener search pages, public opinion documents, and official implementation sources:

```sh
make environmental-implementation-cohort ARGS="--refresh --extraction-date 2026-07-26"
```

The target writes 191 deduplicated published federal citing-opinion events, 65 nationwide-applicability/published-citation-presence cells, five practical agency episodes, normalized descriptive/data-quality rows, a full-text missingness audit, a pending expert-review queue, a structured Gurganus classification transcription, a manifest, and CSV/Markdown summaries. It verifies five explicitly published-only 730-day CourtListener searches, uses a stable provider-cluster tie-breaker, retains unavailable public text as `unclear` with a reason and search snippet, and verifies official agency or Federal Register source terms and hashes. Raw search pages and documents are cached under ignored `data/raw/environmental-implementation-cohort/`.

The lower-court denominator is published citation-linked opinion documents, not all legally relevant case opportunities. The 65-cell frame records nationwide precedential applicability and published-citation presence, not empirical exposure. Full-text missingness is nonrandom, and automated directional values remain pending expert legal review. The practical denominator is Gurganus's complete purposive sample of five salient environmental statutory cases; its four compliant and one narrowly compliant labels are case-study composition, not an estimable rate. These boundaries preclude an ignored-precedent rate, representative constitutional-case claim, or general government-noncompliance rate.

The main replication archive supports analytic reproduction from frozen normalized outputs; it does not include the ignored raw cache or rerun network acquisition. After refreshing the cohort, create a separate local acquisition snapshot for rights review with `make environmental-source-snapshot`. That archive includes cached CourtListener search JSON, public opinion documents, Crossref metadata, and official implementation sources with per-file and source-tree hashes; it excludes the Gurganus article full text and should undergo repository redistribution review before public deposit.

## Observed, Coded, Assumed, Simulated

Observed inputs:

- Normalized calibration rows in `data/calibration/`.
- The aggregate lower-court precedent-treatment benchmark in `data/benchmarks/lower-court-precedent-treatment-aggregate-v1.csv`, bounded to doctrinal uptake and not practical compliance.
- The environmental published-citation event, nationwide-applicability/citation-presence, pending expert-review, and practical-implementation cohorts in `data/benchmarks/`, bounded to their five purposively selected statutory cases and documented source denominators.
- Imported legislative-output profiles read through the documented CSV contract in `data/external/legislative/`.

Benchmark preparation inputs:

- Extraction schemas and blank coding templates in `data/benchmarks/`.
- Generated benchmark-readiness and extraction work queues in `reports/benchmark-*`; emergency docket-linkage extracts and summaries; closed OT2023 and OT2024 published-statistics certiorari cohorts with manifests, normalized calibration rows, term summaries, and a generated multi-term comparison; the older Journal certiorari slices; the 876-precedent aggregate lower-court treatment benchmark; the five-decision environmental published-citation and practical-implementation snapshot; and ECtHR monitoring materials. The paired certiorari cohorts cover 8,076 paid/IFP dockets and 7,716 docketed certiorari petitions. Three OT2024 petitions remain pending and the OT2024 manifest explicitly excludes four same-cutoff-date dockets above the Journal count-defined snapshot ranges. These materials support bounded docket-visible certiorari, aggregate doctrinal-uptake, descriptive environmental citation-presence, purposive practical environmental implementation, and monitoring-capacity descriptions. They do not close expert environmental treatment coding, issue, counsel, split-quality, vehicle-quality, relevant-case opportunity, remedy-fidelity, representative government-noncompliance, or external emergency-implementation evidence.

Coded institutional rules:

- Scenario definitions in `src/main/java/constitutionalreview/simulation/ScenarioCatalog.java`.
- Court-design fields in `src/main/java/constitutionalreview/institution/CourtDesign.java`.
- Review paths and timing in `src/main/java/constitutionalreview/model/AccessPath.java` and `ReviewTiming.java`.

Model assumptions:

- Case-world generation in `src/main/java/constitutionalreview/simulation/WorldGenerator.java`.
- Admission scoring in `src/main/java/constitutionalreview/simulation/AdmissionFilter.java`.
- Strategic response and decision mechanics in `src/main/java/constitutionalreview/institution/ConstitutionalReviewProcess.java`.

Simulated outputs:

- Campaign outputs in `reports/constitutional-review-campaign-v2.*`.
- Calibration guardrails in `reports/calibration-baseline.*`.
- Sensitivity and diagnostic reports in `reports/seed-robustness-v2.*`, `reports/parameter-sweep-v4.*`, `reports/prior-uncertainty-v1.*`, `reports/pathway-validation-dashboard-v1.*`, `reports/primary-source-coverage-v1.*`, `reports/mechanism-ablation-v2.*`, `reports/legislative-family-comparison-v3.*`, and `reports/manipulation-stress-v2.*`.
- Manuscript figure fragments in `paper/figures/`, manuscript table fragments in `paper/tables/`, and standalone production figure exports in `paper/figure-exports/`.

Claim/source traceability:

- `paper/source-audit.csv` maps material literature, model, calibration, result, mechanism, and limitation claims to local artifacts or bibliography keys. `paper/scripts/check_source_audit.py` is a structural traceability check; substantive cohort counts, hashes, and semantics are enforced by `paper/scripts/verify_paper_artifacts.py`.
- `data/calibration/provenance-manifest.csv` and `data/external/legislative/source-provenance.csv` document source versions, source URLs, raw-source requirements, transformation scripts, fixture hashes, and denominator notes.

## Data availability and permission

The review packages support analytic replication from normalized files. Reacquiring external sources can yield later versions. Keep refresh runs separate from the frozen comparison. Any eventual Journal of Law and Courts Dataverse deposit requires author approval, a rights review and any necessary discussion of access restrictions with the editors. This guide records no deposit or submission.
