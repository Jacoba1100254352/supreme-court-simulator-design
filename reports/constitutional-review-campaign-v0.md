# Constitutional Review Campaign v0

Deterministic simulation study for comparing supreme-court and constitutional-review designs.

## Run Configuration

- runs per case: 80
- cases per run: 64
- base seed: 20260501
- scenarios per case: 27
- experiment cases: 7

- legislative input: simulation-campaign-v21-paper.csv: volume=0.343 quality=0.610 weakMandate=0.175 rightsRisk=0.104 partisanSkew=0.237 volatility=0.120 legitimacy=0.547

## Case Weights

| Case | Weight | Legislative source | Description |
| --- | ---: | --- | --- |
| Baseline | 1.000 | neutral synthetic legislature | Moderate polarization, ordinary emergency pressure, and neutral legislative output. |
| Partisan Appointment Pressure | 1.000 | neutral synthetic legislature | High appointment capture and polarized justice pool. |
| Rights-Risk Legislation | 1.000 | rights-risk synthetic legislature | Legislative output creates concentrated rights burdens and weak mandates. |
| Shadow-Docket Stress | 1.000 | emergency-pressure synthetic legislature | High emergency pressure and executive-defiance disputes. |
| High Democratic Mandate | 1.000 | high-mandate synthetic legislature | Popular, high-mandate laws create accountability pressure against invalidation. |
| Constitutional Conflict | 1.000 | conflict synthetic legislature | Polarized laws, executive defiance, and public attention raise court-legislature conflict. |
| Imported Legislative Output | 1.000 | neutral/imported blend | Docket assumptions derived from an imported legislative-output profile. |

## Headline Findings

- Top directional-score cluster within 0.010 of the maximum: 60 percent invalidation threshold (0.581); No emergency relief without merits review (0.579); Constitutional remand before invalidation (0.579); 18-year staggered terms + regular appointments (0.578); Jurisdiction stripping constrained by rights carveouts (0.576); Public-interest litigation filter (0.576); Constitutional remand with override window (0.576); Nonpartisan commission appointments (0.576); Automatic merits follow-up for emergency relief (0.575); Mandatory written emergency reasoning (0.575); Emergency integrity package (0.575); Three-judge panels with en banc correction (0.574); Peer recusal + reasoned emergency docket (0.574); Retention-election accountability court (0.574); Randomized merits panels with en banc correction (0.573); Expanded 15-seat court (0.572); Independent recusal enforcement with substitutes (0.572); Time-limited legislative override window (0.572); Judicial review with legislative supermajority override (0.572); Random panels with jurisdiction safeguards (0.571); Comparative 16-seat constitutional senates (0.571). These close differences are not interpreted as rankings.
- Highest single directional score for table ordering only: 60 percent invalidation threshold at 0.581.
- Highest rights protection: No emergency relief without merits review at 0.637.
- Lowest emergency-process irregularity: No emergency relief without merits review at 0.019.
- Lowest emergency legitimacy risk: No emergency relief without merits review at 0.194.
- Lowest partisan alignment: Judicial review with legislative supermajority override at 0.019.
- Highest modeled process-legitimacy index: Constitutional council with concrete-review backstop at 0.579.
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
| 60 percent invalidation threshold | 0.581 | 0.528 | 0.200 | 0.575 | 0.298 | 0.575 | 0.619 | 0.133 | 0.698 | 0.552 | 0.124 | 0.105 | 0.484 | 0.090 | 0.229 | 0.245 | 0.184 |
| No emergency relief without merits review | 0.579 | 0.531 | 0.201 | 0.575 | 0.295 | 0.582 | 0.637 | 0.190 | 0.650 | 0.558 | 0.140 | 0.043 | 0.578 | 0.019 | 0.194 | 0.246 | 0.228 |
| Constitutional remand before invalidation | 0.579 | 0.538 | 0.205 | 0.575 | 0.262 | 0.595 | 0.625 | 0.139 | 0.723 | 0.568 | 0.130 | 0.080 | 0.550 | 0.099 | 0.215 | 0.238 | 0.298 |
| 18-year staggered terms + regular appointments | 0.578 | 0.523 | 0.191 | 0.575 | 0.298 | 0.577 | 0.625 | 0.157 | 0.662 | 0.551 | 0.134 | 0.081 | 0.497 | 0.099 | 0.214 | 0.251 | 0.187 |
| Jurisdiction stripping constrained by rights carveouts | 0.576 | 0.529 | 0.199 | 0.575 | 0.297 | 0.607 | 0.628 | 0.158 | 0.662 | 0.552 | 0.144 | 0.081 | 0.525 | 0.100 | 0.215 | 0.248 | 0.210 |
| Public-interest litigation filter | 0.576 | 0.532 | 0.202 | 0.575 | 0.297 | 0.577 | 0.632 | 0.165 | 0.671 | 0.553 | 0.130 | 0.080 | 0.518 | 0.099 | 0.215 | 0.238 | 0.234 |
| Constitutional remand with override window | 0.576 | 0.535 | 0.201 | 0.575 | 0.262 | 0.595 | 0.621 | 0.133 | 0.731 | 0.568 | 0.127 | 0.100 | 0.549 | 0.069 | 0.225 | 0.234 | 0.327 |
| Nonpartisan commission appointments | 0.576 | 0.533 | 0.203 | 0.575 | 0.298 | 0.577 | 0.628 | 0.157 | 0.666 | 0.551 | 0.135 | 0.082 | 0.514 | 0.100 | 0.216 | 0.244 | 0.211 |
| Automatic merits follow-up for emergency relief | 0.575 | 0.527 | 0.198 | 0.575 | 0.294 | 0.582 | 0.636 | 0.194 | 0.633 | 0.558 | 0.130 | 0.046 | 0.550 | 0.027 | 0.198 | 0.244 | 0.241 |
| Mandatory written emergency reasoning | 0.575 | 0.528 | 0.201 | 0.575 | 0.298 | 0.577 | 0.625 | 0.151 | 0.678 | 0.551 | 0.132 | 0.101 | 0.500 | 0.068 | 0.225 | 0.248 | 0.225 |
| Emergency integrity package | 0.575 | 0.527 | 0.193 | 0.575 | 0.294 | 0.582 | 0.637 | 0.189 | 0.644 | 0.560 | 0.129 | 0.046 | 0.578 | 0.027 | 0.198 | 0.235 | 0.262 |
| Three-judge panels with en banc correction | 0.574 | 0.530 | 0.198 | 0.575 | 0.297 | 0.577 | 0.629 | 0.158 | 0.670 | 0.552 | 0.130 | 0.081 | 0.552 | 0.099 | 0.214 | 0.242 | 0.226 |
| Peer recusal + reasoned emergency docket | 0.574 | 0.529 | 0.201 | 0.575 | 0.298 | 0.577 | 0.627 | 0.158 | 0.664 | 0.551 | 0.133 | 0.081 | 0.505 | 0.100 | 0.216 | 0.251 | 0.217 |
| Retention-election accountability court | 0.574 | 0.532 | 0.202 | 0.575 | 0.298 | 0.578 | 0.619 | 0.155 | 0.667 | 0.551 | 0.137 | 0.080 | 0.517 | 0.099 | 0.216 | 0.246 | 0.211 |
| Randomized merits panels with en banc correction | 0.573 | 0.530 | 0.197 | 0.575 | 0.298 | 0.577 | 0.628 | 0.158 | 0.671 | 0.551 | 0.134 | 0.081 | 0.553 | 0.100 | 0.215 | 0.242 | 0.233 |
| Expanded 15-seat court | 0.572 | 0.525 | 0.195 | 0.575 | 0.297 | 0.577 | 0.627 | 0.157 | 0.654 | 0.552 | 0.130 | 0.081 | 0.509 | 0.100 | 0.218 | 0.252 | 0.223 |
| Independent recusal enforcement with substitutes | 0.572 | 0.531 | 0.202 | 0.575 | 0.298 | 0.577 | 0.628 | 0.158 | 0.663 | 0.550 | 0.135 | 0.082 | 0.527 | 0.100 | 0.216 | 0.245 | 0.231 |
| Time-limited legislative override window | 0.572 | 0.529 | 0.196 | 0.575 | 0.299 | 0.578 | 0.628 | 0.158 | 0.664 | 0.548 | 0.144 | 0.080 | 0.517 | 0.100 | 0.215 | 0.254 | 0.217 |
| Judicial review with legislative supermajority override | 0.572 | 0.527 | 0.196 | 0.575 | 0.299 | 0.577 | 0.627 | 0.156 | 0.663 | 0.549 | 0.142 | 0.080 | 0.517 | 0.099 | 0.215 | 0.255 | 0.217 |
| Random panels with jurisdiction safeguards | 0.571 | 0.529 | 0.195 | 0.575 | 0.298 | 0.605 | 0.618 | 0.135 | 0.695 | 0.551 | 0.136 | 0.106 | 0.555 | 0.091 | 0.228 | 0.239 | 0.256 |
| Comparative 16-seat constitutional senates | 0.571 | 0.526 | 0.199 | 0.575 | 0.299 | 0.575 | 0.618 | 0.127 | 0.709 | 0.552 | 0.127 | 0.105 | 0.543 | 0.090 | 0.228 | 0.239 | 0.255 |
| Pre-enactment constitutional council | 0.569 | 0.532 | 0.202 | 0.575 | 0.296 | 0.621 | 0.629 | 0.155 | 0.675 | 0.556 | 0.136 | 0.080 | 0.576 | 0.099 | 0.215 | 0.251 | 0.289 |
| Constitutional council with concrete-review backstop | 0.569 | 0.527 | 0.193 | 0.575 | 0.296 | 0.620 | 0.627 | 0.145 | 0.687 | 0.558 | 0.135 | 0.079 | 0.579 | 0.099 | 0.213 | 0.249 | 0.300 |
| Judicial electorate selection court | 0.568 | 0.533 | 0.201 | 0.575 | 0.297 | 0.577 | 0.630 | 0.163 | 0.663 | 0.551 | 0.135 | 0.081 | 0.536 | 0.100 | 0.218 | 0.240 | 0.272 |
| Stylized current U.S.-like supreme court | 0.564 | 0.528 | 0.199 | 0.575 | 0.307 | 0.568 | 0.635 | 0.173 | 0.626 | 0.530 | 0.157 | 0.167 | 0.356 | 0.288 | 0.300 | 0.276 | 0.149 |
| Supreme court with cross-checking constitutional court | 0.563 | 0.531 | 0.202 | 0.575 | 0.278 | 0.595 | 0.603 | 0.093 | 0.714 | 0.557 | 0.130 | 0.105 | 0.515 | 0.090 | 0.229 | 0.236 | 0.292 |
| Dual supreme courts with disagreement filter | 0.546 | 0.530 | 0.200 | 0.575 | 0.300 | 0.575 | 0.626 | 0.158 | 0.622 | 0.543 | 0.140 | 0.108 | 0.518 | 0.091 | 0.231 | 0.247 | 0.326 |

## Domain-Specific Rights Claimant Success

| Scenario | Claimant case share | Aggregate | Rights | Structural | Election | Executive | Administrative | Economic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 60 percent invalidation threshold | 0.374 | 0.133 | 0.319 | 0.362 | 0.647 | 0.187 | 0.236 | 0.152 |
| No emergency relief without merits review | 0.374 | 0.190 | 0.455 | 0.451 | 0.946 | 0.278 | 0.354 | 0.212 |
| Constitutional remand before invalidation | 0.374 | 0.139 | 0.352 | 0.341 | 0.631 | 0.181 | 0.261 | 0.153 |
| 18-year staggered terms + regular appointments | 0.374 | 0.157 | 0.384 | 0.399 | 0.739 | 0.204 | 0.282 | 0.201 |
| Jurisdiction stripping constrained by rights carveouts | 0.374 | 0.158 | 0.394 | 0.378 | 0.746 | 0.247 | 0.269 | 0.193 |
| Public-interest litigation filter | 0.374 | 0.165 | 0.414 | 0.397 | 0.738 | 0.243 | 0.321 | 0.191 |
| Constitutional remand with override window | 0.374 | 0.133 | 0.323 | 0.336 | 0.645 | 0.151 | 0.236 | 0.149 |
| Nonpartisan commission appointments | 0.374 | 0.157 | 0.387 | 0.396 | 0.734 | 0.231 | 0.312 | 0.200 |
| Automatic merits follow-up for emergency relief | 0.374 | 0.194 | 0.463 | 0.461 | 0.961 | 0.333 | 0.401 | 0.254 |
| Mandatory written emergency reasoning | 0.374 | 0.151 | 0.363 | 0.388 | 0.743 | 0.196 | 0.279 | 0.189 |
| Emergency integrity package | 0.374 | 0.189 | 0.452 | 0.433 | 0.944 | 0.279 | 0.386 | 0.212 |
| Three-judge panels with en banc correction | 0.374 | 0.158 | 0.393 | 0.390 | 0.722 | 0.216 | 0.324 | 0.192 |
| Peer recusal + reasoned emergency docket | 0.374 | 0.158 | 0.388 | 0.404 | 0.744 | 0.244 | 0.289 | 0.208 |
| Retention-election accountability court | 0.374 | 0.155 | 0.384 | 0.367 | 0.722 | 0.201 | 0.279 | 0.186 |
| Randomized merits panels with en banc correction | 0.374 | 0.158 | 0.391 | 0.400 | 0.738 | 0.185 | 0.286 | 0.202 |
| Expanded 15-seat court | 0.374 | 0.157 | 0.388 | 0.402 | 0.727 | 0.231 | 0.296 | 0.187 |
| Independent recusal enforcement with substitutes | 0.374 | 0.158 | 0.392 | 0.395 | 0.720 | 0.216 | 0.296 | 0.197 |
| Time-limited legislative override window | 0.374 | 0.158 | 0.396 | 0.378 | 0.750 | 0.178 | 0.288 | 0.194 |
| Judicial review with legislative supermajority override | 0.374 | 0.156 | 0.383 | 0.363 | 0.742 | 0.229 | 0.339 | 0.187 |
| Random panels with jurisdiction safeguards | 0.374 | 0.135 | 0.328 | 0.341 | 0.649 | 0.177 | 0.276 | 0.166 |
| Comparative 16-seat constitutional senates | 0.374 | 0.127 | 0.305 | 0.301 | 0.638 | 0.156 | 0.196 | 0.117 |
| Pre-enactment constitutional council | 0.374 | 0.155 | 0.382 | 0.363 | 0.743 | 0.205 | 0.268 | 0.185 |
| Constitutional council with concrete-review backstop | 0.374 | 0.145 | 0.365 | 0.320 | 0.694 | 0.167 | 0.214 | 0.151 |
| Judicial electorate selection court | 0.374 | 0.163 | 0.404 | 0.412 | 0.752 | 0.248 | 0.314 | 0.218 |
| Stylized current U.S.-like supreme court | 0.374 | 0.173 | 0.390 | 0.397 | 0.964 | 0.304 | 0.373 | 0.208 |
| Supreme court with cross-checking constitutional court | 0.374 | 0.093 | 0.231 | 0.256 | 0.402 | 0.144 | 0.190 | 0.128 |
| Dual supreme courts with disagreement filter | 0.374 | 0.158 | 0.383 | 0.403 | 0.762 | 0.209 | 0.311 | 0.190 |

## Stress Case Leaders

| Case | Best directional | Highest rights | Lowest emerg. irregularity | Lowest partisan align. |
| --- | --- | --- | --- | --- |
| Baseline | No emergency relief without merits review (0.610) | Automatic merits follow-up for emergency relief (0.646) | No emergency relief without merits review (0.011) | Judicial review with legislative supermajority override (0.015) |
| Partisan Appointment Pressure | No emergency relief without merits review (0.608) | No emergency relief without merits review (0.642) | No emergency relief without merits review (0.011) | Dual supreme courts with disagreement filter (0.017) |
| Rights-Risk Legislation | Constitutional remand before invalidation (0.549) | Automatic merits follow-up for emergency relief (0.604) | No emergency relief without merits review (0.018) | Dual supreme courts with disagreement filter (0.020) |
| Shadow-Docket Stress | 60 percent invalidation threshold (0.548) | Stylized current U.S.-like supreme court (0.664) | No emergency relief without merits review (0.037) | Time-limited legislative override window (0.022) |
| High Democratic Mandate | No emergency relief without merits review (0.629) | No emergency relief without merits review (0.645) | No emergency relief without merits review (0.008) | Dual supreme courts with disagreement filter (0.009) |
| Constitutional Conflict | 60 percent invalidation threshold (0.520) | Stylized current U.S.-like supreme court (0.641) | No emergency relief without merits review (0.039) | Jurisdiction stripping constrained by rights carveouts (0.033) |
| Imported Legislative Output | No emergency relief without merits review (0.615) | Emergency integrity package (0.648) | No emergency relief without merits review (0.010) | Time-limited legislative override window (0.013) |
