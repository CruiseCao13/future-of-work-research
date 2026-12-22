# Singapore hiring experiments

Design checkpoint 22 December 2026 • A pilot already revealed strong employer imbalance and a small set of Singapore pay disclosures. The following descriptive comparisons were specified during collection, before full-sample tabulation. They are exploratory, with no confirmatory p-values. The protocol uses a single stock of adverts, with no inference to flows or population parameters. Version and results follow in the outcome table below.

| ID | Question and working hypothesis | Data and primary evaluation | Challenge or stopping rule |
|---|---|---|---|
| EXP-001 | Are selected Singapore technical adverts spread across employers? Expect one employer to account for at least one quarter. | Employer, location and title. Calculate maximum employer share and sum of squared shares (HHI) within title-coded technical adverts. | Restrict to unambiguous Singapore locations. Sector and board selection can dominate. |
| EXP-002 | Is Python mentioned more often than SQL or R in technical descriptions? | Description mentions and technical title indicator. Compare ad shares and pair intersections, counting each ad once. | Remove largest technical employer. Manually check short tokens. Library lists need not imply requirements. |
| EXP-003 | Is explicit annual base pay higher with both Python and SQL than with neither? | Singapore dollar annual base midpoint, role family and seniority. Compare within-family, within-level medians only with at least 20 observations and three employers per cell. | Stop below gate. Even a passing result is vulnerable to selective disclosure. |
| EXP-004 | Are numeric experience floors scarcer for early-career than senior ads? | Parse application criteria for years of experience. Compare detection shares by explicit title cues. | Repeat within technical titles. Missing text cannot identify zero experience. |
| EXP-005 | Is a named degree more common in early-career than senior criteria? | Detect named bachelor, master or doctorate terms in candidate sections and compare detection rates. | Repeat within technical titles. Equivalent experience, enrolment and preferences can qualify a mention. No degree returns or effects on hiring can be identified. |

## Outcome table

H2026-12-22 is the frozen [ad feature set](../data/processed/hiring_ads.csv). Use the repository environment and run **python -m src.hiring.analyse** for every row. The comparison directions were specified during the pilot. The employer frame and title dictionary were expanded after inspecting titles. No inferential null tests are appropriate for this purposive sample.

| ID | Status | Main result | Robustness and interpretation |
|---|---|---|---|
| EXP-001 | Completed, descriptive | Centre for Strategic Infocomm Technologies supplies 59/334 technical ads (17.66%). Employer HHI is 0.06610. The quarter-share hypothesis fails. | With strict locations the same 59 ads account for 25.11% of 235 and HHI rises to 0.08907. The conclusion changes with geography. |
| EXP-002 | Completed, descriptive | Of 334 technical ads, Python appears in 191, SQL in 64, R in eight. Python and SQL co-occur in 49. | Removing that largest employer leaves 155, 60 and seven out of 275. The order holds. Role mix and unadvertised requirements can explain differences. |
| EXP-003 | Blocked by disclosure | Eight annual base records, six at one firm. Even pooling titles and levels fails the cell-size gate. | Including all 22 numeric pay observations would mix hours, months, years and unspecified bases without reaching the 40 required across two groups. No coefficient, premium or null finding. |
| EXP-004 | Completed, descriptive | Years detected in 2/98 early versus 181/389 senior ads. | Technical titles give 0/38 versus 45/115, consistent with the hypothesis. Unequal heading detection and internship wording constrain access claims. |
| EXP-005 | Completed, descriptive | Named degree detected in 23/98 early versus 73/389 senior ads. | Technical titles give 14/38 versus 24/115. Enrolment and equivalent-experience clauses can explain the result even without a completed-degree gate. |

The [sample table](../tables/hiring_samples.csv), [employer counts](../tables/hiring_employer.csv) and [skill pairs](../tables/hiring_pairs.csv) contain intermediate results. The separate [AI notice sensitivity test](../reports/06-skills-demand.md) was exploratory after inspection of repeated phrases.
