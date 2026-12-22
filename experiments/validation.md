# Decision tests before release 0.3.0

22 December 2026 · Information cutoff and protocol date · Dataset 2026.12.22-3

Baseline 568c1e3be2b3a447947a6c499fb4dd7fbbb0b563 was cloned from the public tag into a fresh environment. All 59 tests and eight R programs passed with no tracked drift. This is an internal replication. The researchers have seen Phase II findings. No study here has been externally registered.

Separate linked workstreams cover access (033), observed transitions (034), control of value (035) and small businesses (036). The following tests fix the primary comparisons before new scoring. Unavailable inputs do not default to zero.

## EXP-037 · Does retrieval reduce the risk of treating unlike tenders alike?

Use same-agency earlier-year candidates already retrieved in EXP-031. Restrict to FY2025, positive nonexact matches outside the 30 previously judged decisions. Draw up to 24 per stratum [0,0.4), [0.4,0.6), [0.6,1] in ascending SHA-256 order of 'v3' plus tender ID. Mix by a separate hash, show title pairs without scores. Rate as close (substantially same object and service), changed (related with material differences in place, product, service, scale or term), different or unclear. Primary positive is close. Vary it to include changed. Compare a three-shared-keyword screen, the inherited 0.60 similarity cutoff and an added scope-warning rule. Report confusion counts and design-weighted rates inside this finite candidate population. No claim about missed documents outside it. Reject autonomous reuse on any material false positive. Record second-reader disagreement where available.

## EXP-038 · Does an energy screen add information beyond last year's meter?

Use the newly located BCA 2025 workbook. The schema and first three records are known. Test 2025 separately from earlier years. Require commercial groups of at least 20 complete histories. Compare last value and a lag-based pooled linear model using earlier transitions only, with absolute error as primary loss. Check persistence against peer ranks and size strata. No backcasting from current occupancy attributes. Reject a more complex model that fails to beat persistence. Never infer savings from a rank.

## EXP-039 · Can a worker fund the path before a return arrives?

Compare monthly liquid balances for eight strategies at 1, 3, 5, 10 and 20 years. Charge published fees separately from shadow hours. Vary overlapping preparation, time, job interruptions, earnings, real returns and failed sales. Use zero incremental earnings as a control for each strategy. Reject unfunded paths even when their terminal wealth advantage looks positive. Distinguish the value of delivery labour from business surplus and from verified legal ownership.

## EXP-040 · Does demand travel all the way to an independent owner?

Map intermediate assumptions, identify missing links and price reversible tests. A repeated public purchase is evidence of a budget for a bundle. Reject the inference of entry from the purchase alone. A stand-alone opportunity needs evidence of separability, buyer access, repeat positive contribution after replacement labour and permission to retain or transfer the asset. Track trial costs independently of odds. No outreach.

## Execution record

Executed on 22 December 2026. Primary source and observation hashes are in the [registry](../references/sources.csv) and [frozen ledger](../data/metadata/frozen_inputs.json). Run `make reproduce` after setup, then `make verify-r`. No application or commercial trial was conducted.

| Experiment | Result and falsification | Validation boundary |
|---|---|---|
| [037](../reports/54-tender-validation.md) | 11 of 24 strict matches for the first reader at 0.60. Warning loses five of these and still misses material differences. Reject unaided reuse. | 72 separately rated pairs. Reader sensitivity, 4,000 stratified resamples and broader relevance. The warning is exploratory. No confirmed full-specification truth. |
| [038](../reports/55-energy-validation.md) | Fitted change loses in all four building types. Retain last value. | 693 eligible observations. A single retrospective test year. Refit from the restricted workbook separately. |
| [039](../reports/56-capital-and-time.md) | Regret leader changes when pay increments are equal or zero. Financing can bind before any positive return. | No placement likelihood. Test lower expenses, different savings, overlapping education, closure and negative pay. |
| [040](../reports/58-buyer-and-dependency-tests.md) | Recorded losses and 13 adjacent award records leave the sale link unobserved. | Compare evidence and substitutes along each path. No conversion rate. |
| [041](../reports/57-ownership-tests.md) | Exploratory test added after reading the issuer accounts and Federal Reserve survey. Does self-employment assure positive equity? The nonemployer median is zero. Both vesting and forfeiture appear in the employee plan. | Reconcile both share years. Reprice 48 sale cases with replacement work. Do not convert share units to people, medians to probabilities or example contracts to sales. |

For the private reading packet, obtain the matching MOF file as described in [Phase II](../methodology/opportunities.md) and run `.venv/bin/python -c 'from src.viability.scope import packet; packet()'`. Only the identifiers, assessments and differences are released. Review the shuffled pairs before opening any judgement file. `derive()` in the same module returns the scope indicators from original titles. The offline analysis starts from fixed indicators and both sets of labels. [Corrections](../updates/review-0.3.0.md)
