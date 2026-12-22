# 57 · When does a job create an asset?

22 December 2026 · EXP-041 · Exploratory comparison after source discovery

**A person can own shares without acquiring customers. A person can acquire customers and still own a job that disappears when they stop working.** Separate cash earned, legal rights and transferability. Three empirical checks distinguish these outcomes.

## 1. Can labour compensation become equity directly?

In [DBS Group's 2025 annual report, Note 38.2](https://links.sgx.com/FileOpen/DBS%20Annual%20Report%202025.ashx?App=Announcement&FileID=877753), the employee purchase plan covers permanent employees up to executive director level from 2025, subject to scheme availability. Salary-linked contributions start at S$50 monthly and are capped at the lesser of 10% of salary and S$1,000. The 25% match vests 24 months after the plan year's last contribution. Termination ordinarily cancels unvested matches, subject to specified exceptions.

| Group matching shares | Opening | Granted | Bonus adjustment | Vested | Forfeited | Closing |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 1,351,872 | 667,117 | 115,299 | 409,813 | 83,586 | 1,640,889 |
| 2025 | 1,640,889 | 691,665 | 0 | 492,865 | 95,139 | 1,744,550 |

Both [share accounts](../data/snapshots/viability_equity.csv) reconcile. Vested counts exclude temporarily withheld shares until release. Grants and releases come from different cohorts. Share units cannot estimate the probability of an employee vesting, nationality or proceeds received.

For a year of minimum contributions totalling S$600, a fully vested S$150 equivalent match gives S$750 before price changes. A 20% decline from the effective acquisition price removes that arithmetic advantage. With lapse, the same decline leaves S$480. This [stress example](../tables/viability_vesting.csv) ignores fees, tax, dividends, purchase timing and alternatives. Salary and wealth can suffer together. Verify the actual plan and vesting rights. Do not assume a particular employer, a guaranteed return or operational control.

## 2. Does self-employment produce a saleable business?

The [US Federal Reserve's 2022 Survey of Consumer Finances, Box on business ownership, Table A](https://www.federalreserve.gov/publications/october-2023-changes-in-us-family-finances-from-2019-to-2022.htm) separates family finances from business value.

| Family business group | Share of business families | Median business equity, US$ | Median other net worth, US$ | Income uncertain |
|---|---:|---:|---:|---:|
| Nonemployer | 52.2% | 0 | 194,000 | 44.5% |
| Two to five employees | 25.4% | 141,000 | 575,900 | 37.9% |
| More than five | 22.4% | 400,000 | 1,250,700 | 34.5% |
| Other families | — | — | 155,700 | 33.9% |

The nonemployer **mean** is US$142,700. A typical value inferred from that average would be misleading. Classification includes self-employed respondents without a separately reported business and uses the largest workforce for multiple holdings. Box 4 footnote 3 also assigns exclusively passive interests to the largest group, further limiting any inference about hiring. Measures are self-reported stocks, not realised sales. The survey cannot tell whether capital preceded hiring, whether a worker could have reached the same wealth by saving, or whether an equivalent Singapore business would sell. The [business cohorts](53-small-business.md) track a different unit and add failures omitted from current-owner comparisons.

## 3. Can the service pay a replacement?

Take one S$500 order, S$20 materials, S$50 fixed cash, 15 hours acquiring the account and three hours per delivery. These are [illustrations](37-low-capital-entrepreneurship.md), not observed demand. Cash after expenses is S$430. After replacing acquisition and delivery at S$40 per hour the residual is **−S$290**. A second identical order from the same customer with no additional selling gives S$910 in cash and **+S$70** after replacing 21 hours. At S$60 per hour the two-order residual falls to −S$350. At eight hours of delivery and S$60 an hour each S$500 delivery merely pays direct costs, so no number of repeats covers acquisition.

For n deliveries, price p, replacement wage w and hours h, residual equals n(p − 20 − wh) − 50 − 15w. This is a ceiling before insurance, systems, supervision, tax, cost of capital and bad debts. [48 sensitivity cases](../tables/viability_owner.csv) vary price, time, repeats and replacement cost. [A wage-based alternative](53-small-business.md) prices sales separately. Treating new business as costless after the first order favours the hypothesis.

## Claim only the stage demonstrated

| Gate | Minimum evidence | Stop claiming progress if… |
|---|---|---|
| Skill → valuable decision | A measured error, delay or cost changed against a comparator | More output leaves the decision unchanged |
| Decision → relationship | An authorised buyer requests a repeat | Only a supervisor likes the demonstration |
| Relationship → service | A second delivery works with a measured cost and clear rights | Each delivery requires starting over |
| Service → productive asset | Another operator reproduces the result, including sales and quality control, at positive residual | The founder is indispensable, the employer owns the method or customer access is non-transferable |
| Asset → ownership income | Documented distributions after paid labour and reinvestment, or a realised transfer | Only revenue, a valuation, an unvested promise or a founder's draw is recorded |

Employee share ownership bypasses the middle steps but conveys a different claim. The business path remains an unproven sequence. Protect wages while testing it. Do not copy an employer's client list, code, confidential records or procedures into a private venture.

[SCF inputs](../data/snapshots/viability_scf.csv) · [Calculations](../src/viability/rights.py) · [Control of assets](52-value-capture.md)
