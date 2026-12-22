# 54 · A useful precedent can be a dangerous template

22 December 2026 · EXP-037 · Singapore Ministry of Finance open tender decisions

**Reject automatic reuse of a previous scope.** Of 24 highly similar title pairs, the primary reader judged only 11 close enough in substance. Yet 23 were close or related with material changes. A comparison aid may be useful precisely because specifications differ. Its commercial value depends on what a reviewer catches and how long that takes.

## A separate judgement sample

Use the [earlier retrieval file](../tables/opportunity_retrieval.csv) with FY2021–24 candidates for FY2025 decisions, same agency and no later-year tokens. Exclude normalised exact hits and every target in the previous 30-pair manual sample. Require a positive best score. This gives 1,883 candidate pairs, including no-award decisions. Select 24 by a [prespecified deterministic draw](../experiments/validation.md) in each band. Band populations are 1,070 below 0.40, 368 from 0.40 to below 0.60, and 445 at or above 0.60.

Two internal AI readers separately inspected the 72 mixed-order title pairs. The first knew the design and judged before viewing per-case scores. A fresh second reader saw only shuffled pairs and a rubric, with no scores, previous judgements or surrounding research context. These are independent readings by related systems, **not independent human or buyer validation**. Keep both [labels and short reasons](../data/snapshots/viability_judgments.csv). They agreed on 66 of 72 four-way labels. Of 16 primary close judgements all were also close for the second reader. Four additional second-reader positives included separate batches of similar works. One borderline case involved geographic versus pipe-size scope.

## Precision and recall inside the candidate set

A positive requires substantially the same object and service. Related but changed, different and unclear count against the strict test. Reweight each observation by band population divided by 24. The counts below are unweighted to keep the denominator visible. Rates use those design weights.

| Rule | Accepted | Close | Other | Missed close | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| Three common keywords | 67 | 16 | 51 | 0 | 16.9% | 100.0% |
| Jaccard at least 0.60 | 24 | 11 | 13 | 5 | 45.8% | 72.7% |
| Threshold plus no change warning | 12 | 6 | 6 | 10 | 50.0% | 39.6% |

The keyword baseline screens the **same selected pair**, already favoured by overlap. This is a test of filtering, not an independent search engine. Other candidates and no-hit decisions were not labelled. Corpus recall, invitation-time performance, manual minutes and winning bids are unobserved. The later year is held out from candidate history but earlier research has seen the year. This is not a prospective validation.

For the second reader the threshold gives 58.3% precision and 68.2% recall. For the broader primary question of possible relevance, precision rises to 95.8% and recall falls to 37.1%. In 4,000 within-band resamples the central 95% range for primary strict precision is 25.0–66.7%, and recall 52.6–91.1%. The resampling assumes exchangeable pairs inside bands and ignores repeated buyers and shared source tenders. It cannot expose missed errors in empty cells, explain reviewer bias or establish national accuracy.

## Can a change warning make reuse safe?

The exploratory warning compares numeric tokens excluding calendar years and added or removed action families such as installation, lease and maintenance. The rule was built after the first reading. Treat it as development evidence. In case 28 a new island changes a maintenance scope. In case 62 the sport changes. Both escape the warning. The [lookup](../src/opportunity/lookup.py) can nominate comparisons. The [difference function](../src/viability/scope.py) can prompt review but cannot approve reuse.

In this balanced set the warning saves seven false acceptances while missing five extra close pairs. If one false acceptance costs F and one missed precedent M, the warning lowers loss only when 7F exceeds 5M before review costs. All affected pairs are in the same band. At ten minutes to reject a false candidate, the 13 false positives from the threshold would consume 130 minutes, an illustration. No time was measured. Suspend any offer of autonomous comparison. Test manual versus assisted review on new specifications with independent adjudication before claiming time savings.

[Official decisions](https://data.gov.sg/datasets/d_acde1106003906a75c3fa052592f2fcb/view) · [Pairs and warnings](../tables/viability_pairs.csv) · [Performance](../tables/viability_performance.csv) · [Resampling](../tables/viability_resamples.csv) · [Agreement](../tables/viability_agreement.csv)
