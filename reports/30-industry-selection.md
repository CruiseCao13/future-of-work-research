# 30 · Which growing industries offer an entry point?

22 December 2026 · Singapore · EXP-021 and EXP-022

**An expanding industry can support employment while disappointing new suppliers.** Of 207 service activities matched on official labels, 145 had both more establishments and higher operating revenue in 2024 than in 2019. In 51 of the 145, aggregate gross operating surplus nevertheless fell. Sixteen of the 145 had negative aggregate surplus in 2024. A firm-level failure rate cannot be recovered from these industry counts.

## Owners and suppliers

Use the same SSIC 2025 revision of [SingStat M601481](https://tablebuilder.singstat.gov.sg/table/TS/M601481) for all three years. Select detailed series nested two levels below each headline. Join the exact classification code and title across counts, revenue and surplus. A household goods category differs by code 47536 versus 47537 across blocks. Omit it pending clarification. Public administration and own-account workers are excluded. Finance estimates are experimental. Values are nominal.

| Activity | Establishments 2019 → 2024 | Revenue in S$m 2019 → 2024 | Gross operating surplus in S$m 2019 → 2022 → 2024 |
|---|---:|---:|---:|
| Computer programming | 4,780 → 8,407 | 8,155 → 29,311 | 599 → −1,623 → −961 |
| IT consultancy and computer facilities management | 4,120 → 6,944 | 12,772 → 23,816 | 730 → −241 → 698 |
| Architecture, engineering and related consultancy | 5,949 → 6,549 | 22,079 → 23,972 | 2,224 → 1,958 → 2,455 |
| Educational support services | 1,339 → 2,673 | 398 → 433 | 64 → −37 → −36 |
| Industrial machinery wholesale, SSIC 46541 | 1,795 → 1,610 | 15,097 → 21,049 | 746 → 1,778 → 1,530 |

Starting in 2022 yields 41 surplus declines among 118 growing categories. Programming surplus improved from its negative 2022 level. Excluding financial activities, 47 of 128 report declines from 2019. Group totals can reflect single large firms, transfer pricing, changes in costs or the composition of establishments. Establishments measure neither individual businesses nor entries net of identified failures. The educational support category cannot isolate educational technology. [All comparisons](../tables/markets_services.csv) · [Source extract](../data/snapshots/markets_services.csv).

## Employees

The separate national-accounts test starts with [14 baseline industries](02-singapore-labour-market.md). Exclude public administration and education because productivity is published separately. Align finance and real estate labels as documented in the [code](../src/markets/analyse.py). For each window ending in 2025 require all four changes to be positive.

1. Multiply the annual growth factors for chained-dollar value added per worker and subtract one.
2. Divide the change factor in total employee compensation by the change factor in consumer prices. This is a compensation pool, which can rise through headcount alone.
3. Compare current-price employee compensation divided by industry value added at both endpoints.
4. Sum changes in employment from the year after the baseline through 2025.

| Baseline | Positive productivity | Rising real pool | Higher employee share | Added jobs | All four | Plus rising vacancies in September 2026 year over year |
|---|---:|---:|---:|---:|---|---|
| 2019 | 9 | 13 | 5 | 9 | Professional services, food and beverage services | Professional services |
| 2022 | 10 | 13 | 6 | 10 | Manufacturing, transportation and storage | Manufacturing |

No industry passes all five in both windows. In professional services the 2019–25 productivity gain of 0.292% falls to −0.008% if each printed annual rate is reduced by 0.05 percentage points, the limiting lower rounding case. Dropping the rising-share criterion leaves manufacturing and professional services in the intersection at published precision. These post hoc checks show why a single league table would mislead. September 2026 is a separate contemporaneous filter. Neither historical window includes those vacancies as a predictor.

## Potential customers

![Share of intermediate use by the largest buying industry](../figures/markets_customers.png)

For 104 of 107 domestic product rows, intermediate use is positive. One buyer industry accounts for more than half in 25. R&D illustrates the denominator problem. S$202m of intermediate use is entirely within its own industry, while S$10,849m enters fixed capital formation. An absent outside-industry marker means the denominator is zero. Firm concentration, expenditure available to new suppliers and the timing of contract renewal remain unknown. [Method and example](33-supply-chains.md).

## Decision coverage and limits

The [35-activity comparison](../tables/markets_pathways.csv) includes the 33 target areas plus accounting and technical consultancy. The [mapping file](../data/metadata/markets_scope.csv) identifies broader or adjacent categories. Each row combines separate research leads. Never sum the rows. Of 35, 27 link to an industry account, 29 to a Q2 2026 professional, managerial, executive and technician (PMET) vacancy category and 34 to an illustrative June 2025 monthly gross wage distribution. The wage label applies across employers, occupations differ in seniority, and the vacancy count applies across the **entire** mapped category. Neither is a direct pay or hiring estimate for the niche.

| Decision dimensions | Evidence available | Still missing |
|---|---|---|
| Demand, employment, vacancies, cyclicality and downside | Annual comparisons and vacancy screens, with [historical reversals](02-singapore-labour-market.md) | Longer realised niche-level demand |
| Pay, real wage growth, productivity and labour share | Wage quartiles, aggregate real compensation, output per worker, employee share | Individual real pay progression and hours |
| Capital intensity and concentration | [Commitments](16-capital-allocation.md), [operator outlays](35-data-centres.md) and buyer-industry concentration | Comparable installed capital and seller shares |
| Entry, experience, credentials, regulation, foreign-worker access and mobility | [Role-specific checks](../tables/markets_review.csv), employer cases and [Singapore policy](18-employment-policy-and-mobility.md) | Entry success, sponsorship and recognition across borders |
| AI substitution and complementarity, automation and skill transfer | [Task comparison](28-smile-curve.md) and tested duties | Displaced hours and realised transitions |
| Business entry, initial capital, competence time and eventual ownership | Row-specific validation work and failure risks are hypotheses | Quoted costs, proficiency tests, renewals, survival and owner returns |

For employees, investigate factories and engineering service suppliers through actual work responsibilities. For a small operator, validate a narrow workflow with an identified buyer before building software. For an investor, gross surplus and establishment growth leave risk-adjusted returns unresolved.

## Sources and replication

[Gross value added](https://tablebuilder.singstat.gov.sg/table/TS/M015731) · [Compensation](https://tablebuilder.singstat.gov.sg/table/TS/M016011) · [Real productivity changes](https://tablebuilder.singstat.gov.sg/table/TS/M015771) · [Domestic use](https://tablebuilder.singstat.gov.sg/table/CT/C060018) · [Employment, vacancies, wages and CPI](../data/metadata/sg_sources.csv) · [Sector results](../tables/markets_sectors.csv) · [Experiments](../experiments/markets.md). SSIC 2020 national aggregates and SSIC 2025 services data are analysed separately.
