# 41 · Skills depreciation and human capital

22 December 2026 · EXP-024 · Breadth of employer mentions and exposure to obsolescence

## Which skills are worth testing first?

**Python and SQL have evidence of use across several employer segments.** Presentation and optimisation also span many segments as words, but the words cover very different tasks. A label can travel further than the expertise behind it. An advertisement snapshot cannot measure the annual rate at which any skill loses value.

## A harder test than counting advertisements

Use the fixed [first-wave features](../data/processed/hiring_ads.csv) so every employer has the same dictionary and manual review procedure. Exclude new platforms from this comparison until extraction rules are common. A segment counts only if at least two distinct employer labels mention the term. Recount with three to see where removing a single employer could erase the evidence. A hundred mentions by one firm still fail the first test. AI uses the limited recruitment-notice exclusion from [report 06](06-skills-demand.md).

| Term | All ads, two employers | Singapore only, two | Singapore only, three | Technical titles, two | Outside two finance segments, two |
|---|---:|---:|---:|---:|---:|
| Presentation | 9 | 8 | 7 | 5 | 7 |
| Python | 7 | 7 | 6 | 7 | 5 |
| Optimisation | 7 | 7 | 6 | 6 | 5 |
| SQL | 6 | 6 | 4 | 6 | 4 |
| Java | 7 | 7 | 4 | 7 | 5 |
| AWS | 7 | 7 | 2 | 7 | 5 |
| Project management | 8 | 6 | 1 | 1 | 6 |
| Stakeholder management | 6 | 5 | 3 | 1 | 5 |
| AI after notice filter | 7 | 7 | 7 | 7 | 5 |
| R | 3 | 3 | 1 | 1 | 1 |

Numbers count qualifying employer segments. The [complete table](../tables/mobility_reach.csv) covers 81 terms across four sample definitions. Of 11 possible segments, nine have two or more employers in the full sample of 1,017 adverts, nine in 719 strict locations and seven in 334 technical titles. Removing financial technology and trading and investment leaves 502 ads and seven eligible segments. Threshold changes can remove a segment because of its size alone.

In the strict sample, 41 employers mention Python and 30 mention SQL. Python and AWS each reach seven segments at two employers. At three employers their breadth falls to six and two respectively. Project management also falls sharply. These differences can arise from role mix, hiring templates and sample composition. Concentration is a reason to verify portability with another employer before committing to a vendor-specific course. It cannot establish that a technology is becoming obsolete.

## The distinction between skill use, scarcity and pay

[Research on applied STEM careers](https://doi.org/10.3386/w25065) reports that the initial relative return to these degrees more than halved during the first decade of work in its sample. A relative premium can narrow even while individual real wages rise. The study does not estimate the depreciation of Python, SQL or a Singapore degree. [Linked patent and worker research](https://doi.org/10.3386/w31846) similarly distinguishes weaker earnings growth among some incumbents from gains in aggregate pay and employment for their occupation.

The alternative hypothesis is that AI makes expertise easier to acquire. In a [support-centre deployment](https://doi.org/10.1093/qje/qjae044), less experienced workers improved speed and quality more than experienced agents. That makes earlier productive participation plausible. Whether the gains accrue to the worker through pay depends on demand, outside options and the ability to demonstrate responsibility for the result.

## A low-cost test of skill transfer

Use the same small, public or authorised dataset twice. A suitable exercise is to reconcile duplicate service orders, separate job delays from missing records and prepare a decision memo.

1. Use SQL to establish the unit of observation and check dates, counts and totals. Use Python to reproduce the checks and identify discrepancies.
2. Optimise one scheduling choice against an explicit constraint. Compare with the current rule, including the cost of a missed priority job. Keep this as a demonstration unless someone with operational authority validates the constraints.
3. Present the result to a technical reviewer and a user of the output. Ask each to identify a decision that changes, a plausible error and the cost of fixing it. Repeat with a different input format.

The test is a proposed design. Cap an initial attempt at 12 hours over three weeks with no paid software. Stop pursuing the tool as a differentiator if the second task requires rebuilding everything or users cannot identify a relevant decision. If the work transfers, test the same evidence against actual role assessments. No premium is assigned to a certificate or portfolio. A documented mandatory credential would override this sequence.

## Falsification and references

The breadth result is descriptive within one employer frame. A blind audit could show that most apparent references concern generic company language. A repeated employer panel could show shrinking requirements despite stable mentions. Future comparisons should track entrants, incumbents, vanished jobs and changing tool aliases separately. Only a matched longitudinal sample with actual pay can test depreciation.

[Experiment specification](../experiments/mobility.md) · [Extraction review](../methodology/hiring.md) · [Source and claim links](../data/metadata/mobility_claims.csv)
