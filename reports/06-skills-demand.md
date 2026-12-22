# 06 · The hiring notice inside the AI signal

**Last updated 22 December 2026** · Singapore hiring snapshot H2026-12-22

## Question and executive findings

How often do Singapore-inclusive ads mention AI, and which technical terms recur across employers? The answer to whether most adverts mention AI flips after a narrow text change. **538 of 1,017 adverts mention AI (52.9%). Removing lines matching one form of AI hiring notice leaves 473 (46.5%).** Such notices can describe how an application is screened. Reading them as job skills overstates the signal.

Python appears in 191 of 334 technical-title adverts. Its lead over SQL and R survives removal of the largest technical employer. The ordering differs within financial technology and consulting. This evidence supports a descriptive comparison of advertised vocabulary. A skill premium, rising adoption or scarcity requires separate evidence.

## Scope and methodology

The [Singapore employer sample](04-job-posting-analysis.md) is a single observation of public Greenhouse and Lever feeds. We count each term once per representative ad across the description, excluding the title. The [81-term dictionary](../tables/hiring_taxonomy.csv) uses boundaries, curated aliases and local context for ambiguous terms. Employer segments describe the board, irrespective of the employee's function.

| Segment or screening rule | Ads | Python | SQL | R | Both Python and SQL |
|---|---:|---:|---:|---:|---:|
| All | 1,017 | 288 | 146 | 13 | 88 |
| Technical titles | 334 | 191 | 64 | 8 | 49 |
| Technical excluding the largest employer | 275 | 155 | 60 | 7 | 45 |
| Technical with strict Singapore location | 235 | 133 | 42 | 4 | 35 |
| Trading and investment, all titles | 143 | 100 | 23 | 2 | 21 |
| Financial technology, all titles | 372 | 54 | 66 | 6 | 30 |
| Consulting, all titles | 57 | 11 | 18 | 0 | 6 |

![Skill mention rates by employer segment](../figures/hiring_skills.png)

## Evidence and interpretation

Python and SQL co-occur in 88 of 146 SQL adverts but only 88 of 288 Python adverts. A Python-only search would miss 58 SQL adverts. The difference in denominators matters for search coverage. A pair can occur in a list of acceptable alternatives. It need not be a joint requirement.

Python spans 45 employers across nine segments. SQL spans 34 employers across ten. Ranking one skill above the other on transferability changes with the unit of comparison. One employer accounts for every public technology advert, making the segment result especially sensitive to a single hiring template.

| Term | Anywhere | In an explicit minimum section | Preferred section or language |
|---|---:|---:|---:|
| Python | 288 | 34 | 44 |
| SQL | 146 | 10 | 40 |
| R | 13 | 1 | 2 |
| AI | 538 | 23 | 120 |
| ML | 141 | 7 | 29 |

The final two columns can overlap across different lines and omit general qualifications sections. They measure text position and wording. They are too dependent on template design to recover the true proportion required.

### A counterexample to naive AI demand counts

A [Binance posting](https://job-boards.eu.greenhouse.io/binance/jobs/5017147101) identified by HG-binance-5017147101 carries an AI notice concerning application review. After inspecting repeated phrases, we excluded lines in which the expanded AI term and its abbreviation are followed within 50 characters by a reference to the hiring process. Of 65 lost advert matches, 61 come from Binance. Within this employer the count falls from 105 to 44. In technical titles it falls from 195 to 184 across all employers.

This post hoc stress test can drop substantive material on a shared line. Other interview policies and company descriptions remain. The corrected count is still a mention measure. A stronger test would classify task requirements in independently labelled text and repeat the measurement on different boards.

### Diagnostic review

A reviewer examined 98 ad–token contexts from 91 distinct ads, sampling 14 exact-token cases each for R, C, Go, AI, ML, Python and SQL. The initial screen gave 72 true positives, 24 true negatives, one false positive and one false negative. Conditional precision and recall were each 72/73. One financial-crime abbreviation resembled machine learning. The C rule missed a combined C/C++ reference. Correcting those two rules resolved the errors on the same sample. This is an in-sample diagnostic. It excludes undetected synonyms, does not measure retrieval recall across all text, and supplies no validation of required versus preferred status. See [reviewed labels](../data/metadata/hiring_labels.csv) and [confusion counts](../tables/hiring_audit.csv).

## Limitations and conclusion

Boilerplate, sampling, course descriptions, role mix and aliases offer competing explanations for the observed frequencies. An employer may omit widely assumed skills. R mentions may concentrate outside this sample in research-intensive organisations. A low mention count cannot establish commoditisation. No time trend, causal claim, or pay association is identified here.

The durable finding within this sample is the ordering of Python, SQL and R in technical titles under two specified exclusions. The majority-AI result fails even a limited template check.

## References

[Board sources](../data/metadata/hiring_sources.csv) · [Extraction and audit rules](../methodology/hiring.md) · [Skill summary](../tables/hiring_skills.csv) · [Pair counts](../tables/hiring_pairs.csv) · [Employer segments](../tables/hiring_segment.csv) · [Sample definitions](../tables/hiring_samples.csv) · [Experiments](../experiments/hiring.md)
