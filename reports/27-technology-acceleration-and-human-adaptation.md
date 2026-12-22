# 27 · Can a skill earn its cost before the work changes?

22 December 2026 · Singapore · EXP-028 · Conditional stress test

## The timing problem

A short commercial window rewards a fast test, but the fastest route may never open the target occupation. Even a free course can consume the entire window. Count months from the decision, including education, a search and the time spent acquiring practical experience before a gain begins. [Report 40](40-education-return-on-investment.md) uses a faster educational path. Here we deliberately model an employed learner with less time.

| Clock | Definition | Work sample | Applied course | Part-time statistics MSc |
|---|---|---:|---:|---:|
| Training | Assumed months, roughly five hours a week | 3 | 12 | 48 |
| Market entry | Search after study, months | 2 | 3 | 3 |
| Experience | Months to full benefit after entry | 1 | 3 | 3 |
| First full benefit | Month from start | 7 | 19 | 55 |
| Technology | Last month with an incremental payoff | 12, 36, 60, 120 or 240 | Same | Same |

The postgraduate duration is the long end of a [published part-time schedule](../data/snapshots/mobility_fees.csv). The 960 hours are a constraint for testing feasibility, with no assertion that they suffice to finish the degree. For the other paths even the durations are design choices. If the assessed timetable needs more hours than can be protected alongside work, mark the option infeasible before comparing pay.

## What happens as the clock shortens?

The economic hurdle includes S$20 for each study hour as a sensitivity assumption. Using the [path inputs](../data/metadata/opportunity_paths.csv), the monthly additional disposable income needed to recover the cost is as follows, rounded to dollars.

| Time before incremental earnings end | Work sample | Course | MSc with conditional support | MSc list price |
|---|---:|---:|---:|---:|
| 1 year | 217 | No earning months | No earning months | No earning months |
| 3 years | 43 | 350 | No earning months | No earning months |
| 5 years | 24 | 150 | 6,960 | 11,920 |
| 10 years | 11 | 62 | 633 | 1,084 |
| 20 years | 6 | 28 | 225 | 385 |

An extra six months of waiting removes every payment in the five-year MSc case. For someone learning within an existing job, overlapping the search or earning earlier could reverse this result. A binding qualification requirement can also make a short demonstration worthless as a substitute.

## Acceleration is a hypothesis

Adoption, technical capability and the withdrawal of wage premiums follow different clocks. [Singapore firm survey evidence](20-scenario-analysis-2036.md) measures adoption. [Historical evidence](../experiments/mobility.md) cautions against extrapolating diffusion into individual adjustment. A one-year expiry can represent cheap replication, a change of platform or loss of a client. A hypothetical singularity that changes the feasibility of work or the price system invalidates the fixed-income model. It supplies no date or probability.

**Decision rule.** Before taking on irreversible fees, obtain a current role specification or an assessment rubric, test a representative task and check the time budget against the actual course calendar. Revisit after each quarter with observed interview feedback. Preserve general skills if the specific tool loses its premium.

[Threshold calculations](../tables/opportunity_thresholds.csv) · [Stress grid](../tables/opportunity_simulation.csv) · [Model code](../src/opportunity/economics.py)
