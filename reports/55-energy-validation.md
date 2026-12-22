# 55 · The meter is hard to beat

22 December 2026 · EXP-038 · Singapore, annual electricity per square metre of gross floor area

**Keep the simple screen for inspection planning. Reject the proposed model upgrade.** Last year's value predicted 2025 better than a fitted change model in all four building types. Nothing in this comparison establishes waste, savings or a buyer.

## A later test

The newer [BCA benchmarking release](https://www1.bca.gov.sg/sustainability/legislation-on-environmental-sustainability-for-buildings/existing-buildings/building-energy-benchmarking-report/) contains a [separate workbook](https://go.gov.sg/bca-bebr-data) with 996 rows, including 703 in four commercial uses. Require positive floor area and four positive annual observations from 2022–25. This leaves 693 records. Classify within the current workbook only. The [2019–20 result](45-opportunity-discovery-and-commercial-validation.md) came from a different frame. No properties were linked across releases.

| Population | Eligible / listed | Last value | Two-year mean | Fitted change |
|---|---:|---:|---:|---:|
| Hotels | 84 / 86 | 20.15 | 23.52 | 26.93 |
| Mixed use | 254 / 258 | 17.32 | 21.05 | 19.00 |
| Offices | 238 / 241 | 11.65 | 13.28 | 12.37 |
| Retail | 117 / 118 | 25.65 | 31.80 | 31.41 |
| All | 693 / 703 | 17.12 | 20.50 | 19.78 |

Values are mean absolute errors in kWh/m²/year. Fit ordinary least squares for the 2023–24 change using four type intercepts, the 2023 level and the 2022–23 change. Advance the features one year and add the predicted change to 2024. The fitted model beats persistence for only 219 of 693 individual observations. This tests later outcomes for known buildings. One retrospective vintage, complete-case selection, revised values and current type labels limit real-time generalisation. No weather observed in 2025 entered the forecast.

## Is the earlier concentration still there?

Independently rank each year within type, including ties at the 75th percentile. Of 175 high observations in 2024, 155 remained high in 2025 (88.6%), against 175 of 693 overall. Of 175 high in 2022, 138 were high at the endpoint but only 125 remained high every year. Recompute within type and floor area split at 15,000 m² and the one-year result is 154 of 176. With a 75% air-conditioned share split, excluding unknown values and cells under 20, it is 146 of 167. The split excludes 20 shares above 100% and a small cell of 18, and retains 15 reported zeros. Cut points are analyst sensitivity checks. Conditioned area is an equipment proxy, not hours of operation.

[Changi monthly temperatures](https://data.gov.sg/datasets/d_755290a24afe70c8f9e8bcbf9f251573/view) averaged 28.44°C in 2024 and 28.09°C in 2025, weighting months equally. [Gazetted hotel occupancy](https://data.gov.sg/datasets/d_a728577abbe4ff3f3409b9129be28a53/view) moved from 81.4% to 81.6% while median hotel intensity in the matched sample barely moved (242.32 to 242.36). Coverage was revised in November 2026. These are common national time shifts. Four observations cannot isolate weather, humidity or occupancy effects. Year-specific ranks absorb a uniform shift but heterogeneous loads could explain the entire signal.

## Who can act?

A facilities employee with authorised access can test whether a flag changes the inspection queue after checking meter boundaries, tenant mix, occupancy hours and essential loads. Stop if explanations exhaust the flags. A qualified operator must own interventions. A useful economic outcome needs measured savings net of investigation, equipment and downtime against a credible comparator.

[Loss totals](../data/snapshots/viability_energy_loss.csv) · [Rank counts](../tables/viability_energy.csv) · [Errors](../tables/viability_energy_errors.csv) · [Context](../data/snapshots/viability_energy_context.csv) · [Rebuild](../src/viability/energy.py)

Only analytical aggregates are included under the [source restrictions](https://www1.bca.gov.sg/terms-of-use/). The offline run recomputes summaries. To check the fit from source, obtain the same authorised workbook as `data/raw/validation/energy.xlsx`, obtain both official CSVs with `python -m src.viability.collect` and use the 2026-12-22 versions under their dated directory. Run `python -m src.viability.energy --check-local`. A later release may no longer match. Never rename revised observations to make them pass.
