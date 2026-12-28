# Constitutional Review Campaign v2

Deterministic simulation study for comparing supreme-court and constitutional-review designs.

## Run Configuration

- runs per case: 80
- cases per run: 64
- base seed: 20260501
- scenarios per case: 27
- experiment cases: 20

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
| Appointment Timing Manipulation | 1.000 | adversarial/imported blend | Political actors time vacancies under high capture and public pressure. |
| Emergency Application Flood | 1.000 | emergency-flood synthetic legislature | Executives and litigants route controversial policies through urgent stay requests. |
| Override Evasion Loop | 1.000 | override-evasion synthetic legislature | Legislatures repeatedly revise invalidated laws to test rights carveouts and override thresholds. |
| Recusal Pressure Campaign | 0.850 | recusal-pressure synthetic legislature | High-salience litigants try to force or avoid recusals around ideologically charged cases. |
| Court Expansion Retaliation | 0.850 | expansion-retaliation synthetic legislature | A polarized political system reacts to judicial conflict with expansion threats and capture pressure. |

## Headline Findings

- Top directional-score cluster within 0.010 of the maximum: 60 percent invalidation threshold (0.569); Constitutional remand before invalidation (0.566); No emergency relief without merits review (0.565); 18-year staggered terms + regular appointments (0.565); Constitutional remand with override window (0.564); Public-interest litigation filter (0.563); Jurisdiction stripping constrained by rights carveouts (0.563); Nonpartisan commission appointments (0.562); Mandatory written emergency reasoning (0.561); Automatic merits follow-up for emergency relief (0.561); Three-judge panels with en banc correction (0.561); Retention-election accountability court (0.560); Peer recusal + reasoned emergency docket (0.560); Emergency integrity package (0.560); Randomized merits panels with en banc correction (0.559); Comparative 16-seat constitutional senates (0.559). These close differences are not interpreted as rankings.
- Highest single directional score for table ordering only: 60 percent invalidation threshold at 0.569.
- Highest rights protection: Stylized current U.S.-like supreme court at 0.634.
- Lowest emergency-process irregularity: No emergency relief without merits review at 0.023.
- Lowest emergency legitimacy risk: No emergency relief without merits review at 0.205.
- Lowest partisan alignment: Jurisdiction stripping constrained by rights carveouts at 0.022.
- Highest modeled process-legitimacy index: Emergency integrity package at 0.580.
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
| 60 percent invalidation threshold | 0.569 | 0.535 | 0.200 | 0.589 | 0.323 | 0.559 | 0.612 | 0.139 | 0.678 | 0.535 | 0.147 | 0.120 | 0.475 | 0.099 | 0.243 | 0.259 | 0.188 |
| Constitutional remand before invalidation | 0.566 | 0.547 | 0.209 | 0.589 | 0.286 | 0.580 | 0.620 | 0.149 | 0.700 | 0.552 | 0.153 | 0.093 | 0.545 | 0.109 | 0.230 | 0.254 | 0.305 |
| No emergency relief without merits review | 0.565 | 0.539 | 0.202 | 0.589 | 0.319 | 0.567 | 0.633 | 0.208 | 0.609 | 0.540 | 0.164 | 0.050 | 0.578 | 0.023 | 0.205 | 0.261 | 0.232 |
| 18-year staggered terms + regular appointments | 0.565 | 0.533 | 0.197 | 0.589 | 0.322 | 0.561 | 0.621 | 0.167 | 0.634 | 0.534 | 0.156 | 0.093 | 0.491 | 0.108 | 0.228 | 0.266 | 0.192 |
| Constitutional remand with override window | 0.564 | 0.544 | 0.203 | 0.589 | 0.286 | 0.580 | 0.616 | 0.140 | 0.713 | 0.552 | 0.148 | 0.116 | 0.543 | 0.077 | 0.241 | 0.249 | 0.334 |
| Public-interest litigation filter | 0.563 | 0.542 | 0.206 | 0.589 | 0.322 | 0.562 | 0.628 | 0.175 | 0.645 | 0.535 | 0.156 | 0.092 | 0.513 | 0.108 | 0.229 | 0.254 | 0.239 |
| Jurisdiction stripping constrained by rights carveouts | 0.563 | 0.539 | 0.203 | 0.589 | 0.322 | 0.591 | 0.623 | 0.169 | 0.634 | 0.534 | 0.169 | 0.094 | 0.519 | 0.109 | 0.229 | 0.265 | 0.215 |
| Nonpartisan commission appointments | 0.562 | 0.541 | 0.206 | 0.589 | 0.322 | 0.562 | 0.623 | 0.169 | 0.634 | 0.533 | 0.157 | 0.094 | 0.509 | 0.109 | 0.230 | 0.260 | 0.216 |
| Mandatory written emergency reasoning | 0.561 | 0.535 | 0.200 | 0.589 | 0.322 | 0.561 | 0.618 | 0.158 | 0.651 | 0.535 | 0.153 | 0.116 | 0.491 | 0.077 | 0.239 | 0.261 | 0.229 |
| Automatic merits follow-up for emergency relief | 0.561 | 0.537 | 0.203 | 0.589 | 0.318 | 0.567 | 0.633 | 0.213 | 0.592 | 0.541 | 0.153 | 0.057 | 0.549 | 0.031 | 0.211 | 0.259 | 0.247 |
| Three-judge panels with en banc correction | 0.561 | 0.541 | 0.204 | 0.589 | 0.322 | 0.562 | 0.624 | 0.169 | 0.640 | 0.534 | 0.154 | 0.094 | 0.546 | 0.109 | 0.229 | 0.257 | 0.231 |
| Retention-election accountability court | 0.560 | 0.542 | 0.207 | 0.589 | 0.322 | 0.563 | 0.614 | 0.166 | 0.638 | 0.533 | 0.161 | 0.093 | 0.511 | 0.108 | 0.230 | 0.261 | 0.216 |
| Peer recusal + reasoned emergency docket | 0.560 | 0.537 | 0.203 | 0.589 | 0.322 | 0.561 | 0.622 | 0.168 | 0.633 | 0.534 | 0.156 | 0.093 | 0.499 | 0.108 | 0.229 | 0.267 | 0.221 |
| Emergency integrity package | 0.560 | 0.540 | 0.204 | 0.589 | 0.317 | 0.567 | 0.634 | 0.209 | 0.602 | 0.542 | 0.152 | 0.057 | 0.580 | 0.031 | 0.212 | 0.251 | 0.268 |
| Randomized merits panels with en banc correction | 0.559 | 0.540 | 0.202 | 0.589 | 0.322 | 0.561 | 0.623 | 0.167 | 0.641 | 0.534 | 0.156 | 0.095 | 0.547 | 0.109 | 0.229 | 0.257 | 0.238 |
| Comparative 16-seat constitutional senates | 0.559 | 0.535 | 0.202 | 0.589 | 0.323 | 0.559 | 0.613 | 0.135 | 0.687 | 0.536 | 0.146 | 0.121 | 0.537 | 0.099 | 0.244 | 0.253 | 0.260 |
| Expanded 15-seat court | 0.559 | 0.535 | 0.201 | 0.589 | 0.322 | 0.561 | 0.622 | 0.168 | 0.626 | 0.535 | 0.153 | 0.094 | 0.504 | 0.109 | 0.233 | 0.266 | 0.228 |
| Independent recusal enforcement with substitutes | 0.559 | 0.539 | 0.204 | 0.589 | 0.322 | 0.561 | 0.622 | 0.168 | 0.634 | 0.534 | 0.157 | 0.094 | 0.523 | 0.109 | 0.230 | 0.260 | 0.236 |
| Time-limited legislative override window | 0.558 | 0.538 | 0.201 | 0.589 | 0.323 | 0.563 | 0.623 | 0.169 | 0.634 | 0.531 | 0.166 | 0.093 | 0.512 | 0.109 | 0.229 | 0.269 | 0.222 |
| Random panels with jurisdiction safeguards | 0.558 | 0.540 | 0.203 | 0.589 | 0.323 | 0.589 | 0.614 | 0.145 | 0.670 | 0.534 | 0.160 | 0.122 | 0.550 | 0.099 | 0.243 | 0.255 | 0.261 |
| Judicial review with legislative supermajority override | 0.558 | 0.539 | 0.204 | 0.589 | 0.323 | 0.562 | 0.624 | 0.168 | 0.634 | 0.531 | 0.167 | 0.094 | 0.512 | 0.109 | 0.230 | 0.271 | 0.222 |
| Constitutional council with concrete-review backstop | 0.555 | 0.539 | 0.203 | 0.589 | 0.320 | 0.606 | 0.624 | 0.158 | 0.660 | 0.541 | 0.161 | 0.092 | 0.578 | 0.108 | 0.228 | 0.265 | 0.309 |
| Pre-enactment constitutional council | 0.555 | 0.541 | 0.205 | 0.589 | 0.320 | 0.606 | 0.624 | 0.165 | 0.646 | 0.539 | 0.162 | 0.092 | 0.572 | 0.108 | 0.229 | 0.267 | 0.295 |
| Judicial electorate selection court | 0.554 | 0.543 | 0.206 | 0.589 | 0.322 | 0.562 | 0.625 | 0.172 | 0.636 | 0.534 | 0.157 | 0.094 | 0.530 | 0.109 | 0.232 | 0.254 | 0.278 |
| Stylized current U.S.-like supreme court | 0.552 | 0.538 | 0.204 | 0.589 | 0.332 | 0.552 | 0.634 | 0.191 | 0.598 | 0.513 | 0.183 | 0.187 | 0.345 | 0.308 | 0.316 | 0.291 | 0.153 |
| Supreme court with cross-checking constitutional court | 0.551 | 0.539 | 0.203 | 0.589 | 0.302 | 0.579 | 0.597 | 0.098 | 0.695 | 0.541 | 0.148 | 0.120 | 0.508 | 0.100 | 0.244 | 0.249 | 0.297 |
| Dual supreme courts with disagreement filter | 0.532 | 0.539 | 0.202 | 0.589 | 0.324 | 0.559 | 0.621 | 0.169 | 0.589 | 0.525 | 0.160 | 0.123 | 0.512 | 0.100 | 0.245 | 0.262 | 0.332 |

## Domain-Specific Rights Claimant Success

| Scenario | Claimant case share | Aggregate | Rights | Structural | Election | Executive | Administrative | Economic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 60 percent invalidation threshold | 0.397 | 0.139 | 0.312 | 0.367 | 0.642 | 0.175 | 0.263 | 0.161 |
| Constitutional remand before invalidation | 0.397 | 0.149 | 0.351 | 0.347 | 0.650 | 0.180 | 0.291 | 0.165 |
| No emergency relief without merits review | 0.397 | 0.208 | 0.467 | 0.461 | 0.946 | 0.324 | 0.441 | 0.235 |
| 18-year staggered terms + regular appointments | 0.397 | 0.167 | 0.388 | 0.403 | 0.730 | 0.218 | 0.323 | 0.206 |
| Constitutional remand with override window | 0.397 | 0.140 | 0.324 | 0.335 | 0.635 | 0.169 | 0.269 | 0.159 |
| Public-interest litigation filter | 0.397 | 0.175 | 0.416 | 0.412 | 0.745 | 0.233 | 0.333 | 0.197 |
| Jurisdiction stripping constrained by rights carveouts | 0.397 | 0.169 | 0.391 | 0.396 | 0.748 | 0.254 | 0.326 | 0.205 |
| Nonpartisan commission appointments | 0.397 | 0.169 | 0.394 | 0.402 | 0.740 | 0.249 | 0.334 | 0.203 |
| Mandatory written emergency reasoning | 0.397 | 0.158 | 0.355 | 0.401 | 0.736 | 0.219 | 0.287 | 0.190 |
| Automatic merits follow-up for emergency relief | 0.397 | 0.213 | 0.476 | 0.486 | 0.962 | 0.374 | 0.450 | 0.262 |
| Three-judge panels with en banc correction | 0.397 | 0.169 | 0.395 | 0.403 | 0.726 | 0.212 | 0.341 | 0.199 |
| Retention-election accountability court | 0.397 | 0.166 | 0.387 | 0.375 | 0.730 | 0.227 | 0.314 | 0.196 |
| Peer recusal + reasoned emergency docket | 0.397 | 0.168 | 0.388 | 0.404 | 0.743 | 0.252 | 0.326 | 0.201 |
| Emergency integrity package | 0.397 | 0.209 | 0.471 | 0.456 | 0.944 | 0.320 | 0.429 | 0.237 |
| Randomized merits panels with en banc correction | 0.397 | 0.167 | 0.387 | 0.399 | 0.736 | 0.212 | 0.336 | 0.209 |
| Comparative 16-seat constitutional senates | 0.397 | 0.135 | 0.305 | 0.320 | 0.630 | 0.154 | 0.224 | 0.140 |
| Expanded 15-seat court | 0.397 | 0.168 | 0.391 | 0.405 | 0.740 | 0.228 | 0.332 | 0.199 |
| Independent recusal enforcement with substitutes | 0.397 | 0.168 | 0.392 | 0.398 | 0.731 | 0.231 | 0.338 | 0.202 |
| Time-limited legislative override window | 0.397 | 0.169 | 0.394 | 0.393 | 0.743 | 0.202 | 0.317 | 0.200 |
| Random panels with jurisdiction safeguards | 0.397 | 0.145 | 0.328 | 0.369 | 0.657 | 0.177 | 0.290 | 0.176 |
| Judicial review with legislative supermajority override | 0.397 | 0.168 | 0.391 | 0.384 | 0.742 | 0.232 | 0.337 | 0.205 |
| Constitutional council with concrete-review backstop | 0.397 | 0.158 | 0.371 | 0.342 | 0.701 | 0.175 | 0.271 | 0.169 |
| Pre-enactment constitutional council | 0.397 | 0.165 | 0.385 | 0.380 | 0.731 | 0.202 | 0.311 | 0.187 |
| Judicial electorate selection court | 0.397 | 0.172 | 0.402 | 0.411 | 0.746 | 0.237 | 0.329 | 0.217 |
| Stylized current U.S.-like supreme court | 0.397 | 0.191 | 0.411 | 0.424 | 0.960 | 0.347 | 0.400 | 0.217 |
| Supreme court with cross-checking constitutional court | 0.397 | 0.098 | 0.230 | 0.256 | 0.418 | 0.139 | 0.191 | 0.127 |
| Dual supreme courts with disagreement filter | 0.397 | 0.169 | 0.383 | 0.411 | 0.767 | 0.238 | 0.356 | 0.203 |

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
| Appointment Timing Manipulation | No emergency relief without merits review (0.613) | No emergency relief without merits review (0.649) | No emergency relief without merits review (0.010) | Jurisdiction stripping constrained by rights carveouts (0.020) |
| Emergency Application Flood | 60 percent invalidation threshold (0.497) | Stylized current U.S.-like supreme court (0.665) | No emergency relief without merits review (0.059) | Jurisdiction stripping constrained by rights carveouts (0.038) |
| Override Evasion Loop | 60 percent invalidation threshold (0.524) | Emergency integrity package (0.614) | No emergency relief without merits review (0.031) | Judicial review with legislative supermajority override (0.028) |
| Recusal Pressure Campaign | 60 percent invalidation threshold (0.525) | Stylized current U.S.-like supreme court (0.634) | No emergency relief without merits review (0.037) | Time-limited legislative override window (0.041) |
| Court Expansion Retaliation | Constitutional remand before invalidation (0.507) | Stylized current U.S.-like supreme court (0.627) | No emergency relief without merits review (0.040) | Time-limited legislative override window (0.044) |
