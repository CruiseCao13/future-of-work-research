# Industry evidence and replication

The **industry-v1** freeze was read on 2026-12-22. Use [the source register](../data/metadata/industry_sources.csv) and [claim locators](../data/metadata/industry_claims.csv) for original links and exact report references. Source IDs identify publications. A follow-up from the same organisation, a repeated project or a recast table is not independent corroboration. The [experiment log](../experiments/industry.md) separates measured descriptive questions from unresolved hypotheses.

## Snapshot construction

Only selected published facts and original calculations are included. The underlying reports, licensed Lightcast records and advertisement text are excluded. No source licence is transferred. Checksums identify the original EDB and IMDA PDFs retrieved locally. Web-reader-only sources have no file digest. Missing publication days remain blank. Do not infer release dates from crawl times.

For manual refresh, open the corresponding source and inspect the following fields. The names below refer to CSV files prefixed with `industry_` in [data/snapshots](../data/snapshots/). Store a new dated revision separately and reconcile definitions and totals before changing the reader. Avoid replacing the frozen vintage.

| Input | Transcription rule | Important boundary |
|---|---|---|
| commitments | IEDB2025 Charts 1, 6 and 16, calendar-year labels, pp. 10, 15 and 25 | Historical cohorts as published in 2026. No vintage-safe forecast validation. |
| activity | IEDB2022–25 Table A, pp. 7, 7, 10 and 9. Selected five recurring labels and exact jobs. Use the revised 2022 table. | Residual derived by subtraction from the later aggregate, including rounding and changes in reported categories. |
| groups | IEDB2025 Table A, activity subtotals only | Double counting would result from adding detail rows. Use the exact total of 15,704. |
| ai | IIMDA Figure 19, p. 25. Read both bars for every sector. | Printed counts, unknown collection changes. Other sectors include the residual unless flagged. |
| adoption | IIMDA Figures 7–8 and text, pp. 14–15 | Selected employer sectors and size groups overlap. |
| tech | IIMDA Figure 16, p. 21, within and outside information and communications | Employment stocks rounded to hundreds. The conclusion on p. 26 uses coarser rounding. |
| skills | IIMDA pp. 23–25, text values for 2019 and 2024 | Python and SQL baselines reconstructed from stated point changes, not digitised from chart coordinates. |
| energy | IEMAS para. 2 | Approximate survey projections over a decade. |
| robots | IIFR25 opening paragraphs and regional results | Selected countries and the world benchmark, industrial robot stock per 10,000 manufacturing jobs. |
| company | IAMAT pp. 8, 81–82 and IAMAT25 Human Capital | Fiscal-year flows in US$ millions, approximate headcounts at year end. RD&E includes engineering. |
| segments | IAMAT pp. 80–82 | Use FY2026 definitions for every year. Exclude Other. Segment totals alone cannot recover consolidated numbers. |

## Computation and verification

Run `python -m src.industry.analyse` for the CSV tables and `python -m src.industry.analyse --figures` for SVG files. Execute `python -m pytest tests/test_industry.py` and, with base R available, `Rscript src/industry/verify.R` from the repository root. CSV percentage results are printed to five decimal places to preserve arithmetic. Use a tolerance of 0.00001 percentage points for rounded outputs and exact checks on integer counts.

- Compare signs of adjacent-year first differences. Omit both adjacent comparisons when dropping an interior year. No comparison spans a missing year. Ties are separate. Blank differences on initial observations are intentional.
- Compute shares with internally consistent denominators. A contribution is the change in one category divided by the change in the published sum. Annualised change in the AI table is the fifth root of the 2024 to 2019 ratio minus one, expressed as a percentage. It does not imply continuous growth.
- For share sensitivity, move every outside count by five and the focal category by five in the opposite direction. These are illustrative perturbations around multiples of ten. They are neither known publication bounds nor sampling intervals.
- For relative robot density use the published world aggregate. Expenditure and income are nominal within each source. No currencies are combined. Project job ratios describe a cohort, with no adjustment for completions, displacement or local procurement.

The briefings select counterexamples and operational cases purposively. Selection favours visible investment, public programmes and large employers. The one SMRT role illustrates requirements separately from the project recruitment frame. No prevalence, sponsorship, vacancy count or employment elasticity follows from the case studies.
