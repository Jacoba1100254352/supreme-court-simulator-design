# Interim relief and downstream use

## Version map

The original article draft and December 3 exploratory probe correspond to `aefa464`. The grant correction is `97a80d7`. The original probe archive's SHA-256 is `6d476ad775b4e8d417603528f445fc2fcfd34089f47c4fec52470eb9f281d081`. The correction changed both the measurement of interim relief and the state updated after an unsuccessful request. Earlier scores do not describe the corrected version.

`make emergency-replay` reconstructs the two exact Java source trees in a temporary directory, starting with the included sources. `tools/emergency_replay/versions.json` contains reverse line edits and SHA-256 fingerprints for each restored tree, the legislative input, the campaign, the ablation and the 390-row probe for each version. The separate launcher permits JDK 21 to call the historical package-private main. Neither Git history nor a network connection is needed. The original and fixed versions use their own scoring function. The archived probe recompiles just that function's class in a temporary tree with the three direct terms zeroed. `reports/emergency-historical-replay-v1.csv` labels the two sets of results. The new paired runner instead passes weights to the same event equation.

| Emergency rule | Original package | Original rule | Original zero | Fixed package | Fixed rule | Fixed zero |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Written reasons | −0.063736 | −0.061674 | −0.010325 | −0.076689 | −0.074830 | −0.023617 |
| Automatic follow-up | −0.110808 | −0.112241 | +0.006814 | −0.144497 | −0.144176 | −0.036824 |
| No interim relief | −0.112725 | −0.111515 | −0.028129 | −0.155895 | −0.154447 | −0.071026 |

These are first-seed differences in mean disruption per generated matter. Package columns use the original pair positions. Rule columns use the same position with full or zero direct credits. The probe offsets each reform by its original pair index, so rows use different input worlds. The largest absolute historical difference between two copies of the same design in different slots was 0.003669. The corrected automatic zero comparison ranges from −0.036451 to −0.032915 in the other 12 seeds. The obsolete version ranges from +0.003061 to +0.008424. Those positive values fall inside the declared descriptive band.

The primary [paired study](emergency-paired-study.md) uses shared worlds and stage streams across all designs. Its all-seed estimates differ from the version replay by design. The 27-design campaign retains its historical streams and uses 20 environments, 80 runs of 64 matters each. The 200 ablation rows reproduce the fixed checkpoint exactly. The 540 campaign rows differ from the fixed checkpoint only on the two corrected stay-docket rates, each in 520 rows. The campaign has no application-level forecast date.

## Audit of the grant flag

| Consumer | Current meaning and consequences |
| --- | --- |
| `ConstitutionalReviewProcess.emergencyProcedure` and `emergencyOrder` | A modeled operative stay, including a shadow stay, sets grant. Scheduling alone does not. A stay changes the interim position. Administrative holds, partial grants, renewed motions, same-litigation supersession and actual days are outside the simulator. |
| `emergencyOrder` follow-through | Automatic follow-up sends a grant to the affirm/reverse branch. The same majority that made the grant already satisfies its affirm test. Every such grant therefore receives the affirm label. Other accelerated matters draw later certiorari or argument labels. Other grants can draw later affirmance or reversal. Those labels are distinct from the same-matter review and invalidation flags. |
| `emergencyLegitimacyRisk` | Adds 0.08 for relief and 0.02 otherwise, with a separate opacity, acceleration and disagreement calculation. This enters public confidence. |
| `DisruptionWeights.score` | Actual relief adds 0.12 and 0.06 in place of 0.02. Shadow relief adds another 0.18. Later reversal adds 0.10 and any other later label subtracts 0.04. Direct credits are separate. |
| `constitutionalConflict` and subsequent decision fields | The score enters preliminary and final conflict at 0.12. Preliminary conflict affects simulated noncompliance, then resistance, the final conflict, stability and compliance calculations. The score also enters precedent durability directly. |
| `CourtState.applyDecision` | A triggered procedure with requested relief intensity above 0.42 and no relief adds 0.16 to executive emergency strategy and 0.06 to emergency incentive learning. This includes acceleration without a stay. Disruption itself enters conflict load, executive emergency strategy and emergency incentive learning at 0.04, 0.12 and 0.16. Learning also retains separate reductions of 0.08 for reasons and 0.10 for acceleration, even at zero score weights. Later cases inherit the resulting state. |
| `MetricsAccumulator`, `ScenarioReport` and `CampaignRunner` | Grants over all generated matters, over triggered procedures and within the generated stay docket are separate. The latter uses only stay-docket grants. The same restriction applies to within-docket acceleration. Legacy ratio helpers return zero on an empty risk set. None of the primary paired estimates uses that convention. |
| Composite results | The score enters legitimacy/control, strategic pressure, restraint, low conflict and reported emergency incentive learning. Restraint also explicitly rewards reasons and acceleration. Shadow stage still affects rights, claimant credit, precedent, stability, conflict and cost-related pathways even when direct credits are zero. These are formula-dependent summaries. |
| `CalibrationRunner`, tables, dashboards and exports | Source `emergencyOrderRate` counts grants among applications. Generated `emergencyOrderRate` counts procedures per generated matter. Source `shadowDocketAbuse` records visible disagreement. It cannot measure generated irregularity or reasons of the Court. Seven prior checks drawing on unlike emergency constructs now use the existing internal fallback bands, including one commission-alignment proxy. They do not tune parameters. The observed peak application count remains only in source summaries, with no index comparison. |

The [frozen evidence queue](../reports/emergency-implementation-priority-queue-v1.csv) and historical extracts retain their source labels and original bytes. A docket-visible writing flag cannot establish Court authorship. Outcome coding requires the order text, a request-level risk set and an independent check of contested labels.
