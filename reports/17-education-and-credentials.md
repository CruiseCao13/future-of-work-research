# 17 · Graduate outcomes and the value of credentials

Last updated 22 December 2026 · Singapore university cohorts 2016–24

## Did pay and access move together?

Among 84 matched programme cells, 79 reported a lower full-time permanent employment rate in 2024 than in 2022. The median paired change was **−8.4 percentage points**. The median change in gross monthly pay among those in qualifying work was **+7.32% nominal and −0.02% real**. The latter is effectively flat at the precision relevant here.

## What is observed?

The six-university Graduate Employment Survey reports rates among graduates in the labour force around six months after examinations. Full-time permanent work requires at least 35 hours per week and includes contracts of at least a year. Gross pay is conditional on such work. If lower-paid graduates fail to find jobs, conditional median pay can rise even as the cohort fares worse.

![Matched programme employment and pay changes](../figures/sg_cohorts.png)

Match the university, school and degree after trimming whitespace and standardising missing school codes. Exclude award subgroups marked Cum Laude, flagged or suppressed degree labels, and named law, pharmacy, medicine and architecture programmes to reduce small cells and follow-up timing differences. Require both measures at each endpoint. Each cell has weight one. Divide each pay median by the year's all-items CPI and multiply by 100. Use graduation year for the CPI even where survey month differs. The change in the median is distinct from the median change used here.

| Start to 2024 | Paired cells | Rate falls | Median change, points | Median real pay growth |
|---|---:|---:|---:|---:|
| 2019 | 51 | 39 | −2.9 | +4.75% |
| 2021 | 66 | 53 | −6.3 | +2.53% |
| 2022 | 84 | 79 | −8.4 | −0.02% |
| 2023 | 87 | 63 | −4.2 | +1.24% |
| 2022, relax footnote matching | 99 | 91 | −8.1 | +0.21% |

## Robustness and competing explanations

Dropping one institution at a time puts the 2022 comparison between −10.2 and −7.65 points. Three SUTD pairs have no school name at either endpoint. Without that university the decline is 8.5 points. Its survey month changed in 2024 and the source notes a disrupted 2023 cohort. The relaxed variant strips footnote symbols and allows some small cells. Across the changing set of qualifying programmes, the median rate fell from 88.65% to 80.2%. The raw file has 149 programme rows in 2024, of which 143 report pay. The exact match design loses renamed and newly introduced programmes.

The 2022 cohort entered a tight market. The 2019 contrast is smaller and real pay increased. Sector composition, grade mix, participation and response patterns could change the results. In particular, these are repeated programme observations, with different individuals, and lack a non-graduate comparison. There is no identified effect of generative AI or a causal estimate of the return to a degree.

## What employers say

MOM reports qualifications were not the main hiring determinant for 79.6% of vacancies in 2025 versus 78.8% in 2024. A degree can still function as an initial threshold. An entry-level PMET vacancy in the ministry's September reply uses a minimum offered salary in the S$2,300–5,000 range. Nearly 80% required up to three years of experience. That definition includes experienced hires and can exclude high-paying graduate roles. In the latest release the entry proxy fell from 31,700 in June to 30,000 in September 2026. It is a different measure from [title cues](04-job-posting-analysis.md).

## Conclusion and references

The first-job transition weakened compared with 2022 in this sample. The starting year changes the pay finding. Study an education premium with matched non-graduates, costs of study and longer-run earnings including time out of work.

- [MOE Graduate Employment Survey](https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view), notes and column definitions · [SingStat CPI M213801](https://data.gov.sg/datasets/d_8f735359b9eb7ac1028dca1b1cb4b094/view), All Items.
- [MOM vacancy report](https://www.mom.gov.sg/newsroom/press-releases/2026/0320-job-vacancies-report-2025), paragraph 5 · [8 September reply](https://www.mom.gov.sg/newsroom/parliament-questions-and-replies/2026/0908-written-answer-to-pq-on-entry-level-job-vacancies) · [Q3 release](https://www.mom.gov.sg/newsroom/press-releases/2026/1221-labour-market-report-3q-2026), paragraph 4.
- [Programme pairs](../tables/sg_pairs.csv) · [Sensitivity](../tables/sg_sensitivity.csv) · [Annual coverage](../tables/sg_graduate_cells.csv) · [Independent recalculation](../R/verify.R)
