# Parameter Sweep Priors v4

Scenario bands from named uncertainty priors, not only random seeds. Prior weights are descriptive modeling weights used to document relative plausibility; the percentile bands below still summarize one observation per prior profile.

## Run Configuration

- runs per sweep world: 40
- cases per run: 48
- base seed: 20260501
- named priors: 14
- legislative input: simulation-campaign-v21-paper.csv

## Named Prior Profiles

| Key | Name | Weight | Legislative source | Rationale |
| --- | --- | ---: | --- | --- |
| `baseline` | Baseline institutional prior | 1.000 | neutral synthetic legislature | Central case for ordinary constitutional review. |
| `low-polarization` | Low-polarization prior | 0.600 | neutral synthetic legislature | Political branches and candidate pool are less polarized. |
| `high-polarization` | High-polarization prior | 0.850 | neutral synthetic legislature | Polarization and appointment capture both rise. |
| `low-appointment-capture` | Low appointment-capture prior | 0.550 | neutral synthetic legislature | Appointment incentives are less partisan. |
| `high-appointment-capture` | High appointment-capture prior | 0.800 | neutral synthetic legislature | Vacancies become unusually strategic. |
| `low-public-pressure` | Low public-pressure prior | 0.450 | neutral synthetic legislature | Cases receive less public attention. |
| `high-public-pressure` | High public-pressure prior | 0.700 | neutral synthetic legislature | Public attention and accountability pressures rise. |
| `low-emergency-share` | Low emergency-share prior | 0.500 | neutral synthetic legislature | Few cases arrive as urgent applications. |
| `high-emergency-share` | High emergency-share prior | 0.850 | parameter emergency profile | Emergency routing becomes institutionally important. |
| `low-rights-risk` | Low rights-risk prior | 0.450 | parameter low-rights profile | Legislative outputs rarely burden protected interests. |
| `high-rights-risk` | High rights-risk prior | 0.850 | parameter high-rights profile | Rights burdens and legal defects are common. |
| `weak-mandate` | Weak democratic-mandate prior | 0.750 | parameter weak-mandate profile | Reviewed laws have low public legitimacy. |
| `high-conflict` | High constitutional-conflict prior | 0.900 | parameter conflict profile | Interbranch conflict and defiance risk rise together. |
| `imported-legislative-family` | Imported legislative-family prior | 0.700 | parameter/imported blend | A congressional simulator output is blended into the docket assumptions. |

## Scenario Bands

| Scenario | Directional 5/50/95 | Legal 5/50/95 | Rights 5/50/95 | Shadow 5/50/95 | Conflict 5/50/95 | Strategic 5/50/95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No emergency relief without merits review | 0.511 / 0.609 / 0.625 | 0.460 / 0.659 / 0.693 | 0.615 / 0.645 / 0.651 | 0.008 / 0.011 / 0.044 | 0.343 / 0.380 / 0.607 | 0.177 / 0.201 / 0.339 |
| 18-year staggered terms + regular appointments | 0.514 / 0.606 / 0.622 | 0.493 / 0.660 / 0.691 | 0.597 / 0.638 / 0.645 | 0.059 / 0.080 / 0.161 | 0.338 / 0.381 / 0.595 | 0.188 / 0.215 / 0.336 |
| Automatic merits follow-up for emergency relief | 0.506 / 0.605 / 0.622 | 0.454 / 0.655 / 0.691 | 0.612 / 0.643 / 0.649 | 0.012 / 0.018 / 0.053 | 0.338 / 0.378 / 0.593 | 0.181 / 0.206 / 0.331 |
| 60 percent invalidation threshold | 0.515 / 0.605 / 0.621 | 0.522 / 0.667 / 0.694 | 0.585 / 0.631 / 0.640 | 0.050 / 0.070 / 0.155 | 0.343 / 0.383 / 0.597 | 0.184 / 0.208 / 0.330 |
| Emergency integrity package | 0.505 / 0.604 / 0.621 | 0.460 / 0.661 / 0.695 | 0.616 / 0.643 / 0.653 | 0.013 / 0.018 / 0.054 | 0.340 / 0.377 / 0.594 | 0.173 / 0.198 / 0.323 |
| Jurisdiction stripping constrained by rights carveouts | 0.510 / 0.604 / 0.622 | 0.481 / 0.659 / 0.688 | 0.601 / 0.638 / 0.644 | 0.056 / 0.076 / 0.167 | 0.346 / 0.390 / 0.615 | 0.174 / 0.207 / 0.342 |
| Public-interest litigation filter | 0.513 / 0.603 / 0.617 | 0.494 / 0.663 / 0.692 | 0.603 / 0.644 / 0.647 | 0.060 / 0.080 / 0.163 | 0.344 / 0.383 / 0.593 | 0.173 / 0.200 / 0.325 |
| Mandatory written emergency reasoning | 0.509 / 0.602 / 0.618 | 0.503 / 0.664 / 0.692 | 0.592 / 0.635 / 0.646 | 0.033 / 0.049 / 0.123 | 0.339 / 0.384 / 0.594 | 0.180 / 0.210 / 0.330 |
| Nonpartisan commission appointments | 0.509 / 0.602 / 0.619 | 0.487 / 0.659 / 0.691 | 0.599 / 0.640 / 0.647 | 0.060 / 0.078 / 0.165 | 0.345 / 0.386 / 0.599 | 0.178 / 0.207 / 0.333 |
| Peer recusal + reasoned emergency docket | 0.506 / 0.601 / 0.617 | 0.491 / 0.664 / 0.692 | 0.597 / 0.635 / 0.644 | 0.060 / 0.079 / 0.168 | 0.344 / 0.384 / 0.603 | 0.186 / 0.216 / 0.341 |
| Three-judge panels with en banc correction | 0.506 / 0.601 / 0.617 | 0.494 / 0.662 / 0.690 | 0.597 / 0.637 / 0.646 | 0.058 / 0.081 / 0.167 | 0.345 / 0.383 / 0.600 | 0.176 / 0.204 / 0.329 |
| Constitutional remand before invalidation | 0.513 / 0.601 / 0.617 | 0.539 / 0.681 / 0.707 | 0.597 / 0.634 / 0.643 | 0.058 / 0.079 / 0.169 | 0.338 / 0.381 / 0.600 | 0.173 / 0.200 / 0.326 |
| Retention-election accountability court | 0.507 / 0.600 / 0.618 | 0.496 / 0.662 / 0.691 | 0.579 / 0.633 / 0.639 | 0.057 / 0.080 / 0.161 | 0.351 / 0.393 / 0.612 | 0.180 / 0.208 / 0.333 |
| Time-limited legislative override window | 0.505 / 0.600 / 0.616 | 0.482 / 0.657 / 0.687 | 0.601 / 0.638 / 0.645 | 0.058 / 0.080 / 0.164 | 0.353 / 0.395 / 0.623 | 0.184 / 0.211 / 0.343 |
| Constitutional remand with override window | 0.510 / 0.599 / 0.614 | 0.548 / 0.686 / 0.705 | 0.590 / 0.634 / 0.642 | 0.032 / 0.050 / 0.127 | 0.342 / 0.381 / 0.597 | 0.171 / 0.196 / 0.322 |
| Independent recusal enforcement with substitutes | 0.508 / 0.599 / 0.615 | 0.491 / 0.660 / 0.691 | 0.597 / 0.638 / 0.646 | 0.059 / 0.080 / 0.164 | 0.345 / 0.385 / 0.595 | 0.180 / 0.208 / 0.330 |
| Randomized merits panels with en banc correction | 0.507 / 0.598 / 0.615 | 0.495 / 0.662 / 0.691 | 0.598 / 0.637 / 0.648 | 0.058 / 0.079 / 0.162 | 0.345 / 0.387 / 0.594 | 0.180 / 0.205 / 0.327 |
| Expanded 15-seat court | 0.504 / 0.598 / 0.616 | 0.493 / 0.658 / 0.690 | 0.597 / 0.636 / 0.648 | 0.056 / 0.078 / 0.164 | 0.340 / 0.385 / 0.600 | 0.182 / 0.215 / 0.340 |
| Judicial review with legislative supermajority override | 0.503 / 0.598 / 0.616 | 0.478 / 0.655 / 0.687 | 0.603 / 0.640 / 0.647 | 0.057 / 0.077 / 0.168 | 0.354 / 0.396 / 0.625 | 0.187 / 0.216 / 0.346 |
| Random panels with jurisdiction safeguards | 0.503 / 0.598 / 0.613 | 0.507 / 0.664 / 0.690 | 0.584 / 0.630 / 0.640 | 0.051 / 0.070 / 0.156 | 0.350 / 0.388 / 0.609 | 0.177 / 0.200 / 0.329 |
| Pre-enactment constitutional council | 0.504 / 0.597 / 0.614 | 0.494 / 0.669 / 0.696 | 0.602 / 0.639 / 0.645 | 0.059 / 0.078 / 0.160 | 0.351 / 0.393 / 0.615 | 0.180 / 0.208 / 0.337 |
| Constitutional council with concrete-review backstop | 0.500 / 0.595 / 0.610 | 0.503 / 0.671 / 0.696 | 0.602 / 0.639 / 0.643 | 0.058 / 0.080 / 0.163 | 0.348 / 0.394 / 0.615 | 0.180 / 0.209 / 0.339 |
| Judicial electorate selection court | 0.499 / 0.595 / 0.612 | 0.487 / 0.662 / 0.695 | 0.599 / 0.639 / 0.647 | 0.057 / 0.080 / 0.166 | 0.344 / 0.386 / 0.603 | 0.173 / 0.202 / 0.330 |
| Comparative 16-seat constitutional senates | 0.509 / 0.595 / 0.612 | 0.526 / 0.670 / 0.697 | 0.583 / 0.628 / 0.637 | 0.051 / 0.069 / 0.151 | 0.341 / 0.380 / 0.589 | 0.175 / 0.201 / 0.322 |
| Stylized current U.S.-like supreme court | 0.498 / 0.590 / 0.609 | 0.494 / 0.656 / 0.680 | 0.611 / 0.640 / 0.651 | 0.177 / 0.238 / 0.423 | 0.361 / 0.410 / 0.644 | 0.202 / 0.235 / 0.366 |
| Supreme court with cross-checking constitutional court | 0.496 / 0.586 / 0.602 | 0.529 / 0.660 / 0.688 | 0.565 / 0.619 / 0.628 | 0.052 / 0.070 / 0.153 | 0.363 / 0.402 / 0.621 | 0.178 / 0.201 / 0.322 |
| Dual supreme courts with disagreement filter | 0.474 / 0.575 / 0.595 | 0.470 / 0.639 / 0.675 | 0.596 / 0.636 / 0.645 | 0.052 / 0.071 / 0.155 | 0.374 / 0.414 / 0.627 | 0.182 / 0.211 / 0.330 |

## What Would Change the Interpretation

The table below reports each named prior's top directional-score cluster within 0.010 of that prior's best score. A design conclusion should weaken if it appears only under one narrow prior, if its cluster membership depends on high emergency pressure or high conflict, or if its apparent advantage comes with rights-protection, compliance, or emergency-power caveats.

| Prior | Cluster scenario | Score | Rights | Shadow | Emerg. downstream | Gov. noncomp. | Lower-court resistance | Caveat |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Baseline institutional prior | No emergency relief without merits review | 0.610 | 0.644 | 0.011 | 0.026 | 0.086 | 0.246 | front-line cluster |
| Baseline institutional prior | 60 percent invalidation threshold | 0.608 | 0.635 | 0.069 | 0.071 | 0.068 | 0.248 | rights-protection caveat |
| Baseline institutional prior | Automatic merits follow-up for emergency relief | 0.608 | 0.646 | 0.017 | 0.027 | 0.070 | 0.245 | front-line cluster |
| Baseline institutional prior | Emergency integrity package | 0.606 | 0.647 | 0.017 | 0.026 | 0.080 | 0.246 | front-line cluster |
| Baseline institutional prior | 18-year staggered terms + regular appointments | 0.606 | 0.646 | 0.078 | 0.052 | 0.082 | 0.248 | front-line cluster |
| Baseline institutional prior | Jurisdiction stripping constrained by rights carveouts | 0.605 | 0.640 | 0.074 | 0.054 | 0.098 | 0.249 | front-line cluster |
| Baseline institutional prior | Public-interest litigation filter | 0.605 | 0.645 | 0.077 | 0.053 | 0.084 | 0.249 | front-line cluster |
| Baseline institutional prior | Mandatory written emergency reasoning | 0.604 | 0.645 | 0.050 | 0.067 | 0.073 | 0.247 | front-line cluster |
| Baseline institutional prior | Three-judge panels with en banc correction | 0.604 | 0.642 | 0.076 | 0.054 | 0.069 | 0.246 | front-line cluster |
| Baseline institutional prior | Randomized merits panels with en banc correction | 0.603 | 0.646 | 0.075 | 0.051 | 0.071 | 0.246 | front-line cluster |
| Baseline institutional prior | Nonpartisan commission appointments | 0.603 | 0.641 | 0.076 | 0.053 | 0.085 | 0.249 | front-line cluster |
| Baseline institutional prior | Time-limited legislative override window | 0.602 | 0.643 | 0.076 | 0.052 | 0.093 | 0.249 | front-line cluster |
| Baseline institutional prior | Constitutional remand before invalidation | 0.602 | 0.637 | 0.078 | 0.052 | 0.089 | 0.215 | rights-protection caveat |
| Baseline institutional prior | Peer recusal + reasoned emergency docket | 0.602 | 0.643 | 0.078 | 0.054 | 0.085 | 0.248 | front-line cluster |
| Baseline institutional prior | Retention-election accountability court | 0.601 | 0.636 | 0.078 | 0.055 | 0.092 | 0.249 | front-line cluster |
| Baseline institutional prior | Independent recusal enforcement with substitutes | 0.600 | 0.643 | 0.077 | 0.054 | 0.083 | 0.248 | front-line cluster |
| Baseline institutional prior | Pre-enactment constitutional council | 0.600 | 0.644 | 0.075 | 0.049 | 0.076 | 0.245 | front-line cluster |
| Baseline institutional prior | Constitutional remand with override window | 0.600 | 0.634 | 0.049 | 0.067 | 0.088 | 0.215 | rights-protection caveat |
| Low-polarization prior | No emergency relief without merits review | 0.612 | 0.639 | 0.010 | 0.023 | 0.084 | 0.242 | front-line cluster |
| Low-polarization prior | 60 percent invalidation threshold | 0.610 | 0.628 | 0.059 | 0.062 | 0.072 | 0.244 | rights-protection caveat |
| Low-polarization prior | Jurisdiction stripping constrained by rights carveouts | 0.608 | 0.634 | 0.069 | 0.047 | 0.082 | 0.243 | front-line cluster |
| Low-polarization prior | 18-year staggered terms + regular appointments | 0.608 | 0.636 | 0.074 | 0.049 | 0.081 | 0.244 | front-line cluster |
| Low-polarization prior | Automatic merits follow-up for emergency relief | 0.608 | 0.642 | 0.016 | 0.024 | 0.079 | 0.242 | front-line cluster |
| Low-polarization prior | Public-interest litigation filter | 0.607 | 0.636 | 0.070 | 0.047 | 0.069 | 0.243 | front-line cluster |
| Low-polarization prior | Emergency integrity package | 0.606 | 0.642 | 0.017 | 0.024 | 0.076 | 0.241 | front-line cluster |
| Low-polarization prior | Retention-election accountability court | 0.606 | 0.635 | 0.072 | 0.046 | 0.076 | 0.243 | front-line cluster |
| Low-polarization prior | Peer recusal + reasoned emergency docket | 0.606 | 0.635 | 0.075 | 0.047 | 0.068 | 0.243 | front-line cluster |
| Low-polarization prior | Nonpartisan commission appointments | 0.605 | 0.636 | 0.072 | 0.047 | 0.086 | 0.245 | front-line cluster |
| Low-polarization prior | Constitutional remand before invalidation | 0.605 | 0.631 | 0.071 | 0.045 | 0.077 | 0.210 | rights-protection caveat |
| Low-polarization prior | Randomized merits panels with en banc correction | 0.604 | 0.635 | 0.073 | 0.047 | 0.070 | 0.243 | front-line cluster |
| Low-polarization prior | Mandatory written emergency reasoning | 0.603 | 0.633 | 0.043 | 0.057 | 0.076 | 0.243 | front-line cluster |
| Low-polarization prior | Three-judge panels with en banc correction | 0.603 | 0.632 | 0.072 | 0.048 | 0.090 | 0.246 | front-line cluster |
| Low-polarization prior | Constitutional remand with override window | 0.603 | 0.625 | 0.047 | 0.061 | 0.070 | 0.209 | rights-protection caveat |
| Low-polarization prior | Time-limited legislative override window | 0.603 | 0.638 | 0.078 | 0.052 | 0.079 | 0.244 | front-line cluster |
| Low-polarization prior | Judicial review with legislative supermajority override | 0.602 | 0.633 | 0.069 | 0.048 | 0.092 | 0.245 | front-line cluster |
| Low-polarization prior | Independent recusal enforcement with substitutes | 0.602 | 0.637 | 0.070 | 0.047 | 0.076 | 0.243 | front-line cluster |
| High-polarization prior | No emergency relief without merits review | 0.607 | 0.644 | 0.012 | 0.030 | 0.097 | 0.264 | front-line cluster |
| High-polarization prior | Jurisdiction stripping constrained by rights carveouts | 0.603 | 0.638 | 0.077 | 0.055 | 0.083 | 0.264 | front-line cluster |
| High-polarization prior | Automatic merits follow-up for emergency relief | 0.602 | 0.642 | 0.019 | 0.030 | 0.077 | 0.262 | front-line cluster |
| High-polarization prior | 60 percent invalidation threshold | 0.602 | 0.626 | 0.072 | 0.075 | 0.077 | 0.266 | rights-protection caveat |
| High-polarization prior | Emergency integrity package | 0.601 | 0.643 | 0.019 | 0.030 | 0.081 | 0.262 | front-line cluster |
| High-polarization prior | 18-year staggered terms + regular appointments | 0.601 | 0.640 | 0.080 | 0.058 | 0.102 | 0.268 | front-line cluster |
| High-polarization prior | Retention-election accountability court | 0.599 | 0.636 | 0.081 | 0.059 | 0.085 | 0.265 | front-line cluster |
| High-polarization prior | Mandatory written emergency reasoning | 0.598 | 0.635 | 0.049 | 0.069 | 0.087 | 0.266 | front-line cluster |
| High-polarization prior | Constitutional remand before invalidation | 0.598 | 0.638 | 0.080 | 0.057 | 0.093 | 0.232 | rights-protection caveat |
| High-polarization prior | Public-interest litigation filter | 0.597 | 0.646 | 0.082 | 0.061 | 0.094 | 0.266 | front-line cluster |
| High-polarization prior | Constitutional remand with override window | 0.597 | 0.633 | 0.053 | 0.074 | 0.079 | 0.231 | rights-protection caveat |
| High-polarization prior | Peer recusal + reasoned emergency docket | 0.597 | 0.634 | 0.080 | 0.058 | 0.090 | 0.266 | front-line cluster |
| Low appointment-capture prior | No emergency relief without merits review | 0.612 | 0.646 | 0.010 | 0.023 | 0.084 | 0.239 | front-line cluster |
| Low appointment-capture prior | 60 percent invalidation threshold | 0.611 | 0.630 | 0.064 | 0.062 | 0.072 | 0.241 | rights-protection caveat |
| Low appointment-capture prior | Automatic merits follow-up for emergency relief | 0.610 | 0.644 | 0.016 | 0.021 | 0.071 | 0.238 | front-line cluster |
| Low appointment-capture prior | Jurisdiction stripping constrained by rights carveouts | 0.610 | 0.639 | 0.073 | 0.046 | 0.082 | 0.240 | front-line cluster |
| Low appointment-capture prior | 18-year staggered terms + regular appointments | 0.609 | 0.638 | 0.072 | 0.046 | 0.084 | 0.242 | front-line cluster |
| Low appointment-capture prior | Emergency integrity package | 0.609 | 0.643 | 0.016 | 0.022 | 0.066 | 0.237 | front-line cluster |
| Low appointment-capture prior | Constitutional remand before invalidation | 0.608 | 0.631 | 0.068 | 0.043 | 0.078 | 0.207 | rights-protection caveat |
| Low appointment-capture prior | Nonpartisan commission appointments | 0.608 | 0.640 | 0.069 | 0.044 | 0.072 | 0.239 | front-line cluster |
| Low appointment-capture prior | Mandatory written emergency reasoning | 0.608 | 0.636 | 0.044 | 0.057 | 0.068 | 0.239 | front-line cluster |
| Low appointment-capture prior | Retention-election accountability court | 0.607 | 0.632 | 0.072 | 0.045 | 0.069 | 0.240 | front-line cluster |
| Low appointment-capture prior | Public-interest litigation filter | 0.606 | 0.644 | 0.073 | 0.046 | 0.081 | 0.240 | front-line cluster |
| Low appointment-capture prior | Peer recusal + reasoned emergency docket | 0.606 | 0.631 | 0.071 | 0.043 | 0.075 | 0.241 | rights-protection caveat |
| Low appointment-capture prior | Randomized merits panels with en banc correction | 0.605 | 0.629 | 0.073 | 0.046 | 0.064 | 0.240 | rights-protection caveat |
| Low appointment-capture prior | Constitutional remand with override window | 0.605 | 0.636 | 0.043 | 0.055 | 0.080 | 0.207 | administrative-cost caveat |
| Low appointment-capture prior | Three-judge panels with en banc correction | 0.604 | 0.634 | 0.073 | 0.047 | 0.085 | 0.242 | front-line cluster |
| Low appointment-capture prior | Independent recusal enforcement with substitutes | 0.604 | 0.638 | 0.070 | 0.045 | 0.082 | 0.241 | front-line cluster |
| Low appointment-capture prior | Expanded 15-seat court | 0.603 | 0.636 | 0.073 | 0.048 | 0.075 | 0.241 | front-line cluster |
| Low appointment-capture prior | Judicial review with legislative supermajority override | 0.603 | 0.640 | 0.074 | 0.046 | 0.081 | 0.240 | front-line cluster |
| Low appointment-capture prior | Pre-enactment constitutional council | 0.603 | 0.637 | 0.071 | 0.044 | 0.077 | 0.239 | front-line cluster |
| Low appointment-capture prior | Time-limited legislative override window | 0.603 | 0.638 | 0.070 | 0.044 | 0.093 | 0.242 | front-line cluster |
| High appointment-capture prior | No emergency relief without merits review | 0.608 | 0.645 | 0.012 | 0.029 | 0.081 | 0.260 | front-line cluster |
| High appointment-capture prior | Emergency integrity package | 0.604 | 0.651 | 0.019 | 0.030 | 0.072 | 0.258 | front-line cluster |
| High appointment-capture prior | 60 percent invalidation threshold | 0.603 | 0.632 | 0.077 | 0.079 | 0.084 | 0.265 | rights-protection caveat |
| High appointment-capture prior | 18-year staggered terms + regular appointments | 0.602 | 0.631 | 0.080 | 0.058 | 0.079 | 0.264 | rights-protection caveat |
| High appointment-capture prior | Automatic merits follow-up for emergency relief | 0.602 | 0.643 | 0.019 | 0.029 | 0.089 | 0.262 | front-line cluster |
| High appointment-capture prior | Peer recusal + reasoned emergency docket | 0.601 | 0.643 | 0.082 | 0.057 | 0.085 | 0.263 | front-line cluster |
| High appointment-capture prior | Nonpartisan commission appointments | 0.601 | 0.640 | 0.080 | 0.059 | 0.084 | 0.263 | front-line cluster |
| High appointment-capture prior | Public-interest litigation filter | 0.601 | 0.643 | 0.084 | 0.060 | 0.086 | 0.264 | front-line cluster |
| High appointment-capture prior | Mandatory written emergency reasoning | 0.600 | 0.637 | 0.053 | 0.072 | 0.082 | 0.264 | rights-protection caveat |
| High appointment-capture prior | Jurisdiction stripping constrained by rights carveouts | 0.600 | 0.634 | 0.082 | 0.058 | 0.108 | 0.265 | rights-protection caveat |
| High appointment-capture prior | Retention-election accountability court | 0.600 | 0.631 | 0.083 | 0.057 | 0.082 | 0.264 | rights-protection caveat |
| High appointment-capture prior | Constitutional remand before invalidation | 0.600 | 0.633 | 0.081 | 0.056 | 0.092 | 0.231 | rights-protection caveat |
| High appointment-capture prior | Three-judge panels with en banc correction | 0.599 | 0.634 | 0.081 | 0.057 | 0.081 | 0.263 | front-line cluster |
| High appointment-capture prior | Judicial review with legislative supermajority override | 0.598 | 0.642 | 0.077 | 0.056 | 0.091 | 0.264 | front-line cluster |
| High appointment-capture prior | Randomized merits panels with en banc correction | 0.598 | 0.637 | 0.079 | 0.058 | 0.087 | 0.264 | front-line cluster |
| High appointment-capture prior | Constitutional remand with override window | 0.598 | 0.634 | 0.052 | 0.071 | 0.083 | 0.229 | rights-protection caveat |
| Low public-pressure prior | No emergency relief without merits review | 0.610 | 0.646 | 0.011 | 0.027 | 0.086 | 0.248 | front-line cluster |
| Low public-pressure prior | 18-year staggered terms + regular appointments | 0.608 | 0.639 | 0.080 | 0.054 | 0.079 | 0.251 | rights-protection caveat |
| Low public-pressure prior | Jurisdiction stripping constrained by rights carveouts | 0.606 | 0.640 | 0.074 | 0.052 | 0.086 | 0.249 | front-line cluster |
| Low public-pressure prior | 60 percent invalidation threshold | 0.606 | 0.635 | 0.067 | 0.070 | 0.084 | 0.252 | rights-protection caveat |
| Low public-pressure prior | Automatic merits follow-up for emergency relief | 0.606 | 0.645 | 0.017 | 0.024 | 0.087 | 0.249 | front-line cluster |
| Low public-pressure prior | Emergency integrity package | 0.605 | 0.650 | 0.017 | 0.025 | 0.081 | 0.248 | front-line cluster |
| Low public-pressure prior | Public-interest litigation filter | 0.605 | 0.647 | 0.077 | 0.050 | 0.076 | 0.250 | front-line cluster |
| Low public-pressure prior | Mandatory written emergency reasoning | 0.605 | 0.637 | 0.047 | 0.062 | 0.076 | 0.250 | rights-protection caveat |
| Low public-pressure prior | Nonpartisan commission appointments | 0.605 | 0.645 | 0.076 | 0.050 | 0.081 | 0.250 | front-line cluster |
| Low public-pressure prior | Peer recusal + reasoned emergency docket | 0.605 | 0.642 | 0.075 | 0.051 | 0.074 | 0.250 | front-line cluster |
| Low public-pressure prior | Constitutional remand before invalidation | 0.603 | 0.642 | 0.079 | 0.051 | 0.073 | 0.216 | rights-protection caveat |
| Low public-pressure prior | Retention-election accountability court | 0.603 | 0.634 | 0.076 | 0.049 | 0.080 | 0.250 | rights-protection caveat |
| Low public-pressure prior | Three-judge panels with en banc correction | 0.602 | 0.644 | 0.081 | 0.055 | 0.082 | 0.250 | front-line cluster |
| Low public-pressure prior | Time-limited legislative override window | 0.602 | 0.641 | 0.076 | 0.051 | 0.092 | 0.252 | front-line cluster |
| Low public-pressure prior | Judicial review with legislative supermajority override | 0.601 | 0.645 | 0.075 | 0.051 | 0.085 | 0.250 | front-line cluster |
| Low public-pressure prior | Expanded 15-seat court | 0.601 | 0.644 | 0.076 | 0.052 | 0.083 | 0.251 | front-line cluster |
| Low public-pressure prior | Constitutional remand with override window | 0.601 | 0.637 | 0.049 | 0.063 | 0.071 | 0.216 | rights-protection caveat |
| Low public-pressure prior | Independent recusal enforcement with substitutes | 0.600 | 0.639 | 0.078 | 0.052 | 0.080 | 0.251 | rights-protection caveat |
| High public-pressure prior | No emergency relief without merits review | 0.607 | 0.648 | 0.013 | 0.032 | 0.087 | 0.251 | front-line cluster |
| High public-pressure prior | 18-year staggered terms + regular appointments | 0.605 | 0.644 | 0.083 | 0.061 | 0.084 | 0.253 | front-line cluster |
| High public-pressure prior | Automatic merits follow-up for emergency relief | 0.604 | 0.649 | 0.020 | 0.031 | 0.086 | 0.251 | front-line cluster |
| High public-pressure prior | 60 percent invalidation threshold | 0.603 | 0.633 | 0.075 | 0.080 | 0.085 | 0.255 | rights-protection caveat |
| High public-pressure prior | Jurisdiction stripping constrained by rights carveouts | 0.602 | 0.644 | 0.088 | 0.064 | 0.108 | 0.255 | front-line cluster |
| High public-pressure prior | Emergency integrity package | 0.602 | 0.650 | 0.020 | 0.031 | 0.093 | 0.251 | front-line cluster |
| High public-pressure prior | Peer recusal + reasoned emergency docket | 0.601 | 0.640 | 0.081 | 0.058 | 0.090 | 0.254 | front-line cluster |
| High public-pressure prior | Three-judge panels with en banc correction | 0.601 | 0.643 | 0.084 | 0.062 | 0.078 | 0.252 | rights-protection caveat |
| High public-pressure prior | Nonpartisan commission appointments | 0.600 | 0.643 | 0.086 | 0.061 | 0.088 | 0.254 | front-line cluster |
| High public-pressure prior | Mandatory written emergency reasoning | 0.600 | 0.637 | 0.053 | 0.075 | 0.092 | 0.255 | rights-protection caveat |
| High public-pressure prior | Public-interest litigation filter | 0.600 | 0.647 | 0.087 | 0.062 | 0.088 | 0.254 | front-line cluster |
| High public-pressure prior | Retention-election accountability court | 0.599 | 0.636 | 0.083 | 0.060 | 0.094 | 0.255 | rights-protection caveat |
| High public-pressure prior | Time-limited legislative override window | 0.599 | 0.635 | 0.083 | 0.059 | 0.103 | 0.256 | rights-protection caveat |
| High public-pressure prior | Constitutional remand before invalidation | 0.599 | 0.638 | 0.085 | 0.061 | 0.077 | 0.220 | rights-protection caveat |
| High public-pressure prior | Constitutional remand with override window | 0.598 | 0.634 | 0.054 | 0.073 | 0.079 | 0.219 | rights-protection caveat |
| High public-pressure prior | Independent recusal enforcement with substitutes | 0.598 | 0.645 | 0.085 | 0.060 | 0.095 | 0.254 | front-line cluster |
| High public-pressure prior | Expanded 15-seat court | 0.598 | 0.647 | 0.086 | 0.061 | 0.076 | 0.252 | front-line cluster |
| High public-pressure prior | Judicial review with legislative supermajority override | 0.597 | 0.639 | 0.087 | 0.062 | 0.105 | 0.256 | rights-protection caveat |
| Low emergency-share prior | No emergency relief without merits review | 0.615 | 0.643 | 0.009 | 0.017 | 0.069 | 0.241 | front-line cluster |
| Low emergency-share prior | Jurisdiction stripping constrained by rights carveouts | 0.614 | 0.640 | 0.059 | 0.034 | 0.063 | 0.241 | front-line cluster |
| Low emergency-share prior | 60 percent invalidation threshold | 0.612 | 0.639 | 0.053 | 0.051 | 0.082 | 0.245 | front-line cluster |
| Low emergency-share prior | 18-year staggered terms + regular appointments | 0.612 | 0.642 | 0.063 | 0.038 | 0.073 | 0.243 | front-line cluster |
| Low emergency-share prior | Automatic merits follow-up for emergency relief | 0.611 | 0.644 | 0.014 | 0.018 | 0.073 | 0.242 | front-line cluster |
| Low emergency-share prior | Nonpartisan commission appointments | 0.611 | 0.640 | 0.062 | 0.037 | 0.067 | 0.243 | front-line cluster |
| Low emergency-share prior | Emergency integrity package | 0.611 | 0.649 | 0.014 | 0.018 | 0.067 | 0.241 | front-line cluster |
| Low emergency-share prior | Mandatory written emergency reasoning | 0.611 | 0.634 | 0.035 | 0.044 | 0.060 | 0.242 | rights-protection caveat |
| Low emergency-share prior | Constitutional remand before invalidation | 0.610 | 0.636 | 0.060 | 0.036 | 0.065 | 0.209 | rights-protection caveat |
| Low emergency-share prior | Public-interest litigation filter | 0.610 | 0.644 | 0.063 | 0.037 | 0.071 | 0.243 | front-line cluster |
| Low emergency-share prior | Three-judge panels with en banc correction | 0.609 | 0.639 | 0.059 | 0.037 | 0.072 | 0.243 | front-line cluster |
| Low emergency-share prior | Expanded 15-seat court | 0.609 | 0.633 | 0.057 | 0.036 | 0.056 | 0.242 | rights-protection caveat |
| Low emergency-share prior | Peer recusal + reasoned emergency docket | 0.608 | 0.635 | 0.062 | 0.037 | 0.074 | 0.244 | front-line cluster |
| Low emergency-share prior | Retention-election accountability court | 0.608 | 0.631 | 0.059 | 0.036 | 0.071 | 0.243 | rights-protection caveat |
| Low emergency-share prior | Independent recusal enforcement with substitutes | 0.607 | 0.638 | 0.061 | 0.037 | 0.070 | 0.243 | front-line cluster |
| Low emergency-share prior | Constitutional remand with override window | 0.607 | 0.637 | 0.035 | 0.045 | 0.069 | 0.209 | rights-protection caveat |
| Low emergency-share prior | Time-limited legislative override window | 0.606 | 0.641 | 0.060 | 0.036 | 0.088 | 0.246 | front-line cluster |
| Low emergency-share prior | Judicial review with legislative supermajority override | 0.605 | 0.642 | 0.057 | 0.036 | 0.086 | 0.244 | front-line cluster |
| Low emergency-share prior | Randomized merits panels with en banc correction | 0.605 | 0.637 | 0.060 | 0.035 | 0.079 | 0.244 | front-line cluster |
| High emergency-share prior | 18-year staggered terms + regular appointments | 0.519 | 0.621 | 0.180 | 0.193 | 0.239 | 0.404 | compliance caveat |
| High emergency-share prior | Public-interest litigation filter | 0.518 | 0.629 | 0.175 | 0.185 | 0.242 | 0.404 | compliance caveat |
| High emergency-share prior | 60 percent invalidation threshold | 0.516 | 0.611 | 0.178 | 0.247 | 0.248 | 0.408 | compliance caveat |
| High emergency-share prior | Jurisdiction stripping constrained by rights carveouts | 0.516 | 0.622 | 0.187 | 0.198 | 0.253 | 0.405 | compliance caveat |
| High emergency-share prior | Constitutional remand before invalidation | 0.515 | 0.623 | 0.186 | 0.196 | 0.243 | 0.369 | compliance caveat |
| High emergency-share prior | No emergency relief without merits review | 0.515 | 0.647 | 0.049 | 0.120 | 0.258 | 0.399 | compliance caveat |
| High emergency-share prior | Nonpartisan commission appointments | 0.514 | 0.620 | 0.180 | 0.193 | 0.233 | 0.404 | compliance caveat |
| High emergency-share prior | Independent recusal enforcement with substitutes | 0.514 | 0.627 | 0.184 | 0.198 | 0.241 | 0.405 | compliance caveat |
| High emergency-share prior | Mandatory written emergency reasoning | 0.513 | 0.612 | 0.144 | 0.236 | 0.233 | 0.405 | compliance caveat |
| High emergency-share prior | Constitutional remand with override window | 0.513 | 0.614 | 0.142 | 0.232 | 0.240 | 0.370 | compliance caveat |
| High emergency-share prior | Comparative 16-seat constitutional senates | 0.512 | 0.607 | 0.169 | 0.235 | 0.229 | 0.406 | rights-protection caveat |
| High emergency-share prior | Automatic merits follow-up for emergency relief | 0.511 | 0.636 | 0.059 | 0.128 | 0.246 | 0.398 | compliance caveat |
| High emergency-share prior | Peer recusal + reasoned emergency docket | 0.511 | 0.622 | 0.186 | 0.199 | 0.248 | 0.405 | compliance caveat |
| High emergency-share prior | Three-judge panels with en banc correction | 0.511 | 0.625 | 0.186 | 0.199 | 0.258 | 0.406 | compliance caveat |
| High emergency-share prior | Randomized merits panels with en banc correction | 0.510 | 0.623 | 0.178 | 0.190 | 0.260 | 0.407 | compliance caveat |
| High emergency-share prior | Pre-enactment constitutional council | 0.510 | 0.626 | 0.179 | 0.189 | 0.245 | 0.402 | compliance caveat |
| High emergency-share prior | Retention-election accountability court | 0.510 | 0.613 | 0.182 | 0.193 | 0.260 | 0.406 | compliance caveat |
| High emergency-share prior | Time-limited legislative override window | 0.509 | 0.622 | 0.180 | 0.193 | 0.267 | 0.407 | compliance caveat |
| High emergency-share prior | Judicial review with legislative supermajority override | 0.509 | 0.626 | 0.183 | 0.194 | 0.255 | 0.406 | compliance caveat |
| High emergency-share prior | Constitutional council with concrete-review backstop | 0.509 | 0.628 | 0.181 | 0.191 | 0.247 | 0.402 | compliance caveat |
| Low rights-risk prior | Jurisdiction stripping constrained by rights carveouts | 0.637 | 0.644 | 0.052 | 0.030 | 0.034 | 0.176 | rights-protection caveat |
| Low rights-risk prior | No emergency relief without merits review | 0.636 | 0.650 | 0.006 | 0.018 | 0.045 | 0.177 | rights-protection caveat |
| Low rights-risk prior | 60 percent invalidation threshold | 0.636 | 0.635 | 0.046 | 0.041 | 0.025 | 0.178 | rights-protection caveat |
| Low rights-risk prior | 18-year staggered terms + regular appointments | 0.635 | 0.644 | 0.053 | 0.033 | 0.042 | 0.179 | rights-protection caveat |
| Low rights-risk prior | Automatic merits follow-up for emergency relief | 0.635 | 0.646 | 0.010 | 0.012 | 0.038 | 0.177 | rights-protection caveat |
| Low rights-risk prior | Nonpartisan commission appointments | 0.634 | 0.649 | 0.055 | 0.032 | 0.033 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Emergency integrity package | 0.632 | 0.643 | 0.010 | 0.012 | 0.029 | 0.175 | rights-protection caveat |
| Low rights-risk prior | Retention-election accountability court | 0.632 | 0.639 | 0.054 | 0.031 | 0.039 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Public-interest litigation filter | 0.632 | 0.644 | 0.053 | 0.032 | 0.042 | 0.179 | rights-protection caveat |
| Low rights-risk prior | Time-limited legislative override window | 0.631 | 0.643 | 0.054 | 0.031 | 0.039 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Mandatory written emergency reasoning | 0.631 | 0.643 | 0.030 | 0.038 | 0.039 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Judicial review with legislative supermajority override | 0.631 | 0.649 | 0.057 | 0.033 | 0.035 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Peer recusal + reasoned emergency docket | 0.630 | 0.647 | 0.058 | 0.033 | 0.040 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Constitutional remand before invalidation | 0.630 | 0.641 | 0.054 | 0.030 | 0.037 | 0.147 | rights-protection caveat |
| Low rights-risk prior | Independent recusal enforcement with substitutes | 0.630 | 0.648 | 0.056 | 0.034 | 0.038 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Three-judge panels with en banc correction | 0.629 | 0.645 | 0.057 | 0.033 | 0.048 | 0.179 | rights-protection caveat |
| Low rights-risk prior | Expanded 15-seat court | 0.629 | 0.647 | 0.054 | 0.031 | 0.042 | 0.178 | rights-protection caveat |
| Low rights-risk prior | Randomized merits panels with en banc correction | 0.628 | 0.642 | 0.056 | 0.032 | 0.042 | 0.179 | rights-protection caveat |
| Low rights-risk prior | Pre-enactment constitutional council | 0.628 | 0.641 | 0.056 | 0.033 | 0.035 | 0.177 | rights-protection caveat |
| Low rights-risk prior | Constitutional remand with override window | 0.628 | 0.641 | 0.027 | 0.036 | 0.036 | 0.146 | rights-protection caveat |
| Low rights-risk prior | Random panels with jurisdiction safeguards | 0.628 | 0.643 | 0.049 | 0.044 | 0.039 | 0.177 | rights-protection caveat |
| High rights-risk prior | No emergency relief without merits review | 0.531 | 0.600 | 0.027 | 0.052 | 0.242 | 0.401 | compliance caveat |
| High rights-risk prior | 60 percent invalidation threshold | 0.527 | 0.552 | 0.116 | 0.159 | 0.225 | 0.405 | compliance caveat |
| High rights-risk prior | Constitutional remand before invalidation | 0.526 | 0.562 | 0.122 | 0.109 | 0.226 | 0.365 | compliance caveat |
| High rights-risk prior | 18-year staggered terms + regular appointments | 0.525 | 0.570 | 0.125 | 0.118 | 0.223 | 0.403 | compliance caveat |
| High rights-risk prior | Automatic merits follow-up for emergency relief | 0.524 | 0.599 | 0.035 | 0.073 | 0.235 | 0.399 | compliance caveat |
| High rights-risk prior | Emergency integrity package | 0.524 | 0.600 | 0.035 | 0.070 | 0.232 | 0.399 | compliance caveat |
| High rights-risk prior | Constitutional remand with override window | 0.521 | 0.552 | 0.093 | 0.147 | 0.227 | 0.366 | compliance caveat |
| High rights-risk prior | Mandatory written emergency reasoning | 0.521 | 0.562 | 0.092 | 0.151 | 0.215 | 0.402 | compliance caveat |
| High rights-risk prior | Peer recusal + reasoned emergency docket | 0.521 | 0.572 | 0.119 | 0.110 | 0.240 | 0.404 | compliance caveat |
| Weak democratic-mandate prior | 60 percent invalidation threshold | 0.543 | 0.605 | 0.096 | 0.117 | 0.193 | 0.378 | compliance caveat |
| Weak democratic-mandate prior | Constitutional remand with override window | 0.540 | 0.612 | 0.074 | 0.114 | 0.181 | 0.339 | compliance caveat |
| Weak democratic-mandate prior | No emergency relief without merits review | 0.540 | 0.623 | 0.021 | 0.042 | 0.194 | 0.373 | compliance caveat |
| Weak democratic-mandate prior | 18-year staggered terms + regular appointments | 0.538 | 0.612 | 0.107 | 0.089 | 0.180 | 0.376 | compliance caveat |
| Weak democratic-mandate prior | Nonpartisan commission appointments | 0.538 | 0.613 | 0.105 | 0.090 | 0.177 | 0.376 | compliance caveat |
| Weak democratic-mandate prior | Public-interest litigation filter | 0.538 | 0.618 | 0.102 | 0.088 | 0.196 | 0.378 | compliance caveat |
| Weak democratic-mandate prior | Constitutional remand before invalidation | 0.538 | 0.616 | 0.112 | 0.092 | 0.194 | 0.341 | compliance caveat |
| Weak democratic-mandate prior | Mandatory written emergency reasoning | 0.536 | 0.613 | 0.077 | 0.116 | 0.169 | 0.375 | compliance caveat |
| Weak democratic-mandate prior | Peer recusal + reasoned emergency docket | 0.536 | 0.611 | 0.103 | 0.088 | 0.192 | 0.377 | compliance caveat |
| Weak democratic-mandate prior | Automatic merits follow-up for emergency relief | 0.536 | 0.618 | 0.028 | 0.052 | 0.202 | 0.375 | compliance caveat |
| Weak democratic-mandate prior | Emergency integrity package | 0.535 | 0.624 | 0.029 | 0.053 | 0.181 | 0.372 | compliance caveat |
| Weak democratic-mandate prior | Expanded 15-seat court | 0.534 | 0.610 | 0.105 | 0.088 | 0.184 | 0.376 | compliance caveat |
| Weak democratic-mandate prior | Comparative 16-seat constitutional senates | 0.534 | 0.605 | 0.098 | 0.121 | 0.195 | 0.379 | compliance caveat |
| Weak democratic-mandate prior | Jurisdiction stripping constrained by rights carveouts | 0.533 | 0.613 | 0.102 | 0.087 | 0.232 | 0.380 | compliance caveat |
| High constitutional-conflict prior | 60 percent invalidation threshold | 0.512 | 0.603 | 0.142 | 0.186 | 0.239 | 0.439 | compliance caveat |
| High constitutional-conflict prior | Constitutional remand before invalidation | 0.507 | 0.617 | 0.160 | 0.147 | 0.255 | 0.401 | compliance caveat |
| High constitutional-conflict prior | 18-year staggered terms + regular appointments | 0.504 | 0.614 | 0.151 | 0.142 | 0.251 | 0.438 | compliance caveat |
| High constitutional-conflict prior | Constitutional remand with override window | 0.504 | 0.610 | 0.119 | 0.180 | 0.261 | 0.403 | compliance caveat |
| High constitutional-conflict prior | Comparative 16-seat constitutional senates | 0.504 | 0.605 | 0.141 | 0.184 | 0.236 | 0.438 | compliance caveat |
| High constitutional-conflict prior | Mandatory written emergency reasoning | 0.503 | 0.608 | 0.112 | 0.177 | 0.250 | 0.438 | compliance caveat |
| High constitutional-conflict prior | Public-interest litigation filter | 0.503 | 0.626 | 0.156 | 0.143 | 0.247 | 0.437 | compliance caveat |
| Imported legislative-family prior | No emergency relief without merits review | 0.618 | 0.652 | 0.009 | 0.025 | 0.065 | 0.230 | rights-protection caveat |
| Imported legislative-family prior | 18-year staggered terms + regular appointments | 0.615 | 0.641 | 0.070 | 0.046 | 0.067 | 0.234 | rights-protection caveat |
| Imported legislative-family prior | Automatic merits follow-up for emergency relief | 0.615 | 0.649 | 0.015 | 0.024 | 0.066 | 0.231 | rights-protection caveat |
| Imported legislative-family prior | Emergency integrity package | 0.615 | 0.657 | 0.015 | 0.024 | 0.059 | 0.229 | front-line cluster |
| Imported legislative-family prior | Jurisdiction stripping constrained by rights carveouts | 0.614 | 0.644 | 0.074 | 0.052 | 0.072 | 0.232 | rights-protection caveat |
| Imported legislative-family prior | 60 percent invalidation threshold | 0.614 | 0.643 | 0.062 | 0.064 | 0.070 | 0.235 | rights-protection caveat |
| Imported legislative-family prior | Nonpartisan commission appointments | 0.612 | 0.646 | 0.073 | 0.051 | 0.074 | 0.234 | rights-protection caveat |
| Imported legislative-family prior | Peer recusal + reasoned emergency docket | 0.610 | 0.642 | 0.073 | 0.049 | 0.067 | 0.233 | rights-protection caveat |
| Imported legislative-family prior | Mandatory written emergency reasoning | 0.610 | 0.646 | 0.045 | 0.060 | 0.069 | 0.233 | rights-protection caveat |
| Imported legislative-family prior | Three-judge panels with en banc correction | 0.610 | 0.648 | 0.072 | 0.050 | 0.072 | 0.233 | rights-protection caveat |
| Imported legislative-family prior | Retention-election accountability court | 0.610 | 0.641 | 0.073 | 0.049 | 0.077 | 0.235 | rights-protection caveat |
| Imported legislative-family prior | Public-interest litigation filter | 0.609 | 0.647 | 0.074 | 0.052 | 0.081 | 0.235 | rights-protection caveat |
| Imported legislative-family prior | Constitutional remand before invalidation | 0.608 | 0.644 | 0.077 | 0.051 | 0.075 | 0.201 | rights-protection caveat |
