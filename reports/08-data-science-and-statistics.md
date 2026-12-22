# 08 · Demand for analytical tools and the work behind them

*Last updated 2026-12-22 · Evidence vintage industry-v1*

**Question.** Do Singapore employers increasingly ask for data skills, and does that identify a growing profession?

**Finding.** The share of technology advertisements specifying Python rose more than the share requiring AI skills between 2019 and 2024. Meanwhile the technology workforce grew mainly outside information and communications in 2023–24. Tool requirements span occupations, so neither result tells us whether data scientists gained on data engineers.

## Scope and method

The Infocomm Media Development Authority (IMDA) analysis of Lightcast data uses all technology postings in each endpoint year as its denominator. Recover the rounded Python and SQL baselines by subtracting published percentage-point changes. Compare separately with IMDA and Ministry of Manpower employment stocks. No link exists here between a posted requirement and a worker’s eventual job or pay.

| Requirement | 2019 share | 2024 share | Percentage-point change |
|---|---:|---:|---:|
| Python | ≈15% | 24% | +9 |
| SQL | ≈15% | 20% | +5 |
| AI skills, broad definition | 11% | 14% | +3 |

![Technology postings by skill share across the two endpoint years](../figures/industry_skills.svg)

[Skills table](../tables/industry_skills.csv) · [Employment decomposition](../tables/industry_tech.csv)

## Distinguishing occupation from industry

The stock of technology professionals rose from 208,300 to 214,000. Employers outside information and communications accounted for 4,700 of the 5,700 net increase, about 82% using rounded counts. The corresponding within-sector increase was 1,000. These are changes in stock, which also reflect exits and reclassification. The employment window differs from the skills window.

In rail, a [condition monitoring role](12-transportation-and-infrastructure.md) links defect thresholds, reporting and data integration to engineering knowledge. In banking, [credit review](10-finance-and-quantitative-research.md) links extraction to validation. These tasks motivate separate tests for data pipelines, statistical calibration, causal inference and operational decisions. Generic tool mentions cannot identify the demand for Bayesian methods, experimental design, optimisation or econometrics.

## A counterexample to broadening demand

EXP-006 asks whether the **share** of AI-related technology postings outside information and communications grew. Sum all eight sectors in IMDA Figure 19, treating the residual Others as outside that industry. The outside count increased from 2,460 of 3,480 in 2019 to 5,120 of 9,150 in 2024. Its share therefore **fell from 70.7% to 56.0%**. Information and communications alone contributed 3,010 of the 5,670 increase. The sector with slower technology employment growth in 2023–24 still accounted for more than half of this much longer AI posting increase.

Dropping Others gives 67.4% and 51.3%. Even allowing every displayed count to vary by five in the direction most favourable to a reversal, the 2019 share remains higher. This stress test says nothing about changes in platform selection. IMDA's broad AI definition includes robotics and visual recognition. A generative AI interpretation would be too narrow.

[Sector counts](../tables/industry_ai.csv) · [Sensitivity calculations](../tables/industry_composition.csv)

## Alternative explanations and conclusion

A shift toward employers that explicitly list tools could change observed shares with little change in work. The same posting can require several skills. Even the 2024 Python and SQL margins allow any overlap from zero to 20% of technology postings. This follows from the lower bound max(0, 24 + 20 − 100) and the upper bound min(24, 20). Neither a bundle premium nor R’s decline follows.

The defensible signal is wider specification of analytical tools. Validate a profession-level claim with stable occupation mappings, within-employer posting shares, filled positions and matched wage distributions. A decline within continuing employers despite the aggregate gain would favour a composition explanation.

## References

- [IMDA, Singapore Digital Economy Report 2025, Figures 16, 18 and 19 and accompanying text, pp. 21–25](https://www.imda.gov.sg/-/media/imda/files/about/resources/corporate-publications/annual-report/imda-sgde-report-fy2024-2025.pdf)
- [SMRT condition monitoring engineer, responsibilities and skills](https://careers.smrt.com.sg/job/Singapore-Executive-Senior-Engineer,-Condition-Monitoring/1214970166/)
- [DBS, FY2025 CRO statement, risk management and AI governance](https://www.dbs.com/annualreports/2025/cro-statement.html)
