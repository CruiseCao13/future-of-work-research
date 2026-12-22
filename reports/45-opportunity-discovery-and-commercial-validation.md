# 45 · Two working prototypes and the price of a false match

22 December 2026 · EXP-031 and EXP-032 · Retrospective tests, no sales or customer outreach

## 1. Earlier purchasing decisions for a supplier

A service company preparing a quote needs previous specifications, award status and differences in coverage. Free notices are a strong competitor. Can a small offline program find useful earlier comparisons without a paid model?

For each current tender, restrict to the same agency and earlier fiscal years starting FY2021. Compare normalised exact titles with sets of distinct alphabetic tokens after removing generic procurement terms, numbers and short tokens. Require at least five tokens on both sides. Jaccard similarity is the intersection size divided by the union size. Use the best earlier title, resolving ties by most recent date then greatest ID. An abstention counts in the full denominator. These are archive retrieval tests. Award dates are later than invitations, so operational lead time is untested.

| Target FY | Decisions | Eligible | Exact title | Similarity ≥0.60 | With only preceding FY | Range at 0.75 to 0.45 |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 2,480 | 2,039 | 48 | 490 | 234 | 326–715 |
| 2025 | 2,407 | 2,015 | 60 | 535 | 241 | 383–761 |

For FY2025, 153 of 410 matched pairs with two comparable single-supplier fields have the same normalised supplier label. Neither the denominator nor the criterion identifies a renewal. The 535 links have a median gap of 692 days, conditional on discovery in this short archive. Of 475 nonexact links, a [seeded review](../data/metadata/opportunity_review.csv) of 30 found 11 close scopes, 14 related but changed, three different and two unclear. Counting related scopes as useful moves the result from 11 to 25. This is one internal reading of descriptions. It cannot establish recall or acceptance by a supplier.

The 535 links use 443 distinct earlier IDs. Only 490 pairs have two award statuses. In 147 cases the best score ties. Choosing the oldest tied date instead raises the median gap to 896 days. Matching descriptions cannot establish a renewal cycle or even a prior purchase.

The analyst must flag specifications. One apparent repeat switched from commercial to technical advisory work. Another linked electrical installations to a mock-up for the same hospital. In contrast a systems award for 37 buildings was retrieved across a four-year gap. Try this offline example from the project root after setup:

~~~sh
.venv/bin/python -m src.opportunity.lookup 'Building and Construction Authority' 'maintenance of BCA tremor monitoring system TMS for buildings' --before 2025
~~~

The result is BCA000ETT21000013. The later BCA000ETT25000019 includes a term and extension options. Prices without scope and duration are unsafe comparisons. This pair helped motivate the experiment and is not independent validation.

## 2. Which buildings merit a closer meter review?

Within each BCA file independently, group by building function and reported size. Use only large and small offices, hotels, retail and mixed developments where detailed labels are available. Require 20 positive values per group per year. Mark values at or above the linearly interpolated 75th percentile, including ties. Ask which previously high observations remain high one year later among rows with both measures. The comparison is the share of all paired buildings high in the later year.

![Energy intensity screening](../figures/opportunity_energy.png)

| File and years | Paired | Persistently high / previously high | All later high |
|---|---:|---:|---:|
| 2018 file, 2017–18 | 1,036 | 235 / 262 | 263 / 1,036 |
| 2019 file, 2018–19, size only | 594 | 137 / 149 | 150 / 594 |
| 2020 file, 2017–18 | 502 | 114 / 129 | 128 / 502 |
| 2020 file, 2019–20 | 518 | 117 / 132 | 133 / 518 |

The 2020 file has 564 rows. Excluding 32 with omitted size leaves 532. Group size and missing values bring the last pair to 518. The 2019 file cannot distinguish commercial functions in its generic building label. It is a sensitivity check only. None of the initially valid rows was lost in the paired comparisons within each file. The difference in coverage across releases is large. Never assume that missing buildings closed or that the records form one stable panel.

The 2019–20 paired median intensity change was −13.75%, yet relative positions often persisted. Occupancy, tenancy, operating hours and equipment loads can explain persistent differences. Geography, retroactive corrections and the later file's group labels prevent a real-time forecast claim. **Offer a check on data and operating context, never a guaranteed reduction in bills.** A useful follow-up needs a facilities partner willing to provide approved, current meter readings and document what action a flag changed.

## Commercial decision

Both prototypes pass a limited technical test. Neither demonstrates a buyer at any price. Benchmark the extra analyst minutes against the current workflow, then test whether an authorised buyer will pay to repeat the work. The [five trial protocols](47-actionable-pathways.md) specify stopping criteria.

[MOF decisions](https://data.gov.sg/datasets/d_acde1106003906a75c3fa052592f2fcb/view) · [Retrieval grid](../tables/opportunity_backtest.csv) · [Match detail](../tables/opportunity_retrieval.csv) · [BCA collection](https://data.gov.sg/collections/22/view) · [Energy results](../tables/opportunity_energy.csv) · [Energy features](../data/snapshots/opportunity_energy.csv)
