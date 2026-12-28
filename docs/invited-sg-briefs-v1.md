# What the Solicitor General recommended in five invited petitions

**Separate descriptive reading, 28 December 2026.** These labels were read from the government's briefs with AI assistance. Independent human verification remains open. The emergency paper uses none of them as data.

The [frozen queue](../reports/petition-characteristics-priority-queue-v1.csv) has 30 invited certiorari petitions, 10 from OT2023 and 20 from OT2024. Its 40-petition pilot was selected separately and has no overlap. In the original cohort each recommendation field reports only that a brief was filed. I preserve that field and attach the new information by term and docket.

I had previously examined Borochov. For a bounded test I used the first calendar month with an invited filing among the 20 OT2024 petitions whose original docket pages were available locally. I first selected all five filed in May 2025 using the [link inventory](../data/benchmarks/invited-sg-brief-links-ot2024-v1.csv). I used no subsequent Court results for selection. This retrospective exercise cannot measure out-of-sample accuracy.

| Petition | Filed | Recommendation and scope | Printed conclusion |
| --- | --- | --- | --- |
| 24-345, FS Credit | May 22 | Grant on the private action for rescission | [22](https://www.supremecourt.gov/DocketPDF/24/24-345/359454/20250522141630237_24-345FSCreditCVSGfinal.pdf#page=28) |
| 24-171, Cox | May 27 | Grant on both contributory infringement and willfulness | [23](https://www.supremecourt.gov/DocketPDF/24/24-171/359730/20250527172556075_Cox-Sony.CVSG.pdf#page=29) |
| 24-181, Sony | May 27 | Deny on vicarious liability | [23](https://www.supremecourt.gov/DocketPDF/24/24-181/359732/20250527172838692_Cox-Sony.CVSG.pdf#page=29) |
| 24-277, Borochov | May 27 | Deny on the scope of foreign sovereign immunity | [20](https://www.supremecourt.gov/DocketPDF/24/24-277/359647/20250527121413280_24-277_Borochov_CVSG.pdf#page=26) |
| 24-350, Port of Tacoma | May 27 | Grant on the reach of citizen suits to enforce permit conditions | [23](https://www.supremecourt.gov/DocketPDF/24/24-350/359744/20250527202211954_24-350%20Port_of_Tacoma.pdf#page=29) |

The [five records](../data/benchmarks/invited-sg-recommendations-may-2025-v1.csv) correspond to **four distinct texts and four disputes**. The two Cox and Sony downloads have different official links and identical SHA-256 values. Their common conclusion names each docket and gives opposite recommendations. Pages 7 and 8 distinguish the questions. A single recommendation per PDF would lose one of them. Later U.S. merits briefs, including the September filings in 24-171 and 24-345, cannot supply a petition-stage recommendation.

The United States appears as amicus. Alignment concerns only whether the Court should hear the case. A recommendation for denial implies no general endorsement of a respondent's position. The filing date is the earliest recorded availability here. A later forecast could use the recommendation starting the next day absent a reliable posting time. The final text and docket contents were inspected retrospectively. This is a selected filing window with no population estimate, no invitation effect and no imputation for the remaining 25 petitions.

## Verification

Run `python3 -B tools/invited_briefs.py` to check the normalized frame, chronology, selection, document groups and locators. The original OT2024 cohort SHA-256 is `27cb24e2189501b8ffc8b0976ab3e945c8ef2d3943ce0913864d7f3c46a9ec45`. The petition queue SHA-256 is `92066f2a51a75294aec88711646795a1b59e425857ea83f8090cf9005a9692f2`.

With the original HTML files and the individual docket PDFs named by docket number, the optional `--dockets DIRECTORY --pdfs DIRECTORY` arguments reproduce all 20 filing links and check the five hashes, printed pages and each docket's conclusion text using Poppler. The original HTML includes later events and may change. Keep new downloads separate if a hash differs. This mechanical verification does not resolve a disputed interpretation.
