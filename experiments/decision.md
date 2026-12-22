# EXP-047 · When does another hour of research help?

22 December 2026 · [Protocol](resource-protocol.md) · [Time budgets](../tables/options_time.csv) · [Conditional regret](../tables/options_regret.csv) · [Python](../src/options/budget.py) · [Independent R arithmetic](../src/options/verify.R)

**Stop if the next result cannot change the decision.** Time boxes below cap losses. They do not predict learning speed, sleep, productivity, employer support or the availability of a specific course. Preserve ordinary work, health, recovery and existing obligations first. Never treat an unallocated hour as a paid shift forgone.

## The resource constraint

Start with discretionary hours actually available after protected commitments. Four-week capacity is four times that amount. Subtract four weeks of [study load](../reports/56-capital-and-time.md), language practice, preparation for professional feedback, commercial research and a technical sample. A separate case allows two project hours to be done during work **only if explicitly released**. Do not count those hours a second time. A negative balance rejects a plan. Spare time can remain unused.

| Free per week | Four-week balance after 1,800 hours over two years | Feasible next step without work release |
|---:|---:|---|
| 10 | −29.2 h | Reconsider pace before adding anything |
| 18 | 2.8 h | One short exercise, no four-hour bundle |
| 20 | 10.8 h | Eight-hour review plan leaves 2.8 h |
| 24 | 26.8 h | Capacity alone gives no reason for another report |

The four-hour test uses two hours on a task, one on explaining it and one on role requirements. The eight-hour option adds two practice hours, one language hour and one preparing for permitted review. A sixteen-hour option adds eight hours of research with no assumed additional benefit. At 20 hours free each week it overruns by 5.2 hours. At a chosen S$20 per otherwise unpaid hour that extra research consumes S$160 in time value. No cash expense is imputed. A short exercise can replace part of existing study only if the work really overlaps.

## Information value has an upper bound

Use the 3% [cash model](../src/options/education.py) with £15,000 at S$1.70, no missed pay, 1,800 hours valued at either zero or S$20, five and ten years. Four conditional states span zero gain, S$500 after study, S$1,000 after study or S$500 after study when S$500 was available without study from month seven. Study gains start in month 25. These scenarios deliberately include both an indispensable credential and a costly delay. None is assigned a likelihood.

Let V be the study increment over work alone. Regret is max(0,V) minus the chosen increment. Before the first bill allow a four-hour test with no delay or additional cash cost. Perfect information chooses the better path every time, a reversed signal always chooses the worse, no information leaves the person working. The perfect case is a ceiling on avoided error. A practice task cannot reveal lifetime income. A bill due before feedback or a lost intake can invalidate even this ceiling.

| Max regret across four states, S$ | Work | Commit to study | Perfect test | No useful signal | Reversed |
|---|---:|---:|---:|---:|---:|
| 5 years, time at zero | 7,611 | 33,485 | 0 | 7,611 | 33,485 |
| 10 years, time at zero | 55,665 | 33,485 | 0 | 55,665 | 55,665 |
| 10 years, time at S$20 | 20,751 | 68,399 | 80 | 20,831 | 68,479 |

Even the smaller worst loss switches with horizon and time value. The available states bound this result. There are no defensible priors or estimates of signal reliability for expected sample information, Bayesian or bandit allocation. In any specified two-outcome case with no false positives the minimum probability of averting a loss L is test cost divided by L. If a test cannot avert any decision loss, avoid it. False positives and delay raise the required benefit.

## Mechanisms to check in the field

| Framework | Observable implication and stop condition |
|---|---|
| Resource-based view and comparative advantage | Compare the same explanation of a defect with and without operational context. Keep the context only if it changes a feasible check, reduces time or prevents a miss. A rare skill is not established by co-mention. |
| Human capital and path dependence | Separate prior troubleshooting from formal maintenance tenure. Verify the exact gate that would disappear with training. Avoid another credential when it leaves the gate unchanged. |
| Social capital and transaction cost economics | Check who trusts, supervises and signs off on the second delivery. Count coordination and rework time. Withdraw private asset claims if the relationship or rights remain with another party. |
| Effectuation and real options | Use a lawful public example with existing equipment. Keep the right to stop before non-refundable tuition or equipment. Actual withdrawal terms take precedence. |
| Information value and exploration versus exploitation | Prewrite the decision a better result would change. Prefer one task with an acceptance criterion to another research cycle. Stop when the marginal signal cannot alter the choice. |
| Economic rent and opportunity cost | Subtract the best credible alternative and the cost of replacing sales, delivery and supervision. Do not attribute a common raise to study. |
| Risk of ruin | Ring-fence obligations and a personal reserve. Reject any plan crossing it even if terminal value is high. This is a liquidity constraint with no estimated failure probability. |

## Decision quality and outcome quality

[Download the offline exercise](../docs/decision-lab.html) and open it locally. It locks the written choice before revealing four shifted weeks. The sample uses the highest request count over weeks 157–208 and the prior eight weeks to set a deliberately simple teaching rule. No future week selects the part. The team inspected later outcomes before publication. This is a historical exercise, without independent participant testing.

Use the [journal](../docs/decision-journal.csv) only in a private copy. Record the decision before acting, cite dated evidence, keep the rejected alternative and specify an adverse outcome. Append a linked review row. Assess the original process against its own information cutoff before scoring the outcome. Do not revise the original decision after seeing results. A correct reconciliation can cost more on the realised path. A lucky guess earns no process credit.

For each review ask whether failures and missing buyers were counted (survivorship and selection), whether a base rate was inverted, whether contrary evidence was hidden, whether a signal deserved confidence and whether the next unspent dollar is justified. Exclude sunk costs. Avoid paralysis by allowing one bounded correction. If the experiment displaces needed rest or produces no decision change, stop. [Decision memo](../reports/59-validation-decisions.md)
