# 05 · Pay ranges in Singapore's technical occupations

Last updated 22 December 2026 · June 2025 resident wage data · December 2026 hiring sample

## Does a higher occupational median indicate a better entry offer?

The wage distributions overlap substantially. The data scientist median was S$1,390 a month above the data engineer median. The middle half of both groups overlapped from S$7,857 to S$11,400. Entry pay cannot be recovered from these distributions.

## Population and method

MOM combines its Occupational Wage Survey with administrative records for private establishments with at least 25 employees. We retain all 523 published labels. Gross monthly wages include regular cash allowances, commissions and overtime before employee CPF and tax. Basic figures exclude those additions. Neither includes employer CPF, bonuses or equity. Compare percentiles within the same population and month, in nominal SGD. A difference of medians is not a median worker-level allowance.

| Occupation | Gross P25 | Gross P50 | Gross P75 | Basic P50 |
|---|---:|---:|---:|---:|
| AI / machine learning engineer | 8,000 | 10,700 | 14,046 | 10,300 |
| Data scientist | 7,857 | 10,111 | 13,727 | 9,522 |
| Automation engineer | 6,694 | 10,019 | 15,482 | 9,972 |
| Operations research analyst | 7,114 | 9,600 | 13,398 | 9,055 |
| Data engineer | 6,351 | 8,721 | 11,400 | 8,551 |
| Software developer | 5,994 | 7,808 | 11,092 | 7,605 |
| Rolling stock engineer | 5,427 | 6,146 | 7,176 | 6,111 |
| Statistical officer / data analyst | 4,561 | 5,869 | 7,375 | 5,694 |

![Gross wage interquartile intervals and medians](../figures/sg_wages.png)

Across labels the [unweighted median of the medians](../tables/sg_wage_summary.csv) is S$4,534, with quartiles at S$3,086 and S$6,897. A small specialist category gets the same weight as a large occupation. No national worker median is inferred. The [full table](../tables/sg_wages.csv) also gives the within-label gross interquartile range. Automation engineering spans S$8,788 compared with S$1,749 for rolling stock engineers. Experience, seniority, industry and employer mix could all account for dispersion.

## Disclosure and selection

In the [ad sample](04-job-posting-analysis.md), only eight of 1,017 ads disclosed explicit annual base figures and six came from one firm. Broadening the definition to hourly, monthly and other recorded SGD amounts gives 22. Multiplying an hourly figure by assumed hours or treating target earnings as guaranteed pay would change the estimand. We therefore withhold the proposed salary model. Silence does not establish low pay. The sample may miss local platforms with quite different disclosure rules.

## Conclusion and references

Use the distributions as evidence about incumbent pay. Neither a premium for any skill nor likely entry compensation follows. A defensible next comparison would stratify an independently collected sample by occupation, level, hours, employer and pay basis. [Graduate salaries](17-education-and-credentials.md) condition on finding qualifying work and use another population.

[MOM resident occupational wages, June 2025](https://data.gov.sg/datasets/d_9917e751f7498502f70052a940a3f312/view), notes 1–6 and occupation rows · [SQL summary](../sql/wage_summary.sql) · [EXP-003](../experiments/hiring.md) · [International comparability](03-international-comparison.md)
