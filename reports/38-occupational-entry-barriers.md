# 38 · Which openings do entry filters hide?

Last updated 22 December 2026 · EXP-018 and EXP-019 · Singapore

## Finding and decision

Would an engineer changing roles find more plausible vacancies by searching the body of the advert as well as the title? In a sample of 948 Singapore-labelled, non-internship adverts dated 2026, we found **42 invitations to entry-level applicants, graduates or candidates without previous work experience**. Of these, 29 lacked the platform's entry-level tag. **26 lacked both the tag and an early-career title**. Ten different posters account for those 26. A search confined to apparently junior roles would have missed practical entry routes.

An invitation can still require relevant study, an internship, evidence of skill or the right to work. A single posting label, Fuku, appears on 16 of the 26 missed invitations. After excluding the four largest posters in the full Workable collection, nine examples remain across eight other posters. These are leads for applicant research. There are no measured acceptance rates.

## How the sample changes the result

[Workable publishes an XML feed](https://help.workable.com/hc/en-us/articles/4420464031767-Utilizing-the-XML-job-feed) for programmatic use. The 22 December transfer ended before the feed was complete. A retry returned a rate limit and collection stopped. We extracted only fully closed records. The missing tail could materially affect technology, geography and posting age. We cannot estimate national prevalence from these data.

We observed 2,618 Singapore-tagged records. Removing five repeated IDs, 13 location conflicts, 17 internal advertisements, ten pools and a referral programme left 2,572 IDs. Conservative title and description linkage yielded **1,707 ad clusters under 154 posting labels**. The dates range from 28 July 2021 through 8 December 2026. A provider date can differ from first publication. Some advertisements may be stale. Of the 1,707, 1,197 carry 2026 dates. There are 134 multi-country signals, 99 remote flags, 33 regional title cues, 96 internships and 310 contract or temporary indicators. These categories overlap. The Singapore city screen retained 1,509. The year and internship screens reduced that set to 948.

For a deliberately narrow check, require the city field to read Singapore, reject observed multiple sites and exclude internships. Inspect all primary phrase hits in the 2026 subset for a graduate or no-experience invitation. A second pattern searches the first pass's misses. One initial match concerned the level of a certification. Seven further invitations appeared in the supplementary pass. Another seven waive specific domain experience only. The last seven are excluded. The [coded contexts](../data/metadata/expansion_context.csv) are a diagnostic review by one research agent. Unscreened negatives could still contain other invitations.

| Subsample of the 948 | Ads | Reviewed invitations | Without entry tag | Without tag or early title | Posters supplying last column |
|---|---:|---:|---:|---:|---:|
| All | 948 | 42 | 29 | 26 | 10 |
| Exclude four largest posters | 618 | 22 | 11 | 9 | 8 |
| September and October only | 321 | 14 | 11 | 10 | 5 |
| Exclude contracts and remote work | 756 | 38 | 28 | 25 | 9 |

In the 948, **476 have no experience tag**. The gain from reading the body can arise through missing metadata. The opposite error also occurs. A [senior infrastructure and security management posting](https://apply.workable.com/j/5A8A500825) tagged for entry calls for at least ten years of leadership experience. The tag alone is unsuitable as a measure of employability. [Sensitivity calculations](../tables/expansion_invitations.csv) · [Full record features](../data/processed/expansion_ads.csv)

## Entry routes worth testing

The following comparisons use the archived descriptions. Links can expire. The search tests are proposed work samples, with no claim that an employer requires those exact submissions.

| Role and original evidence | Actual opening and remaining barrier | First test while keeping a job |
|---|---|---|
| [Hardware product associate](https://apply.workable.com/j/8B239E643A) | Recent graduates considered. Mechanical or electrical engineering degree or related qualification and interest in electronics. Mandarin required for supplier communication. | Compare two component specifications, record failure criteria and propose a supplier acceptance test. |
| [Equipment service](https://apply.workable.com/j/E59CEA178E) and [rail field service](https://apply.workable.com/j/2F4AC69761) | The former accepts little relevant experience with practical troubleshooting skills. The latter calls for three rail years, electrical training, English and an existing permit. | Build a fault log from a public equipment manual. Check whether the employer accepts adjacent equipment experience before paying for a specialist credential. |
| [Merchant operations](https://apply.workable.com/j/5DBB864487) and [derivatives operations](https://apply.workable.com/j/BF130861EA) | The merchant role welcomes graduates. The derivatives role accepts graduates with Excel automation skills, names business or finance study and prefers one year in support. | Demonstrate a reconciliation with exception handling. Ask whether automation evidence can substitute for prior back-office exposure. |
| [Business analysis](https://apply.workable.com/j/556C042577) and [cloud infrastructure](https://apply.workable.com/j/31FAB2CB0C) | The former permits a diploma or degree in any field with some role-specific exclusions. The latter lists three to five years but also considers relevant credentials in place of direct experience. | Document an operational requirement and test case. Obtain a written explanation of credential substitution before funding an exam. |
| [Junior data science](https://apply.workable.com/j/BAEC7C0A67) and [applied AI](https://apply.workable.com/j/1A9684305E) | Engineering or statistics study can qualify for the first role. Both ask new graduates for relevant project or internship evidence. The AI description also asks for deployment experience. | Compare a time-ordered operational prediction with a simple benchmark and document intervention cost and failure cases. |

The evidence supports broadening a search. It remains too thin for occupation rankings. For instance, the [narrow title screen](../tables/expansion_routes.csv) contains three field service adverts, six data scientist adverts and nine business analyst adverts.

## Pay, work eligibility and transferability

Across all Workable representatives, 920 descriptions have a numeric experience cue. Only 767 yield a candidate-section lower-bound mention. A phrase can concern a driving licence or an alternative career track. There are 604 bachelor-level platform tags, 453 named degree mentions in non-preference candidate text, 100 certification acronym matches, 1,117 communication mentions and 116 staff management cues. The denominators and extraction rules differ. A mention says little about the price of a skill.

There are 51 explicit Singapore dollar pay observations, including floors and ceilings. Fuku and Decathlon account for 40. Twenty-eight are monthly, ten hourly and twelve lack a usable period. The remaining annual observation is an earnings ceiling. There is no added annual base salary comparison. Currency-ambiguous dollar figures were withheld. [Monetary review](../data/metadata/expansion_pay.csv) · [Poster and sample contrasts](../tables/expansion_sensitivity.csv)

A screen for sponsorship language matched 48 descriptions. Manual context review found three affirmative work-pass statements. A [project coordinator role](https://apply.workable.com/j/FB53EC2044) mentions permit support but calls for two to three related years. A [senior underwriting role](https://apply.workable.com/j/036B056839) mentions Employment Pass support and three to seven years of underwriting. A [gameplay animator role](https://apply.workable.com/j/47AFF03241) mentions a Singapore pass but places relocation expense on the candidate. Eleven other postings limit or exclude sponsorship or require pre-existing rights. A further one concerns founder support. Other matches concerned training, corporate sponsors or site access. A [warehouse role](https://apply.workable.com/j/F61CC59C43) offers training without work experience but excludes visa provision without using the sponsorship token. Silence gives no information about willingness. [Sponsorship coding](../data/metadata/expansion_sponsorship.csv) · [Selected eligibility statements](../data/metadata/expansion_access.csv)

## A separate public-sector test

![Entry-label changes and experience bounds by field](../figures/expansion_public.png)

We compared three [Open Government Products archive](https://github.com/opengovsg/careersgovsg-jobs-data) copies using distinct HRP posting pairs with valid date windows. The archive is unofficial and can lag. No HRP record has a populated location field. These are public-service recruitment signals, excluded from the Singapore-location ad count. The archive allows a comparison of published experience fields with an explicit entry tag.

| Date in 2026 | IDs | Entry tags | IDs excluding internships and traineeships | Remaining tags | Remaining zero-year lower bounds |
|---|---:|---:|---:|---:|---:|
| 19 June | 2,012 | 223 | 1,947 | 209 | 616 |
| 22 September | 2,005 | 289 | 1,776 | 132 | 598 |
| 22 December | 1,920 | 149 | 1,805 | 124 | 592 |

June to September appears to improve from 11.1% to 14.4% by entry tags. Excluding internships and traineeships **reverses the direction**, from 10.7% to 7.4%. Restricting to agencies present at all dates also yields a decline after those exclusions. A wider criterion, a zero-year lower bound, instead rises from 31.6% to 33.7%. A posting with a range starting at zero can also accommodate experienced hires.

In December, engineering had five entry tags and 88 zero lower bounds among 236 non-intern, non-trainee postings. Of those 88, just five were explicitly permanent. Analytics had nine entry tags and 35 zero lower bounds among 92, of which 11 combined a permanent label and a zero lower bound. All 147 Land Transport Authority postings were contract or fixed term, with 74 zero lower bounds and just two entry tags. An income-constrained entrant must investigate contract length and renewal independently.

Only 241 IDs persisted from June to September and 282 from September to December. Closure, relisting, vacancy filling and expiry are observationally confounded. Three snapshots cannot separate a graduate hiring season from a persistent shift. [Public results](../tables/expansion_public.csv) · [Identifier overlap](../data/snapshots/expansion_overlap.csv)

## Conclusion and falsification

Try a two-pass search for four weeks. Retain ordinary title and platform filters in the first pass. In the second, search the text for graduate invitations, experience substitutions and explicit exclusions. Count unique roles that clear the applicant's actual degree, work eligibility, contract and skill constraints. If a blind review of new employers yields no additional eligible opportunities, abandon the extra screening work. Callback rates, offers and pay require separate follow-up.

[Experiment definitions, acquisition and replication](../experiments/expansion.md) · [Source revisions and checksums](../data/metadata/expansion_sources.csv) · [Claim register](../data/metadata/expansion_claims.csv) · [Earlier recruitment frame](04-job-posting-analysis.md)
