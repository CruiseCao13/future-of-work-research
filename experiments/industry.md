# Sector experiments

Design recorded 2026-12-22 after reading the source tables and before calculating the full series. These are exploratory analyses. No significance tests or repeated tuning. Snapshot **industry-v1**, with input locators in [the sector notes](../methodology/industry.md). Reproduce all numerical results with `python -m src.industry.analyse`.

## EXP-011 · Does a larger investment pipeline imply more jobs?

The hypothesis predicts same-direction changes in fixed asset investment (FAI) and incremental jobs expected at implementation, more often than opposite movements. The descriptive null is equal numbers in both directions. Require consecutive annual EDB project cohorts with both fields. Count signs of first differences, report zero changes separately and repeat for operating commitments. Check influence of removing any one cohort without bridging the gap. Contrast electronics and precision engineering and decompose the final change. These project portfolios have overlapping implementation periods. We cannot infer realised headcount, statistical independence or an employment multiplier.

## EXP-006 · Is demand for AI skills broadening beyond information and communications?

The hypothesis predicts a rising share outside information and communications among Singapore technology advertisements requiring AI skills. The null is no change in this share. Require matched sector counts at both endpoints in IMDA Figure 19. Use shares of the published sum, and check the direction after removing residual sectors and after allowing for rounding. Compare with absolute growth. This measures composition among sampled postings with AI requirements. It cannot identify new vacancies, GenAI requirements or uptake by individual firms.

## EXP-010 · Does task exposure imply reduced entry?

A displacement hypothesis predicts lower junior recruitment after adoption even when product demand and the supply of entrants are stable. The null is no change. Distinguish employee productivity, payroll stocks, recruitment and recorded hours. Cross-check the sign and outcome of task studies against payroll studies, including designs reporting null results. No common scale justifies pooling. Identification would require adoption dates, vacancies filled, career stage, matching, pre-trends and a comparison cohort. The evidence synthesis in [report 07](../reports/07-ai-and-automation.md) is descriptive only.

## EXP-015 · Is value shifting toward production?

A limited proxy test asks whether manufacturing accounts for a larger share of anticipated direct value added than of FAI in the 2025 pipeline. Compare both with jobs shares. The descriptive null is equal shares. A reversal in value *capture* requires separate evidence on margins after capital costs across linked stages over time. No aggregate split can identify that reversal. See [report 22](../reports/22-smile-curve-and-value-capture.md).

## Findings at the 2026-12-22 cutoff

| Experiment | Execution status | Result and challenge |
|---|---|---|
| EXP-006 | Completed descriptive comparison | Outside-sector counts rose from 2,460 to 5,120, but their share declined from 70.7% to 56.0%. Removing Others and perturbing counts do not change direction. The relative broadening hypothesis fails in this sample. [Sensitivity table](../tables/industry_composition.csv) |
| EXP-010 | Evidence review completed, Singapore identification unresolved | Productivity gains in support, a slowdown in selected development tasks, less US hiring in highly exposed age groups and small Danish hours effects can coexist. Employment displacement remains unidentified locally. |
| EXP-011 | Completed for commitments, realised project linkage unresolved | FAI agrees in direction in 3 of 9 changes versus 6 of 9 for operating expenditure. No single omitted year changes the majority direction. Electronics alone agrees in all three changes since 2022. One issuer’s global capex and employment both grew. [Cohort results](../reports/16-capital-allocation.md) |
| EXP-015 | Accounting comparison completed, structural inference unresolved | Manufacturing had 85.7% of fixed commitments against 15.4% of expected VA. An exploratory issuer check added after the initial comparison found higher systems than services margins across three recast years. The units differ and neither estimates excess returns by stage. |
