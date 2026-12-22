# 01 · Did the labour market regain its pre-pandemic footing?

Last updated 22 December 2026 · World and 25 selected economies · Annual estimates, 2016–2025

## Executive findings

The global employment-to-population ratio for ages 15 and over recovered its 2019 level by 2023. By 2025 it stood 0.44 percentage points above that level. Only **nine of the 25 selected economies** exceeded their own 2019 ratios in 2025. A global aggregate can mask weakness even when unemployment is low.

Population ageing also gave an incomplete signal. The share aged 65 and over rose in all 25 economies between 2016 and 2025. The labour force expanded in 23 of them. Measuring workforce scarcity requires more than a population age profile.

## Scope, data and method

The [annual panel](../data/snapshots/comparison_wdi.csv) uses December 2026 World Development Indicators (WDI) data including ILO modelled estimates. For the cycle comparison subtract each economy's 2019 employment ratio from its later ratio. Use the separately published world aggregate rather than averaging countries. Test sensitivity by changing the base year to 2016. The 25 economies reflect research priorities and carry equal weight **only** in the direction counts. We exclude incomplete 2026 annual outcomes.

## Empirical evidence

| World series | 2019 | 2020 | 2021 | 2023 | 2025 |
|---|---:|---:|---:|---:|---:|
| Annual real GDP growth (%) | 2.69 | −2.87 | 6.50 | 2.86 | 2.95 |
| Employment / population 15+ (%) | 57.62 | 55.72 | 56.73 | 58.23 | 58.06 |
| Unemployment / labour force (%) | 5.59 | 6.59 | 6.05 | 4.85 | 4.79 |
| Manufacturing value added / GDP (%) | 15.84 | 15.79 | 16.25 | 15.50 | 15.14 |

![Employment-to-population changes in Singapore, the United States and the world](../figures/comparison_cycle.png)

Output growth rebounded in 2021 while the employment ratio was still 0.88 percentage points below 2019. In 2022 the ratio was 57.56%, just short of 2019. That small gap makes the precise crossover year sensitive to model revisions. Manufacturing's nominal value-added share fell by about 0.69 percentage points between 2019 and 2025. That share cannot establish a decline in physical output or industrial jobs. Relative prices and faster services growth can move it.

The Singapore series reached 67.71% in 2025 compared with 66.85% in 2019. The United States moved from 60.54% to 59.11%. All 25 selected economies saw declines in 2020 relative to 2019. The count above baseline in 2025 increases from nine to **13** when the base changes to 2016. See [country-level arithmetic](../tables/comparison_markets.csv).

## Interpretation and contrary evidence

A common contraction followed by uneven recovery fits both short-run disruption and longer shifts in participation. A decline in unemployment can accompany labour-force exits. Employment relative to everyone aged 15 and over partly addresses that denominator problem, yet it also falls mechanically when a larger population share retires, holding age-specific employment constant.

Japan illustrates the danger of extrapolating from age alone. Its 65+ share rose 2.48 percentage points between 2016 and 2025 while its employment ratio increased by 3.79 points. In China the corresponding changes were +4.42 and −4.17 points. The contrast cannot identify effects from migration, participation, hours, age structure or retirement policies.

## Limitations and conclusion

The indicators are revised, modelled in part and measured at national level. The latest vintage cannot reconstruct what a forecaster knew in 2019. The WDI Singapore concepts can differ from resident-only or age-restricted official series. Use [national evidence](02-singapore-labour-market.md) for local decisions. Before interpreting an occupation's recovery as structural, test whether it persists relative to the surrounding economy and whether results survive alternative base years and age standardisation.

## References and replication

World Bank WDI series for [real GDP growth](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG), [employment ratio](https://data.worldbank.org/indicator/SL.EMP.TOTL.SP.ZS), [unemployment](https://data.worldbank.org/indicator/SL.UEM.TOTL.ZS), [labour force](https://data.worldbank.org/indicator/SL.TLF.TOTL.IN), [age composition](https://data.worldbank.org/indicator/SP.POP.65UP.TO.ZS) and [manufacturing](https://data.worldbank.org/indicator/NV.IND.MANF.ZS). [Claims C01–C04](../data/metadata/comparison_claims.csv) and [direction checks](../tests/test_comparison.py). Rebuild with `python -m src.comparison.analyse` and `python -m src.comparison.figures`.
