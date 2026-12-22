# 23 · Which conclusions survive an adversarial review?

Last updated 22 December 2026 · Sensitivity checks across the first release

## Question and finding

Would a different market, denominator, definition or forecast origin change the conclusions? The decline in matched programme employment rates persists across observed starting years. Other apparent findings, including a majority of AI mentions and an industry difference in analytics vocabulary, change with simple coding decisions.

## Tests of the evidence

| Original inference at risk | Adversarial check | Outcome | Remaining explanation |
|---|---|---|---|
| Persistent industries have strong current hiring | Compare year-on-year vacancy stocks for each qualifying industry | All three fell | Filled openings, cancelled jobs and slower churn all reduce stocks |
| Real graduate pay stagnated | Move the initial cohort to 2019 | Median real growth rises to 4.75% across 51 matched cells | Different programme survival and a different cycle |
| A majority of adverts signal AI work | Exclude one type of hiring notice | Mentions fall below half | Other boilerplate may remain, genuine descriptions may be removed |
| Analytics vocabulary is more common on finance boards | Require strict Singapore labels | Finance 31.56%, industrial 31.58% | Employer and role mix drive the comparison |
| A common ISCO code makes jobs comparable | Measure the ratio of highest and lowest occupational medians within each group | Median ratio 1.33 in 108 groups | Genuine specialisation and different seniority can drive dispersion |
| The highest-ranked occupation is robust | Apply five preference schemes, then remove long training routes | The sole common top-ten role fails the training screen | Entry education understates preparation costs |

![Occupational ranking sensitivity in the US screen](../figures/comparison_ranks.png)

## Time-series failure case

The [forecast diagnostic](../methodology/forecasting.md) compares fixed one-quarter estimates for 31 targets. Previous-quarter mean absolute error was 1,950 vacancies in 2019 and 9,692 in 2020–22. The second window includes a structural disruption by construction. A short calm window would understate later risk. An archive of first releases is needed to assess revision effects before live forecasting.

## Biases that the tests cannot remove

Vacancy duration increases the chance of appearing on a particular day. Networks of public employer boards underrepresent offline hiring. Small establishments are absent from portions of the official evidence. Survivor bias also affects exact programme links. Corporate publications disproportionately describe investments that management considers promising. A division's gross expansion can coincide with cuts elsewhere. Country comparisons can move with participation, demographic composition and revisions to modelled estimates.

An employer-holdout extraction audit is still needed. The [98 checks](../tables/hiring_audit.csv) were used to revise the rules and cannot supply unbiased performance estimates. Employer responses on AI adoption may reflect pre-existing reorganisation. Observational timing and a field experiment on a specific task answer separate questions.

## Conclusion and references

Prioritise failures that would change a decision. If independent employer panels show continuing junior hiring after adoption and stable activity, weaken the displacement hypothesis. If local operations fail to scale with commissioned capacity, revise the industrial pathway. If the labour-force denominator changes, re-estimate rather than chain survey levels.

[Industry windows](../tables/sg_sectors.csv) · [Graduate contrasts](../tables/sg_sensitivity.csv) · [Ad definitions](../tables/hiring_samples.csv) · [Finance contrast](../tables/sg_ad_contrasts.csv) · [ISCO dispersion](../tables/comparison_isco.csv) · [Preference sensitivity](../tables/comparison_sensitivity.csv) · [Open issues](../methodology/limitations.md)
