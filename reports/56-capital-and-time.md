# 56 · Can a worker finance a transition that eventually pays?

22 December 2026 · EXP-039 · Conditional Singapore-dollar stress tests

## What changes the education decision?

**Treat the 54-month delay as a slow case.** It adds six months of search and experience to the long end of a [24–48 month part-time schedule](https://www.stat.nus.edu.sg/education/graduate/msc-in-statistics/prospective-students/). It is not the observed time to an offer. Compare unchanged employment against a ten-year opportunity window, counted from enrolment. With all search and preparation during study, the shorter path has 96 earning months. The sequential long path has 66. The student keeps working in both cases.

| Fee scenario | First gain month | Monthly cash hurdle | Including 960 hours at S$20 |
|---|---:|---:|---:|
| Eligible local, S$22,562 | 25 | 235 | 435 |
| Eligible local | 55 | 342 | 633 |
| International list, S$52,320 | 25 | 545 | 745 |
| International list | 55 | 793 | 1,084 |

These are **required additional disposable dollars**, rounded, under [published fee schedules](../data/snapshots/mobility_fees.csv), not estimated graduate premiums. At 24 months, 960 hours means roughly nine hours per week. Someone constrained to five needs a different workload or timetable. Actual required hours are unknown. A six-month overlap is infeasible where graduation must precede entry.

Let m be positive earning months. Cash hurdle equals fees plus actual earnings forgone, divided by m. Economic hurdle adds a chosen value for unrewarded time and any positive surplus of a feasible alternative, again divided by m. Never value paid work lost as leisure lost for the same hours. Stress S$0, 10, 20 and 40 per non-work hour and a separate S$4,000 income interruption. No remaining earning month gives an undefined hurdle.

The [earlier S$1,477 and S$1,928 thresholds](43-economic-mobility-simulation.md) require a S$500 monthly alternative from month seven, after S$100 and 60 hours. The earlier calculation is arithmetically reproducible. There is no buyer evidence for the S$500. Assign zero to the unproven project and the thresholds revert to S$633 and S$1,084 in the slow, S$20 case. A degree can be rational if it unlocks a verified opportunity. The project does not deserve a presumption of success either.

## Cash before recovery

The [monthly engine](../src/viability/capital.py) uses an illustrative S$4,000 net income and S$3,200 or S$3,800 living costs. Initial balances are S$5,000, S$15,000 or S$30,000. These are synthetic budgets. No individual contributed a financial record. In the gradual case below all successful moves receive exactly S$250 extra monthly. Use S$5,000 initially and S$3,200 monthly costs.

| Path | Delay in months | Direct commitment | Real liquid assets after 10 years | Minimum balance |
|---|---:|---:|---:|---:|
| A Stay employed | 0 | 0 | 101,000 | 5,000 |
| B Work and study, lower fee | 24 | 22,562 | Unfunded | −5,900 |
| C Switch job | 6 | 200 | 129,300 | 4,800 |
| D Applied project inside employment | 6 | 100 | 129,400 | 4,900 |
| E Enter commercial operations | 9 | 300 | 128,450 | 4,700 |
| F Permitted independent service alongside job | 6 | 100 | 129,400 | 4,900 |
| G Business instead of employment from month 13 | 15 | 5,000 | 110,250 | 0 |
| H Project then conditional applied course | 18 | 1,600 | 124,900 | 4,900 |

B has a positive ten-year difference on paper (+S$1,438), yet needs S$10,900 up front. The tuition-only gap is S$5,900. At S$800 monthly saving and no shocks, eight more months of saving clear that first hurdle. **The clock changes the sign.** With a fixed deadline ten years from today, saving first leaves 88 earning months. At S$250 the difference becomes 88 × 250 − 22,562 = **−S$562**, versus +S$1,438 when ten years start at enrolment. With S$15,000 already available, the lower-fee schedule survives only five of seven ten-year cases. Programme fees exclude incidentals. The timing approximation groups acceptance and the first semester in month one, then three bills six months apart. Funding or other payment calendars can change feasibility.

G assumes three months without pay and then S$4,250 monthly net owner drawings. It touches zero before the first draw. The drawing includes labour. It is a demanding assumption before any transferable value exists. Even with no incremental gain, the enterprise must replace the entire former pay. If income continuity is binding, exclude G. Where [outside income is prohibited](https://www.mom.gov.sg/faq/work-pass-general/can-a-work-pass-holder-work-in-multiple-jobs), exclude independent work. A change of employer also requires separate clearance.

## What survives seven competing scenarios?

![Liquidity and opportunity costs](../figures/viability_cash.png)

The [case file](../data/metadata/viability_cases.csv) declares every shock. A–G denote gradual adoption, routine displacement, physical automation, capital concentration, cheaper entry, recession and slower AI. Letters in the strategy column have a separate meaning. Z holds incremental income at zero. These are contrasts, without frequencies. Read columns job through enterprise as monthly real cash differences after recurring costs. Positive gains expire at the window. Persistent losses stress asymmetric downside. A S$2,000 shortfall deliberately tests a halving of illustrative earnings, comparable in magnitude only to [MOM's retrenchment cohort](https://www.mom.gov.sg/newsroom/parliament-questions-and-replies/2026/1104-written-answer-to-pq-on-retrenched-workers-transitioning-to-self-employment). The observed median decline concerned only the roughly 3% who entered self-employment within six months.

Monthly liquid assets carry the annual real return converted to a monthly factor on positive balances. Deduct bills before earnings, then add net income less expenses. First negative balance rules out the path. Later values after a breach are arithmetic diagnostics without financing. Inflation only converts the real closing balance into nominal dollars. No business sale, borrowing, windfall, retirement balance, personal tax schedule or independent return on education is assumed.

Interruptions start in month 13 for all workers. F and G stress alternating collections. G can lose further capital after launch. In recession it closes after six operating months, then assumes three unpaid months before regaining base pay. H commits after an assumed positive signal, including a false positive in D and a missed gain in E. Outside A, wait includes the scenario delay for each move. Committed learning hours exclude future operating labour. Skill transfer and redeployment remain unpriced.

For each case subtract terminal assets from the best funded strategy. Compare maximum regret only among strategies funded in all seven cases. At S$5,000 initial capital and S$3,200 expenses, the ten-year minimum is C (S$19,261 maximum regret). But C can lose S$19,261 relative to staying. D loses at most S$122 in the same constructed set because the design bounds its cash cost and assumes no pay cut. Overriding all recurring increments, even losses, with S$250 makes D the minimax option. H still needs a signal and G retains its exit and collection shocks. Setting them to zero makes A win. Removing F and G still leaves C first under the original gains. **The preferred route depends on unobserved pay changes.** No empirical earnings ranking follows.

[1, 3, 5, 10 and 20 year balances](../tables/viability_cash.csv) · [Regret](../tables/viability_regret.csv) · [Assumption reversals](../tables/viability_switch.csv) · [Tuition grid](../tables/viability_hurdles.csv) · [Actual transitions](51-transition-atlas.md)

## Phase IV correction · the relevant alternative can also change jobs

22 December 2026 · EXP-043 · [Grid](../tables/options_degree.csv) · [Engine](../src/options/education.py) · [R replication](../src/options/verify.R)

The two Singapore fee levels above do not represent all online opportunities. A [public British fee schedule](https://courses.leeds.ac.uk/d053/data-science-statistics-online-msc) quotes £15,000 total and £1,250 per 15 credits for the stated 2026/27 fee period, with course-by-course payment and 24 months part-time. No enrolment is assumed. Put twelve bills at the start of every other month from month 1. Actual dates, extensions and incidental costs are unknown. A **scenario** of S$1.70 per pound gives S$2,125 per module. The 1.50 and 1.90 bounds are stress inputs, not currency observations. The [earlier published schedules](../data/snapshots/mobility_fees.csv) retain their different instalments. Comparing costs does not equate qualifications.

At a 3% annual real discount rate, what constant monthly **extra disposable income** over unchanged employment would just recover discounted bills? Start the clock today. No lost earnings, shadow time or financing cost in this table. The comparison does not require waiting for graduation.

| First gain | 3 years | 5 years | 10 years | 20 years | Cash NPV at 10 years with S$500 gain | Sustained cash payback |
|---|---:|---:|---:|---:|---:|---:|
| Month 7 during study | 872 | 499 | 254 | 142 | +24,085 | Month 60 |
| Month 25 | 2,230 | 765 | 308 | 157 | +15,421 | Month 81 |
| Month 55 | No gain yet | 4,766 | 466 | 190 | +1,809 | Month 116 |

**The comparison that matters.** At S$500 from month 7 the five-year advantage over staying is only S$58. With the same gain on the same date without enrolment, the ten-year difference is **−S$24,822**, the present value of the bills. If work alone pays S$500 from month 7 and study delays the same move to month 25, it falls to **−S$33,486**. Study must then deliver about S$916 per month above today's path starting in month 25 to tie the earlier switch. This scenario does not establish that such a move exists. A documented degree requirement, paid study time, employer funding, retention or longer-lasting gains could reverse the result.

**Timing and downside.** With first gain in month 25, the ten-year hurdle is S$272–345 across the FX cases. A study-specific loss of two S$4,000 paycheques immediately before moving raises the central hurdle to S$402. Valuing 960 otherwise unpaid hours at S$20 increases the economic hurdle to S$540 and takes economic NPV at S$500 to −S$3,199. No such charge is deducted from cash or imputed to hours already counted as paid work lost. A slower programme spreads the bills but may also delay the move. Zero gain is a paid-for but unsuccessful transition. The S$25,500 peak funding need in the month-25 central case assumes no ordinary monthly saving. It is not an upfront invoice. Paid modules already completed are sunk for the next decision, subject to withdrawal terms.

**Replication.** For month t use d(t) = (1+r) raised to −t/12. Sum d(t) times the difference between end-month disposable gains on both paths less actual lost pay, then subtract each bill times d(t−1). For an economic NPV subtract d(t) times unpaid hours valued separately over study. Divide discounted cost including the alternative's gains by the sum of d(t) over earning months for the hurdle. No remaining earning months means no finite hurdle. Payback is the first earning month after the last negative cumulative discounted month-end balance inside the horizon. Reserve is the maximum undiscounted constant-dollar cash deficit on the study path relative to stable employment, checking bills before receipts. Rate, costs and gains are constant in real terms. No tax modelling, probability, lifelong premium or causal return is identified. The 13 cases vary timing, currency, programme and labour assumptions across three starts, four horizons and eight gains from S$0 to S$3,000. Base R recomputes all 1,248 rows from independent schedules to S$0.00001 tolerance.

### A second constraint surfaced during verification

The [2026/27 programme catalogue](https://catalogue.leeds.ac.uk/Programme/202627?code=MSC-DSS-OD) gives 180 credits, typically six modules per year. [University regulation 3.2](https://secretariat.leeds.ac.uk/home/academic-regulations-and-taught-student-policies-and-procedures/academic-regulations/) defines ten learning hours per credit. That is 1,800 **notional** hours or 17.3 per week if spread across 104 weeks, compared with 9.2 for the earlier 960-hour sensitivity. The difference is material. The added credit case at S$20 per unpaid hour takes the month-25 ten-year economic hurdle from S$540 to **S$742** and the S$500 economic NPV to **−S$19,492**. Cash NPV remains +S$15,421. The hours would have to be worth less than about S$8.83 each for economic break-even in this case. Zero is possible for some marginal hours. No worker is assumed able to sell all study time.

A 15-credit course implies 150 hours. Measure one week of available time with work and recovery protected before treating concurrent study, an extra portfolio project and active search as jointly feasible. At ten hours per week even perfect scheduling needs 180 weeks of study. Check allowable pacing and interruption terms separately. The added case follows source verification and is an explicit revision to the earlier plan.

**Joint downside challenge.** Under the month-25 S$500 path with a month-7 S$500 alternative and an incremental 1,800 hours at S$20, subtract the credit case time PV from the alternative case cash NPV. The result is −S$68,399. The economic hurdle is S$916.04 + S$742.18 − S$308.40 = S$1,349.82 per month. Count only extra unpaid hours beyond those required by the other path. This stress favours a costless alternative that may not exist.
