# 29 · Who participates when an industry grows?

22 December 2026 · Singapore · EXP-020 · 2019 and 2023

**The decline in the aggregate employee share depends on two industries.** Compensation of employees divided by value added at basic prices fell from 41.85% to 41.00%. Removing wholesale trade alone or water transport alone reverses the change. In 69 industries both nominal employee compensation and value added increased. In 31 of those, the compensation share still fell.

![Selected industries' employee compensation shares](../figures/markets_distribution.png)

## Accounting for the movement

For each industry the source reports compensation of employees, other taxes less subsidies on production, and gross operating surplus. Their sum matches value added within rounding. Compensation includes labour costs beyond take-home cash. The measure excludes a separate allocation for the labour of the self-employed. Gross surplus includes depreciation and can be negative. Shares outside 0–100% are retained.

Weight each industry's employee share by its fraction of total value added. The within-industry term sums changes in employee shares multiplied by average industry weights. The composition term sums changes in industry weights multiplied by average employee shares. We multiply by 100 to express changes in percentage points. This exact decomposition averages both possible orders of changing weights and shares.

| Universe, reweighted within each row | 2019 | 2023 | Within industries, pp | Industry mix, pp |
|---|---:|---:|---:|---:|
| All 107 | 41.85% | 41.00% | −0.30 | −0.55 |
| Exclude ownership of dwellings | 43.49% | 42.65% | −0.31 | −0.53 |
| Positive gross surplus in both years, 98 industries | 41.07% | 40.54% | +0.36 | −0.89 |
| Exclude wholesale and water transport | 44.82% | 48.28% | +2.27 | +1.20 |

[Industry contributions](../tables/markets_reallocation.csv) · [Shares and 107 single exclusions](../tables/markets_distribution.csv). The joint exclusion is an exploratory stress test selected after seeing the results. In the exhaustive single exclusions, removing wholesale yields +1.57 points and removing water transport +0.43. The other 105 cases retain a decline. The positive-surplus restriction also changes the sign of the within component. Excluding losing activities would bias an assessment of a prospective owner's risk.

## What an employee and an owner can infer

In chip equipment, the employee share fell from 17.1% to 15.6% while nominal compensation rose from S$685m to S$1,348m. In industrial machinery installation the share remained higher, but nominal compensation fell from S$320m to S$289m. Neither share tells an entrant how many jobs opened, what a new employee earned or what they could save. A useful interview question is whether the employer can identify a repeatable, funded work package with entry-grade responsibilities.

An owner must finance working capital, replacement and customer acquisition. Gross margin subtracts cost of revenue from sales before division by sales. Operating margin also incorporates operating expenses. An estimate of return on invested capital needs after-tax operating profit and an appropriate invested-capital base. Economic rent requires an opportunity cost of capital and other factors. None of these measures can be read directly from the surplus share.

## Scope, limitations and references

Use the 107 industry columns and last five rows of the SingStat total use tables for [2019](https://tablebuilder.singstat.gov.sg/table/CT/17833) and [2023](https://tablebuilder.singstat.gov.sg/table/CT/C060017), same March 2026 vintage. [Extract](../data/snapshots/markets_accounts.csv) · [Independent checks](../src/markets/verify.R). Wholesale prices, shipping conditions, industry mix and corporate location choices can shift nominal value added without changes in bargaining power. The findings give no causal estimate of automation or of household ownership gains. The 2023 endpoint limits inference about later AI uptake.
