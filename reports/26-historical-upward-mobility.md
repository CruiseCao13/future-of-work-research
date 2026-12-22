# 26 · Historical upward mobility during technological revolutions

22 December 2026 · EXP-023 · Historical studies and two reanalyses of published tables

## Who moved up when the technology improved?

**The new jobs and the displaced workers often belonged to different cohorts.** US telephone automation offers unusually direct evidence. Later entrants found work in clerical and service occupations, while incumbent operators had worse outcomes at the next census. Separately, a US establishment cohort shows how easily a study of today's surviving businesses can omit a majority of those that started.

These are selected historical contrasts. They distinguish wage earners, establishments and owners. None of the datasets jointly measures inheritance, initial wealth, social ties and eventual household net worth. The strongest evidence concerns ways of earning income without buying the underlying machinery.

## Evidence across waves

| Technology and setting | What changed for workers or businesses | Entry mechanism and its limit |
|---|---|---|
| Mechanised cotton spinning, France | In [archival plant evidence](https://doi.org/10.3386/w27503), low-productivity plants disappeared as factory methods improved. Production moved out of the home. | Factory work provided access to machinery owned by others. The plant data cannot say whether displaced home workers obtained it. |
| Britain, first industrial revolution | In [Allen's reconstruction](https://www.nuff.ox.ac.uk/Users/Allen/engelspause.pdf), output per worker rose 46% from 1780 to 1840 and real wages 12%. In 1840–1900 these figures were 90% and 123%. | The first period favoured accumulation outside wages in this account. The author discusses conflicting wage and output reconstructions around Figure 1. Neither series follows the same people for 60 years. |
| Electrification and mass production, US, 1910–40 | A [county census study](https://doi.org/10.3386/w26477) using hydroelectric potential to instrument transmission expansion estimates a 3.3 percentage point rise in the share of operatives and a 2.1 point fall in farmers. | Operating equipment offered a wage route. Workers could migrate, so changing occupation shares do not track particular farmers. Water resources could also affect local industry directly. |
| Automated telephone switching, US, 1920–40 | Most operator work disappeared in affected networks. New cohorts had other jobs, including clerical work. [Linked records](https://www.dpgross.com/papers/answering-call-automation.pdf) uncover losses among incumbents. | New services can absorb younger entrants without transferring the seniority or earnings of earlier workers. |
| Industrial robots, US, 1990–2007 | [Commuting-zone evidence](https://doi.org/10.3386/w23285) links higher exposure to weaker local employment and wages. | Installation and repair are possible destinations. A regional decline can coexist with expanding repair teams. The regional estimates do not identify hiring into those teams. |
| Office computerisation | [Office software research](https://doi.org/10.3386/w29866) finds higher posted requirements and a broader task bundle. The study reports higher wages for graduates within office support alongside employment losses in that occupation. | A job title can survive after the entry standard changes. A wage rise among those remaining need not indicate a gain for displaced workers. |
| Commercial internet | [Norwegian broadband rollout](https://doi.org/10.1093/qje/qjv028) favoured skilled over less skilled labour. | Access to the infrastructure alone did not equalise access to the tasks it complemented. |
| Cloud computing and AI | [A study of China](https://doi.org/10.3386/w32811) links cloud exposure to both entry and exit. The AI results favour persistence of larger firms. | A low infrastructure bill may enable a small provider to start while doing little to retain its customers. Financing and industry exposure differ across firms. |
| Mobile information and smartphone platforms | [Kerala fisheries](https://doi.org/10.1162/qjec.122.3.879) experienced less price dispersion and waste after mobile service arrived in 1997–2001. A separate [platform experiment](https://doi.org/10.3386/w33177) found increased work time with faster access to pay. | Fishers used earlier mobile phones to coordinate sales. App-based driving can change cash timing. Neither gain demonstrates a durable software margin or increased net household wealth. |
| Generative and physical AI | [Customer support evidence](https://doi.org/10.1093/qje/qjae044) shows larger gains for less experienced workers. Comparable realised entrant outcomes from emerging physical AI remain unobserved here. | Seek a supervised role with measurable error costs. Historical robot effects cannot supply an autonomous-system employment forecast. |

## An incumbent test using linked census records

Feigenbaum and Gross compare women employed as operators with matched women before and after a city's first automatic switch. Their small-city analysis links census observations ten years apart. The change occurs between censuses, so the exposure is **not necessarily ten full years**. The outcome below is the probability of still working in both the same occupation and industry, conditional on working at follow-up.

![Estimated occupational persistence after automated switching](../figures/mobility_operators.png)

From [Table VI A, pp. 1918–20](https://www.dpgross.com/papers/answering-call-automation.pdf), multiply the operator-by-switch coefficient by 100. Approximate normal intervals use the reported city-clustered standard errors. The all-age estimates are −10.9 points with city-by-year fixed effects and −10.7 with worker-pair fixed effects. The latter interval spans approximately −15.2 to −6.2 points. For workers aged 26 and older the pair specification ranges from −19.5 to +2.5 points. With overlapping samples these are sensitivity checks, not independent studies or a test of age differences.

[Eight reconstructed intervals](../tables/mobility_operators.csv) use published coefficients, without fitting the original regression. The authors also report lower occupational income scores, which assign a common earnings proxy to each occupation. They cannot reveal an individual's exact earnings loss. Conditioning on continued work excludes exits and could distort comparisons.

## Who disappears from a commercial success story?

Track the [BLS March 2013 cohort](https://www.bls.gov/opub/ted/2024/34-7-percent-of-business-establishments-born-in-2013-were-still-operating-in-2023.htm) through March 2023. Divide year-ten survival by year-five survival to measure persistence among five-year survivors. The complement is the conditional exit share.

| US private sector | Alive at 5 years | Alive at 10 years | Exit in years 6–10 among five-year survivors |
|---|---:|---:|---:|
| All | 50.6% | 34.7% | 31.4% |
| Information | 44.3% | 29.1% | 34.3% |
| Professional, scientific and technical services | 46.3% | 30.9% | 33.3% |
| Manufacturing | 57.7% | 43.6% | 24.4% |

![Establishment survival under different sector definitions](../figures/mobility_survival.png)

An information business interviewed on its fifth anniversary belongs to a group of which about 66% remained at year ten. Only 29% of the starting cohort made it that far. The same industrial label can therefore support misleadingly different claims by changing the starting date. [All 40 contrasts](../tables/mobility_exits.csv) use the March rows. The BLS prose gives 32.1% for wholesale at ten years, which appears in the age-nine row. We preserve 30.1% from the age-ten row and draw no recommendation from wholesale.

Establishments include branches. Closure can follow restructuring, sale or consolidation, and survival can coexist with losses. Industry capital requirements may screen entrants before birth, explaining some of manufacturing's higher conditional survival. These figures do not estimate survival for a Singapore sole proprietor.

## What transfers to a low-capital entrant?

A worker able to use an employer's machine or data under supervision avoids buying it. Access still depends on location and trusted referrals. [US mass-layoff evidence](https://doi.org/10.3386/w21262) associates stronger neighbourhood hiring networks with re-employment, particularly for low earners. For someone without such a network, one test is to compete for an adjacent operator, planner or service role using a verifiable work sample. Record failures to reach an interview as well as successful hires. If employers repeatedly insist on licensed experience, the experiment has identified a binding barrier.

**Limits and references.** [Source ledger](../data/metadata/mobility_sources.csv) and [experiment record](../experiments/mobility.md). The broad historical comparisons use selected published findings, including author abstracts explicitly marked in the ledger. Evidence is substantially deeper for telephone operators and establishment attrition. A linked history of asset ownership, earnings and migration could overturn the interpretation of upward mobility.
