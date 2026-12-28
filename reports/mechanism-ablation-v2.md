# Mechanism Ablation v2

Pairwise comparisons that change one institutional mechanism at a time where the catalog permits a close proxy.

## Run Configuration

- runs per pair/case: 60
- cases per run: 48
- base seed: 20260501
- mechanisms: 25
- stress cases: 8
- legislative input: simulation-campaign-v21-paper.csv

Positive deltas improve higher-better metrics. Negative deltas improve lower-better diagnostics such as partisan alignment, shadow abuse, conflict, and administrative cost.

## Weighted Mechanism Summary

| Mechanism | Base -> Variant | Directional | Legal | Rights | Shadow | Conflict | Lower-court compliance | LC resistance | Enforcement | Gov. noncomp. | Emerg. opp. | Emerg. downstream | Precedent durability | Admin cost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Invalidation threshold | `current-us-like` -> `supermajority-review` | 0.017 | 0.025 | -0.025 | -0.225 | -0.041 | 0.022 | -0.010 | 0.008 | -0.040 | -0.170 | -0.071 | 0.091 | 0.040 |
| Emergency restraint | `current-us-like` -> `emergency-restraint-court` | 0.015 | -0.018 | -0.000 | -0.314 | -0.036 | 0.028 | -0.015 | 0.017 | -0.017 | -0.224 | -0.156 | 0.013 | 0.084 |
| Term regularization | `current-us-like` -> `term-limited-balanced` | 0.014 | 0.009 | -0.018 | -0.214 | -0.042 | 0.022 | -0.010 | 0.010 | -0.029 | -0.154 | -0.103 | 0.049 | 0.042 |
| Automatic merits follow-up | `current-us-like` -> `automatic-merits-follow-up` | 0.012 | -0.018 | -0.003 | -0.301 | -0.044 | 0.030 | -0.015 | 0.017 | -0.029 | -0.205 | -0.144 | 0.006 | 0.097 |
| Mandatory written emergency reasoning | `current-us-like` -> `mandatory-written-emergency-reasoning` | 0.010 | 0.015 | -0.022 | -0.249 | -0.040 | 0.022 | -0.010 | 0.009 | -0.029 | -0.182 | -0.077 | 0.066 | 0.080 |
| Recusal and emergency process | `current-us-like` -> `recusal-and-emergency-reform` | 0.009 | 0.009 | -0.017 | -0.212 | -0.039 | 0.020 | -0.010 | 0.009 | -0.024 | -0.155 | -0.102 | 0.052 | 0.071 |
| Emergency integrity bundle | `current-us-like` -> `emergency-integrity-package` | 0.009 | -0.017 | -0.000 | -0.302 | -0.044 | 0.031 | -0.016 | 0.017 | -0.033 | -0.205 | -0.145 | 0.008 | 0.120 |
| Appointment screening | `current-us-like` -> `nonpartisan-commission` | 0.009 | 0.004 | -0.016 | -0.211 | -0.035 | 0.019 | -0.010 | 0.010 | -0.021 | -0.154 | -0.100 | 0.043 | 0.066 |
| Strong recusal enforcement | `current-us-like` -> `strong-recusal-enforcement` | 0.006 | 0.004 | -0.017 | -0.216 | -0.037 | 0.020 | -0.010 | 0.010 | -0.026 | -0.155 | -0.102 | 0.041 | 0.087 |
| Constitutional remand | `nonpartisan-commission` -> `constitutional-remand` | 0.004 | 0.037 | -0.002 | -0.001 | -0.002 | 0.020 | -0.037 | 0.020 | -0.006 | 0.000 | -0.002 | 0.065 | 0.093 |
| Public-interest litigation filter | `nonpartisan-commission` -> `public-interest-litigation-filter` | 0.002 | 0.007 | 0.006 | -0.001 | -0.003 | 0.002 | -0.001 | 0.000 | -0.003 | 0.000 | -0.002 | 0.016 | 0.025 |
| Accountability election | `nonpartisan-commission` -> `accountability-retention-court` | -0.000 | 0.003 | -0.010 | -0.003 | 0.013 | 0.002 | -0.001 | 0.001 | -0.004 | -0.000 | -0.004 | 0.003 | -0.001 |
| Remand and override-window bundle | `term-limited-balanced` -> `remand-override-window-package` | -0.003 | 0.043 | -0.006 | -0.031 | 0.002 | 0.018 | -0.036 | 0.020 | -0.002 | -0.026 | 0.029 | 0.083 | 0.150 |
| Panel routing | `term-limited-balanced` -> `panel-en-banc` | -0.003 | 0.003 | 0.001 | 0.000 | -0.000 | 0.001 | -0.001 | 0.000 | -0.008 | 0.000 | 0.001 | 0.009 | 0.038 |
| Jurisdiction-stripping constraints | `term-limited-balanced` -> `jurisdiction-stripping-constraints` | -0.004 | -0.005 | 0.000 | 0.001 | 0.015 | -0.001 | 0.001 | 0.030 | 0.016 | -0.000 | 0.001 | -0.001 | 0.022 |
| Randomized merits panels | `term-limited-balanced` -> `randomized-merits-panels` | -0.005 | 0.002 | 0.002 | 0.001 | -0.001 | 0.000 | -0.000 | 0.000 | -0.000 | 0.001 | 0.001 | 0.007 | 0.045 |
| Constitutional council | `nonpartisan-commission` -> `constitutional-council` | -0.006 | 0.012 | -0.001 | -0.002 | 0.015 | 0.007 | -0.002 | 0.045 | 0.001 | -0.000 | -0.002 | 0.019 | 0.082 |
| Court expansion | `term-limited-balanced` -> `expanded-court-fifteen` | -0.006 | 0.000 | -0.000 | 0.001 | -0.001 | 0.000 | -0.000 | -0.000 | -0.003 | -0.000 | 0.002 | -0.008 | 0.035 |
| Legislative override window | `term-limited-balanced` -> `legislative-override-window` | -0.007 | -0.006 | 0.003 | 0.001 | 0.023 | -0.003 | 0.001 | 0.002 | 0.010 | 0.000 | 0.001 | -0.003 | 0.030 |
| Legislative override | `term-limited-balanced` -> `legislative-override` | -0.007 | -0.006 | 0.002 | -0.000 | 0.024 | -0.004 | 0.001 | 0.001 | 0.012 | 0.001 | -0.000 | -0.000 | 0.030 |
| Judicial electorate selection | `nonpartisan-commission` -> `judicial-electorate-selection` | -0.007 | 0.004 | -0.001 | 0.002 | 0.000 | 0.000 | -0.000 | -0.000 | -0.001 | 0.000 | 0.001 | 0.008 | 0.064 |
| Council with concrete-review backstop | `nonpartisan-commission` -> `council-concrete-hybrid` | -0.008 | 0.015 | 0.004 | 0.001 | 0.017 | 0.005 | -0.001 | 0.046 | 0.010 | 0.001 | -0.002 | 0.027 | 0.100 |
| Panel and jurisdiction safeguards | `term-limited-balanced` -> `panel-jurisdiction-safeguards` | -0.008 | 0.011 | -0.009 | -0.007 | 0.012 | -0.002 | 0.001 | 0.027 | 0.008 | -0.015 | 0.035 | 0.039 | 0.071 |
| Cross-checking court | `nonpartisan-commission` -> `cross-checking-courts` | -0.013 | 0.025 | -0.030 | -0.010 | 0.015 | 0.009 | -0.020 | 0.017 | -0.010 | -0.015 | 0.031 | 0.062 | 0.083 |
| Dual-court filter | `nonpartisan-commission` -> `dual-supreme-courts` | -0.030 | -0.024 | -0.004 | -0.010 | 0.028 | -0.008 | 0.002 | -0.003 | 0.001 | -0.016 | 0.032 | -0.043 | 0.119 |
