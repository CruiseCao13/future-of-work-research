# 19 · Where does an occupational transition require different work?

Last updated 22 December 2026 · US occupational ratings and selected Singapore requirements · Exploratory study

## Research question and findings

Can overlapping analytical skills make one transition easier than another? The comparison is most useful when it identifies a **specific task that a prospective entrant has yet to demonstrate**. On the available US profiles, a move from business intelligence to data warehousing raises the importance of programming by 1.25 points on a five-point scale. The corresponding move from data science to software development raises the importance of technology design by 1.76 points. Singapore employers also ask for evidence of operating systems in production.

A mismatch cuts in both directions. For automotive to robotics engineering the largest increase is equipment maintenance. Yet the highest-rated task selected for the robotics profile involves checking designs, calculations or costings. A transition into robotics research could demand quite different preparation. Job duties should override the profile when they disagree.

## Scope, data and method

We matched [12 pathways](../data/metadata/comparison_paths.csv) to US occupational definitions in the [O*NET® 31.1 Database](https://www.onetcenter.org/database.html). We compared 35 skill-importance ratings per complete pair. The calculation subtracts origin from destination and identifies shared strengths using the lower of the two ratings. Skill differences are descriptive, with no statistical test or estimated success probability. [Detailed results](../tables/comparison_transitions.csv) include destination education, related experience and training in the broader US BLS category where meaningful.

![Largest increase in skill importance by occupational transition](../figures/comparison_transfers.png)

## Evidence and possible tests of readiness

The paths below are research hypotheses. Each proposed work sample tests a gap suggested by the destination profile. It is not an employer requirement. For the US entry column, B means a bachelor's degree is typical at the broader parent level, with no related occupation experience assigned unless shown otherwise. A dash means the residual category is too broad. The table does not establish application eligibility.

| Origin → destination proxy | Shared skill and largest increase | US entry | Work sample, alternative route and failure mode |
|---|---|---|---|
| Mechanical engineering → business intelligence | Reading comprehension, speaking +0.50 | B | Brief a production manager on downtime using reconciled shift totals. Start with plant reporting. Accuracy alone may leave the operating decision unclear. |
| Mechanical engineering → data science | Critical thinking, programming +1.37 | B | Compare a failure model with a time-based maintenance rule on later periods. Start in reliability analysis. Maintenance records entered after failure can leak the answer. |
| Rail conductors → operations research | Critical thinking, mathematics +2.25 | B | Replan a disrupted timetable and show where constraints bind. Scheduling support can supply operating context. An optimal plan with impossible crew movements fails. |
| Rail conductors → industrial engineering | Speaking, mathematics +1.00 | B | Estimate false alarms and missed defects under candidate alert rules. Route through inspection support. Knowledge of operations alone may fail an engineering credential screen. |
| Mechanical engineering → mechatronics | Critical thinking, writing +0.37 | — | Document control limits and acceptance tests for a supervised lab setup. Start with commissioning support. A polished model can omit sensor faults. |
| Statistics → financial risk | Missing destination ratings | B | Evaluate calibration by time period and customer segment. Model validation offers a narrower scope. A generic classifier can miss the financial loss function. |
| Business intelligence → data warehousing | Critical thinking, programming +1.25 | B, under five years related work | Demonstrate recovery from duplicate and late records. Start with ownership of a reporting pipeline. A dashboard alone hides data integrity problems. |
| Data science → software development for ML | Programming, technology design +1.76 | B | Benchmark serving latency and rehearse rollback. Start with deployment in an existing model team. Accuracy does not demonstrate reliable operation. |
| Statistics → financial quantitative analysis | Mathematics, financial resource management +1.00 | — | Test a valuation or execution rule with realistic costs and held-out periods. Consider research support. Results can disappear after fees. |
| Automotive → robotics engineering | Critical thinking, equipment maintenance +2.38 | — | Compare design predictions with documented sensor or actuator faults. Begin with component validation. Simulation alone can conceal wear. |
| Industrial engineering → logistics analysis | Critical thinking, negotiation +0.50 | B | Reconcile inventory and defend a service-level trade-off. Start in production planning. A low-cost plan may ignore contractual limits. |
| Software development → systems analysis | Judgement, speaking +0.88 | B | Trace a client incident from business impact to system fault and acceptance criteria. Begin with technical support. A fix without clear handover can fall short. |

## Employer checks in Singapore

These are deliberately selected examples, observed on 22 December. They illustrate screening constraints and cannot identify their prevalence.

- [SMRT condition monitoring](https://careers.smrt.com.sg/job/Singapore-Executive-Senior-Engineer,-Condition-Monitoring/1214970166/) specifies mechanical or electrical engineering education, treats prior maintenance engineering as a bonus, and lists Excel and Power BI. Responsibilities include setting intervention thresholds and prioritising defects. A degree screen and maintenance judgement can matter together.
- [Temus, Data Engineer](https://job-boards.greenhouse.io/temus/jobs/5211840008) lists three to seven years building and operating batch or streaming data solutions. [AppLovin, Machine Learning Engineer](https://boards.greenhouse.io/applovin/jobs/4737370006?gh_jid=4737370006) lists three to five years building production ML systems and asks for recommendation-system experience. The broad software developer experience category can understate barriers in a specialism.
- [Engineers Gate, Quantitative Research Intern](https://job-boards.greenhouse.io/engineersgate/jobs/8328653) targets graduate-level candidates with Python skills and treats finance or quantitative research experience as a plus. [OKX, Senior Data Scientist in risk](https://job-boards.greenhouse.io/okx/jobs/7575853003) asks for at least four years in fraud analytics and allows consideration of a bachelor's degree with substantial experience. Fraud analytics is an adjacent specialism, distinct from the missing general financial risk skills profile.

## Interpretation, counterarguments and limits

Operating a production system or contributing to maintenance can require access to facilities or a live team. That makes the opportunity cost of leaving a position with relevant equipment access potentially material. Changes within an existing employer could reduce this cost, subject to vacancy and supervision. The evidence cannot price retraining time, lost earnings or certification returns. No path-specific certification is assumed mandatory without local verification.

The [ratings](../data/snapshots/comparison_skills.csv) combine assessment years. A low difference can mean both occupations rely heavily on the same skill. It can also reflect coarse measurement. Replace a rail conductor with a scheduler or an ML engineer with a research scientist and the ordering may change. Typical US education can be misleading for a Singapore employer. Test these hypotheses against actual moves, skill assessments and matched entry postings before describing any route as accessible.

## Conclusion and references

The strongest evidence concerns concrete gaps in task ownership and experience. Comparative learning hours and placement probabilities remain unresolved. See the [matching method and licence](../methodology/classification.md), [BLS Table 1.2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.Htm), [selected advertisement records](../data/processed/hiring_ads.csv) and [claims C07–C11](../data/metadata/comparison_claims.csv). SMRT is a separate employer case outside the advertisement totals.
