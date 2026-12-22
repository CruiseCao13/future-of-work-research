# 03 · How comparable are labour markets and purchasing power?

Last updated 22 December 2026 · 25 economies, 2016–2025 · Historical and modelled estimates

## Question and executive findings

How far can a local employment signal travel across borders? Singapore and Hong Kong had labour forces of similar size in 2025, yet manufacturing accounted for 16.26% of Singapore's economy in 2024 against 0.93% in Hong Kong. The comparison cautions against assuming similar opportunities for industrial specialists.

Currency conversion also changes the apparent size of a pay difference. For 2025 the Singapore household consumption price index derived here was **78.3 with the US at 100**. A market-exchange conversion and a purchasing-power conversion answer different questions. Neither alone establishes a better employment offer.

## Scope and methodology

The [WDI panel](../data/snapshots/comparison_wdi.csv) covers Singapore, the United States, United Kingdom, Germany, Switzerland, Australia, Canada, Japan, South Korea, China, Hong Kong, Netherlands, United Arab Emirates, Malaysia, India, Indonesia, Vietnam, Denmark, Sweden, Norway, Finland, Iceland, Brazil, Mexico and South Africa. The World Bank's world aggregate is retained separately.

The table combines 2025 labour indicators with 2024 industrial structure to preserve coverage for Japan and the United States. Labour-force size includes people seeking work. Employment opportunity also depends on hiring flows and competition. The price index uses **100 × household and non-profit consumption PPP factor / annual official exchange rate**, both expressed in local currency units. The result approximates the cost of a representative basket relative to the United States. These are calculations from official series, with no imputation.

## Empirical evidence

| Economy | Labour force, millions (2025) | Unemployment % (2025) | Manufacturing % of GDP (2024) | Consumption prices, US = 100 (2025) |
|---|---:|---:|---:|---:|
| Singapore | 3.76 | 2.82 | 16.26 | 78.3 |
| Hong Kong | 3.79 | 2.80 | 0.93 | 74.0 |
| Malaysia | 18.72 | 3.76 | 22.49 | 33.4 |
| South Korea | 29.87 | 2.68 | 26.71 | 61.9 |
| Germany | 43.57 | 3.71 | 18.08 | 81.2 |
| United States | 174.83 | 4.20 | 9.88 | 100.0 |
| Japan | 69.48 | 2.45 | 18.82 | 69.0 |
| Vietnam | 57.04 | 1.52 | 24.33 | Missing |

![Price levels for selected national consumption baskets](../figures/comparison_prices.png)

[All markets and changes since 2016](../tables/comparison_markets.csv). The consumption basket includes non-profit institutions serving households (NPISHs). Vietnam's 2025 exchange rate is missing from this extract. Canada's manufacturing share is unavailable for 2024. National averages can mask high rents in particular cities.

## Interpretation and sensitivity

Singapore's 2025 conversion factors were about 1.024 local dollars per international dollar and 1.307 per US dollar. Dividing local pay by the first factor measures comparable local consumption units. Dividing it by the second approximates the period-average value available for international transfers. The purchasing-power figure would be about 28% higher numerically for the same amount. This difference does not represent a raise.

From 2016 to 2025 the annual yen-per-US-dollar rate increased 37.6%, while Singapore dollars per US dollar fell 5.4%. Even unchanged domestic pay would then produce very different changes in dollar comparisons. The UK and Switzerland also differ in basket price levels. Their national figures cannot substitute for matched city budgets.

## Can matching the currency fix the earnings comparison?

We tested six conversions in ILOSTAT's Wages and Working Time Statistics, series EAR_EMTA_SEX_CUR_NB_A. In the 19 December 2026 edition the latest Singapore observation was 2021. That benchmark year also allows comparison with the constant 2021 PPP measure without an additional inflation adjustment. For the total across sexes, all three national entries describe gross monthly earnings of full-time workers. Their metadata reveal different estimands.

| 2021 entry | Statistic | Population restriction or source |
|---|---|---|
| Singapore | Median | June Labour Force Survey, nationals and residents in the source note, main job |
| Japan | Weighted mean | June wage structure survey, establishments with at least five employees, some areas excluded |
| China | Mean | Administrative records for private-sector urban employment |

For Singapore, 4,680 local dollars converted to 4,419.631 international dollars at 2021 purchasing power or 3,483.482 US dollars at market rates. Across all three economies, dividing the local values by corresponding WDI factors recovers all six published conversions within 0.0005 units. This validates arithmetic with likely shared inputs. It does not make a national median and a sector-specific mean comparable. No relative wage ranking follows. See [the conversion audit](../tables/comparison_earnings_audit.csv), [ILOSTAT, COND dataset](https://ilostat.ilo.org/data/bulk/) and [claim C16](../data/metadata/comparison_claims.csv).

## Counterarguments and mobility limits

A larger manufacturing share could reflect capital-intensive plants, price changes or specialisation in higher-value products. It cannot show how many technicians or analysts are hired. Unemployment can remain low alongside scarce skilled openings if informal work absorbs labour. [Report 01](01-global-macroeconomics.md) considers population composition and participation.

A defensible wage comparison requires identical occupation scope, seniority, hours, reference period, bonus treatment and worker coverage. It also requires household-specific taxes and payroll contributions, housing and health costs, work authorisation, language and credential requirements, and local rules on hours and benefits. [Occupation mapping](../methodology/classification.md) identifies unresolved title matches. Missing national access or employer willingness evidence remains unknown. No international after-tax salary or migration ranking is supported.

## Conclusion and references

Compare domestic conditions and conversion factors separately until matched earnings and eligibility evidence are available. The indicators provide context for industrial demand and for future real-pay comparisons. See [claims C05–C06](../data/metadata/comparison_claims.csv) and [source credits](../methodology/classification.md).

World Bank WDI series for [labour force](https://data.worldbank.org/indicator/SL.TLF.TOTL.IN), [ILO unemployment](https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS), [manufacturing share](https://data.worldbank.org/indicator/NV.IND.MANF.ZS), [household consumption PPP](https://data.worldbank.org/indicator/PA.NUS.PRVT.PP) and [official exchange rates](https://data.worldbank.org/indicator/PA.NUS.FCRF).
