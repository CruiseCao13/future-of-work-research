# 07 · AI exposure, task performance and early-career hiring

*Last updated 2026-12-22 · Evidence vintage industry-v1*

**Question.** Can assistance improve novice performance while employment opportunities for new entrants deteriorate?

**Finding.** Yes, these outcomes can coexist. Support agents resolved more customer issues with AI assistance in one study. US payroll data show slower growth for young workers in highly exposed occupations. A Danish study found little short-run change in recorded hours or earnings. They test different margins of adjustment. None estimates a Singapore displacement rate.

## Scope and method

EXP-010 compares task experiments, firm surveys and administrative labour records. The unit of observation ranges from a software issue to an occupation-age group. Pooling the estimates would conflate completion time, throughput, employment and wages. We retain each study’s own comparison group and date.

| Evidence | Outcome and comparator | Interpretation boundary |
|---|---|---|
| Brynjolfsson, Li and Raymond, 2025 | Among 5,172 support agents in a staggered rollout, access raised issues resolved per hour by 15% on average. Less experienced and less skilled agents gained more. | Most staff worked in the Philippines. Timing depended partly on training capacity. Results concern incumbent productivity. |
| METR, early 2025 | With tool access, 16 experienced maintainers took 19% longer across 246 issues in familiar repositories. | Random assignment at task level, small selected developer pool. [Later evidence](09-software-and-computing.md) is less clear. |
| Humlum and Vestergaard, March 2026 revision | Danish surveys linked to administrative records in 11 exposed occupations. Difference-in-differences estimates rule out effects above 2% on earnings and recorded hours in the first two years after ChatGPT. | Depends on parallel trends and recorded outcomes. Workers reported new integration and oversight tasks. |
| Brynjolfsson, Chandar and Chen, August 2026 | In a US payroll sample from November 2022 to June 2026, employment at ages 22–25 in the two most exposed quintiles fell about 11%, versus roughly 10% growth in the other three. | Relative shortfall about 19% against the lower-exposure growth path. Age proxies entry. Divergence weakened with education controls and some pre-trends differed. |

The US authors attribute the gap mainly to reduced hiring and find less adjustment through base pay. The approximate relative comparison is 0.89 divided by 1.10, minus one. It is a difference between observed growth paths. Calling it the fraction of jobs eliminated by AI would require a causal counterfactual. Exposure could coincide with post-pandemic hiring reversals, weaker demand for graduates or other changes in occupation mix. Excluding technology firms and accounting for rate sensitivity did not fully remove the pattern. The Danish and US papers remain working papers in these versions.

## Singapore adoption and the path to employment

Singapore’s Infocomm Media Development Authority (IMDA) reports AI use among small and medium enterprises (SMEs) rising from 4.2% to 14.5% in 2023–24, and among non-SMEs from 44.0% to 62.5%. A larger *relative* increase at small firms coexisted with a wider percentage-point gap. Its definition includes embedded features, far broader than deployed autonomous agents. [Firm adoption data](../tables/industry_adoption.csv).

![Proportion of Singapore firms reporting use of AI in selected industries](../figures/industry_adoption.svg)

| Task | Capability and implementation evidence | Economic or regulatory constraint to test | Possible change in work |
|---|---|---|---|
| Support agent resolves a familiar query | Live response assistance in the support study | Escalations, audit and service quality can offset cost savings | Fewer routine replies, more judgement on exceptions |
| Developer changes a mature service | Code suggestions in METR's controlled tasks | Review effort and knowledge of interfaces | Generation can add debugging work |
| Credit analyst assembles evidence | DBS reports information extraction and validation. Agent-generated memos were a prospective workflow. | Traceability, accountable review and controls on data use | Reassign drafting time to review, monitor approval quality |
| Maintenance engineer evaluates an alarm | SMRT describes development of an anomaly detector for axle boxes | False alarms, physical access and consequences of missed faults | Automated triage alongside inspection and verification |

Technical feasibility alone says little about the cost of dependable output. Measure the cost per accepted result including inference, integration, checking and error remediation. Verify commercial use, workflow ownership and any regulatory approvals separately. Then distinguish substitution of hours from augmentation of output. Evidence for a new task such as model evaluation does not establish a new occupation or permanent headcount.

## Competing mechanisms and conclusions

At fixed demand and staffing intensity, a team that resolves more cases per hour needs fewer labour hours. Lower prices, shorter queues or improved quality can instead expand demand. Faster novice learning could narrow productivity differences and eventually compress wages. If junior tasks disappear, training pipelines may shrink and experienced reviewers may become scarcer. Cheaper prototyping could support new small firms or let incumbents consolidate design and delivery. These remain hypotheses, including whether fewer supervisors or new verification layers emerge.

For Singapore, compare entry hires per continuing employer with separations, apprenticeship participation, progression and quality-adjusted output before and after documented adoption. Stratify by occupation and technology use, inspect pre-trends and control for sector demand. Stable or increasing entry against comparable non-adopters would challenge the substitution hypothesis. Until linked data exist, the evidence supports monitoring junior hiring and verification work separately. It cannot support a net employment forecast.

## References

- [Brynjolfsson, Li and Raymond, Generative AI at Work, Abstract and Sections I–III](https://academic.oup.com/qje/article/140/2/889/7990658)
- [METR, early-2025 developer experiment, design and results](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- [Humlum and Vestergaard, Still Waters, Rapid Currents, NBER 33777, March 2026, abstract and introduction](https://www.nber.org/system/files/working_papers/w33777/w33777.pdf)
- [Brynjolfsson, Chandar and Chen, Canaries in the Coal Mine?, August 2026, pp. 1–4 and Section 2.4](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf)
- [IMDA, Singapore Digital Economy Report 2025, pp. 14–15, Figures 7 and 8](https://www.imda.gov.sg/-/media/imda/files/about/resources/corporate-publications/annual-report/imda-sgde-report-fy2024-2025.pdf)
- [DBS, FY2025 CRO statement, Gen AI and data governance](https://www.dbs.com/annualreports/2025/cro-statement.html)
- [SMRT Group Review 2024/25, The East-West Line Disruption](https://www.smrt.com.sg/getmedia/f5eeb838-eb2e-4289-9f76-94513d49fe56/SMRT-Group-Review-2024_25.pdf)
