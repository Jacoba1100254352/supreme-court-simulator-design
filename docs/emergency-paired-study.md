# Paired emergency study

Run `make paired-emergency` with JDK 21 or newer and Python 3.10 or newer. The original specification is in [the dated plan](emergency-analysis-plan-v1.md). All counts concern generated courts and matters. No observed U.S. application, justice, lower court or litigant enters the outcome calculation.

## What is paired

Each of 13 seeds starts 60 histories in each of eight fixed environments. Each history has 48 matters. The environment index starts at zero in `emergency-environments-v1.csv` order. Add 10,003 times that index to the starting seed. `MatchedRandom.derive` keys each run, then separately the world, initial selection and each matter position. All arms receive the same world, matter objects, candidate pool and selection stream. Stage streams use the matter key and enum ordinal. Recusal and vote draws also use justice identity. Branches may read different amounts of a stage stream. Stored state, choices, replacement membership and legally relevant opportunities can diverge. A changed draw count in one stage cannot displace the next stage's stream.

The Java runner compares full reports after reversing the eight design positions, duplicating the comparator at a different position and running the comparator alone in its original position. It checks all 104 seed/environment combinations, each with 60 replications. It also checks identity of case keys, fixed denominators, agreement of grants and operative stays, and exact replay of original scores. These checks do not establish a model of actual behavior.

`current` is the current-like design. A `_rule` substitutes only the emergency rule. A `_package` takes the corresponding whole catalog design. `writing_only` keeps the open vote, stay and scheduling logic and imposes reasons on emergency procedures. Design-specific behavior, including endogenous responses to a reasoned procedure, can change. This is the closest writing-only comparison. The mandatory-reasoning catalog rule also changes the threshold, the initial merits exclusion and acceleration.

## Reading the outputs

Files below are in `reports/` with prefix `emergency-` and suffix `-v1.csv`. Differences always subtract the comparator at the same weights, except that `feedback_gap` takes the live contrast minus the fixed contrast. For that row the control and alternative columns are the fixed and live differences themselves.

| File stem | Observation and units |
| --- | --- |
| `environments` | Original and normalized weight, replication count, generated matter count, explicit request count. All eight weights happen to be equal. |
| `replications` | One weighted mean disruption score per seed, replication, arm and main setting. Each of the 780 rows combines eight environments. |
| `score-grid` | Mean disruption per generated matter. Settings encode tenths of the original reasons, acceleration and automatic discounts in that order. `no_later` removes the three discounts and all later-event terms. |
| `thresholds` | Joint rescaling fraction bracketing a point-estimate crossing at 0 or ±0.010. Empty brackets mean no crossing on the tested grid. Linear interpolation has no behavioral or legal interpretation. |
| `seed-estimates` | First seed and 12 additional seeds separately, with 60 blocks apiece. |
| `outcomes` | Ratios of pooled totals by risk set. Binary outcomes are proportions. Costs, claimant success, protection, disruption and lower-court compliance are indices. `hypotheticalDays7` is seven times the request relief proportion under a stipulated uniform seven-day duration. Real exposure time is unavailable. |
| `accounting` | Additive decomposition of differences on each arm's original event path. Includes exploratory removals after the planned direct and later-event tests. |

`out/emergency-study/scores.csv` stores sums over the 48 matters for every arm and setting. `fixed` applies a new equation to each original episode with clipping before summing. `live` recomputes all stages and state transitions. Histories with identical active coefficients are reused only where a rule makes the relevant indicator structurally absent. `histories.csv` records sufficient statistics for the full, zero and no-later live runs. Both large files are regenerated locally.

For block b, pool totals across environments with normalized weights. A mean divides by 48. For a ratio q, divide the mean numerator by the mean denominator. Form each arm's block influence (numerator − q × denominator) / mean denominator. Take the sample standard deviation of paired differences of influences and divide by √780. Intervals are estimate ±1.96 standard errors. This permits a zero denominator in an individual block. It accounts for shared inputs, repeated matters within a simulated court and variable numbers of requests. It excludes real-world sampling, model and parameter uncertainty. The largest full/zero primary half-width was 0.000719 rounded up. The prespecified extension was unnecessary.

## Risk sets and interpretation

`cases` includes every generated matter, including screened and untriggered matters. Those contribute zero to emergency disruption. `requests` is the pretreatment subset whose generator label is stay, injunction or vacatur. It includes requests that never trigger a procedure. `outside` is the complement. The stylized emergency trigger may fire outside the explicit request subset. `outsideRelief` divides those grants by all matters, while `reliefOutside` divides by the complement alone. `triggered` includes application-only, response and expiry stages. Conditioning on that status selects on the rule and prior events. An episode without interim relief need not be a denial. `reviewed` is the model's same-matter merits flag, `invalidations` its modeled invalidations. Later certification or argument is distinct from a later disposition. `affirmed` and `reversed` are branch labels. `reasons` records the modeled reasoned procedure, `explanations` the broader explanation flag, and `disagreements` an indication of a public disagreement. None resolves the authorship of a real writing.

The claimant denominator requires a rights burden of at least 0.45. `success` uses all matters, `successGivenClaim` only claimants. The original code gives full credit to invalidation or shadow relief, then 0.35 for settlement or 0.55 for constitutional remand. `equalGivenClaim` assigns all claimant stays the same full credit, without changing later behavior. For the written-rule comparison the sign reverses under that coding. `requestSuccess` and `requestSuccessGivenClaim` have the analogous request denominators.

The fixed decomposition first removes the three direct credits, then reversal and other later-event terms, then the 0.18 shadow-stage surcharge, then the 0.16 extra charge for actual relief (0.12 + 0.06 instead of 0.02). After removal of discounts and later terms the score lies between zero and 0.92, so subtracting the last two charges is exact. The final residual includes case characteristics and 0.02 per triggered episode. Scores already used to evolve the original path stay in that history. The last two removals are additional accounting checks, not newly fitted behavioral simulations. No weight-independent social welfare measure is claimed.
