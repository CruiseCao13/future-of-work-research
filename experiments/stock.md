# EXP-044 · Can a replenishment decision beat a simple review?

## Protocol · 22 December 2026

**Question.** Does modelling intermittent industrial requests justify changing orders? A candidate passes only if it beats a four-week mean replenishment rule on total relevant cost without reducing immediate fill, both in the central case and under each stated stress. Also compare against a buffered periodic rule and a simple frequent review. An advantage over an unbuffered rule alone does not justify adopting a more complex forecast.

Freeze the following choices before computing results. Use all six files of [B2B-Parts-Rec v1](https://doi.org/10.5281/zenodo.19492687), in shifted time. Form 312 fixed seven-day bins beginning on the first day of the first file year. For each part retain one request per order. In the first 156 weeks require at least eight requests and four active weeks. Freeze membership and ABC by training value, XYZ by training variation. Allow 52 weeks to establish operating state. Score the last 104 in order, with no resets at the midpoint. Keep items that cease trading. Show the fraction of all later requests represented by the training cohort.

Use one hypothetical unit per request. Model regular deliveries in two weeks. Compare four-week periodic policies, frequent review, reorder points with safety stock, min–max, economic order quantities and intermittent forecasts. Keep the review rule fixed for forecast comparisons. Charge simulated order, holding and emergency costs. Stress supplier delays, cheaper emergency cover, more expensive capital, larger batches and possible unrecorded demand. Report fill, misses, interventions, stock, stability and sensitivity. No physical quantities, receipt dates, opening stock, rejected orders, procurement costs or transport premiums are observed. No commercial or Singapore savings claim is possible.

Separately measure repeats after the first *observed* order. This can test how much demand comes from previously seen accounts. It cannot establish the mechanism, cost or timing of acquiring a new customer.

## Result · Measure the exception before changing the rule

**No candidate cleared the cost and immediate service gate in all eight scenarios.** In the central simulation a weekly review with a buffer fills 89.29% from stock, against 77.31% for an unbuffered four-week rule. It consumes **32.49% more average on-hand value** for a 1.81% reduction in relevant costs. That small advantage vanishes below an emergency premium of 23.12% of each part's value proxy. At 5% the weekly rule costs 26.38% more. Review frequency and the buffer change together in this comparison. Holding the four-week interval fixed shows that adding a buffer alone raises fill to 93.45% and increases total cost.

**Decision.** Defer a forecasting product. If permitted access becomes available, first reconcile urgent orders with ordinary stock issues. Find the premium, the part values exposed, service constraints, order handling costs and receipt delays. Without those records the test cannot identify an economical ordering rule. A public notebook or calculation alone cannot establish employer interest, client access or a sale.

![Cost difference for two replenishment rules under different emergency charges](../figures/stock_threshold.png)

## Observed · How much demand is accessible to an outsider?

[B2B-Parts-Rec](https://zenodo.org/records/19492687) covers industrial parts and supplies for food and beverage manufacturing clients across regions. The six files contain 285,941 lines and 24,532 orders from 238 accounts. The [authors' dictionary](https://github.com/Infraste03/B2B-Parts-Rec) describes a fixed date shift. File labels 2024–2029 are anonymised. All files were available on 22 December 2026. These observations cannot be assigned to calendar events, railway operations or the Singapore market.

Of the final 7,837 orders, **7,715 (98.44%)** came from accounts already present before the final 104 weeks. Each account enters one [first-seen cohort](../data/snapshots/stock_accounts.csv). A repeat requires another order on a later day, with at least 364 days of record coverage from the initial order to be included in the denominator.

| First appearance in a 52-week block | Accounts | With full follow-up | Repeat within 28 days | Repeat within 364 days |
|---|---:|---:|---:|---:|
| First block | 158 | 158 | 69 | 135 |
| Blocks two through five | 75 | 75 | 9 | 37 |
| Last block | 5 | 0 | Unobserved | Unobserved |

First-block relationships may predate the files. Later entrants could also be returning accounts. A missing repeat could reflect a different supplier, a long part life or an inactive plant. There are no unsuccessful bids, introductions, first payments or supplier acquisition costs here. The account totals establish a reason to investigate access through an existing supplier. They cannot estimate a newcomer’s odds. Do not apply the 98.44% order share to a prospective client list.

## Observed · Which requests are replayed?

The [weekly frame](../data/snapshots/stock_frame.csv) contains 221,886 distinct order–part combinations after collapsing multiple lines for the same item on one order. Each order maps to one date and one account. A request is evidence of ordering activity. Several lines could represent several machines. Physical volume remains unknown.

| Phase | Shifted weeks | Use |
|---|---|---|
| Training | 1–156 | Choose 2,694 recurring parts, set valuations, fit the pooled model and freeze segments |
| Warm-up | 157–208 | Start from zero, let each policy develop its own stock and open orders |
| Test | 209–312 | Compare the same requests at each origin using only prior weeks and current receipts |

The selected parts represent **49,353 of 68,212** later requests (72.35%). Keep all 235 parts with no subsequent test requests. Across the 280,176 scored part-weeks 87.20% contain no request. Slow retirement and new products remain a blind spot. A blank week can also mean suppressed orders, unavailable parts or incomplete capture. No source inventory quantity, order fill or actual stockout frequency is available.

## Conditional · What each policy changes

Each request consumes one hypothetical unit. A part's value index is its training median positive order-level price, divided by the median across parts with prices (39.25 in file units). Collapse duplicate lines by their median price first. For 62 parts lacking a positive median input after filtering, set the index to one. Customer price need not equal inventory acquisition cost. The equal-values case removes price dispersion.

Measure inventory position as on-hand plus undelivered regular orders. At the opening of each week, receive due orders, review position, place orders and then process requests. Regular orders placed before week *t* are usable before week *t + 2* in the central case. Fill denotes units immediately available divided by units requested. Assume every residual unit obtains urgent cover without changing regular stock. Real emergencies can involve delays, service penalties or impossible substitutions.

Use trailing 52-week mean *m* and population standard deviation *s*, including zeros. Round targets up. The buffered target for *h* weeks is *h m + 1.28 s √h*. The multiplier is a common experimental setting with no guaranteed service probability. The programmed rules are as follows.

| Rule | Intervention |
|---|---|
| Periodic | Every four weeks order up to six times the mean, without a buffer |
| Buffered | Same calendar with a six-week buffered target |
| Weekly | Each week order up to a three-week buffered target |
| Min–max | Review weekly. When position is at or below a two-week buffered threshold, restore to the six-week buffered target |
| Event EOQ | Fixed training reorder point for two weeks with buffer. Replace each threshold crossing by a lot of size √(104 × training mean × order fee / annual carrying charge per unit), nearest integer, at least one |
| Croston | Weekly rule with *m* replaced by smoothed nonzero size divided by smoothed inter-arrival time |
| SBA | Croston forecast multiplied by 0.95, retaining the same weekly buffer |
| Ridge | Weekly rule with a pooled one-week forecast replacing *m*, truncated at zero |

Event EOQ represents continuous position review on a weekly shipping calendar. With fixed lot and threshold, only issues from regular stock reduce position. Crossings between receipts can be counted together at the next dispatch boundary. Each lot incurs an order fee. This does not measure the value of minute-by-minute dispatch.

For Croston use the first demand size and its one-based week for initialisation. Update both components with smoothing weight 0.1 at each active week. See [Ducharme, Agard and Trépanier, equations 3–5](https://www.cirrelt.ca/documentstravail/cirrelt-2024-02.pdf) for the SBA form. Both can keep forecasting an obsolete part. The ridge model uses the prior week, trailing means over 4, 13 and 52 weeks, and the trailing 52-week fraction of active weeks. Fit weeks 53–156 by squared loss with unit penalty on unscaled slopes only. Freeze coefficients. All methods update inputs at each origin and hold each estimated rate constant over its planning horizon. Weekly mean absolute error (MAE) scores the one-step rate alone. For event EOQ it reports the companion rolling mean diagnostic. The reorder point stays fixed.

### Cost, exposure and stability

Relevant cost equals the sum of three charges over 104 weeks. Pay 0.25 index units per regular order event per part, 0.26/52 times closing on-hand value per week and a 25% premium on emergency value. The base cost of supplying each request is common. This is a continuing-operation comparison without a final liquidation or write-off. It excludes shared shipping, minimum spend, supplier capacity and downtime penalties. Stock and pipeline values measure exposure under these assumptions. Cash credit terms and actual working capital remain unknown.

| Central simulation | Cost index | Immediate fill | Emergency units | Regular events | Average on-hand value | MAE |
|---|---:|---:|---:|---:|---:|---:|
| Periodic | 26,802 | 77.31% | 11,198 | 21,363 | 19,307 | 0.250 |
| Buffered | 27,849 | 93.45% | 3,234 | 21,230 | 37,475 | 0.250 |
| Weekly | 26,318 | 89.29% | 5,284 | 32,102 | 25,580 | 0.250 |
| Min–max | 26,884 | 94.74% | 2,596 | 19,991 | 38,392 | 0.250 |
| Event EOQ | 27,247 | 96.91% | 1,527 | 12,129 | 42,577 | 0.250 |
| Croston | 26,156 | 89.05% | 5,402 | 31,890 | 25,044 | 0.287 |
| SBA | 26,274 | 88.54% | 5,656 | 31,876 | 24,649 | 0.281 |
| Ridge | 27,159 | 90.50% | 4,688 | 30,585 | 29,784 | 0.253 |

[All 64 comparisons](../tables/stock_results.csv) include the central case and seven one-factor changes. Double actual lead time without warning, lower the emergency premium to 5%, double annual carrying cost, double units per request, add possible missed demand, equalise values, or cut order fees by 90%. The missing-demand stress inserts a unit in a quiet test week if the zero-based row and week indices sum to a multiple of 52. This adds 4,697 unrecorded units visible in stock balances alone. It tests exposure to a specific pattern. There is no identified bound on lost orders.

- **Price the decision.** Subtract periodic costs from weekly costs. Regular ordering and holding rise by 5,946.79 units while emergency value falls by 25,725.26 units. Their ratio gives the [premium at parity](../tables/stock_contrasts.csv). Under a four-week supplier delay, weekly fill falls to 79.15%. No strategy passes more than five scenarios. These nested comparisons have no probability weights.
- **Inspect the concentration.** Weekly review with a buffer increases cost on 1,749 parts and decreases it on 689. Among 423 class A parts it reduces cost by 2,029 index units. B and C costs rise by 455 and 1,089. Training-only ABC assigns parts in descending training request value using prior cumulative shares below 80%, below 95%, then the remainder. X, Y and Z denote training coefficients of variation at most one, above one through two and above two. The [segments](../tables/stock_segments.csv) are descriptive. Picking a hybrid rule now would reuse the test data.
- **Check operational workload.** A shared warning fires when opening stock is below a one-week buffered mean target. Under weekly review 3,769 part-weeks require emergency cover. The signal misses 1,418 and raises 16,588 false alerts. Only 12.41% of alerts coincide with a shortage. Part criticality is unknown. Do not route every warning to a human. The weekly rule adds 10,739 order events, though mean total absolute week-to-week change in quantities falls from 719 to 651. Excess measures average on-hand value above 13 weeks of training usage by part. Closing inactive value covers parts with zero recorded requests over the scored interval.
- **Challenge the forecast.** Croston lowers central cost by 0.61% against weekly mean review but slightly reduces fill. Its fill is lower in the [first test half](../tables/stock_stability.csv) and higher in the second. Ridge improves fill at a cost premium. No holdout supports an unconditional upgrade.

### Follow-up diagnostic after initial scoring

What happens if the planner sees only warehouse issues, while another buyer handles shortages? For four mean-based rules, start the test with the same state and drop urgent purchases from the history used to make subsequent forecasts. Keep all requests for scoring. Under [periodic review](../tables/stock_feedback.csv), MAE falls from 0.250 to 0.236 even as fill drops from 77.31% to 72.16% and emergency units rise from 11,198 to 13,739. With mostly quiet weeks a smaller forecast can look better on absolute error. This extra scenario was added after inspecting the main outputs. It does not establish that the source records missed any requests.

### Internal challenge after the main test

The initial protocol called the bins complete. The last observed shifted request is on 20 December of file year six, three days before the end of the last bin. This could be a real quiet period or incomplete capture. Removing the final week leaves 48,445 requests and a weekly cost advantage of 572.73 (26,041.07 against 26,613.81). The direction survives.

**Frequency was confounded with buffer size.** Keep four-week reviews and change only the safety multiplier. At 0.50 the simulated cost is 25,559 with 85.48% fill. At 1.00 it is 26,652 with 91.15% fill. Both are cheaper than no buffer under central prices. The 1.28 setting costs 27,849. A plan to increase review frequency should first be compared with adjusting the buffer in the existing process. This post-hoc challenge cannot nominate a winner without another test. [Ten challenge rows](../tables/stock_challenge.csv) are independently reconstructed in R.

## Smallest decision-changing exercise

Use the [public weekly series](../data/snapshots/stock_panel.csv.gz) for a two-hour reconciliation exercise with an existing computer and no additional cash. Explain one false warning, one missed shortage and the largest premium the periodic rule can absorb before switching. The opportunity cost is two hours of competing study or job screening. The alternative explanation is that an established purchasing system already records all exceptions and separates critical parts appropriately. Stop when the cost threshold cannot be compared with permitted data or no action changes. Before a live test require authorisation, a decision owner and actual orders, receipts, stock counts, handling time and criticality. No such test occurred.

## Reproduction, attribution and licence

Adapted from Francesca Stefano, Francesco Zanichelli and Dietmar Jannach, *B2B-Parts-Rec*, v1, Zenodo, 10 April 2026, [DOI 10.5281/zenodo.19492687](https://doi.org/10.5281/zenodo.19492687), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The authors request citation of *B2B-Parts-Rec: A Novel Dataset to Study Business-to-Business Recommendation Problems*. Changes include date indexing, collapsing lines, aggregating accounts, selecting parts and removing identifiers. The derived observations retain CC BY 4.0. The scenarios and interpretation belong to this project. [Sources](../data/metadata/stock_sources.csv) · [Claim register](../data/metadata/stock_claims.csv)

From the repository root after setup, run the following. The optional acquisition step reads six reviewed source files, about 194 MB, checks their hashes and regenerates the three public inputs. Changed bytes stop collection. A new data revision needs separate review. All other steps work offline.

```sh
# Optional licensed source reconstruction
.venv/bin/python -m src.stock.collect
# Offline
.venv/bin/python -m src.stock.analyse
MPLBACKEND=Agg .venv/bin/python -m src.stock.figure
Rscript --vanilla src/stock/verify.R
.venv/bin/python -m pytest -q tests/test_stock.py
```

The independent R implementation uses a dated order ledger and checks all cost components, immediate fill and warning counts over 64 policy cases and four feedback runs. It also reconstructs the seven parity points from the central paths. Absolute tolerance is 0.000001 against six-decimal outputs. This verifies arithmetic under specified assumptions. It supplies no external validation of the cost inputs.

### Does the cost advantage travel across parts?

**Withdraw any general claim that more frequent review is cheaper.** The [concentration stress](../tables/stock_concentration.csv) removes 27 parts above the 99th percentile of training request value. Weekly review then costs **510.11 more** than periodic, reversing the original 484.52 advantage. Capping unit value at the training 95th percentile instead costs 492.10 more. Fill still increases about 12 percentage points. Prices affect the objective even if order timing is unchanged. These are retrospective sensitivity checks without a new holdout.

An always-zero forecast achieves absolute error of 49,353 ÷ 280,176 = 0.1762, below all tabulated forecasts. A zero-stock target starting empty would fill no requests from stock. This is why forecast error alone fails as a purchasing objective. Before testing any live process, verify the value basis, unusual orders and emergency costs with the authorised decision owner.
