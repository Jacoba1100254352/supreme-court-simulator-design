# Constitutional Review Campaign v1

Deterministic simulation study for comparing supreme-court and constitutional-review designs.

## Run Configuration

- runs per case: 80
- cases per run: 64
- base seed: 20260501
- scenarios per case: 27
- experiment cases: 15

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
| Low Appointment Capture | 0.750 | neutral synthetic legislature | Appointment incentives are less partisan and the justice pool is less polarized. |
| Extreme Appointment Capture | 1.000 | neutral synthetic legislature | Appointment incentives are highly partisan and vacancies become ideological leverage points. |
| Low Emergency Pressure | 0.750 | neutral synthetic legislature | Few cases arrive through urgent stay requests or executive emergency disputes. |
| Extreme Emergency Pressure | 1.000 | extreme-emergency synthetic legislature | Emergency applications, executive-power disputes, and time-sensitive election conflicts are common. |
| Low Rights Risk | 0.750 | low-rights-risk synthetic legislature | Legislative output is legally careful, low-volatility, and rarely burdens protected interests. |
| Extreme Rights Risk | 1.000 | extreme-rights-risk synthetic legislature | Legislative output often creates concentrated rights burdens under contested public mandates. |
| Weak-Mandate Legislation | 1.000 | weak-mandate synthetic legislature | Many reviewed laws have low public legitimacy and high override pressure after invalidation. |
| Strong-Mandate Legislation | 0.750 | strong-mandate synthetic legislature | Popular legislation creates the hardest democratic-responsiveness pressure for review. |

## Headline Findings

- Top directional-score cluster within 0.010 of the maximum: 60 percent invalidation threshold (0.581); No emergency relief without merits review (0.579); Constitutional remand before invalidation (0.578); 18-year staggered terms + regular appointments (0.578); Jurisdiction stripping constrained by rights carveouts (0.576); Public-interest litigation filter (0.576); Nonpartisan commission appointments (0.575); Constitutional remand with override window (0.575); Automatic merits follow-up for emergency relief (0.575); Mandatory written emergency reasoning (0.574); Three-judge panels with en banc correction (0.574); Peer recusal + reasoned emergency docket (0.574); Emergency integrity package (0.574); Retention-election accountability court (0.573); Randomized merits panels with en banc correction (0.572); Independent recusal enforcement with substitutes (0.572); Expanded 15-seat court (0.572); Time-limited legislative override window (0.572); Judicial review with legislative supermajority override (0.571); Comparative 16-seat constitutional senates (0.571); Random panels with jurisdiction safeguards (0.571). These close differences are not interpreted as rankings.
- Highest single directional score for table ordering only: 60 percent invalidation threshold at 0.581.
- Highest rights protection: Emergency integrity package at 0.635.
- Lowest emergency-process irregularity: No emergency relief without merits review at 0.019.
- Lowest emergency legitimacy risk: No emergency relief without merits review at 0.190.
- Lowest partisan alignment: Time-limited legislative override window at 0.018.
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
| 60 percent invalidation threshold | 0.581 | 0.524 | 0.197 | 0.574 | 0.299 | 0.572 | 0.616 | 0.133 | 0.694 | 0.551 | 0.126 | 0.105 | 0.482 | 0.088 | 0.224 | 0.243 | 0.183 |
| No emergency relief without merits review | 0.579 | 0.527 | 0.198 | 0.574 | 0.295 | 0.579 | 0.635 | 0.192 | 0.644 | 0.557 | 0.140 | 0.043 | 0.576 | 0.019 | 0.190 | 0.243 | 0.226 |
| Constitutional remand before invalidation | 0.578 | 0.536 | 0.205 | 0.574 | 0.263 | 0.592 | 0.622 | 0.141 | 0.716 | 0.567 | 0.131 | 0.080 | 0.548 | 0.098 | 0.213 | 0.237 | 0.297 |
| 18-year staggered terms + regular appointments | 0.578 | 0.522 | 0.193 | 0.574 | 0.298 | 0.574 | 0.624 | 0.159 | 0.658 | 0.550 | 0.135 | 0.080 | 0.497 | 0.097 | 0.210 | 0.250 | 0.187 |
| Jurisdiction stripping constrained by rights carveouts | 0.576 | 0.527 | 0.198 | 0.574 | 0.298 | 0.604 | 0.626 | 0.159 | 0.659 | 0.551 | 0.145 | 0.081 | 0.523 | 0.098 | 0.212 | 0.247 | 0.209 |
| Public-interest litigation filter | 0.576 | 0.532 | 0.204 | 0.574 | 0.298 | 0.574 | 0.630 | 0.166 | 0.668 | 0.551 | 0.133 | 0.079 | 0.517 | 0.097 | 0.212 | 0.237 | 0.233 |
| Nonpartisan commission appointments | 0.575 | 0.530 | 0.202 | 0.574 | 0.298 | 0.574 | 0.626 | 0.160 | 0.660 | 0.550 | 0.135 | 0.081 | 0.513 | 0.099 | 0.212 | 0.243 | 0.210 |
| Constitutional remand with override window | 0.575 | 0.533 | 0.200 | 0.574 | 0.263 | 0.592 | 0.619 | 0.133 | 0.726 | 0.568 | 0.126 | 0.100 | 0.547 | 0.068 | 0.223 | 0.232 | 0.325 |
| Automatic merits follow-up for emergency relief | 0.575 | 0.525 | 0.199 | 0.574 | 0.294 | 0.579 | 0.634 | 0.197 | 0.627 | 0.557 | 0.130 | 0.047 | 0.549 | 0.026 | 0.194 | 0.242 | 0.240 |
| Mandatory written emergency reasoning | 0.574 | 0.524 | 0.198 | 0.574 | 0.298 | 0.574 | 0.622 | 0.151 | 0.672 | 0.551 | 0.131 | 0.100 | 0.498 | 0.068 | 0.221 | 0.245 | 0.223 |
| Three-judge panels with en banc correction | 0.574 | 0.530 | 0.200 | 0.574 | 0.298 | 0.574 | 0.626 | 0.160 | 0.664 | 0.551 | 0.133 | 0.081 | 0.552 | 0.098 | 0.211 | 0.241 | 0.225 |
| Peer recusal + reasoned emergency docket | 0.574 | 0.526 | 0.200 | 0.574 | 0.298 | 0.574 | 0.625 | 0.159 | 0.658 | 0.550 | 0.134 | 0.080 | 0.504 | 0.098 | 0.211 | 0.250 | 0.216 |
| Emergency integrity package | 0.574 | 0.529 | 0.200 | 0.574 | 0.294 | 0.579 | 0.635 | 0.193 | 0.637 | 0.558 | 0.130 | 0.047 | 0.578 | 0.026 | 0.196 | 0.234 | 0.262 |
| Retention-election accountability court | 0.573 | 0.531 | 0.204 | 0.574 | 0.298 | 0.575 | 0.617 | 0.156 | 0.663 | 0.550 | 0.138 | 0.080 | 0.516 | 0.098 | 0.213 | 0.245 | 0.210 |
| Randomized merits panels with en banc correction | 0.572 | 0.528 | 0.196 | 0.574 | 0.298 | 0.574 | 0.625 | 0.158 | 0.666 | 0.551 | 0.134 | 0.081 | 0.552 | 0.098 | 0.211 | 0.240 | 0.232 |
| Independent recusal enforcement with substitutes | 0.572 | 0.528 | 0.200 | 0.574 | 0.298 | 0.574 | 0.625 | 0.159 | 0.659 | 0.550 | 0.135 | 0.081 | 0.526 | 0.098 | 0.212 | 0.243 | 0.230 |
| Expanded 15-seat court | 0.572 | 0.523 | 0.196 | 0.574 | 0.298 | 0.574 | 0.625 | 0.159 | 0.649 | 0.551 | 0.132 | 0.081 | 0.508 | 0.098 | 0.215 | 0.250 | 0.222 |
| Time-limited legislative override window | 0.572 | 0.526 | 0.195 | 0.574 | 0.299 | 0.575 | 0.626 | 0.159 | 0.659 | 0.548 | 0.142 | 0.080 | 0.516 | 0.098 | 0.211 | 0.252 | 0.216 |
| Judicial review with legislative supermajority override | 0.571 | 0.528 | 0.198 | 0.574 | 0.299 | 0.574 | 0.626 | 0.159 | 0.658 | 0.548 | 0.144 | 0.081 | 0.517 | 0.098 | 0.212 | 0.253 | 0.216 |
| Comparative 16-seat constitutional senates | 0.571 | 0.523 | 0.196 | 0.574 | 0.299 | 0.572 | 0.615 | 0.128 | 0.703 | 0.552 | 0.126 | 0.105 | 0.542 | 0.088 | 0.224 | 0.237 | 0.253 |
| Random panels with jurisdiction safeguards | 0.571 | 0.528 | 0.196 | 0.574 | 0.298 | 0.602 | 0.617 | 0.138 | 0.688 | 0.550 | 0.137 | 0.106 | 0.555 | 0.089 | 0.224 | 0.238 | 0.255 |
| Pre-enactment constitutional council | 0.568 | 0.530 | 0.201 | 0.574 | 0.296 | 0.617 | 0.627 | 0.156 | 0.669 | 0.555 | 0.138 | 0.080 | 0.574 | 0.098 | 0.211 | 0.250 | 0.287 |
| Constitutional council with concrete-review backstop | 0.568 | 0.528 | 0.198 | 0.574 | 0.296 | 0.617 | 0.625 | 0.148 | 0.679 | 0.557 | 0.139 | 0.079 | 0.579 | 0.097 | 0.211 | 0.248 | 0.300 |
| Judicial electorate selection court | 0.567 | 0.533 | 0.203 | 0.574 | 0.298 | 0.574 | 0.628 | 0.164 | 0.660 | 0.550 | 0.135 | 0.081 | 0.534 | 0.099 | 0.215 | 0.238 | 0.271 |
| Stylized current U.S.-like supreme court | 0.564 | 0.526 | 0.200 | 0.574 | 0.307 | 0.565 | 0.634 | 0.175 | 0.623 | 0.529 | 0.158 | 0.166 | 0.358 | 0.284 | 0.295 | 0.274 | 0.149 |
| Supreme court with cross-checking constitutional court | 0.562 | 0.528 | 0.200 | 0.574 | 0.278 | 0.592 | 0.601 | 0.095 | 0.707 | 0.557 | 0.129 | 0.105 | 0.513 | 0.089 | 0.225 | 0.234 | 0.290 |
| Dual supreme courts with disagreement filter | 0.546 | 0.528 | 0.199 | 0.574 | 0.300 | 0.572 | 0.624 | 0.160 | 0.618 | 0.543 | 0.137 | 0.107 | 0.517 | 0.089 | 0.227 | 0.245 | 0.325 |

## Domain-Specific Rights Claimant Success

| Scenario | Claimant case share | Aggregate | Rights | Structural | Election | Executive | Administrative | Economic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 60 percent invalidation threshold | 0.380 | 0.133 | 0.311 | 0.363 | 0.645 | 0.172 | 0.237 | 0.154 |
| No emergency relief without merits review | 0.380 | 0.192 | 0.444 | 0.438 | 0.933 | 0.280 | 0.397 | 0.212 |
| Constitutional remand before invalidation | 0.380 | 0.141 | 0.343 | 0.338 | 0.641 | 0.167 | 0.262 | 0.154 |
| 18-year staggered terms + regular appointments | 0.380 | 0.159 | 0.385 | 0.396 | 0.726 | 0.202 | 0.290 | 0.195 |
| Jurisdiction stripping constrained by rights carveouts | 0.380 | 0.159 | 0.385 | 0.385 | 0.745 | 0.232 | 0.297 | 0.187 |
| Public-interest litigation filter | 0.380 | 0.166 | 0.411 | 0.396 | 0.742 | 0.227 | 0.299 | 0.185 |
| Nonpartisan commission appointments | 0.380 | 0.160 | 0.388 | 0.396 | 0.733 | 0.237 | 0.302 | 0.193 |
| Constitutional remand with override window | 0.380 | 0.133 | 0.321 | 0.324 | 0.631 | 0.162 | 0.242 | 0.147 |
| Automatic merits follow-up for emergency relief | 0.380 | 0.197 | 0.455 | 0.460 | 0.953 | 0.343 | 0.403 | 0.243 |
| Mandatory written emergency reasoning | 0.380 | 0.151 | 0.355 | 0.387 | 0.743 | 0.205 | 0.254 | 0.179 |
| Three-judge panels with en banc correction | 0.380 | 0.160 | 0.390 | 0.391 | 0.722 | 0.198 | 0.315 | 0.182 |
| Peer recusal + reasoned emergency docket | 0.380 | 0.159 | 0.381 | 0.390 | 0.743 | 0.242 | 0.293 | 0.196 |
| Emergency integrity package | 0.380 | 0.193 | 0.451 | 0.434 | 0.931 | 0.292 | 0.377 | 0.215 |
| Retention-election accountability court | 0.380 | 0.156 | 0.378 | 0.365 | 0.716 | 0.212 | 0.281 | 0.178 |
| Randomized merits panels with en banc correction | 0.380 | 0.158 | 0.381 | 0.388 | 0.732 | 0.197 | 0.303 | 0.198 |
| Independent recusal enforcement with substitutes | 0.380 | 0.159 | 0.383 | 0.388 | 0.725 | 0.217 | 0.307 | 0.193 |
| Expanded 15-seat court | 0.380 | 0.159 | 0.386 | 0.395 | 0.733 | 0.218 | 0.303 | 0.180 |
| Time-limited legislative override window | 0.380 | 0.159 | 0.387 | 0.373 | 0.738 | 0.175 | 0.296 | 0.187 |
| Judicial review with legislative supermajority override | 0.380 | 0.159 | 0.382 | 0.376 | 0.739 | 0.223 | 0.309 | 0.187 |
| Comparative 16-seat constitutional senates | 0.380 | 0.128 | 0.301 | 0.304 | 0.629 | 0.147 | 0.197 | 0.121 |
| Random panels with jurisdiction safeguards | 0.380 | 0.138 | 0.327 | 0.358 | 0.660 | 0.167 | 0.273 | 0.166 |
| Pre-enactment constitutional council | 0.380 | 0.156 | 0.377 | 0.364 | 0.725 | 0.193 | 0.275 | 0.176 |
| Constitutional council with concrete-review backstop | 0.380 | 0.148 | 0.359 | 0.327 | 0.689 | 0.161 | 0.231 | 0.154 |
| Judicial electorate selection court | 0.380 | 0.164 | 0.399 | 0.401 | 0.745 | 0.221 | 0.299 | 0.201 |
| Stylized current U.S.-like supreme court | 0.380 | 0.175 | 0.387 | 0.400 | 0.951 | 0.318 | 0.359 | 0.200 |
| Supreme court with cross-checking constitutional court | 0.380 | 0.095 | 0.231 | 0.254 | 0.422 | 0.133 | 0.173 | 0.130 |
| Dual supreme courts with disagreement filter | 0.380 | 0.160 | 0.377 | 0.400 | 0.773 | 0.215 | 0.327 | 0.187 |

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
| Low Appointment Capture | No emergency relief without merits review (0.612) | Automatic merits follow-up for emergency relief (0.647) | No emergency relief without merits review (0.011) | Time-limited legislative override window (0.010) |
| Extreme Appointment Capture | No emergency relief without merits review (0.609) | Automatic merits follow-up for emergency relief (0.646) | No emergency relief without merits review (0.011) | Time-limited legislative override window (0.020) |
| Low Emergency Pressure | 60 percent invalidation threshold (0.616) | Public-interest litigation filter (0.643) | No emergency relief without merits review (0.008) | Dual supreme courts with disagreement filter (0.013) |
| Extreme Emergency Pressure | 60 percent invalidation threshold (0.521) | Stylized current U.S.-like supreme court (0.665) | No emergency relief without merits review (0.047) | Judicial review with legislative supermajority override (0.029) |
| Low Rights Risk | Jurisdiction stripping constrained by rights carveouts (0.637) | Three-judge panels with en banc correction (0.646) | No emergency relief without merits review (0.006) | Time-limited legislative override window (0.008) |
| Extreme Rights Risk | 60 percent invalidation threshold (0.522) | Automatic merits follow-up for emergency relief (0.599) | No emergency relief without merits review (0.027) | Judicial review with legislative supermajority override (0.026) |
| Weak-Mandate Legislation | 60 percent invalidation threshold (0.543) | Stylized current U.S.-like supreme court (0.622) | No emergency relief without merits review (0.020) | Jurisdiction stripping constrained by rights carveouts (0.017) |
| Strong-Mandate Legislation | No emergency relief without merits review (0.636) | Emergency integrity package (0.643) | No emergency relief without merits review (0.007) | Dual supreme courts with disagreement filter (0.009) |
