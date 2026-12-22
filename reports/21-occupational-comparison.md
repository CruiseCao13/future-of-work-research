# 21 · Growth, openings and the price of changing priorities

Last updated 22 December 2026 · Singapore wage classification and US 2025–35 projections

## Research question and executive findings

Which occupations look attractive when pay, scale and entry conditions matter together? The answer depends on what “opportunity” means. The US Bureau of Labor Statistics (BLS) projects **34.6%** growth for data scientists and **10.2%** for software developers. It also projects **95,300 annual openings** for software developers against **24,800** for data scientists. A much larger base and replacement needs change the comparison.

Across 115 eligible occupational categories, the median range across five preference rankings is **59 places**. A single winner would obscure differences in education, workplace training and the weight placed on projections.

## What a shared occupation code hides in Singapore

The [Singapore wage crosswalk](../tables/comparison_ssoc.csv) matches all 523 June 2025 Ministry of Manpower labels to SSOC 2024 by exact title after folding case. The official correspondence provides a single ISCO-08 destination for 482 labels, several partial destinations for 38, and none for three. For example, statistical officer/data analyst (21231) spans ISCO 2120 and 3314. We exclude these ambiguous cases from the following calculation.

Among 244 international groups reached by unambiguous links, 108 include at least two published labels. In each of those groups divide the highest gross monthly median by the lowest. **The median of those 108 ratios is 1.33**, and 38 ratios reach 1.50. The figure shows two selected examples for resident employees in private establishments with at least 25 employees. Gross wages include regular cash payments and exclude bonuses.

![Variation in Singapore occupational wage medians within ISCO codes 2120 and 2141](../figures/comparison_ssoc.png)

The median ratio is 1.35 using basic pay, 1.31 after removing the three groups with a highest gross median of S$20,000, and 1.23 in the 52 groups containing exactly two labels. The last comparison matters because a wider range is more likely in larger groups. Differences in worker seniority, employer mix and duties could explain the spread. These ratios measure variation between published labels and cannot identify returns to a skill or the pay of an individual worker. See the [dispersion table](../tables/comparison_isco.csv), [MOM wage data](https://data.gov.sg/datasets/d_9917e751f7498502f70052a940a3f312/view), [SingStat correspondence tables](https://www.singstat.gov.sg/standard-classifications/national-classifications/singapore-standard-occupational-classification-ssoc) and [claims C17–C18](../data/metadata/comparison_claims.csv).

## US scope and evidence

The [raw matrix extract](../data/snapshots/comparison_bls.csv) contains 831 detailed line items, 825 with reported wage medians, and a separate national benchmark. Numbers below refer to occupations in the United States. Wages are 2025 annual wage medians for covered nonfarm wage and salary workers. They exclude self-employment and do not measure entry salaries. Employment totals have broader coverage.

| US occupation (matrix code) | 2025 jobs, thousands | 2025 median, USD | Projected change through 2035 | Projected annual openings, thousands |
|---|---:|---:|---:|---:|
| Software developers (15-1252) | 1,717.8 | 135,980 | +10.2% | 95.3 |
| Computer programmers (15-1251) | 110.8 | 100,390 | −7.3% | 4.4 |
| Data scientists (15-2051) | 275.6 | 120,230 | +34.6% | 24.8 |
| Statisticians (15-2041) | 31.3 | 105,650 | +11.0% | 1.9 |
| Operations research analysts (15-2031) | 113.1 | 88,940 | +11.9% | 7.5 |
| Industrial machinery mechanics (49-9041) | 446.9 | 64,520 | +17.8% | 44.4 |
| Electrical power-line installers and repairers (49-9051) | 131.9 | 95,320 | +10.3% | 10.9 |
| All occupations (00-0000) | 170,280.8 | 50,980 | +3.5% | 17,461.8 |

BLS openings incorporate labour force exits and occupational transfers as well as net expansion. **232 categories** have negative projected growth and **231** of those still have positive annual openings at published precision. These declining categories collectively account for about 4.34 million projected openings each year. [Group totals](../tables/comparison_groups.csv) use rounded line items and can differ from the published total. Openings do not measure junior roles, current advertisements or actual transitions.

## Method and sensitivity

The [raw decision inputs](../tables/comparison_inputs.csv) cover business and finance, computing and mathematics, architecture and engineering, and installation, maintenance and repair. We exclude small categories below 10,000 jobs, residual titles, missing inputs and unmatched base codes. Rank wages, openings and percentage growth, then add separate indicators for typical entry education below a bachelor's degree and no assigned experience in a related occupation. See the [20-dimension framework](../methodology/scoring-framework.md) for weights, exclusion rules, confidence and limitations. These are analyst preferences, with no fitted probabilities.

![Rank sensitivity across alternative trade-offs and a flat-growth stress case](../figures/comparison_ranks.png)

The [sensitivity table](../tables/comparison_sensitivity.csv) identifies 20 Pareto-efficient categories. Among the 115, only electrical power-line installation and repair appears in the top ten under all five weighting schemes. The result illustrates a measurement hazard. Both that role and industrial machinery maintenance have long-term workplace training in the BLS classification. The binary education indicator cannot capture the effort required to reach proficiency.

Restricting the list to 67 categories with no or short-term workplace training removes both. Raising the size threshold to 50,000 leaves 73 categories and places machinery mechanics first under equal weights. Software development ranks first under pay emphasis and 55th under entry emphasis. If net growth falls to zero while implied occupational separations remain unchanged, data science shifts from eighth under balanced weights to 35th under the four remaining criteria. Both the demand measure and its weights change in this illustration.

## Alternative explanations and limitations

Existing workplace automation may correlate with projected growth without causing it. The rank correlation between a [US work-context measure](../tables/comparison_profiles.csv) and projected growth is −0.155 across 738 linked categories. Within architecture and engineering it is +0.149, compared with −0.026 for computing and mathematics. The context field describes automation already in use. It provides no measure of generative AI capacity, profitability or displacement. Different dates, occupational mixes, broad groups and unmatched codes can all change the sign. [Recalculation checks](../tests/test_comparison.py) use average ranks for ties.

The [50 study titles](../tables/comparison_roles.csv) map to 33 candidate US occupation profiles and 26 parent codes. Some correspond to narrow specialisms inside the same broad category. Attaching a separate growth estimate to each would multiply the appearance of evidence. A decline in the programmer category could also reflect changing boundaries with development work. These US projections do not identify structural demand in Singapore, and no extension through 2036 is made.

## How much of the 50-role list can be observed locally?

The [role evidence table](../tables/role_evidence.csv) places the 50 study labels alongside the US profile definition, selected task, parent education and training, Singapore ad counts and, where the official label matches, local SSOC, ISCO and wage quartiles. All 50 have a candidate definition, 46 a rated task. Only 17 phrases occur intact in a sampled ad title and 13 match a whole MOM wage label after one spelling normalisation. These are different selection rules. For example, software engineer occurs in 67 ads, 58 under strict geography. The official wage category software developer is related but differently named, so the automatic link stays blank.

The [title screen](../src/profiles.py) searches a lower-case word-boundary phrase anywhere in a normalised title. It can include a manager hiring for a team or miss abbreviations and different word orders. Counts can overlap and zero means no literal match. Inspect the supplied ad IDs before interpreting a role. Keep US parent characteristics distinct from local hiring conditions. A shared occupation boundary does not establish identical tasks or compensation.

## Conclusion and references

Track net change and replacement opportunities separately. Treat access as a question about credentials, workplace training and firms' actual selection, and abandon rankings that fail under relevant constraints. [Comparison claims C12–C15](../data/metadata/comparison_claims.csv) provide an audit trail.

Primary sources are [BLS Table 1.2](https://www.bls.gov/emp/tables/occupational-projections-and-characteristics.Htm), [BLS openings concepts](https://www.bls.gov/emp/factsheets/concepts.htm), [National Employment Matrix](https://www.bls.gov/emp/data/occupational-data.htm) and the [O*NET® 31.1 Database](https://www.onetcenter.org/database.html). See [matching and attribution](../methodology/classification.md).
