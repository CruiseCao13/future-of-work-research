# 04 · What a Singapore job board can tell us

**Last updated 22 December 2026** · Singapore hiring snapshot H2026-12-22

## Research question and executive findings

How much evidence of accessible technical employment survives a change in location rules? Across 85 employer labels, 1,017 distinct advertisements list Singapore as an option. Only 719 meet a stricter Singapore-only label test. Of 334 technical titles, one employer accounts for 17.7% overall and **25.1% under the stricter rule**. The same 59 adverts produce both shares. Changing the denominator alone crosses the experiment's one-quarter threshold.

A second constraint is pay. Just 22 ads carry a usable numeric Singapore dollar pay point or range. Eight explicitly identify annual base pay and six of those eight come from Coinbase. A regression of pay on programming skills would largely compare disclosure practices.

## Scope, data and methodology

On 22 December the research pipeline queried two public, read-only employer posting APIs. The frame targeted technology, investment and engineering employers and expanded via searches for Singapore postings in underrepresented sectors. Selection was purposive. The [collection log](../data/metadata/hiring_collection.csv) records every board token and the response digest when available. A token returning 404 gives no information about vacancies at that employer.

| Screening stage | Count | Unit |
|---|---:|---|
| Board requests with usable results | 114 of 176 | API boards |
| Source records inspected | 23,741 | Posts across all locations |
| Singapore in a location field | 1,133 | Posts |
| After excluding prospect forms, broad pools or events and language exceptions | 1,122 | Distinct API IDs and links |
| After collapsing linked adverts | 1,017 | Advert clusters |
| Strict location subset | 719 | Clusters with standard Singapore labels only |

Each retained representative has a source link containing its posting ID, employer, title, Singapore location and a description checked in the platform response. This verifies publication in the feed. A link may expire later. We did not test applications, verify the number of openings, or identify ultimate employers of any intermediary adverts. Greenhouse supplied 852 representatives and Lever supplied 165.

The [review register](../data/metadata/hiring_review.csv) records decisions on 217 within-employer pairs. A shared Greenhouse job identifier can connect separate advertisements for different specialisations. Collapsing such groups conservatively removed variants, potentially hiding real differences. Retaining every ID raises OKX's overall share from 12.68% to 15.24%. See the [deduplication and extraction rules](../methodology/hiring.md) and [advert features](../data/processed/hiring_ads.csv).

## Evidence on access and measurement

![Availability of hiring criteria by title and location](../figures/hiring_coverage.png)

| Title group | Ads | Recognised candidate or minimum section | Numeric years detected | Named degree detected |
|---|---:|---:|---:|---:|
| Early-career cue | 98 | 44 | 2 | 23 |
| Senior cue | 389 | 292 | 181 | 73 |
| Neither cue | 530 | 385 | 203 | 73 |
| Technical early-career subset | 38 | 19 | 0 | 14 |
| Technical senior subset | 115 | 71 | 45 | 24 |

The years pattern appears in 2.0% of early adverts and 46.5% of senior adverts. Even among ads with a recognised candidate or minimum section the gap persists at 2/44 versus 181/292. This is consistent with experience screening. It can also reflect internship templates that list enrolment or graduation dates in place of experience. The Centre for Strategic Infocomm Technologies accounts for 29 of 98 early titles. Its [data engineer internship](https://jobs.lever.co/csit/032f5de4-ff14-46e9-873b-5ef5f03e4ccb) illustrates the distinction between student status and a completed degree.

Named degree terms appear more often in early than senior titles (23.5% versus 18.8%). An enrolment condition, preferred course, or equivalent work experience may qualify the statement. The [field-level coverage table](../tables/hiring_missing.csv) records blanks as unavailable. Neither a zero match nor a missing heading establishes that applicants without a degree are eligible.

## Counterarguments and limitations

- Large fintech employers could explain the entire surface pattern. Financial technology accounts for 372 adverts, and the public technology segment is a single employer. The [employer table](../tables/hiring_employer.csv) allows alternative weighting. This sample has no observed SME sampling fractions.
- A Singapore location can be one option on a global search. The strict test also drops some valid neighbourhood labels. These definitions measure two selection rules, with no claim that they bound true vacancy counts.
- First publication dates range from March 2019 to December 2026 for 848 representatives. Only 755 report first publication during 2026. Live feeds retain evergreen adverts, and the first date can refer to an earlier hiring cycle. This snapshot cannot measure new-post flows, repost rates, hiring speed or structural growth.
- A technical title can be missing even where duties are technical. The [title screener](../tables/hiring_family.csv) identifies 58 families and leaves 301 titles unclassified. These are local text categories and cannot substitute for a statistical occupation code.

## Conclusion and references

The evidence supports substantial sensitivity to how locations and requirements are measured. Claims about actual accessibility require hiring outcomes, a broader employer frame and manually checked eligibility conditions. The salary comparison remains blocked.

See [Greenhouse Job Board API, List jobs](https://docs.greenhouse.io/job-board.html), [Lever Postings API, Get a list of job postings](https://github.com/lever/postings-api), the [employer feed registry](../data/metadata/hiring_sources.csv), [sample breakdowns](../tables/hiring_samples.csv), [reviewed pay fields](../data/metadata/hiring_pay_review.csv) and [experiments EXP-001 to EXP-005](../experiments/hiring.md).
