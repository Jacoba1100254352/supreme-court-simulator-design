# Journal of Law and Courts submission checklist

Checked the [preparation instructions](https://www.cambridge.org/core/journals/journal-of-law-and-courts/information/author-instructions/preparing-your-materials) and [submission instructions](https://www.cambridge.org/core/journals/journal-of-law-and-courts/information/author-instructions/submitting-your-materials) on 28 December 2026. The [study status and rights record](emergency-submission-status.md) separates the revision, computation, evidence and outstanding author decisions.

## Review files

- [Anonymous article](../paper/emergency-review-constitutional-court-design.pdf) or `dist/constitutional-review-anonymous-manuscript.zip`. The journal accepts a PDF for review.
- [Technical supplement](../paper/technical-supplement.pdf) including Tables S1 through S26 and Figures S1 through S4. Retain this evidence with the article. Use the supplement category for the file or the corresponding `dist/constitutional-review-anonymous-supplement.zip` if the journal requests supporting materials.
- `dist/constitutional-review-anonymous-submission.zip` includes both parts for independent reproduction. The [abstract variants](../paper/abstract-variants.md) support the editor's form.
- Enter confirmed author details, affiliation, corresponding contact and ORCID privately. Reserve the full replication archive, [title-page source](../paper/title-page.tex) in a full checkout and `paper/build/title-page.pdf` for nonblind use. The title page remains an author draft.

## Checks before transmitting anything

Run `make replication-check` from a full checkout with the [frozen inputs](../REPLICATION.md). Verify the extracted full and anonymous runs, split archives, `make expert-review-check` and the signed-off declarations for the exact files being sent. A raw refresh produces a different study vintage.

- Keep the full rendered article under 10,000 words including exhibits, declarations and references. `make paper-strict-check` counts the built PDF. Use the source count only as an editing aid.
- Use chronological Chicago 17 author-date citations, an alphabetical list of cited works and in-text or footnote case references. Check double spacing of footnotes, readable text, math symbols, page breaks and sequential exhibit numbers near first discussion.
- Inspect all table headings, figure descriptions and the [separate figure files](../paper/figure-exports/descriptions.md). Preserve text alternatives and a readable grayscale version. Keep high-resolution figure files for acceptance.
- Check the [claim table](../paper/source-audit.csv) against the [estimate ledger](../paper/emergency-estimates.csv). Retain units, paired uncertainty and all scoring qualifications.
- Verify anonymization of the article, supplement, metadata and package. Confirm absence of identifying repository links and recorded reader identities. Public case names can remain. Public source availability may allow recognition even after redaction.
- Inspect declarations of funding, interests, AI assistance, permissions and data availability before references. Verify the methods, captions, dates, versions available, source permissions and relevant instructions for AI-assisted work. The author is responsible for the research and the text.
- With the class available, run `make paper-jlc-template-check` and compile the article with Biber. The journal's [template link](https://www.overleaf.com/latex/templates/cambridge-small-template-class-file/tcfpmdpjdybn) supplies the publisher route. The class check alone cannot establish visual compatibility.

## Acceptance and rights

At submission the corresponding author must tell the editor about any required files that cannot be made public. Clarify any sharing restrictions or exemption before promising access. Prepare the JLC Dataverse record with sufficient material to reproduce the results upon acceptance, even if some materials use another repository. Unless the editor arranges otherwise, make the approved record public by final-file transmission and add its locator in a title-page footnote. Supply final nonblind editable source, separate figures and any required licenses. Obtain author authorization before submission, reviewer contact, or deposit.

## External Review Gate

Before adding more realism layers, send `docs/external-methods-review-request.md` and the anonymous package to one methods-oriented reviewer. Ask them to focus on calibration guardrails, model identification, claim discipline, and whether any manuscript claim sounds more validated than the evidence supports.

Prepared materials are not evidence that they were sent or approved. Use `docs/expert-legal-coding-protocol.md` for the separate two-reader legal packet. Verify actual human returns, record disagreement and adjudication, and obtain the author's approval of declarations before journal submission. The existing AI review cannot satisfy either human gate.

The author should add any recoverable model/version identifiers to the AI-use declaration from actual session records. The package discloses that it does not retain a complete session-by-session version history; do not invent one or treat that disclosure as editorial acceptance.
