# Historical Calibration Baseline v4

This diagnostic combines source ranges widened by tolerances with internal model bounds. The emergency mechanism checks use only the original fallback bounds. The CSV field observed holds the simulated value. A blank source median means there are no source observations. A pass records range membership and supplies no out-of-sample accuracy estimate.

## Run Configuration

- runs: 80
- cases per run: 64
- seed: 20260501
- legislative profile: simulation-campaign-v21-paper.csv

- calibration data directory: `data/calibration`
- source observations: 982

## Summary

- targets within assigned ranges: 23 / 23
- guardrail-use counts: strict_validation=4, model_prior_check=2, loose_calibration=8, mechanism_sanity_check=7, proxy_sanity_check=2

## Sources

| Key | Source | Basis |
| --- | --- | --- |
| `scdb-issue-area` | [Supreme Court Database issue-area codebook](https://scdb.la.psu.edu/online-codebook/issue-area/) | Maps merits cases into broad legal issue areas such as civil rights, First Amendment, due process, privacy, economic activity, judicial power, and federalism. |
| `scdb-unconstitutionality` | [Supreme Court Database declaration-of-unconstitutionality codebook](https://scdb.la.psu.edu/online-codebook/declaration-of-unconstitutionality/) | Identifies decisions declaring federal, state, territorial, municipal, or local law unconstitutional. |
| `hlr-subject-matter` | [Harvard Law Review Supreme Court Statistics, Table III](https://harvardlawreview.org/supreme-court-statistics/) | Tracks subject matter of full opinions and constitutional holdings in recent terms. |
| `hlr-merits` | [Harvard Law Review Supreme Court Statistics, full opinions / merits cases](https://harvardlawreview.org/supreme-court-statistics/) | Distinguishes full-opinion merits cases from emergency-relief application orders. |
| `hlr-emergency` | [Harvard Law Review Supreme Court Statistics, applications for emergency relief](https://harvardlawreview.org/supreme-court-statistics/) | Tracks dispositions, writings, dissenting votes, and justice agreement in applications for emergency relief. |
| `hlr-voting-alignments` | [Harvard Law Review Supreme Court Statistics, voting alignments](https://harvardlawreview.org/supreme-court-statistics/) | Tracks justice alignment patterns in merits opinions and emergency-relief orders. |
| `shadow-docket-database` | [Kastellec and Taboni, Supreme Court Shadow Docket Database, 1993-2025](https://www.cambridge.org/core/journals/journal-of-law-and-courts/article/database-of-the-united-states-supreme-courts-shadow-docket-19932025/266C0FA883BE4120FB4F37D387EFC61E) | Parses Journal orders and separately tracks emergency applications, including stays, injunctions, and vacatur requests. |
| `epstein-recusal` | [Black and Epstein, Recusals and the Problem of an Equally Divided Supreme Court](https://epstein.wustl.edu/recusal) | Reports 599 post-1946 recusal cases and treats recusals as rare case-level events. |
| `scotus-certiorari-docketed-cohort-ot2023` | [Official Supreme Court OT2023 paid/IFP docketed-intake cohort](https://www.supremecourt.gov/docket/docket.aspx) | Enumerates all 4,222 paid and IFP dockets in the official OT2023 Journal statistics window and codes petition-level CFR and CVSG stages. |
| `scotus-certiorari-docketed-cohort-ot2024` | [Official Supreme Court OT2024 published-statistics paid/IFP docketed-intake cohort](https://www.supremecourt.gov/docket/docket.aspx) | Enumerates the 3,854 paid and IFP dockets in the published OT2024 Journal statistics snapshot and codes the same petition-level stages as OT2023; same-cutoff-date dockets above the count-defined ranges are disclosed separately in the cohort manifest. |
| `scdb-formal-precedent` | [Supreme Court Database formal alteration of precedent variable](https://scdb.la.psu.edu/online-codebook/formal-alteration-of-precedent/) | Provides a historical anchor for rare formal precedent alteration. |
| `deep-research-intake-synthesis` | [Normalized comparative intake source-register rows](data/calibration/supreme-court-synthesis/source-register.csv) | Preserves named-source intake-denominator rows with validation-use and coverage metadata; used here as a structural guardrail rather than a one-to-one empirical target. |
| `deep-research-tables-2026` | [Normalized Supreme Court simulator research-table source register](data/calibration/supreme-court-research-2026/source-register.csv) | Preserves named-source rows from the 2026 markdown-table reports, including certiorari CFR/CVSG, emergency applications, comparative access paths, lower-court compliance, and repeat-player evidence. |
| `model-emergency-fallback` | [Internal diagnostic ranges](src/main/java/constitutionalreview/experiment/CalibrationRunner.java) | Uses the original fallback bounds when observed denominators or constructs differ. |
| `model-docket-mix-prior` | [Simulator docket-mix prior](src/main/java/constitutionalreview/simulation/WorldGenerator.java) | Defines stress-domain bounds for generated docket categories that do not map cleanly to a single empirical source denominator. |
## Targets

| Target | Scenario | Use | Evidence tier | Metric | Source metric | Simulated | Range | Source median | Source obs. | Source terms | Status |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Rights-related merits domains track SCDB rights issue areas. | Stylized current U.S.-like supreme court | `strict_validation` | `raw_or_primary_summary` | `rightsClaimRate` | `rightsClaimRate` | 0.204 | 0.064-0.479 | 0.299 | 79 | 1946-2024 | within range |
| Administrative-law challenges track SCDB administrative-action observations. | Stylized current U.S.-like supreme court | `strict_validation` | `raw_or_primary_summary` | `administrativeLawRate` | `administrativeLawRate` | 0.184 | 0.000-0.503 | 0.234 | 79 | 1946-2024 | within range |
| Election disputes remain a stress domain rather than the whole docket. | Stylized current U.S.-like supreme court | `model_prior_check` | `model_prior` | `electionDisputeRate` | `electionDocketShare` | 0.050 | 0.020-0.240 |  | 0 |  | within range |
| Executive-power disputes remain visible but bounded within structural public-law disputes. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `executivePowerDisputeRate` | `structuralRate` | 0.099 | 0.074-0.429 | 0.223 | 79 | 1946-2024 | within range |
| Declarations of unconstitutionality should be uncommon in the full merits docket. | Stylized current U.S.-like supreme court | `strict_validation` | `raw_or_primary_summary` | `invalidationRate` | `invalidationRate` | 0.090 | 0.000-0.223 | 0.066 | 79 | 1946-2024 | within range |
| Admissibility-aware current-like designs should transfer a substantial but not universal share of filed matters to merits. | Stylized current U.S.-like supreme court | `model_prior_check` | `research_synthesis` | `meritsTransferRate` | `admissibilityModelShare` | 0.390 | 0.250-0.850 |  | 0 |  | within range |
| Paid certiorari petitions should be a minority of cert-style intake after the paid/IFP denominator is separated from all filed matters. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `paidCertPetitionShare` | `paidPetitionShare` | 0.311 | 0.246-0.424 | 0.335 | 2 | OT2023-OT2024 | within range |
| IFP certiorari petitions should be the majority of cert-style intake after the paid/IFP denominator is separated from all filed matters. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `ifpCertPetitionShare` | `ifpPetitionShare` | 0.689 | 0.576-0.754 | 0.665 | 2 | OT2023-OT2024 | within range |
| Paid cert-style petitions should expose a separate court-requested-response stage rather than a one-step grant draw. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `paidCfrRequestRate` | `cfrRate_paid` | 0.045 | 0.022-0.171 | 0.126 | 3 | OT2001–OT2004-OT2024 | within range |
| IFP cert-style petitions should expose a lower-frequency court-requested-response stage. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `ifpCfrRequestRate` | `cfrRate_ifp` | 0.039 | 0.000-0.051 | 0.026 | 3 | OT2001–OT2004-OT2024 | within range |
| CVSG requests should remain a rare petition-level transition within the certiorari pathway. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `cvsgRequestRate` | `cvsgRequestRate` | 0.001 | 0.000-0.020 | 0.004 | 2 | OT2023-OT2024 | within range |
| Stay-docket share among generated matters. Journal actions have a different denominator. | Stylized current U.S.-like supreme court | `mechanism_sanity_check` | `model_prior` | `emergencyStayDocketRate` | `model-current-emergency-applications` | 0.046 | 0.000-0.220 |  | 0 |  | within range |
| Emergency procedure incidence among generated matters. The source order-rate series counts grants per application. | Stylized current U.S.-like supreme court | `mechanism_sanity_check` | `model_prior` | `emergencyOrderRate` | `model-current-emergency-orders` | 0.338 | 0.030-0.600 |  | 0 |  | within range |
| Interim relief among all simulated emergency triggers, including procedural stages. | Stylized current U.S.-like supreme court | `mechanism_sanity_check` | `model_prior` | `emergencyGrantConditionalRate` | `model-current-emergency-grant-conditional` | 0.121 | 0.120-0.380 |  | 0 |  | within range |
| Justice-case recusals should be rare. | Stylized current U.S.-like supreme court | `strict_validation` | `raw_or_primary_summary` | `recusalRate` | `recusalRate` | 0.013 | 0.000-0.029 | 0.009 | 1 | 1946-2003 | within range |
| Model irregularity under open procedure. Public disagreement is a separate observable. | Stylized current U.S.-like supreme court | `mechanism_sanity_check` | `model_prior` | `shadowDocketAbuse` | `model-current-shadow-abuse` | 0.209 | 0.050-0.600 |  | 0 |  | within range |
| Precedent stability remains high enough for a stress-inclusive docket with screened and emergency matters. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `precedentStability` | `precedentStability` | 0.761 | 0.753-1.000 | 0.983 | 79 | 1946-2024 | within range |
| Statutory stability remains in a source-derived post-review band. | Stylized current U.S.-like supreme court | `loose_calibration` | `raw_or_primary_summary` | `statutoryStability` | `statutoryStability` | 0.680 | 0.627-1.000 | 0.934 | 79 | 1946-2024 | within range |
| Interbranch compliance stays above a low-conflict floor. | Stylized current U.S.-like supreme court | `proxy_sanity_check` | `raw_or_primary_summary` | `interbranchCompliance` | `statutoryStability` | 0.545 | 0.427-1.000 | 0.934 | 79 | 1946-2024 | within range |
| Commission alignment has no measured counterpart in emergency disagreements. | Nonpartisan commission appointments | `mechanism_sanity_check` | `model_prior` | `partisanAlignment` | `model-commission-partisan-alignment` | 0.020 | 0.000-0.180 |  | 0 |  | within range |
| Internal irregularity check under the no-interim-relief rule. | No emergency relief without merits review | `mechanism_sanity_check` | `model_prior` | `shadowDocketAbuse` | `model-emergency-restraint-shadow` | 0.007 | 0.000-0.100 |  | 0 |  | within range |
| Internal check on acceleration. The model separates scheduling from relief. | No emergency relief without merits review | `mechanism_sanity_check` | `model_prior` | `meritsAccelerationRate` | `model-emergency-restraint-merits-timing` | 0.327 | 0.100-0.750 |  | 0 |  | within range |
| Override designs should produce observable but not constant override attempts. | Judicial review with legislative supermajority override | `proxy_sanity_check` | `raw_or_primary_summary` | `overrideAttemptRate` | `invalidationRate` | 0.071 | 0.000-0.333 | 0.066 | 79 | 1946-2024 | within range |

See `calibration-source-ranges-v4.md` for the generated source-range appendix.
