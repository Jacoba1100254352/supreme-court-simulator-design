# Legislative Family Import Comparison v3

Compares the constitutional-review import contract across multiple congressional-simulator report families.

## Run Configuration

- legislative family directory: data/external/legislative
- imported families: 7
- runs per family: 40
- cases per run: 48
- base seed: 20260501

## Imported Profiles

| Family | Volume | Quality | Weak mandate | Rights risk | Partisan skew | Volatility | Legitimacy | Override pressure | Best scenario |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| simulation-campaign-v0.csv | 0.281 | 0.593 | 0.167 | 0.200 | 0.280 | 0.144 | 0.597 | 0.228 | No emergency relief without merits review (0.616) |
| simulation-campaign-v5.csv | 0.429 | 0.554 | 0.239 | 0.200 | 0.280 | 0.262 | 0.562 | 0.285 | No emergency relief without merits review (0.602) |
| simulation-campaign-v10.csv | 0.518 | 0.582 | 0.268 | 0.200 | 0.227 | 0.326 | 0.565 | 0.307 | No emergency relief without merits review (0.601) |
| simulation-campaign-v15.csv | 0.500 | 0.594 | 0.255 | 0.110 | 0.230 | 0.323 | 0.513 | 0.293 | No emergency relief without merits review (0.606) |
| simulation-campaign-v20.csv | 0.584 | 0.564 | 0.251 | 0.116 | 0.246 | 0.334 | 0.494 | 0.302 | No emergency relief without merits review (0.600) |
| simulation-campaign-v21-paper.csv | 0.343 | 0.610 | 0.175 | 0.104 | 0.237 | 0.120 | 0.547 | 0.213 | No emergency relief without merits review (0.619) |
| simulation-manipulation-stress.csv | 0.283 | 0.582 | 0.102 | 0.163 | 0.274 | 0.097 | 0.552 | 0.202 | No emergency relief without merits review (0.620) |

## Scenario Sensitivity By Family

| Family | Scenario | Directional | Legal | Rights | Shadow | Conflict | Strategic | Override att. |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| simulation-campaign-v0.csv | No emergency relief without merits review | 0.616 | 0.665 | 0.644 | 0.009 | 0.365 | 0.192 | 0.000 |
| simulation-campaign-v0.csv | 60 percent invalidation threshold | 0.614 | 0.673 | 0.634 | 0.060 | 0.370 | 0.199 | 0.000 |
| simulation-campaign-v0.csv | Jurisdiction stripping constrained by rights carveouts | 0.612 | 0.661 | 0.640 | 0.066 | 0.374 | 0.199 | 0.094 |
| simulation-campaign-v0.csv | Automatic merits follow-up for emergency relief | 0.611 | 0.659 | 0.644 | 0.014 | 0.365 | 0.197 | 0.000 |
| simulation-campaign-v0.csv | 18-year staggered terms + regular appointments | 0.611 | 0.662 | 0.643 | 0.072 | 0.375 | 0.207 | 0.000 |
| simulation-campaign-v0.csv | Emergency integrity package | 0.609 | 0.664 | 0.647 | 0.015 | 0.369 | 0.192 | 0.000 |
| simulation-campaign-v0.csv | Public-interest litigation filter | 0.609 | 0.664 | 0.646 | 0.068 | 0.371 | 0.192 | 0.000 |
| simulation-campaign-v0.csv | Three-judge panels with en banc correction | 0.609 | 0.666 | 0.639 | 0.070 | 0.369 | 0.191 | 0.000 |
| simulation-campaign-v0.csv | Mandatory written emergency reasoning | 0.608 | 0.672 | 0.636 | 0.044 | 0.370 | 0.203 | 0.000 |
| simulation-campaign-v0.csv | Peer recusal + reasoned emergency docket | 0.608 | 0.662 | 0.642 | 0.068 | 0.374 | 0.207 | 0.000 |
| simulation-campaign-v0.csv | Nonpartisan commission appointments | 0.608 | 0.664 | 0.637 | 0.070 | 0.370 | 0.200 | 0.000 |
| simulation-campaign-v0.csv | Constitutional remand before invalidation | 0.607 | 0.687 | 0.637 | 0.069 | 0.370 | 0.190 | 0.060 |
| simulation-campaign-v0.csv | Pre-enactment constitutional council | 0.607 | 0.674 | 0.640 | 0.067 | 0.375 | 0.191 | 0.078 |
| simulation-campaign-v0.csv | Retention-election accountability court | 0.607 | 0.664 | 0.636 | 0.071 | 0.386 | 0.204 | 0.093 |
| simulation-campaign-v0.csv | Constitutional remand with override window | 0.607 | 0.690 | 0.637 | 0.042 | 0.370 | 0.191 | 0.064 |
| simulation-campaign-v0.csv | Expanded 15-seat court | 0.605 | 0.666 | 0.641 | 0.071 | 0.376 | 0.206 | 0.000 |
| simulation-campaign-v0.csv | Judicial review with legislative supermajority override | 0.605 | 0.658 | 0.642 | 0.066 | 0.383 | 0.207 | 0.085 |
| simulation-campaign-v0.csv | Random panels with jurisdiction safeguards | 0.605 | 0.666 | 0.640 | 0.063 | 0.382 | 0.193 | 0.084 |
| simulation-campaign-v0.csv | Randomized merits panels with en banc correction | 0.604 | 0.663 | 0.642 | 0.070 | 0.373 | 0.196 | 0.000 |
| simulation-campaign-v0.csv | Independent recusal enforcement with substitutes | 0.604 | 0.660 | 0.643 | 0.071 | 0.375 | 0.200 | 0.000 |
| simulation-campaign-v0.csv | Time-limited legislative override window | 0.604 | 0.657 | 0.644 | 0.068 | 0.389 | 0.208 | 0.088 |
| simulation-campaign-v0.csv | Comparative 16-seat constitutional senates | 0.603 | 0.677 | 0.633 | 0.060 | 0.370 | 0.195 | 0.000 |
| simulation-campaign-v0.csv | Judicial electorate selection court | 0.602 | 0.665 | 0.643 | 0.069 | 0.377 | 0.195 | 0.000 |
| simulation-campaign-v0.csv | Constitutional council with concrete-review backstop | 0.602 | 0.676 | 0.639 | 0.070 | 0.379 | 0.201 | 0.076 |
| simulation-campaign-v0.csv | Stylized current U.S.-like supreme court | 0.598 | 0.660 | 0.639 | 0.217 | 0.396 | 0.225 | 0.000 |
| simulation-campaign-v0.csv | Supreme court with cross-checking constitutional court | 0.595 | 0.668 | 0.626 | 0.058 | 0.393 | 0.193 | 0.000 |
| simulation-campaign-v0.csv | Dual supreme courts with disagreement filter | 0.583 | 0.644 | 0.637 | 0.061 | 0.401 | 0.203 | 0.000 |
| simulation-campaign-v10.csv | No emergency relief without merits review | 0.601 | 0.647 | 0.636 | 0.013 | 0.390 | 0.209 | 0.000 |
| simulation-campaign-v10.csv | Automatic merits follow-up for emergency relief | 0.598 | 0.641 | 0.639 | 0.019 | 0.390 | 0.213 | 0.000 |
| simulation-campaign-v10.csv | 60 percent invalidation threshold | 0.597 | 0.652 | 0.629 | 0.072 | 0.394 | 0.215 | 0.000 |
| simulation-campaign-v10.csv | Emergency integrity package | 0.597 | 0.646 | 0.641 | 0.020 | 0.388 | 0.201 | 0.000 |
| simulation-campaign-v10.csv | Jurisdiction stripping constrained by rights carveouts | 0.597 | 0.643 | 0.632 | 0.082 | 0.404 | 0.212 | 0.102 |
| simulation-campaign-v10.csv | 18-year staggered terms + regular appointments | 0.597 | 0.646 | 0.637 | 0.086 | 0.396 | 0.218 | 0.000 |
| simulation-campaign-v10.csv | Three-judge panels with en banc correction | 0.595 | 0.651 | 0.634 | 0.083 | 0.394 | 0.208 | 0.000 |
| simulation-campaign-v10.csv | Mandatory written emergency reasoning | 0.594 | 0.650 | 0.629 | 0.052 | 0.391 | 0.212 | 0.000 |
| simulation-campaign-v10.csv | Constitutional remand before invalidation | 0.593 | 0.671 | 0.630 | 0.087 | 0.397 | 0.205 | 0.069 |
| simulation-campaign-v10.csv | Constitutional remand with override window | 0.593 | 0.679 | 0.628 | 0.055 | 0.394 | 0.200 | 0.063 |
| simulation-campaign-v10.csv | Retention-election accountability court | 0.592 | 0.647 | 0.629 | 0.081 | 0.408 | 0.215 | 0.093 |
| simulation-campaign-v10.csv | Randomized merits panels with en banc correction | 0.592 | 0.649 | 0.634 | 0.085 | 0.395 | 0.209 | 0.000 |
| simulation-campaign-v10.csv | Judicial review with legislative supermajority override | 0.592 | 0.644 | 0.637 | 0.088 | 0.411 | 0.219 | 0.096 |
| simulation-campaign-v10.csv | Public-interest litigation filter | 0.592 | 0.651 | 0.633 | 0.084 | 0.394 | 0.208 | 0.000 |
| simulation-campaign-v10.csv | Independent recusal enforcement with substitutes | 0.592 | 0.648 | 0.634 | 0.084 | 0.397 | 0.214 | 0.000 |
| simulation-campaign-v10.csv | Peer recusal + reasoned emergency docket | 0.592 | 0.649 | 0.626 | 0.080 | 0.394 | 0.217 | 0.000 |
| simulation-campaign-v10.csv | Time-limited legislative override window | 0.591 | 0.640 | 0.634 | 0.079 | 0.410 | 0.222 | 0.104 |
| simulation-campaign-v10.csv | Nonpartisan commission appointments | 0.591 | 0.642 | 0.635 | 0.086 | 0.402 | 0.220 | 0.000 |
| simulation-campaign-v10.csv | Expanded 15-seat court | 0.590 | 0.649 | 0.634 | 0.085 | 0.395 | 0.218 | 0.000 |
| simulation-campaign-v10.csv | Constitutional council with concrete-review backstop | 0.589 | 0.661 | 0.634 | 0.082 | 0.403 | 0.212 | 0.078 |
| simulation-campaign-v10.csv | Random panels with jurisdiction safeguards | 0.589 | 0.648 | 0.624 | 0.074 | 0.402 | 0.203 | 0.088 |
| simulation-campaign-v10.csv | Pre-enactment constitutional council | 0.589 | 0.653 | 0.634 | 0.079 | 0.407 | 0.217 | 0.095 |
| simulation-campaign-v10.csv | Comparative 16-seat constitutional senates | 0.587 | 0.658 | 0.626 | 0.072 | 0.393 | 0.208 | 0.000 |
| simulation-campaign-v10.csv | Judicial electorate selection court | 0.586 | 0.645 | 0.638 | 0.084 | 0.399 | 0.210 | 0.000 |
| simulation-campaign-v10.csv | Stylized current U.S.-like supreme court | 0.582 | 0.633 | 0.637 | 0.239 | 0.426 | 0.242 | 0.000 |
| simulation-campaign-v10.csv | Supreme court with cross-checking constitutional court | 0.580 | 0.650 | 0.614 | 0.069 | 0.411 | 0.201 | 0.000 |
| simulation-campaign-v10.csv | Dual supreme courts with disagreement filter | 0.567 | 0.626 | 0.627 | 0.069 | 0.422 | 0.215 | 0.000 |
| simulation-campaign-v15.csv | No emergency relief without merits review | 0.606 | 0.660 | 0.643 | 0.013 | 0.380 | 0.199 | 0.000 |
| simulation-campaign-v15.csv | 60 percent invalidation threshold | 0.603 | 0.666 | 0.630 | 0.069 | 0.381 | 0.205 | 0.000 |
| simulation-campaign-v15.csv | 18-year staggered terms + regular appointments | 0.603 | 0.659 | 0.641 | 0.080 | 0.385 | 0.212 | 0.000 |
| simulation-campaign-v15.csv | Jurisdiction stripping constrained by rights carveouts | 0.603 | 0.656 | 0.645 | 0.079 | 0.391 | 0.199 | 0.093 |
| simulation-campaign-v15.csv | Automatic merits follow-up for emergency relief | 0.601 | 0.656 | 0.641 | 0.018 | 0.376 | 0.204 | 0.000 |
| simulation-campaign-v15.csv | Emergency integrity package | 0.601 | 0.661 | 0.646 | 0.019 | 0.376 | 0.193 | 0.000 |
| simulation-campaign-v15.csv | Public-interest litigation filter | 0.600 | 0.663 | 0.643 | 0.081 | 0.380 | 0.196 | 0.000 |
| simulation-campaign-v15.csv | Retention-election accountability court | 0.600 | 0.664 | 0.638 | 0.082 | 0.395 | 0.202 | 0.068 |
| simulation-campaign-v15.csv | Judicial review with legislative supermajority override | 0.600 | 0.659 | 0.638 | 0.078 | 0.388 | 0.206 | 0.088 |
| simulation-campaign-v15.csv | Nonpartisan commission appointments | 0.599 | 0.658 | 0.637 | 0.078 | 0.381 | 0.202 | 0.000 |
| simulation-campaign-v15.csv | Mandatory written emergency reasoning | 0.598 | 0.661 | 0.638 | 0.049 | 0.380 | 0.206 | 0.000 |
| simulation-campaign-v15.csv | Time-limited legislative override window | 0.598 | 0.657 | 0.638 | 0.075 | 0.389 | 0.204 | 0.083 |
| simulation-campaign-v15.csv | Three-judge panels with en banc correction | 0.598 | 0.663 | 0.632 | 0.078 | 0.379 | 0.201 | 0.000 |
| simulation-campaign-v15.csv | Constitutional remand before invalidation | 0.598 | 0.679 | 0.639 | 0.083 | 0.380 | 0.198 | 0.059 |
| simulation-campaign-v15.csv | Peer recusal + reasoned emergency docket | 0.598 | 0.660 | 0.636 | 0.078 | 0.382 | 0.212 | 0.000 |
| simulation-campaign-v15.csv | Independent recusal enforcement with substitutes | 0.597 | 0.657 | 0.640 | 0.081 | 0.381 | 0.205 | 0.000 |
| simulation-campaign-v15.csv | Constitutional remand with override window | 0.597 | 0.683 | 0.634 | 0.051 | 0.379 | 0.195 | 0.061 |
| simulation-campaign-v15.csv | Randomized merits panels with en banc correction | 0.596 | 0.657 | 0.634 | 0.076 | 0.377 | 0.199 | 0.000 |
| simulation-campaign-v15.csv | Expanded 15-seat court | 0.596 | 0.656 | 0.640 | 0.078 | 0.381 | 0.210 | 0.000 |
| simulation-campaign-v15.csv | Comparative 16-seat constitutional senates | 0.594 | 0.668 | 0.637 | 0.070 | 0.382 | 0.201 | 0.000 |
| simulation-campaign-v15.csv | Constitutional council with concrete-review backstop | 0.594 | 0.668 | 0.639 | 0.077 | 0.386 | 0.205 | 0.070 |
| simulation-campaign-v15.csv | Pre-enactment constitutional council | 0.593 | 0.662 | 0.640 | 0.080 | 0.395 | 0.211 | 0.086 |
| simulation-campaign-v15.csv | Random panels with jurisdiction safeguards | 0.592 | 0.656 | 0.633 | 0.073 | 0.391 | 0.201 | 0.077 |
| simulation-campaign-v15.csv | Judicial electorate selection court | 0.592 | 0.658 | 0.641 | 0.080 | 0.382 | 0.196 | 0.000 |
| simulation-campaign-v15.csv | Stylized current U.S.-like supreme court | 0.585 | 0.650 | 0.638 | 0.239 | 0.411 | 0.236 | 0.000 |
| simulation-campaign-v15.csv | Supreme court with cross-checking constitutional court | 0.584 | 0.656 | 0.627 | 0.067 | 0.401 | 0.198 | 0.000 |
| simulation-campaign-v15.csv | Dual supreme courts with disagreement filter | 0.572 | 0.638 | 0.635 | 0.070 | 0.413 | 0.209 | 0.000 |
| simulation-campaign-v20.csv | No emergency relief without merits review | 0.600 | 0.649 | 0.650 | 0.013 | 0.390 | 0.207 | 0.000 |
| simulation-campaign-v20.csv | 60 percent invalidation threshold | 0.600 | 0.658 | 0.637 | 0.070 | 0.389 | 0.211 | 0.000 |
| simulation-campaign-v20.csv | Automatic merits follow-up for emergency relief | 0.598 | 0.645 | 0.648 | 0.020 | 0.383 | 0.206 | 0.000 |
| simulation-campaign-v20.csv | Constitutional remand before invalidation | 0.598 | 0.676 | 0.640 | 0.082 | 0.385 | 0.199 | 0.058 |
| simulation-campaign-v20.csv | 18-year staggered terms + regular appointments | 0.597 | 0.646 | 0.645 | 0.080 | 0.391 | 0.216 | 0.000 |
| simulation-campaign-v20.csv | Emergency integrity package | 0.597 | 0.648 | 0.649 | 0.019 | 0.384 | 0.201 | 0.000 |
| simulation-campaign-v20.csv | Jurisdiction stripping constrained by rights carveouts | 0.596 | 0.641 | 0.649 | 0.083 | 0.404 | 0.214 | 0.110 |
| simulation-campaign-v20.csv | Nonpartisan commission appointments | 0.596 | 0.652 | 0.644 | 0.084 | 0.391 | 0.209 | 0.000 |
| simulation-campaign-v20.csv | Public-interest litigation filter | 0.595 | 0.650 | 0.651 | 0.082 | 0.389 | 0.204 | 0.000 |
| simulation-campaign-v20.csv | Mandatory written emergency reasoning | 0.595 | 0.653 | 0.639 | 0.050 | 0.387 | 0.211 | 0.000 |
| simulation-campaign-v20.csv | Retention-election accountability court | 0.595 | 0.652 | 0.638 | 0.083 | 0.402 | 0.209 | 0.084 |
| simulation-campaign-v20.csv | Peer recusal + reasoned emergency docket | 0.594 | 0.651 | 0.642 | 0.084 | 0.389 | 0.215 | 0.000 |
| simulation-campaign-v20.csv | Expanded 15-seat court | 0.594 | 0.652 | 0.645 | 0.083 | 0.388 | 0.215 | 0.000 |
| simulation-campaign-v20.csv | Constitutional remand with override window | 0.594 | 0.678 | 0.639 | 0.052 | 0.386 | 0.200 | 0.061 |
| simulation-campaign-v20.csv | Three-judge panels with en banc correction | 0.593 | 0.649 | 0.645 | 0.081 | 0.390 | 0.210 | 0.000 |
| simulation-campaign-v20.csv | Randomized merits panels with en banc correction | 0.593 | 0.653 | 0.640 | 0.082 | 0.387 | 0.203 | 0.000 |
| simulation-campaign-v20.csv | Independent recusal enforcement with substitutes | 0.593 | 0.648 | 0.642 | 0.082 | 0.390 | 0.207 | 0.000 |
| simulation-campaign-v20.csv | Judicial review with legislative supermajority override | 0.592 | 0.647 | 0.643 | 0.085 | 0.407 | 0.216 | 0.095 |
| simulation-campaign-v20.csv | Random panels with jurisdiction safeguards | 0.591 | 0.653 | 0.638 | 0.073 | 0.398 | 0.203 | 0.078 |
| simulation-campaign-v20.csv | Time-limited legislative override window | 0.591 | 0.643 | 0.643 | 0.082 | 0.410 | 0.220 | 0.099 |
| simulation-campaign-v20.csv | Comparative 16-seat constitutional senates | 0.589 | 0.657 | 0.642 | 0.067 | 0.392 | 0.212 | 0.000 |
| simulation-campaign-v20.csv | Pre-enactment constitutional council | 0.588 | 0.657 | 0.644 | 0.086 | 0.408 | 0.216 | 0.089 |
| simulation-campaign-v20.csv | Constitutional council with concrete-review backstop | 0.588 | 0.660 | 0.646 | 0.083 | 0.401 | 0.214 | 0.077 |
| simulation-campaign-v20.csv | Judicial electorate selection court | 0.588 | 0.650 | 0.647 | 0.082 | 0.397 | 0.203 | 0.000 |
| simulation-campaign-v20.csv | Stylized current U.S.-like supreme court | 0.583 | 0.644 | 0.645 | 0.248 | 0.423 | 0.237 | 0.000 |
| simulation-campaign-v20.csv | Supreme court with cross-checking constitutional court | 0.581 | 0.651 | 0.627 | 0.073 | 0.406 | 0.200 | 0.000 |
| simulation-campaign-v20.csv | Dual supreme courts with disagreement filter | 0.568 | 0.626 | 0.641 | 0.071 | 0.421 | 0.212 | 0.000 |
| simulation-campaign-v21-paper.csv | No emergency relief without merits review | 0.619 | 0.677 | 0.645 | 0.008 | 0.351 | 0.181 | 0.000 |
| simulation-campaign-v21-paper.csv | 60 percent invalidation threshold | 0.617 | 0.684 | 0.631 | 0.058 | 0.353 | 0.188 | 0.000 |
| simulation-campaign-v21-paper.csv | Emergency integrity package | 0.617 | 0.682 | 0.648 | 0.014 | 0.353 | 0.178 | 0.000 |
| simulation-campaign-v21-paper.csv | Jurisdiction stripping constrained by rights carveouts | 0.616 | 0.679 | 0.638 | 0.068 | 0.359 | 0.181 | 0.066 |
| simulation-campaign-v21-paper.csv | 18-year staggered terms + regular appointments | 0.616 | 0.678 | 0.635 | 0.065 | 0.353 | 0.193 | 0.000 |
| simulation-campaign-v21-paper.csv | Automatic merits follow-up for emergency relief | 0.615 | 0.677 | 0.644 | 0.013 | 0.350 | 0.190 | 0.000 |
| simulation-campaign-v21-paper.csv | Public-interest litigation filter | 0.614 | 0.678 | 0.646 | 0.066 | 0.355 | 0.179 | 0.000 |
| simulation-campaign-v21-paper.csv | Nonpartisan commission appointments | 0.614 | 0.677 | 0.638 | 0.066 | 0.353 | 0.186 | 0.000 |
| simulation-campaign-v21-paper.csv | Peer recusal + reasoned emergency docket | 0.613 | 0.680 | 0.639 | 0.066 | 0.352 | 0.192 | 0.000 |
| simulation-campaign-v21-paper.csv | Three-judge panels with en banc correction | 0.613 | 0.682 | 0.637 | 0.068 | 0.353 | 0.183 | 0.000 |
| simulation-campaign-v21-paper.csv | Mandatory written emergency reasoning | 0.612 | 0.680 | 0.639 | 0.041 | 0.359 | 0.193 | 0.000 |
| simulation-campaign-v21-paper.csv | Judicial review with legislative supermajority override | 0.611 | 0.677 | 0.639 | 0.069 | 0.365 | 0.191 | 0.066 |
| simulation-campaign-v21-paper.csv | Retention-election accountability court | 0.611 | 0.680 | 0.637 | 0.068 | 0.369 | 0.189 | 0.072 |
| simulation-campaign-v21-paper.csv | Expanded 15-seat court | 0.611 | 0.679 | 0.642 | 0.068 | 0.358 | 0.193 | 0.000 |
| simulation-campaign-v21-paper.csv | Constitutional remand before invalidation | 0.611 | 0.695 | 0.644 | 0.071 | 0.360 | 0.185 | 0.049 |
| simulation-campaign-v21-paper.csv | Randomized merits panels with en banc correction | 0.611 | 0.676 | 0.639 | 0.069 | 0.356 | 0.188 | 0.000 |
| simulation-campaign-v21-paper.csv | Random panels with jurisdiction safeguards | 0.610 | 0.681 | 0.635 | 0.057 | 0.359 | 0.181 | 0.064 |
| simulation-campaign-v21-paper.csv | Time-limited legislative override window | 0.609 | 0.676 | 0.640 | 0.071 | 0.371 | 0.197 | 0.080 |
| simulation-campaign-v21-paper.csv | Independent recusal enforcement with substitutes | 0.609 | 0.678 | 0.638 | 0.067 | 0.356 | 0.187 | 0.000 |
| simulation-campaign-v21-paper.csv | Constitutional remand with override window | 0.608 | 0.698 | 0.635 | 0.041 | 0.353 | 0.182 | 0.050 |
| simulation-campaign-v21-paper.csv | Pre-enactment constitutional council | 0.608 | 0.679 | 0.644 | 0.065 | 0.369 | 0.190 | 0.078 |
| simulation-campaign-v21-paper.csv | Judicial electorate selection court | 0.607 | 0.678 | 0.644 | 0.067 | 0.358 | 0.181 | 0.000 |
| simulation-campaign-v21-paper.csv | Constitutional council with concrete-review backstop | 0.606 | 0.688 | 0.635 | 0.068 | 0.360 | 0.191 | 0.062 |
| simulation-campaign-v21-paper.csv | Comparative 16-seat constitutional senates | 0.605 | 0.684 | 0.633 | 0.057 | 0.353 | 0.186 | 0.000 |
| simulation-campaign-v21-paper.csv | Stylized current U.S.-like supreme court | 0.600 | 0.668 | 0.644 | 0.219 | 0.387 | 0.220 | 0.000 |
| simulation-campaign-v21-paper.csv | Supreme court with cross-checking constitutional court | 0.597 | 0.677 | 0.626 | 0.055 | 0.376 | 0.184 | 0.000 |
| simulation-campaign-v21-paper.csv | Dual supreme courts with disagreement filter | 0.586 | 0.659 | 0.636 | 0.057 | 0.386 | 0.191 | 0.000 |
| simulation-campaign-v5.csv | No emergency relief without merits review | 0.602 | 0.643 | 0.636 | 0.012 | 0.390 | 0.208 | 0.000 |
| simulation-campaign-v5.csv | 18-year staggered terms + regular appointments | 0.600 | 0.643 | 0.639 | 0.078 | 0.398 | 0.216 | 0.000 |
| simulation-campaign-v5.csv | 60 percent invalidation threshold | 0.598 | 0.650 | 0.623 | 0.068 | 0.392 | 0.215 | 0.000 |
| simulation-campaign-v5.csv | Emergency integrity package | 0.598 | 0.643 | 0.639 | 0.018 | 0.385 | 0.197 | 0.000 |
| simulation-campaign-v5.csv | Constitutional remand before invalidation | 0.598 | 0.673 | 0.631 | 0.077 | 0.393 | 0.201 | 0.070 |
| simulation-campaign-v5.csv | Automatic merits follow-up for emergency relief | 0.598 | 0.635 | 0.642 | 0.018 | 0.393 | 0.213 | 0.000 |
| simulation-campaign-v5.csv | Public-interest litigation filter | 0.598 | 0.650 | 0.636 | 0.076 | 0.393 | 0.203 | 0.000 |
| simulation-campaign-v5.csv | Jurisdiction stripping constrained by rights carveouts | 0.597 | 0.639 | 0.634 | 0.078 | 0.408 | 0.212 | 0.112 |
| simulation-campaign-v5.csv | Mandatory written emergency reasoning | 0.596 | 0.646 | 0.629 | 0.048 | 0.393 | 0.214 | 0.000 |
| simulation-campaign-v5.csv | Three-judge panels with en banc correction | 0.596 | 0.647 | 0.638 | 0.080 | 0.399 | 0.211 | 0.000 |
| simulation-campaign-v5.csv | Nonpartisan commission appointments | 0.596 | 0.640 | 0.637 | 0.077 | 0.399 | 0.209 | 0.000 |
| simulation-campaign-v5.csv | Peer recusal + reasoned emergency docket | 0.595 | 0.646 | 0.630 | 0.074 | 0.389 | 0.213 | 0.000 |
| simulation-campaign-v5.csv | Retention-election accountability court | 0.595 | 0.644 | 0.627 | 0.076 | 0.408 | 0.212 | 0.106 |
| simulation-campaign-v5.csv | Constitutional remand with override window | 0.595 | 0.670 | 0.631 | 0.046 | 0.395 | 0.198 | 0.076 |
| simulation-campaign-v5.csv | Independent recusal enforcement with substitutes | 0.593 | 0.641 | 0.636 | 0.078 | 0.396 | 0.211 | 0.000 |
| simulation-campaign-v5.csv | Expanded 15-seat court | 0.593 | 0.644 | 0.626 | 0.075 | 0.391 | 0.217 | 0.000 |
| simulation-campaign-v5.csv | Time-limited legislative override window | 0.592 | 0.638 | 0.632 | 0.077 | 0.413 | 0.217 | 0.113 |
| simulation-campaign-v5.csv | Randomized merits panels with en banc correction | 0.592 | 0.645 | 0.631 | 0.081 | 0.396 | 0.214 | 0.000 |
| simulation-campaign-v5.csv | Random panels with jurisdiction safeguards | 0.592 | 0.645 | 0.630 | 0.070 | 0.402 | 0.202 | 0.098 |
| simulation-campaign-v5.csv | Judicial review with legislative supermajority override | 0.591 | 0.635 | 0.636 | 0.079 | 0.412 | 0.221 | 0.112 |
| simulation-campaign-v5.csv | Comparative 16-seat constitutional senates | 0.591 | 0.655 | 0.628 | 0.068 | 0.394 | 0.211 | 0.000 |
| simulation-campaign-v5.csv | Constitutional council with concrete-review backstop | 0.591 | 0.657 | 0.632 | 0.075 | 0.402 | 0.209 | 0.092 |
| simulation-campaign-v5.csv | Judicial electorate selection court | 0.590 | 0.641 | 0.638 | 0.074 | 0.396 | 0.206 | 0.000 |
| simulation-campaign-v5.csv | Pre-enactment constitutional council | 0.589 | 0.645 | 0.638 | 0.078 | 0.409 | 0.214 | 0.100 |
| simulation-campaign-v5.csv | Stylized current U.S.-like supreme court | 0.583 | 0.638 | 0.629 | 0.242 | 0.426 | 0.239 | 0.000 |
| simulation-campaign-v5.csv | Supreme court with cross-checking constitutional court | 0.579 | 0.648 | 0.610 | 0.068 | 0.419 | 0.204 | 0.000 |
| simulation-campaign-v5.csv | Dual supreme courts with disagreement filter | 0.570 | 0.620 | 0.631 | 0.067 | 0.422 | 0.210 | 0.000 |
| simulation-manipulation-stress.csv | No emergency relief without merits review | 0.620 | 0.673 | 0.648 | 0.007 | 0.358 | 0.183 | 0.000 |
| simulation-manipulation-stress.csv | 18-year staggered terms + regular appointments | 0.620 | 0.676 | 0.642 | 0.061 | 0.355 | 0.193 | 0.000 |
| simulation-manipulation-stress.csv | 60 percent invalidation threshold | 0.617 | 0.678 | 0.630 | 0.056 | 0.350 | 0.188 | 0.000 |
| simulation-manipulation-stress.csv | Jurisdiction stripping constrained by rights carveouts | 0.616 | 0.673 | 0.637 | 0.063 | 0.365 | 0.186 | 0.085 |
| simulation-manipulation-stress.csv | Automatic merits follow-up for emergency relief | 0.616 | 0.675 | 0.638 | 0.013 | 0.346 | 0.189 | 0.000 |
| simulation-manipulation-stress.csv | Emergency integrity package | 0.616 | 0.678 | 0.644 | 0.013 | 0.352 | 0.178 | 0.000 |
| simulation-manipulation-stress.csv | Public-interest litigation filter | 0.615 | 0.678 | 0.643 | 0.066 | 0.356 | 0.180 | 0.000 |
| simulation-manipulation-stress.csv | Retention-election accountability court | 0.614 | 0.675 | 0.638 | 0.065 | 0.367 | 0.189 | 0.071 |
| simulation-manipulation-stress.csv | Nonpartisan commission appointments | 0.614 | 0.674 | 0.635 | 0.064 | 0.354 | 0.187 | 0.000 |
| simulation-manipulation-stress.csv | Constitutional remand before invalidation | 0.613 | 0.698 | 0.634 | 0.065 | 0.353 | 0.180 | 0.052 |
| simulation-manipulation-stress.csv | Mandatory written emergency reasoning | 0.613 | 0.675 | 0.635 | 0.041 | 0.356 | 0.193 | 0.000 |
| simulation-manipulation-stress.csv | Judicial review with legislative supermajority override | 0.613 | 0.674 | 0.640 | 0.066 | 0.365 | 0.192 | 0.074 |
| simulation-manipulation-stress.csv | Time-limited legislative override window | 0.613 | 0.672 | 0.641 | 0.064 | 0.369 | 0.190 | 0.081 |
| simulation-manipulation-stress.csv | Three-judge panels with en banc correction | 0.612 | 0.678 | 0.637 | 0.067 | 0.359 | 0.191 | 0.000 |
| simulation-manipulation-stress.csv | Peer recusal + reasoned emergency docket | 0.612 | 0.676 | 0.639 | 0.070 | 0.361 | 0.195 | 0.000 |
| simulation-manipulation-stress.csv | Expanded 15-seat court | 0.612 | 0.673 | 0.639 | 0.061 | 0.354 | 0.195 | 0.000 |
| simulation-manipulation-stress.csv | Randomized merits panels with en banc correction | 0.612 | 0.678 | 0.639 | 0.067 | 0.361 | 0.188 | 0.000 |
| simulation-manipulation-stress.csv | Independent recusal enforcement with substitutes | 0.611 | 0.672 | 0.644 | 0.065 | 0.363 | 0.191 | 0.000 |
| simulation-manipulation-stress.csv | Constitutional remand with override window | 0.611 | 0.697 | 0.633 | 0.036 | 0.352 | 0.175 | 0.051 |
| simulation-manipulation-stress.csv | Random panels with jurisdiction safeguards | 0.610 | 0.675 | 0.635 | 0.057 | 0.366 | 0.182 | 0.078 |
| simulation-manipulation-stress.csv | Pre-enactment constitutional council | 0.610 | 0.683 | 0.639 | 0.064 | 0.369 | 0.190 | 0.066 |
| simulation-manipulation-stress.csv | Constitutional council with concrete-review backstop | 0.608 | 0.684 | 0.634 | 0.064 | 0.358 | 0.186 | 0.063 |
| simulation-manipulation-stress.csv | Judicial electorate selection court | 0.607 | 0.675 | 0.642 | 0.066 | 0.362 | 0.185 | 0.000 |
| simulation-manipulation-stress.csv | Comparative 16-seat constitutional senates | 0.607 | 0.680 | 0.633 | 0.055 | 0.359 | 0.186 | 0.000 |
| simulation-manipulation-stress.csv | Stylized current U.S.-like supreme court | 0.601 | 0.667 | 0.639 | 0.206 | 0.384 | 0.219 | 0.000 |
| simulation-manipulation-stress.csv | Supreme court with cross-checking constitutional court | 0.599 | 0.676 | 0.620 | 0.054 | 0.374 | 0.183 | 0.000 |
| simulation-manipulation-stress.csv | Dual supreme courts with disagreement filter | 0.589 | 0.657 | 0.637 | 0.058 | 0.384 | 0.192 | 0.000 |
