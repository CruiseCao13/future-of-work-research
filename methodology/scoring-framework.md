# What a preference ranking can answer

Last updated 22 December 2026

**Question.** Which US occupational categories offer different trade-offs between published wages, projected demand, and two typical entry conditions? This exercise tests sensitivity to priorities. It cannot estimate the chance of getting hired, individual pay, occupational resilience or the value of a specific degree.

Inspect [raw measurements](../tables/comparison_inputs.csv) first, followed by [criterion values and ranks](../tables/comparison_sensitivity.csv). All five inputs come from [BLS Table 1.2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.Htm). The projected columns depend on BLS assumptions. Only the base specification excludes them.

## Eligibility

Include business and finance (13), computer and mathematical (15), architecture and engineering (17), and installation, maintenance and repair (49). These groups cover both desk and field work in the study. Require a base .00 match in the [US occupational directory](../data/snapshots/comparison_onet.csv), at least 10,000 jobs in 2025, a non-residual label excluding titles ending in “all other”, and complete data for the five inputs. The threshold restricts comparisons to larger labour markets. It provides no statistical assurance. Never replace missing data with zero or rank the 50 narrower proxy titles as distinct occupations.

## Measurements and judgement

| Dimension | Evidence and direction | Confidence and boundary |
|---|---|---|
| Current demand | Employment stock shown as scale only | High for published estimate, weak proxy for vacancies |
| Historical growth | Needs longitudinally consistent code series | Unscored |
| Future resilience | Projected net growth (%) and average annual openings (thousands), higher preferred | Conditional outlook, no crisis resilience measure. Openings include exits and transfers |
| Compensation | 2025 US median annual wage in dollars, higher preferred | Published occupation estimate, excludes self-employment, says little about starting pay |
| Compensation trajectory | Needs longitudinal real compensation | Unscored |
| Entry accessibility | Needs applicant and offer counts by career stage | Unscored |
| Education barrier | One when typical entry education is below a bachelor’s degree, otherwise zero | High for coding, weak for specific entry rules |
| Experience barrier | One when related occupation experience is “None”, otherwise zero | High for coding, weak for firm-specific hiring. No experience in another occupation does not rule out internships |
| Transferability | Paired skills for selected proxies | Unscored outside pairwise diagnostics |
| AI complementarity | Needs implemented productivity evidence | Unscored |
| Automation exposure | US work context shown separately | Existing automation differs from future task exposure |
| International mobility | Requires jurisdiction-specific crosswalks and authorisation | Unscored |
| Industry diversification | Needs employment shares by industry | Unscored |
| Employer concentration | Needs broad firm-level coverage | Unscored |
| Regulatory barriers | Needs local licensing details | Unscored |
| Cyclicality | Needs repeated observations through contractions | Unscored |
| Career progression | Needs longitudinal job moves | Unscored |
| Entrepreneurship | Self-employment alone cannot measure returns | Unscored |
| Learning investment | Training classification used in separate filter | Time and cost unknown |
| Evidence quality | Completeness and size gate | Exclusion only, no compensating points |

Unscored dimensions receive zero weight and no imputed measurement. For the three continuous inputs compute (ascending average rank − 1) / (eligible count − 1). The result is relative and erases differences in magnitude. Each binary input retains 0 or 1. Multiply by these illustrative percentage weights and sum. The highest score receives rank 1. Ties share the better position, with gaps afterwards. Stored decimals enable calculation checks only.

| Scheme | Wage | Openings | Growth | Below bachelor | No related experience |
|---|---:|---:|---:|---:|---:|
| Balanced | 20 | 20 | 20 | 20 | 20 |
| Pay | 60 | 10 | 10 | 10 | 10 |
| Entry | 10 | 10 | 10 | 35 | 35 |
| Expansion | 10 | 20 | 50 | 10 | 10 |
| Observed base | 50 | 0 | 0 | 25 | 25 |

The equal-weight scheme implicitly gives 40% to projected demand. Growth also enters openings, so these criteria overlap. Entry weights can favour roles requiring lengthy workplace training. Across the five schemes report maximum minus minimum rank and the count of top-ten appearances. A Pareto-efficient row has no competitor at least as good on all five criteria and strictly better on one. Frontier membership depends on this candidate set.

## Falsification and scenarios

1. Raise the base employment threshold to 50,000 and rerank from scratch.
2. Keep balanced scores but restrict comparison to occupations where BLS assigns no on-the-job training or only short-term training. The filter cannot capture tuition, physical suitability or licensing.
3. Under a slowdown stress case, set net job growth to zero and hold implied annual separations fixed. Approximate these as published annual openings minus one tenth of the published decade change, floored at zero after rounding. Rerank those openings and weight the remaining four criteria equally. Both exits and transfers could change in a real recession. This exercise isolates one mechanism. Its results do not forecast a recession.
4. Do not assign sector-specific shocks for AI or trade scenarios without evidence of elasticities. Compare the conditional outlook and slowdown ranks only.

The [Python checks](../tests/test_comparison.py) recompute average ranks by pairwise comparison and verify every balanced score to 0.00000001 points, including ties. No score receives a population confidence interval. The weights encode preferences, not estimated parameters.

## Independent numerical audit

Run `Rscript --vanilla src/comparison/verify.R` from the repository root. The [base R implementation](../src/comparison/verify.R) reconstructs the candidate set, ordinal inputs, score matrix, Pareto frontier and stress case from the snapshots. In the December edition the maximum absolute discrepancy across 575 scores was 0.000000491 points after CSV rounding, below the 0.000001 tolerance. All five sets of ranks, the slowdown ranks and all frontier flags agreed exactly. The same check covers projected openings in declining categories (tolerance 0.00000001 thousand) and the rank correlation for existing automation (tolerance 0.0000000001).

For market calculations the script independently computes labour force growth using log differences. The largest difference was 0.0000000419 percentage points against the output tolerance of 0.0000001. For the national price index it was 0.00000468 points against 0.00001. All six 2021 earnings conversions were within half the last published decimal unit (0.0005). Matching the same source with a second program checks arithmetic only.
