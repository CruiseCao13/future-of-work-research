# 40 · Education return on investment

22 December 2026 · EXP-024 · Singapore tertiary education and conditional cost recovery

## What would a postgraduate qualification have to change?

**At the international list fee, a two-year part-time statistics degree would need about S$1,453 of extra disposable cash every month for the following three years to recover tuition within five years of enrolment.** An eligible local student would need about S$627. No observed graduate salary difference establishes that gain. A lower-cost work project is the relevant comparator when it can unlock the same role.

## Observed entry evidence

We extracted 18 selected undergraduate titles from the [Singapore Graduate Employment Survey](https://data.gov.sg/datasets/d_3c55210de27fcccda2ed0c63fdd2b352/view). The rate covers respondents in the labour force and the pay distribution covers graduates in qualifying full-time permanent work. Rates and pay therefore have different denominators. The table illustrates how the ranking can depend on the outcome chosen.

| 2024 programme | Full-time permanent rate | Median gross monthly SGD | Middle 50% in SGD |
|---|---:|---:|---:|
| NUS computer science | 87.8% | 6,500 | 5,600–7,500 |
| NUS data science and analytics | 77.0% | 5,400 | 4,800–6,600 |
| NUS business analytics | 87.8% | 5,400 | 4,900–6,350 |
| NUS electrical engineering | 86.0% | 5,000 | 4,500–5,400 |
| NUS mechanical engineering | 82.4% | 5,000 | 4,380–5,500 |
| NTU data science and artificial intelligence | 76.0% | 5,450 | 5,000–6,500 |
| NTU mathematical sciences | 70.2% | 4,379 | 4,000–5,000 |
| NTU economics | 79.4% | 4,325 | 4,000–5,000 |
| SIT electrical power engineering | 83.3% | 4,400 | 4,000–4,900 |
| SUSS finance | 83.3% | 4,500 | 3,999–5,000 |
| SUSS supply chain management | 79.2% | 4,000 | 3,650–4,500 |

NUS data science and business analytics had identical conditional pay medians in 2024 but a 10.8 point difference in access. At the same institution, data science led mechanical engineering on employment in 2022 by 4.9 points and trailed by 5.4 points in 2024. Graduates differ between cohorts, and the comparison cannot separate the cycle, student selection or employer demand. Programme-level sample sizes and hours are missing.

The [programme file](../tables/mobility_programmes.csv) matches exact institution and trimmed degree title in 2022–24, allowing school reorganisations. It preserves missing titles and expresses medians in 2024 prices using [all-items CPI](https://data.gov.sg/datasets/d_8f735359b9eb7ac1028dca1b1cb4b094/view). Mathematical sciences, power engineering and industrial and systems engineering provide adjacent evidence for applied mathematics, energy and operations research. They are distinct credentials. We find no separately identified statistics premium here.

## Published tuition and cash thresholds

The two NUS programmes have published part-time candidature periods of two to four years and full-time periods of one to two. These are duration limits. Actual completion times, workload and admission probabilities are unknown. The following exercise counts 24 months of study, no search lag, unchanged income during study and flat gains thereafter. All figures are SGD. The recovery clock starts at enrolment.

| AY2027/28 fee case | Total tuition | Gain per month to year 3 | To year 5 | To year 10 | To year 20 |
|---|---:|---:|---:|---:|---:|
| Statistics, eligible local | 22,562 | 1,880 | 627 | 235 | 104 |
| Statistics, eligible international NUS alumni | 41,856 | 3,488 | 1,163 | 436 | 194 |
| Statistics, international list | 52,320 | 4,360 | 1,453 | 545 | 242 |
| Data science and machine learning, eligible local | 29,866 | 2,489 | 830 | 311 | 138 |
| Data science and machine learning, eligible international NUS alumni | 47,088 | 3,924 | 1,308 | 491 | 218 |
| Data science and machine learning, international list | 58,860 | 4,905 | 1,635 | 613 | 273 |

![Tuition thresholds after part-time study](../figures/mobility_time.png)

Eligible local prices incorporate a 40% rebate for citizens and permanent residents and **one-intake awards** of S$8,830 and S$5,450 respectively. International alumni cases include a 20% rebate. Scholarship and sponsorship exclusions matter. Each [regular admission schedule](../data/snapshots/mobility_fees.csv) already includes S$10,900 due on acceptance. Earlier admission splits it into two payments. Separate compulsory charges, extra modules and living costs are excluded.

**Liquidity comes first.** The [statistics application instructions](https://www.stat.nus.edu.sg/education/graduate/msc-in-statistics/prospective-students/) request evidence of S$30,000 in an applicant or sponsor account. This is a documentation requirement, separate from tuition. The [data science programme page](https://www.math.nus.edu.sg/cdsml/ms-dsml/dsml-prospective-students/) lists approved funding documents as an alternative, while its [FAQ](https://www.math.nus.edu.sg/cdsml/ms-dsml/dsml-prospective-students/msc-dsml-faq/) states a minimum account balance remains compulsory for employed part-time applicants. Seek written clarification before paying. No eligibility is assumed.

## What if entry takes longer?

Let N be months from the end of study and search until the gain expires. If N is positive, divide tuition plus foregone cash by the sum of (1 − d) raised to t/12 for t from zero to N − 1. This yields the required first monthly net gain over continuing employment, assuming annual erosion d. A horizon ending before any gains has no finite recovery threshold. The entire cost is charged under a commitment to finish. With withdrawal, only sunk costs and time already spent would apply.

- With the statistics list fee, six months of search after two years of study raises the five-year hurdle to S$1,744. Adding illustrative 10% annual erosion raises the initial hurdle to about S$1,975.
- At four years of part-time study, a further six months of delay leaves six months for repayment in that window. The flat cash threshold becomes S$8,720.
- One year of full-time study losing an assumed S$3,000 a month costs S$88,320 including list tuition. Immediate entry requires S$1,840 a month over the next four years. This is a stress test for people able to pause employment. The income-continuity requirement excludes it as a default.
- A failed transition with zero extra income leaves the entire upfront and instalment cost unrecovered. The data cannot estimate how often this happens.

The [720 scenarios](../tables/mobility_hurdles.csv) have no probabilities. They omit discounting, time spent studying and salvage value if the targeted skill becomes obsolete. [Report 43](43-economic-mobility-simulation.md) separately values time and compares a project. A job change that would have happened anyway supplies no incremental credential benefit.

## Counterevidence and decision

In linked UK records, raw earnings were higher among master's graduates. After accounting for observed selection, the [Institute for Fiscal Studies](https://ifs.org.uk/publications/earnings-returns-postgraduate-degrees-uk) estimated average age-35 differences of +2% for women and −2% for men. Subject and prior field mattered substantially. Residual selection and country differences prevent using either number as a Singapore input. [Georgia Tech admissions research](https://doi.org/10.3386/w22754) found that an online option expanded enrolment near its admission threshold. Pay parity and equivalent hiring access remain unresolved.

The tuition calculation is high-confidence arithmetic under fixed assumptions. The causal gain has low evidential support. Before committing, document whether an otherwise suitable job actually requires postgraduate training, whether an assessed project or targeted certificate would satisfy the same requirement, and whether an employer offers protected practice hours. Keep the degree as a candidate when there is a binding credential barrier or credible new responsibilities and a feasible cash schedule. Reconsider it if the cheaper demonstration clears the same gate.

**Fee references.** NUS MSc Statistics [local p. 1](https://www.stat.nus.edu.sg/wp-content/uploads/sites/8/2026/10/Tuition-Fees-Structure-for-Local-Students_-AY2027-Intake_3.pdf) and [international pp. 1–2](https://www.stat.nus.edu.sg/wp-content/uploads/sites/8/2026/07/Tuition-Fees-Structure-for-International-Students_-AY2027-Intake_2.pdf). NUS MSc Data Science and Machine Learning [local p. 1](https://www.math.nus.edu.sg/wp-content/uploads/sites/4/2026/10/MDSML-AY2027-Local-Students.pdf) and [international pp. 1–2](https://www.math.nus.edu.sg/wp-content/uploads/sites/4/2026/05/MDSML-AY2027-International-Students.pdf).
