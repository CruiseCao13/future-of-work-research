# 02 · Singapore employment growth and the vacancy cycle

Last updated 22 December 2026 · Historical observations through 2025 and current quarterly observations through September 2026

## Where has employment expanded consistently?

Three of 14 selected industries passed a simple persistence test. **Health and social services, financial and insurance services, and public administration and education** each added jobs in all three study windows and every year in 2023–25. Yet vacancies fell year on year in all three in September 2026. It is possible to have a growing workforce and fewer openings today.

## Scope and method

Compare industries with distinct, reasonably aligned names and complete 2017–25 changes in SingStat M183901 and vacancy coverage in M184071. Exclude aggregates, overlapping children and residual categories. Arts, entertainment and recreation lacks the first three employment changes. The [14 rows](../tables/sg_sectors.csv) cover selected industries, not the whole economy. Absolute net changes measure scale, not percentage growth.

Sum the annual changes within equal windows. Require all three sums positive and each of the last three years positive. Remove the best year in each window as a stress test. All three qualifying industries still have positive sums. Dropping the annual condition adds transportation and storage and professional services. Transport's middle block depends on the rebound year.

![Six industries with three periods of changes in employment](../figures/sg_jobs.png)

| Industry | Net 2017–19 | Net 2020–22 | Net 2023–25 | Vacancies Sep 2025 | Sep 2026 |
|---|---:|---:|---:|---:|---:|
| Health and social services | +17,300 | +19,700 | +28,800 | 4,500 | 4,100 |
| Finance and insurance | +17,000 | +22,600 | +23,100 | 5,100 | 4,400 |
| Public administration and education | +10,700 | +12,700 | +10,400 | 8,100 | 7,300 |
| Information and communications | +19,400 | +32,200 | −11,200 | 5,100 | 4,500 |
| Manufacturing | −15,300 | −5,100 | +9,700 | 6,500 | 7,600 |
| Transport and storage | +17,900 | +1,400 | +6,400 | 5,100 | 2,900 |
| Construction | −33,100 | +41,800 | +68,000 | 8,800 | 10,300 |

## Rival indicators

Information and communications lost 5,100, 300 and 5,800 jobs in successive years. Yet MOM reports 74.2% of the industry's 2025 vacancies were newly created positions. That share uses vacancies as its denominator. Other positions may disappear without generating an advert. [Technical employment outside the industry](08-data-science-and-statistics.md) also complicates a sector-based interpretation. Project timing, outsourcing and firm reclassification are alternatives to AI substitution.

Manufacturing has recovered from two negative blocks. Its Q3 2026 vacancies were close to the 2017–19 same-quarter mean of 7,533. Construction's 10,300 compares with 2,867. New projects, delayed replacement and labour availability can raise these stocks. A genuine structural claim needs sustained payroll after commissioning.

![Unadjusted vacancies through September 2026](../figures/sg_vacancies.png)

MOM reported an additional 25,100 employed people in Q3, including 4,100 residents, while retrenchments rose from 4,620 to 4,890. Chart 15, note 8 reconciles the official vacancy levels. The seasonally adjusted count eased from 68,600 in June to 68,000 in September. Unadjusted it fell from 69,900 to 66,200, compared with 67,800 the previous September. The job vacancy survey covers private establishments with at least 25 employees plus the public sector. Its scope differs from total employment.

The [matched Q2 series](../tables/sg_quarterly_rates.csv) illustrates why stocks and flows matter. Manufacturing PMET vacancies rose from 4,100 to 5,000 between Q2 2025 and Q2 2026. Average monthly PMET recruitment remained at 1.0% of employees. In finance and insurance the respective figures fell from 5,900 to 4,500 and from 1.4% to 1.1%. Counts are rounded. The table's separate vacancy rate covers all occupations.

## Demography and competing explanations

The [WDI panel](../tables/comparison_markets.csv) puts Singapore's 65+ share at 14.2% in 2025, up 4.76 points since 2016. Labour force size still grew at about 1.14% per year. Participation, migration and population definitions matter. An ageing population could increase care needs, but budgets, staffing policy and care delivery determine whether those needs turn into jobs.

## Conclusion and references

Monitor vacancies, payroll and recruitment separately. The evidence supports industrial persistence and reversal signals. Specific occupations could move differently within each industry. Verify with employer-linked role counts across vintages before attributing the reversal to a technology.

- [SingStat employment changes](https://data.gov.sg/datasets/d_a326c13e94827819f8f1057c15f00221/view) and [quarterly vacancies](https://data.gov.sg/datasets/d_f3bbdfbf92b811fff364aeed23b5e0bb/view), sector rows. Industry revisions are material.
- [MOM Q3 report](https://stats.mom.gov.sg/publications/report-labour-market-third-quarter-2026/), Chart 15 and notes 8–10, [21 December release](https://www.mom.gov.sg/newsroom/press-releases/2026/1221-labour-market-report-3q-2026), paragraphs 1–5, and [2025 vacancies](https://www.mom.gov.sg/newsroom/press-releases/2026/0320-job-vacancies-report-2025), paragraph 3.
- [Underlying sources and versions](../data/metadata/sg_sources.csv) · [International indicators](../data/metadata/comparison_sources.csv) · [Methods](../methodology/research-design.md)
