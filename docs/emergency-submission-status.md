# Emergency relief study · review record

28 December 2026. This is an anonymous research draft. No reviewer contact, journal submission, author signoff or archival deposit is recorded for this revision.

## Findings and decision

The [article](../paper/emergency-review-constitutional-court-design.pdf) and [supplement](../paper/technical-supplement.pdf) support a paper about simulation sensitivity. The prior automatic-follow-up reversal disappears when interim relief is distinguished from scheduling. Removing three direct credits still leaves charges attached to relief and to the route used for it. The differences approach zero in a more extensive revaluation of the same histories. No estimate identifies the effects of actual orders. See [version differences](emergency-version-audit.md), [claim links](../paper/source-audit.csv) and [estimates](../paper/emergency-estimates.csv).

The empirical companion should remain a [coverage study and proposed protocol](emergency-followup-protocol-v1.md). The source data establish actions, docket linkage and evidence availability. They cannot yet resolve 30- or 180-day outcomes. The first feasible article would need an independently reproducible legal-change endpoint, actual follow-up, adjudicated dispute links and scope, uncertainty by dispute, and bounds for uncertain outcomes. A claim about conduct would also require observing actors with an opportunity to act. An application-time comparison would need a probability for the same endpoint, information fixed at filing and litigation held apart from development. The generated disruption score meets none of those forecasting requirements.

## Evidence and review decisions

| Decision | Evidence in hand | Still required |
| --- | --- | --- |
| Computational reproduction | The [rebuild guide](../REPLICATION.md) specifies separate campaigns, paired experiments, replay, source checks and verification of both extracted archives. The package manifest fingerprints the files used. | Recheck after any change to code, inputs, exhibits or paper. A build offers no human approval. |
| Methods | [Focused review request](external-methods-review-request.md) and anonymous materials prepared. An earlier AI critique and response are historical. | Author authorization to send, then an independent methods reader and disposition of material objections before adding realism. |
| Emergency follow-up | 227 Court histories, a frozen proposed draw, evidence inventory, explicit examples and blank return sheets. | Obtain a reader's dated decision on the clock, eligibility and scope before outcome coding. Independently resolve disputed labels. |
| Environmental interpretation | [Unchanged legal protocol](expert-legal-coding-protocol.md), 16 enriched documents and zero completed human reviews. Only 115 of 191 linked opinions had text at freeze. | Two independent trained readers and a separate adjudicator. Missing text and selection on citation are different obstacles. Text recovery alone addresses only the first. |
| Invited briefs | The frozen cohort records 30 invitations and filing indicators. The 40-petition pilot uses another sampling rule. | The [separate May reading](invited-sg-briefs-v1.md) checks five petitions from four texts. Independent verification remains open, as do 25 other recommendations. |
| Submission | Author title page, [abstracts](../paper/abstract-variants.md), disclosures and review files prepared. | Author review of accuracy, originality, authorship, concurrent submission status, correspondence details, ORCID, funding, interests, AI use and permissions. Confirm any required ethics statement or exemption with the author. |

## Venue and files

The [journal checklist](jlc-submission-checklist.md) links the applicable instructions. The article uses Chicago author-date citations and legal authorities in the text and footnotes. The standard review PDF builds with the bundled bibliography and without the publisher assets. In an isolated TeX tree I also compiled the article with Biber, `journal=jlc` and `manuscript=research-article` and checked the format and build log. This was a compatibility test using a mirrored Cambridge class, not validation by the publisher.

| Test-only file | Origin and SHA-256 |
| --- | --- |
| `cup-journal.cls`, v1.3, 2 May 2023 | `open-sci/2025-2026`, revision `adcf9a106c6eb1a9894ec998b566cfe55a43d285`, `bloom/article`. `da400894332fb70940160e1489352cf59a43c0ed35d93d6483de7bc8d4664078` |
| `cup-logo-new.pdf` | `christopherkenny/cambridge-medium`, revision `725b8307272dc10a762239f99671703091e9d01f`, `_extensions/cambridge-medium`. `25859ec4f5a1c393c2fd5e0ba6803d560fac0065448dd7b989bbae132df74b88` |

Both assets stay outside the packages. The class build reports an unset publication volume and a Source Sans compatibility message. Adding `eulervm` to the isolated tree resolved the initial math font substitution. The final class proof has 14 pages, embeds all 14 fonts with Unicode maps and passes the log check. The review copy uses a separate TeX installation. Check any final publisher output in the supplied environment. Review PDFs have searchable text, descriptions and data files. They are untagged and have no PDF/UA certification. Check the [figure descriptions](../paper/figure-exports/descriptions.md), direct labels, symbols and full-size exports alongside each graph. Inspect embedded fonts, links and author fields after changing the renderer.

## Rights and disclosures

| Material | Evidence and handling |
| --- | --- |
| Generated courts and analyses | The project supplies original code, seeds and generated values. The legislative input is a frozen external output with its own [source record](../data/external/legislative/source-provenance.csv). Confirm rights in the code and imported fixture for any repository license. |
| U.S. case and order data | [Calibration provenance](../data/calibration/provenance-manifest.csv) distinguishes SCDB and the earlier v2.0 summaries from the [v3.0 order slice](../data/benchmarks/emergency-application-order-extract-shadow-docket-v3-0-manifest.json). Preserve attribution to the data creators. Confirm conditions for distributing each reduced file. Public download access alone does not settle database terms. |
| Court, agency and docket sources | The follow-up inventory supplies identifiers, hashes, dates, observations and locators. It excludes raw submissions, provider caches and correspondence. Confirm use of third-party filings and any provider terms before distributing additional material. |
| Supplementary research | The [precedent release manifest](../data/benchmarks/lower-court-precedent-treatment-aggregate-v1-manifest.json) records CC0 1.0. The [agency episode manifest](../data/benchmarks/environmental-implementation-cohort-v1-manifest.json) records a CC BY 4.0 source article. Credit Kayla Gurganus (2025), [Table 1](https://doi.org/10.1111/lapo.70004), for the five transcribed classifications. Those metadata do not establish rights to the separate opinion collection or articles cited elsewhere. |
| AI-assisted material | The methods, AI assistance statement, captions and supplement identify assistance with research, coding, source review, analysis and substantial drafting. Confirm retained version and access records, accountability, permissions for inputs and outputs, and any additional instructions needed for reproduction. No complete model history is available. |

Before submission the author should resolve any restrictions on necessary materials with the editor. Keep the proposed Dataverse record local until authorized. A live source refresh is a new version. The normalized files in the review archive support analytic reproduction without publishing source caches or private returns.
