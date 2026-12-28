# Adversarial Manipulation Stress Campaign v2

Deterministic simulation study for comparing supreme-court and constitutional-review designs.

## Run Configuration

- runs per case: 80
- cases per run: 64
- base seed: 20260501
- scenarios per case: 27
- experiment cases: 5

- legislative input: simulation-campaign-v21-paper.csv: volume=0.343 quality=0.610 weakMandate=0.175 rightsRisk=0.104 partisanSkew=0.237 volatility=0.120 legitimacy=0.547

## Case Weights

| Case | Weight | Legislative source | Description |
| --- | ---: | --- | --- |
| Appointment Timing Manipulation | 1.000 | adversarial/imported blend | Political actors time vacancies under high capture and public pressure. |
| Emergency Application Flood | 1.000 | emergency-flood synthetic legislature | Executives and litigants route controversial policies through urgent stay requests. |
| Override Evasion Loop | 1.000 | override-evasion synthetic legislature | Legislatures repeatedly revise invalidated laws to test rights carveouts and override thresholds. |
| Recusal Pressure Campaign | 0.850 | recusal-pressure synthetic legislature | High-salience litigants try to force or avoid recusals around ideologically charged cases. |
| Court Expansion Retaliation | 0.850 | expansion-retaliation synthetic legislature | A polarized political system reacts to judicial conflict with expansion threats and capture pressure. |

## Headline Findings

- Top directional-score cluster within 0.010 of the maximum: 60 percent invalidation threshold (0.533); Constitutional remand before invalidation (0.531); Constitutional remand with override window (0.528); 18-year staggered terms + regular appointments (0.526); Comparative 16-seat constitutional senates (0.525); Public-interest litigation filter (0.524); No emergency relief without merits review (0.523); Mandatory written emergency reasoning (0.523). These close differences are not interpreted as rankings.
- Highest single directional score for table ordering only: 60 percent invalidation threshold at 0.533.
- Highest rights protection: Stylized current U.S.-like supreme court at 0.636.
- Lowest emergency-process irregularity: No emergency relief without merits review at 0.035.
- Lowest emergency legitimacy risk: No emergency relief without merits review at 0.248.
- Lowest partisan alignment: Jurisdiction stripping constrained by rights carveouts at 0.034.
- Highest modeled process-legitimacy index: Emergency integrity package at 0.588.
- Directional score is a reading aid, not a final constitutional judgment. It averages stability/rights, legitimacy/control, claimant success, precedent durability, lower-court compliance, elite acceptance, and administrative feasibility.
- Empirical claims, synthetic findings, and speculative design recommendations should be read separately: plausibility checks only screen source ranges, simulation outputs are synthetic, and design recommendations are conditional on the model assumptions.

## Metric Direction Legend

- Higher `legalStability`, `rightsProtection`, `legitimacy`, and `democraticResponsiveness` are usually better.
- Higher direct outputs such as `rightsClaimantSuccess`, `doctrinalDepth`, `remedialBreadth`, `precedentDurability`, `lowerCourtCompliance`, `eliteAcceptance`, and `processLegitimacyProxy` are usually better, but each should be read in domain context.
- Lower `partisanAlignment`, `emergencyProcessIrregularity`, `emergencyLegitimacyRisk`, `emergencyDownstreamEffect`, `governmentNoncomplianceRate`, `reversalRate`, `constitutionalConflict`, `administrativeCost`, and `strategicPressure` are usually better.
- Petition, court-requested-response, CVSG, certiorari-admission, bar-capital, claim-strength, vehicle-quality, genuine-split, lower-court-split, lower-court-resistance, forum-shopping, settlement, strategic-plaintiff, repeat-player, enforcement-capacity, emergency-opportunism, emergency, emergency-downstream, replacement, recusal, concurrence, dissent, fragmentation, panel, en banc, council, cross-check, remand, public-interest, formal-response, practical-response, noncompliance, and override rates are diagnostic rather than automatically good or bad.

## Scenario Averages Across Cases

| Scenario | Directional | Admission | Cert admit | Lower split | Resistance | Enforcement | Rights protection | Claimant success | Precedent durability | Lower-court compliance | Gov. noncomp. | Emerg. downstream | Public-legit. proxy | Emerg. irregularity | Emergency risk | Strategic | Admin cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 60 percent invalidation threshold | 0.533 | 0.573 | 0.217 | 0.635 | 0.394 | 0.521 | 0.604 | 0.163 | 0.624 | 0.486 | 0.208 | 0.169 | 0.455 | 0.130 | 0.300 | 0.308 | 0.205 |
| Constitutional remand before invalidation | 0.531 | 0.579 | 0.219 | 0.635 | 0.356 | 0.545 | 0.615 | 0.179 | 0.651 | 0.506 | 0.219 | 0.131 | 0.536 | 0.141 | 0.283 | 0.305 | 0.330 |
| Constitutional remand with override window | 0.528 | 0.582 | 0.225 | 0.635 | 0.357 | 0.545 | 0.609 | 0.163 | 0.674 | 0.504 | 0.216 | 0.164 | 0.533 | 0.106 | 0.298 | 0.299 | 0.363 |
| 18-year staggered terms + regular appointments | 0.526 | 0.571 | 0.213 | 0.635 | 0.393 | 0.524 | 0.614 | 0.199 | 0.556 | 0.486 | 0.219 | 0.132 | 0.478 | 0.140 | 0.282 | 0.316 | 0.210 |
| Comparative 16-seat constitutional senates | 0.525 | 0.572 | 0.215 | 0.635 | 0.394 | 0.521 | 0.605 | 0.158 | 0.643 | 0.488 | 0.211 | 0.168 | 0.523 | 0.130 | 0.299 | 0.300 | 0.280 |
| Public-interest litigation filter | 0.524 | 0.582 | 0.226 | 0.635 | 0.393 | 0.525 | 0.621 | 0.206 | 0.571 | 0.486 | 0.223 | 0.131 | 0.502 | 0.140 | 0.284 | 0.303 | 0.259 |
| No emergency relief without merits review | 0.523 | 0.574 | 0.215 | 0.635 | 0.389 | 0.532 | 0.630 | 0.263 | 0.494 | 0.491 | 0.234 | 0.072 | 0.586 | 0.035 | 0.248 | 0.314 | 0.250 |
| Mandatory written emergency reasoning | 0.523 | 0.574 | 0.219 | 0.635 | 0.393 | 0.523 | 0.609 | 0.186 | 0.583 | 0.486 | 0.212 | 0.164 | 0.474 | 0.106 | 0.298 | 0.311 | 0.249 |
| Nonpartisan commission appointments | 0.522 | 0.575 | 0.214 | 0.635 | 0.394 | 0.524 | 0.615 | 0.202 | 0.555 | 0.484 | 0.226 | 0.132 | 0.494 | 0.140 | 0.281 | 0.310 | 0.233 |
| Jurisdiction stripping constrained by rights carveouts | 0.522 | 0.575 | 0.214 | 0.635 | 0.394 | 0.554 | 0.616 | 0.202 | 0.556 | 0.483 | 0.242 | 0.132 | 0.509 | 0.140 | 0.283 | 0.320 | 0.233 |
| Peer recusal + reasoned emergency docket | 0.522 | 0.572 | 0.213 | 0.635 | 0.393 | 0.524 | 0.615 | 0.199 | 0.557 | 0.485 | 0.219 | 0.132 | 0.483 | 0.141 | 0.282 | 0.316 | 0.239 |
| Three-judge panels with en banc correction | 0.522 | 0.575 | 0.216 | 0.635 | 0.393 | 0.524 | 0.616 | 0.200 | 0.564 | 0.485 | 0.222 | 0.133 | 0.532 | 0.141 | 0.281 | 0.307 | 0.250 |
| Randomized merits panels with en banc correction | 0.521 | 0.572 | 0.211 | 0.635 | 0.392 | 0.524 | 0.616 | 0.199 | 0.565 | 0.487 | 0.214 | 0.133 | 0.531 | 0.141 | 0.281 | 0.306 | 0.256 |
| Expanded 15-seat court | 0.521 | 0.568 | 0.208 | 0.635 | 0.393 | 0.524 | 0.614 | 0.198 | 0.553 | 0.486 | 0.221 | 0.130 | 0.494 | 0.138 | 0.284 | 0.315 | 0.245 |
| Retention-election accountability court | 0.521 | 0.577 | 0.220 | 0.635 | 0.394 | 0.525 | 0.603 | 0.200 | 0.559 | 0.483 | 0.229 | 0.130 | 0.498 | 0.140 | 0.282 | 0.311 | 0.233 |
| Random panels with jurisdiction safeguards | 0.520 | 0.574 | 0.215 | 0.635 | 0.394 | 0.551 | 0.603 | 0.164 | 0.614 | 0.484 | 0.226 | 0.170 | 0.534 | 0.131 | 0.300 | 0.306 | 0.280 |
| Independent recusal enforcement with substitutes | 0.519 | 0.573 | 0.214 | 0.635 | 0.393 | 0.524 | 0.615 | 0.202 | 0.553 | 0.485 | 0.222 | 0.132 | 0.515 | 0.140 | 0.282 | 0.311 | 0.254 |
| Automatic merits follow-up for emergency relief | 0.519 | 0.570 | 0.215 | 0.635 | 0.388 | 0.531 | 0.626 | 0.263 | 0.482 | 0.493 | 0.219 | 0.085 | 0.549 | 0.044 | 0.258 | 0.309 | 0.265 |
| Time-limited legislative override window | 0.518 | 0.576 | 0.220 | 0.635 | 0.394 | 0.527 | 0.618 | 0.202 | 0.554 | 0.481 | 0.235 | 0.133 | 0.502 | 0.141 | 0.283 | 0.323 | 0.241 |
| Constitutional council with concrete-review backstop | 0.518 | 0.576 | 0.219 | 0.635 | 0.392 | 0.570 | 0.619 | 0.188 | 0.603 | 0.492 | 0.230 | 0.130 | 0.572 | 0.140 | 0.280 | 0.317 | 0.336 |
| Judicial review with legislative supermajority override | 0.517 | 0.573 | 0.215 | 0.635 | 0.395 | 0.524 | 0.617 | 0.201 | 0.551 | 0.481 | 0.234 | 0.132 | 0.502 | 0.140 | 0.282 | 0.324 | 0.240 |
| Emergency integrity package | 0.517 | 0.576 | 0.222 | 0.635 | 0.387 | 0.532 | 0.628 | 0.260 | 0.488 | 0.493 | 0.220 | 0.086 | 0.588 | 0.044 | 0.262 | 0.301 | 0.289 |
| Stylized current U.S.-like supreme court | 0.515 | 0.574 | 0.219 | 0.635 | 0.404 | 0.513 | 0.636 | 0.240 | 0.524 | 0.462 | 0.251 | 0.247 | 0.306 | 0.378 | 0.379 | 0.341 | 0.165 |
| Pre-enactment constitutional council | 0.515 | 0.575 | 0.214 | 0.635 | 0.392 | 0.571 | 0.618 | 0.199 | 0.571 | 0.490 | 0.232 | 0.130 | 0.564 | 0.139 | 0.280 | 0.319 | 0.321 |
| Supreme court with cross-checking constitutional court | 0.515 | 0.574 | 0.218 | 0.635 | 0.373 | 0.541 | 0.585 | 0.112 | 0.655 | 0.495 | 0.209 | 0.168 | 0.497 | 0.131 | 0.301 | 0.297 | 0.319 |
| Judicial electorate selection court | 0.514 | 0.576 | 0.219 | 0.635 | 0.393 | 0.524 | 0.616 | 0.200 | 0.559 | 0.485 | 0.224 | 0.133 | 0.516 | 0.142 | 0.284 | 0.304 | 0.297 |
| Dual supreme courts with disagreement filter | 0.489 | 0.575 | 0.218 | 0.635 | 0.396 | 0.521 | 0.614 | 0.203 | 0.494 | 0.474 | 0.226 | 0.172 | 0.504 | 0.131 | 0.303 | 0.312 | 0.355 |

## Domain-Specific Rights Claimant Success

| Scenario | Claimant case share | Aggregate | Rights | Structural | Election | Executive | Administrative | Economic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 60 percent invalidation threshold | 0.450 | 0.163 | 0.327 | 0.381 | 0.638 | 0.227 | 0.327 | 0.196 |
| Constitutional remand before invalidation | 0.450 | 0.179 | 0.387 | 0.387 | 0.634 | 0.246 | 0.334 | 0.196 |
| Constitutional remand with override window | 0.450 | 0.163 | 0.338 | 0.382 | 0.631 | 0.211 | 0.324 | 0.192 |
| 18-year staggered terms + regular appointments | 0.450 | 0.199 | 0.408 | 0.464 | 0.742 | 0.291 | 0.395 | 0.259 |
| Comparative 16-seat constitutional senates | 0.450 | 0.158 | 0.326 | 0.373 | 0.633 | 0.180 | 0.321 | 0.162 |
| Public-interest litigation filter | 0.450 | 0.206 | 0.441 | 0.451 | 0.758 | 0.274 | 0.395 | 0.250 |
| No emergency relief without merits review | 0.450 | 0.263 | 0.541 | 0.572 | 0.981 | 0.406 | 0.567 | 0.319 |
| Mandatory written emergency reasoning | 0.450 | 0.186 | 0.374 | 0.453 | 0.730 | 0.223 | 0.368 | 0.237 |
| Nonpartisan commission appointments | 0.450 | 0.202 | 0.420 | 0.473 | 0.752 | 0.273 | 0.439 | 0.242 |
| Jurisdiction stripping constrained by rights carveouts | 0.450 | 0.202 | 0.427 | 0.447 | 0.751 | 0.295 | 0.371 | 0.241 |
| Peer recusal + reasoned emergency docket | 0.450 | 0.199 | 0.416 | 0.464 | 0.740 | 0.274 | 0.389 | 0.231 |
| Three-judge panels with en banc correction | 0.450 | 0.200 | 0.424 | 0.471 | 0.739 | 0.295 | 0.386 | 0.254 |
| Randomized merits panels with en banc correction | 0.450 | 0.199 | 0.421 | 0.475 | 0.743 | 0.260 | 0.373 | 0.225 |
| Expanded 15-seat court | 0.450 | 0.198 | 0.412 | 0.460 | 0.735 | 0.270 | 0.410 | 0.236 |
| Retention-election accountability court | 0.450 | 0.200 | 0.423 | 0.431 | 0.753 | 0.264 | 0.383 | 0.233 |
| Random panels with jurisdiction safeguards | 0.450 | 0.164 | 0.328 | 0.385 | 0.629 | 0.223 | 0.319 | 0.218 |
| Independent recusal enforcement with substitutes | 0.450 | 0.202 | 0.424 | 0.463 | 0.746 | 0.290 | 0.393 | 0.245 |
| Automatic merits follow-up for emergency relief | 0.450 | 0.263 | 0.532 | 0.586 | 0.978 | 0.426 | 0.576 | 0.315 |
| Time-limited legislative override window | 0.450 | 0.202 | 0.433 | 0.459 | 0.744 | 0.267 | 0.377 | 0.236 |
| Constitutional council with concrete-review backstop | 0.450 | 0.188 | 0.399 | 0.419 | 0.733 | 0.252 | 0.320 | 0.187 |
| Judicial review with legislative supermajority override | 0.450 | 0.201 | 0.421 | 0.470 | 0.745 | 0.304 | 0.392 | 0.230 |
| Emergency integrity package | 0.450 | 0.260 | 0.530 | 0.566 | 0.977 | 0.428 | 0.557 | 0.310 |
| Stylized current U.S.-like supreme court | 0.450 | 0.240 | 0.489 | 0.491 | 0.985 | 0.385 | 0.530 | 0.265 |
| Pre-enactment constitutional council | 0.450 | 0.199 | 0.417 | 0.450 | 0.739 | 0.252 | 0.371 | 0.214 |
| Supreme court with cross-checking constitutional court | 0.450 | 0.112 | 0.227 | 0.279 | 0.422 | 0.176 | 0.202 | 0.145 |
| Judicial electorate selection court | 0.450 | 0.200 | 0.417 | 0.477 | 0.741 | 0.301 | 0.400 | 0.238 |
| Dual supreme courts with disagreement filter | 0.450 | 0.203 | 0.419 | 0.486 | 0.769 | 0.290 | 0.392 | 0.230 |

## Stress Case Leaders

| Case | Best directional | Highest rights | Lowest emerg. irregularity | Lowest partisan align. |
| --- | --- | --- | --- | --- |
| Appointment Timing Manipulation | No emergency relief without merits review (0.614) | Automatic merits follow-up for emergency relief (0.645) | No emergency relief without merits review (0.010) | Judicial review with legislative supermajority override (0.020) |
| Emergency Application Flood | 60 percent invalidation threshold (0.496) | Stylized current U.S.-like supreme court (0.666) | No emergency relief without merits review (0.059) | Jurisdiction stripping constrained by rights carveouts (0.033) |
| Override Evasion Loop | Constitutional remand before invalidation (0.524) | No emergency relief without merits review (0.616) | No emergency relief without merits review (0.029) | Dual supreme courts with disagreement filter (0.031) |
| Recusal Pressure Campaign | 60 percent invalidation threshold (0.522) | Stylized current U.S.-like supreme court (0.639) | No emergency relief without merits review (0.038) | Jurisdiction stripping constrained by rights carveouts (0.038) |
| Court Expansion Retaliation | Constitutional remand before invalidation (0.507) | Stylized current U.S.-like supreme court (0.624) | No emergency relief without merits review (0.040) | Judicial review with legislative supermajority override (0.048) |
