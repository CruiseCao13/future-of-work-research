# Evidence on mobility, time and opportunity

22 December 2026 · Exploratory studies · Data snapshot 2026-12-22, releases and published schedules specified below

Use `python -m src.mobility.analyse` after the phase I advertising tables, then `python -m pytest -q tests/test_mobility.py` and `Rscript --vanilla src/mobility/verify.R`. The offline inputs are [checksum tracked](../data/metadata/mobility_hashes.csv). [Source register](../data/metadata/mobility_sources.csv) · [Claim register](../data/metadata/mobility_claims.csv) · [Code](../src/mobility/analyse.py).

The hypotheses below describe exploratory contrasts. They were developed while inspecting the sources. There is no preregistration or pooled statistical test. For checksum verification, distinguish the original linked-census publication PDF from the separately hashed transcription of Table VI. The author abstracts used for historical context were read through the OpenAlex records identified in the registry. Treat their conclusions as author reports. Some direct bulk downloads returned access restrictions. Published web tables and programme fee schedules were read through their public pages, without storing or redistributing protected originals.

## EXP-023 · Can opportunities for new entrants mask losses for incumbents?

**Prediction.** Stable employment for later entrants can coexist with weaker job persistence among incumbents. The descriptive alternative is that occupational transitions leave both groups intact. A second test asks whether looking only at established businesses materially alters recorded survival.

**Method.** Extract the eight interaction estimates and corresponding city-clustered errors from Feigenbaum and Gross (2024), Table VI A. Compare two sets of fixed effects and recover pointwise 95% intervals by normal approximation from rounded published values. These are estimates conditional on continued employment, without adjustment for multiple subgroup comparisons. Compare the authors' separate evidence about later entrants. Then transcribe March counts expressed as percentages from all three BLS 2013 establishment cohort table panels for seven selected sectors and the total. With S denoting the published percentage still operating, compute 100 × (1 − S_end / S_start). Preserve the age-ten wholesale table value. The accompanying text appears to cite age nine.

**Executed.** The two all-age intervals exclude zero in the negative direction. One older subgroup interval includes zero. Information businesses had 29.1% survival to age ten from entry and 65.7% conditional on reaching age five. The establishment, operator and entrant analyses concern different populations. No ownership effects or transition probabilities for individuals can be inferred. [Report 26](../reports/26-historical-upward-mobility.md)

## EXP-024 · Can credential costs be recovered before the market changes?

**Prediction.** Fee class, duration and lag to a paid transition can alter a decision even when the skill bundle is unchanged. The comparison assumes continued work as the baseline. Reject feasibility within a window when time runs out or a proposed monthly gain is below the required threshold. No success rate is assumed.

**Method.** Take NUS AY2027/28 regular admission charges for two programmes, three fee groups and two course loads. Zero instalments mean no additional tuition billed in the corresponding column. Acceptance is part of tuition. Recheck all totals. Vary minimum and maximum duration, zero or six extra months, annual erosion of zero or 10%, and 1, 3, 5, 10 or 20 years from enrolment. Full-time cases additionally compare zero with S$3,000 of foregone monthly spendable income through search. All assumed amounts and rates are stress parameters in constant purchasing power. Discounting is zero. Divide total cost by the sum of remaining monthly gain factors. Missing hurdle means no earning window. The 720 combinations carry no weights.

**Checks on external validity.** Compare 18 illustrative Singapore bachelor's programme titles at five institutions in 2022–24. Exact names are required within institution, irrespective of administrative school. Missing names stay missing. The sample was selected using the last year, so it excludes disappearing courses. Recalculate the number of employer segments mentioning each of 81 terms in the first hiring wave. Require at least two employer labels, then three. Repeat for strict location, technical titles and removal of financial technology plus trading and investment boards. One reference per employer suffices. Each segment receives one vote.

**Executed.** Two years of part-time study plus a six-month delay raises the statistics list-price five-year cash hurdle from S$1,453 to S$1,744 per month before erosion. Equal pay medians coexist with unequal access. Python and SQL span several employer segments, but a steeper requirement weakens some vendor signals. No earnings premium or observed depreciation rate is identified. Compare the distinct timing assumptions in [EXP-028](../reports/43-economic-mobility-simulation.md). [Report 40](../reports/40-education-return-on-investment.md) · [Report 41](../reports/41-skills-depreciation-and-human-capital.md)

## EXP-025 · Do gross purchasing-power comparisons preserve the order after personal deductions?

**Descriptive null.** Each pair retains its order. Extract nine target economies from OECD Taxing Wages 2026, Table 1.3, national average earnings in 2025, single worker without children. Apply the combined personal rate to earnings in purchasing-power-equivalent US dollars. Compare every unordered pair. A conservative rounding bound is 0.0005 times the sum of the two gross figures plus one dollar for rounded gross amounts. Use absolute monthly gaps to test sensitivity to extra costs, without assuming actual expenditure. The official work-route review is a separate access screen.

**Executed.** Five of 36 pairs reversed. None of the post-deduction differences is within the rounding bound. Four reversals share one country, so these cannot serve as independent trials. Changes in housing, health cover, transfers, local rules or work hours could move the result again. No cross-country career ranking was attempted. [Report 42](../reports/42-international-labour-mobility.md)

## Numerical checks

The independent R implementation recomputes eight intervals, 40 conditional exit contrasts, 720 thresholds using the closed-form geometric series, 36 pair differences and both employer cutoffs for five terms in the strict sample. Six-place decimal output is checked within 0.00000051, with exact missingness. Numerical agreement verifies the transformations, not the accuracy of source estimates. No external peer review is claimed.
