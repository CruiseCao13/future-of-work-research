# EXP-045 · What survives the holder's departure?

22 December 2026 · Dataset 2026.12.22-4 · Singapore with selected international comparators

## Recorded before computing follow-up

**Primary question.** Does a majority of supplier labels without a recent observed Singapore open-tender award subsequently win another award within two years? The archive was used in earlier releases. This is a new retrospective event study, not an untouched validation set. A majority is a test of a claim that repeat awards are common, not a business hurdle rate.

For FY2022 and FY2023 separately (years starting April), index the first single-line award per supplier label in that fiscal year. Use only one row awarded to suppliers under the [frozen MOF data rules](../src/opportunity/prepare.py). Exclude labels with multiple buyer names on the index date. Compare those absent in the preceding fiscal year with labels present then. Record any subsequent single-line win at the same buyer, any other buyer, both and neither. Exclude same-day ties. Use fixed 365- and 730-day follow-up. Test sensitivity to using all available prior fiscal years and to dropping the first 30 days of follow-up, when simultaneous procurement decisions could dominate. Keep years separate because labels may recur. No revenue sums, probabilities of a new contract, firm formation rates or causal inference. The archive contains awards, not the number of bids or bidders.

Other components of this study are exploratory. Case sources were selected and read before specifying the comparisons. A legal right, actual payment and the ability to replace selling and delivery labour are distinct questions.

## Results · Another award is not necessarily a renewal

From the [Singapore Ministry of Finance file](https://data.gov.sg/datasets/d_acde1106003906a75c3fa052592f2fcb/view), the [previously released snapshot](../data/snapshots/opportunity_tenders.csv) has 9,294 single-line records marked as awarded to suppliers, representing 3,523 distinct labels from 1 April 2021 to 31 March 2026. A label is the truncated hash of a trimmed, uppercased supplier name. Buyer means exact agency name. The outcome is another dated award anywhere in this frame, regardless of amount or scope.

| Fiscal year of index | Seen in previous FY | Eligible labels | Any by day 365 | Same buyer by day 730 | Other buyer by day 730 | Both | Any by day 730 |
|---|---|---:|---:|---:|---:|---:|---:|
| 2022 | No | 739 | 168 | 116 | 164 | 32 | 248 (33.6%) |
| 2022 | Yes | 443 | 269 | 162 | 275 | 98 | 339 (76.5%) |
| 2023 | No | 760 | 178 | 116 | 198 | 31 | 283 (37.2%) |
| 2023 | Yes | 409 | 263 | 152 | 268 | 91 | 329 (80.4%) |

The same and other buyer columns overlap. Subtract both once. Three labels in FY2022 and five in FY2023 had ambiguous first buyers and were excluded. A label can enter both annual analyses. Among labels absent the preceding year, **the majority claim fails in both cohorts**. Even among the 283 FY2023 repeats, 167 appeared only at another buyer. One reference site may help, but the data do not tell us who made an introduction or whether the second award used the same capability.

### How fragile is this result?

1. [Lookback and timing](../tables/rights_repeat.csv). Requiring absence over both available prior years cuts the FY2023 repeat count to 186/591 (31.5%). Removing the first 30 follow-up days under the one-year lookback leaves 242/739 (32.7%) and 279/760 (36.7%). Simultaneous purchases alone do not explain the difference.
2. [Exploratory follow-up expansion](../tables/rights_coverage.csv), designed **after** the primary result. Keep the exact same index and previous-year test. Now permit dated supplier lines in item awards and interface records as subsequent appearances. This adds 69 and 91 repeat labels respectively to give **317/739 (42.9%) and 374/760 (49.2%)**. The comparator groups move to 369/443 and 349/409. Further dropping punctuation, spaces and underscores in follow-up name matching gives 319 and 375 labels, with possible false joins. These matches count appearances even if a line does not represent a separate buying decision.
3. **A reviewer challenged the time origin.** An absence in the preceding fiscal year can cover very different intervals before the index. Because no earlier index-year single-line win is possible by construction, this also screens out some winners more than 365 days before the observed index. Reclassify using exactly the previous 365 days, still using single-line histories and keeping the annual index dates. On days 1–730, the wider exact-name counts among previously absent labels become **432/888 (48.6%) and 463/862 (53.7%)**, against 254/294 (86.4%) and 260/307 (84.7%) for previously observed labels. In FY2023, the change brought in 102 additional labels with 89 subsequent appearances. The claim that fewer than half repeat **reverses** for that cohort. Single-line follow-up alone yields 351/888 and 363/862. The stable result is the descriptive difference by prior visibility, not a majority threshold.
4. The FY2023 wider result under the preceding fiscal year definition is only seven exact-name matches below a strict majority. A different channel could easily change it. Unobserved purchases include private orders and routes outside open tenders. See [MOF procurement processes](https://www.mof.gov.sg/policies/government-procurement/procurement-processes/). An agency rename can mimic diversification. Missing activity, labels split across names, common names and unknown ownership complicate firm identification.

These calculations concern **selected award recipients**. A label can be an incumbent that sold through other channels. Repeat winners may be larger or bid more often. Without bids, eligibility, pre-existing contracts and follow-up payments, the data cannot estimate a referral effect, first-customer probability, renewal rate, cash collection, margin or individual access. No interval addresses this selection. A purchase history can justify checking who holds an account, never assuming that an employee can take it along.

## Rights and access checks

[Report 57](../reports/57-ownership-tests.md) compares realised shares, membership and search outcomes against claims on future cash. [Nineteen routes](../data/metadata/rights_routes.csv) distinguish how a claim is obtained, who owes performance, how it may be lost and which questions remain open. These are overlapping mechanisms, not a sample from which to estimate the prevalence of ownership. Financing and liability checks are investigative questions unless sourced terms are supplied. Blank cost, payment-lag and repeat-share fields in the [customer evidence](../data/snapshots/rights_buyers.csv) mean no comparable measure. A report of subscription revenue is not a bank receipt. Negative experiences in these purposively selected accounts do not supply a failure denominator.

### Reproduction

- Run `python -m src.claims.analyse`, `python -m pytest tests/test_rights.py` and `Rscript --vanilla src/claims/verify.R`. R uses distinct event sequences per supplier and reconstructs balances, fractions and stress calculations to absolute tolerance 0.00000051. The first R draft split sorted tenders using unsorted labels. It failed the cross-check. Sorting before grouping fixed the mismatch without changing the Python results. This is an internal numerical cross-check.
- The optional wider extraction uses the unchanged MOF release at `data/raw/opportunity/2026-12-22/awards.csv`. Run `python -m src.claims.extract` and compare the file in `data/interim/` against [twelve frozen aggregate cells](../data/snapshots/rights_followup.csv). Run `RIGHTS_RAW_CHECK=1 Rscript --vanilla src/claims/verify.R` to reconstruct those cells directly. Both were checked locally. Offline replication without the original uses the aggregate cells. The acquisition hash gate is defined in [the original preparation module](../src/opportunity/prepare.py). Contains information from Singapore MOF Government Procurement via GeBIZ under the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence).
- [Sources](../data/metadata/rights_sources.csv) and [claim trace](../data/metadata/rights_claims.csv). Grant, dividend and fund-status rows are selected facts transcribed from the underlying statements. No individual records, advertisements, applications or customer contacts were used to test ownership.
