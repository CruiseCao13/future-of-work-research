# 44 · Which choice survives a change in priorities?

22 December 2026 · EXP-029 · US ranking diagnostic and Singapore decisions

## The old ranking answered several questions at once

The [first exercise](21-occupational-comparison.md) compared 115 eligible US categories. Its typical rank span was 59 places. A below-degree threshold receives as much weight as a continuous measure of pay in the balanced case. It treats every sub-degree category alike and can favour work requiring a long apprenticeship. Growth and openings can also reward the same expansion twice.

We fixed the same 115 observations, changed each criterion's weight to zero or six times the weight of each other criterion and reranked. The latter makes its share 60%. Ties share the best occupied rank. These are preferences, independent of measurement error.

| Criterion removed | Median absolute rank change | Original top ten retained |
|---|---:|---:|
| Median wage | 11 | 5 |
| Projected openings | 14 | 8 |
| Projected growth | 14 | 5 |
| Education threshold | 30 | 2 |
| Previous related work indicator | 6 | 8 |

The education discontinuity was particularly influential. Giving pay 60% moves the median category by 32 ranks. The [input table](../tables/comparison_inputs.csv) and [weight audit](../tables/opportunity_weights.csv) expose which preference changed. Removing a criterion tests sensitivity to unavailable evidence. It does not recover a missing value.

## Dominance and minimax regret

For each of the five [original schemes](../methodology/scoring-framework.md), subtract an occupation's utility from the best feasible utility in that scheme. Take the maximum of those losses for each occupation, then minimise it. All schemes have a 0–100 scale. Differences measure distance in constructed points, with no dollar interpretation. The first study's Pareto test eliminates any row weakly worse on all five criteria and strictly worse on at least one. A dominated option can tie another on worst loss, so check both columns.

Electrical power-line installers and repairers have the smallest worst loss, about 9.7 points. If no more than short-term workplace training is feasible, the leader disappears. Recomputing the best utility separately within each scheme using only the 67 surviving alternatives gives aerospace engineering and operations technologists and technicians the smallest worst loss, about 19.4 points. BLS workplace training duration omits pre-employment schooling. Neither occupation is established as a Singapore entry choice.

## Separate decisions for different participants

| Participant | First comparisons, in order of the stated objective | Evidence still needed |
|---|---|---|
| New entrant | The US entry scheme puts power-line installation then industrial machinery mechanics first. In Singapore start by testing merchant operations or software support if training must fit employment. | Unrestricted hours, actual junior offers, training places and work rights |
| Experienced specialist | The pay-heavy US scheme places software development then computer hardware engineering first. A worker with equipment experience should check local facilities roles before assuming these skills transfer. | Actual offers net of travel, on-call time and foregone progression |
| Low-capital operator | First test scope comparison, then energy screening. The first has a runnable public input and output. The second needs a site partner before savings are testable. | Customer conversion, repeat margin and liability. No profit ranking |
| Long-term investor | Withhold a return ranking. Compare cash conversion after maintenance investment before relying on operating margin. | Purchase price, required reinvestment, risk and cost of capital |
| International mover | Check lawful entry and licence recognition before disposable income. No destination ordering clears the full screen. | Matched role, household, hours, rent, healthcare, language and sponsor willingness |

## Ten separate questions for the Singapore case

Market entry requires an explicit admissible route. Measure income growth from a feasible offer, resilience from repeated demand across windows and capital from [cash retained](43-economic-mobility-simulation.md). Test entrepreneurial optionality with a second paying buyer, mobility with recognised qualifications and time with a calendar. Set downside to the unrecoverable commitment under failure. Measure AI leverage through minutes and errors against a manual process. For ownership, document which data, distribution rights and code can legally be reused.

The [route ledger](../tables/opportunity_routes.csv) keeps missing evidence blank. When eligibility is unknown, suspend that decision. Do not replace these ten dimensions with the five US proxies. [Rank and regret table](../tables/opportunity_regret.csv) · [Computations](../src/opportunity/economics.py) · [BLS Table 1.2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.Htm)
