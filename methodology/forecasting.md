# Short-horizon diagnostics and long-horizon limits

**Question.** Does calendar seasonality improve a one-quarter vacancy benchmark? Use 43 consecutive unadjusted end-quarter observations from Q1 2016 to Q3 2026, MOM via [SingStat M184071](../data/metadata/sg_sources.csv). Evaluate 31 common targets starting in Q1 2019 after three years of history. The forecast function receives only rows strictly before the target. Nothing is tuned.

| Rule | Overall MAE, vacancies | 2019 | 2020–22 | 2023–Q3 2026 |
|---|---:|---:|---:|---:|
| Previous quarter | 7,323 | 1,950 | 9,692 | 6,860 |
| Mean of previous four | 11,877 | 4,288 | 19,085 | 8,135 |
| Same quarter last year | 16,932 | 6,300 | 26,158 | 12,387 |

The rules assume local persistence, short-run smoothing or repeatable seasonality. The quarterly difference reacts faster at turning points, although its own error increased sharply during disruption. Calendar matching and averaging lagged large shifts. Signed error is estimate minus observed. [All errors](../tables/sg_rolling.csv) and [summaries including RMSE](../tables/sg_errors.csv) support independent verification.

This is a retrospective diagnostic on a **single revised vintage**. Industry recoding and survey clarifications were incorporated after some forecast origins. Even an ordered split cannot reconstruct original availability. We therefore withhold real-time validation claims, model selection for deployment, forecast intervals and numerical extrapolation to 2036. No later observation enters a rule as a predictor. To evaluate genuinely historical forecasts, archive releases with timestamp, revisions and horizon, lock each forecast before the target is observed and check errors against both first and revised releases. For interval coverage require calibration on past origins and evaluation over distinct regimes. The 2019 subset has only four targets.
