# 09 · Platform demand and the cost of software changes

*Last updated 2026-12-22 · Evidence vintage industry-v1*

**Question.** Are software skills becoming less valuable as assisted coding spreads?

**Finding.** Platform names became more common in Singapore technology ads while explicit JavaScript requirements fell. A separate developer experiment shows why generated code volume is an unreliable measure of engineering productivity. Neither source measures the wage return to a language.

## Evidence and method

Calculate changes in each requirement’s share of sampled Singapore technology postings from IMDA’s Lightcast analysis. Compare the historical shift with a later international experiment on task completion. The 2019–24 window begins before widespread generative coding assistance. The experiment cannot explain the earlier shift.

| Selected requirement | 2019 | 2024 | Change in points |
|---|---:|---:|---:|
| AWS | 9.9% | 16.6% | +6.7 |
| Microsoft Azure | 4.8% | 13.4% | +8.6 |
| JavaScript | 21% | 12% | −9 |

![Skills mentioned in Singapore technology advertisements](../figures/industry_skills.svg)

IMDA identifies containerisation, orchestration and deployment automation alongside cloud tools. A shift toward managed infrastructure may increase the importance of deployment, observability and incident recovery. Alternatively, employers may simply assume language fluency or name frameworks instead. The [endpoint shares](../tables/industry_skills.csv) cannot distinguish these mechanisms or isolate security, embedded systems and distributed systems jobs.

## Productivity counterexample

In METR’s early-2025 randomised study, experienced developers with AI access took 19% longer on familiar repositories. Participants nevertheless believed they had saved time. In the follow-up, estimated task time fell 18% among returning developers and 4% among new recruits. Published intervals were −38% to +9% and −15% to +9% respectively. Both include zero. Developers reluctant to forgo AI could opt out, potentially removing the largest beneficiaries from the sample.

The sign change therefore supports neither permanent slowdown nor a precisely measured acceleration. A short prototype can reward generation speed, while integrating a change into a mature service requires verification against implicit contracts. These are workload hypotheses.

## Implications and limits

Treat commoditisation as a claim about the cost of accepted changes at a fixed quality level. Compare engineering hours, compute costs, review time, failed deployments and defect rates within task classes. If those costs fall persistently and output demand is inelastic, routine implementation hours may decline. Growth in affordable projects could reverse the headcount effect. No evidence here identifies a structural decline in software engineering employment.

## References

- [IMDA, Singapore Digital Economy Report 2025, pp. 23–24](https://www.imda.gov.sg/-/media/imda/files/about/resources/corporate-publications/annual-report/imda-sgde-report-fy2024-2025.pdf)
- [METR, July 2025 experiment, task assignment, results and perceptions](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- [METR, February 2026 follow-up, raw results and selection effects](https://metr.org/blog/2026-02-24-uplift-update/)
