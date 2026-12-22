# Singapore exploratory experiments

Design and results dated 22 December 2026. Version 2026.12.22-1. The contrasts were developed during analysis. Treat all comparisons as exploratory. Each uses observed features or explicitly labelled assumptions. No population inference or significance search.

## EXP-007 · Data science versus engineering

**Hypothesis** — More data science than data engineering adverts. Equality is the descriptive benchmark. Use the two title families in H2026-12-22. Count ads, distinct employers and Python-or-SQL matches, repeat under strict geography and equal employer weighting. Reproduce 007–009 with `python -m src.contrasts` and [the SQL](../sql/contrasts.sql).

**Executed.** Sixteen science ads versus twelve engineering ads, from seven versus five employers. Strict locations give 13 versus 10. GoTo Group supplies seven science ads and the Centre for Strategic Infocomm Technologies six engineering ads. Python or SQL occurs in 87.5% versus 58.3%. Equal weighting of employers within each family reduces the difference to 80.95% versus 80.00% after rounding. Small cells and title boundaries make a market comparison inconclusive. [Output](../tables/sg_ad_contrasts.csv).

## EXP-008 · Are analytics terms more common on finance boards?

**Hypothesis** — The ad share mentioning Python or SQL in fintech plus trading and investment exceeds that in industrial and physical systems. Compare against equal shares across all titles. Repeat using strict locations and the unweighted mean of employer shares.

**Executed, unstable.** The inclusive comparison is 192/515 against 19/69 (37.28% vs 27.54%). The strict shares are 31.56% and 31.58%. Equal employer weighting of strict locations restores a gap (41.25% vs 24.98%). The null of equal incidence is a reference point only. Title mix, platform selection and international roles can change the ordering. This compares vocabulary, not the value of analytical work.

## EXP-009 · Logistics and rail analytics

**Hypothesis** — A Python or SQL mention is present at multiple logistics employers. Count employers with a match, repeat with strict locations and compare with qualitative rail evidence. The descriptive null is at most one employer.

**Executed, insufficient breadth.** One of 16 adverts across three logistics employers contains either term, from one employer under both location rules. The largest board supplies ten adverts. [SMRT's separate specification](../reports/12-transportation-and-infrastructure.md) points to Excel and Power BI. The screen misses those tools and the board frame cannot represent transportation. No labour-demand conclusion follows.

## EXP-014B · Task direction under five conditional scenarios

**Hypothesis** — Some tasks retain at least two favourable judgements after any one positive is removed, without any adverse sign. Compare with an empty qualifying set on the 12-row [assumption grid](../data/metadata/scenarios.csv). Run `python -m src.scenarios.compare`. **Executed as assumption analysis.** Integration, assurance and risk exceptions pass. A single adverse recoding removes any one of them. No probability, vacancy count or statistically testable null attaches to this exercise. See [report 20](../reports/20-scenario-analysis-2036.md).

## EXP-017 · Can a seasonal benchmark improve on persistence?

**Hypothesis** — Repeating last year's quarter lowers mean absolute error relative to repeating last quarter. Require consecutive quarterly vacancy observations. Compare the three fixed rules on identical targets, then split the period around the 2020–22 disruption. Run `python -m src.singapore analyse`. **Executed, hypothesis contradicted in this vintage.** Persistence has the lowest error overall and in each window. Revised history cannot reproduce the information available to forecasters at the time. [Methods and values](../methodology/forecasting.md).
