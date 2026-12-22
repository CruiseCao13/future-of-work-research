# Samples, units and inference

| Layer | Observation | Selection problem | Diagnostic |
|---|---|---|---|
| Employment changes | Net end-year change by activity | Industry revisions, no role-specific decomposition | Remove peak growth year within window |
| Vacancy survey | Unfilled positions at quarter end | Small private establishments omitted, duration bias | Match quarters and compare recruitment rates |
| Graduate outcomes | Programme, school, institution, cohort | Response, renamed programmes, successful-worker pay | Vary endpoint, exclude each institution, change label rules |
| Public employer feeds | Ad cluster at retrieval | Platform, employer size, evergreen listings and location eligibility | Restore merged variants, restrict locations, exclude dominant employer |
| Wages | Published percentile within an occupation | Worker and establishment mix | Compare basic with gross, audit classification compression |
| Capital | Announced annual project cohort | Selection, overlapping implementation, no closures | Omit each cohort, split operating and fixed spending |
| Countries | Economy and year | Purposive group, changing model estimates | Independent world series, alternative comparison year |

The hiring frame contains 176 attempted board tokens. A 404 is a failed lookup. A working feed with no eligible posting contributes no ads to the analysis. Neither proves absence of hiring. The 85 employer labels with eligible ads are not a census of Singapore employers. Sampling fractions by size and agency status are unavailable. Avoid post-stratification without an eligible sampling frame.

For future waves keep the original roster, record exits, add a separately labelled refreshment sample and reconcile job IDs before counting new listings. Classify agency statements and multi-position ads manually. Do not use a later first-publication field to reconstruct a historical labour market.
