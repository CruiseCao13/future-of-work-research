# 43 · How much extra income becomes capital?

22 December 2026 · EXP-028 · Illustrative scenarios in constant Singapore dollars

## Cash, time and the next best alternative

The reference worker earns throughout study, has limited cash, an engineering degree, a physical infrastructure job, little specialist experience and no inherited business. Their English is sufficient for routine work but a written handover and oral explanation must be tested. They have around five study hours a week. Permission to change employer or undertake outside work is unresolved. There is no private budget, employment history or assumed visa status in this model.

Let **H** be the months until the extra income ends, **W** the sum of study, search, ramp and additional delay, **D** tuition plus income lost, **h** hours, **v** their shadow value and **g** the monthly increase in disposable cash after recurring costs. Count complete earning months **m = max(0, H − W)**. Against continued employment:

- Incremental cash is **mg − D**. Economic surplus subtracts **hv** as well. Do not include the same lost hours twice.
- For positive g, cash recovery occurs in month **W + ceil(D/g)**. Replacing D with D + hv gives economic payback. Replacing D with D + 10,000 gives the month the additional cash balance reaches an illustrative reserve. Ignore crossings outside the window.
- Required g is **(D + hv + B) / m**, where B is the surplus from a feasible alternative. No finite positive gain compensates for zero earning months in these positive-cost paths.

## Ten years from the decision

At a **hypothetical S$500 extra per month saved in full**, no lost wages or extra delay and S$20 per study hour, the paths differ substantially. Tuition uses [NUS published fee scenarios](../data/snapshots/mobility_fees.csv), including acceptance within fees. Other costs, the monthly gain and the reserve target are analytical choices.

| Path | Cash payback month | Economic payback month | Month with extra S$10,000 | Net incremental cash at 10 years | Economic surplus |
|---|---:|---:|---:|---:|---:|
| Work sample | 7 | 9 | 27 | 56,900 | 55,700 |
| Course | 21 | 31 | 41 | 49,500 | 44,700 |
| MSc, conditional support | 100 | Beyond | 120 | 10,438 | −8,762 |
| MSc, international list fee | Beyond | Beyond | Beyond | −19,320 | −38,520 |

Equal g isolates timing. Actual qualifications can unlock very different pay, and a demonstration may earn nothing. With the sample gain fixed at S$500, the MSc must generate about **S$1,477 or S$1,928 a month over staying**, respectively, to match its economic surplus. These are total increments over the original job. Against a failed sample and a feasible stay option the threshold falls to about S$633 or S$1,084. Employer funding, a shorter course or a binding credential could change the comparison.

![Cost and time hurdles](../figures/opportunity_returns.png)

## How the strategy can fail

The [1,440 scenarios](../tables/opportunity_simulation.csv) vary the four paths, five windows, six gains (−250 to +2,000), two delays, three values of time and two income losses. Zero gain represents failed monetisation. A permanent pay cut is worse. At zero gain a completed, self-funded list-price course loses its entire S$52,320 cash fee even if study time is valued at zero. The S$10,900 regular acceptance instalment can rule out entry before any long-run calculation. The early round splits this into two S$5,450 payments. No borrowing, investment return, liquidation of skills, tax rate or probability of success is assumed.

The grid charges the full commitment even if the benefit expires during training. It is not a statement of cash already paid at early horizons. Early abandonment could limit losses. The model ignores interim liquidity after enrolment, financing, time preference, the value of learning itself and benefits after expiry. Cash is incremental capacity to save, conditional on spending behaviour. This cannot estimate household wealth. Test actual fees, weekly workloads and attainable offers before replacing a job. The relevant external validation would follow successful and failed applicants and compare realised disposable gains with those from a lower-cost path.

[Model](../src/opportunity/economics.py) · [Base results](../tables/opportunity_thresholds.csv) · [Opportunity cost](../tables/opportunity_alternative.csv) · [Timing](27-technology-acceleration-and-human-adaptation.md)
