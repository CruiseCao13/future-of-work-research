# 57 · When does a job create an asset?

22 December 2026 · EXP-041 · Exploratory comparison after source discovery

**A person can own shares without acquiring customers. A person can acquire customers and still own a job that disappears when they stop working.** Separate cash earned, legal rights and transferability. Three empirical checks distinguish these outcomes.

## 1. Can labour compensation become equity directly?

In [DBS Group's 2025 annual report, Note 38.2](https://links.sgx.com/FileOpen/DBS%20Annual%20Report%202025.ashx?App=Announcement&FileID=877753), the employee purchase plan covers permanent employees up to executive director level from 2025, subject to scheme availability. Salary-linked contributions start at S$50 monthly and are capped at the lesser of 10% of salary and S$1,000. The 25% match vests 24 months after the plan year's last contribution. Termination ordinarily cancels unvested matches, subject to specified exceptions.

| Group matching shares | Opening | Granted | Bonus adjustment | Vested | Forfeited | Closing |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 1,351,872 | 667,117 | 115,299 | 409,813 | 83,586 | 1,640,889 |
| 2025 | 1,640,889 | 691,665 | 0 | 492,865 | 95,139 | 1,744,550 |

Both [share accounts](../data/snapshots/viability_equity.csv) reconcile. Vested counts exclude temporarily withheld shares until release. Grants and releases come from different cohorts. Share units cannot estimate the probability of an employee vesting, nationality or proceeds received.

For a year of minimum contributions totalling S$600, a fully vested S$150 equivalent match gives S$750 before price changes. A 20% decline from the effective acquisition price removes that arithmetic advantage. With lapse, the same decline leaves S$480. This [stress example](../tables/viability_vesting.csv) ignores fees, tax, dividends, purchase timing and alternatives. Salary and wealth can suffer together. Verify the actual plan and vesting rights. Do not assume a particular employer, a guaranteed return or operational control.

## 2. Does self-employment produce a saleable business?

The [US Federal Reserve's 2022 Survey of Consumer Finances, Box on business ownership, Table A](https://www.federalreserve.gov/publications/october-2023-changes-in-us-family-finances-from-2019-to-2022.htm) separates family finances from business value.

| Family business group | Share of business families | Median business equity, US$ | Median other net worth, US$ | Income uncertain |
|---|---:|---:|---:|---:|
| Nonemployer | 52.2% | 0 | 194,000 | 44.5% |
| Two to five employees | 25.4% | 141,000 | 575,900 | 37.9% |
| More than five | 22.4% | 400,000 | 1,250,700 | 34.5% |
| Other families | — | — | 155,700 | 33.9% |

The nonemployer **mean** is US$142,700. A typical value inferred from that average would be misleading. Classification includes self-employed respondents without a separately reported business and uses the largest workforce for multiple holdings. Box 4 footnote 3 also assigns exclusively passive interests to the largest group, further limiting any inference about hiring. Measures are self-reported stocks, not realised sales. The survey cannot tell whether capital preceded hiring, whether a worker could have reached the same wealth by saving, or whether an equivalent Singapore business would sell. The [business cohorts](53-small-business.md) track a different unit and add failures omitted from current-owner comparisons.

## 3. Can the service pay a replacement?

Take one S$500 order, S$20 materials, S$50 fixed cash, 15 hours acquiring the account and three hours per delivery. These are [illustrations](37-low-capital-entrepreneurship.md), not observed demand. Cash after expenses is S$430. After replacing acquisition and delivery at S$40 per hour the residual is **−S$290**. A second identical order from the same customer with no additional selling gives S$910 in cash and **+S$70** after replacing 21 hours. At S$60 per hour the two-order residual falls to −S$350. At eight hours of delivery and S$60 an hour each S$500 delivery merely pays direct costs, so no number of repeats covers acquisition.

For n deliveries, price p, replacement wage w and hours h, residual equals n(p − 20 − wh) − 50 − 15w. This is a ceiling before insurance, systems, supervision, tax, cost of capital and bad debts. [48 sensitivity cases](../tables/viability_owner.csv) vary price, time, repeats and replacement cost. [A wage-based alternative](53-small-business.md) prices sales separately. Treating new business as costless after the first order favours the hypothesis.

## Claim only the stage demonstrated

| Gate | Minimum evidence | Stop claiming progress if… |
|---|---|---|
| Skill → valuable decision | A measured error, delay or cost changed against a comparator | More output leaves the decision unchanged |
| Decision → relationship | An authorised buyer requests a repeat | Only a supervisor likes the demonstration |
| Relationship → service | A second delivery works with a measured cost and clear rights | Each delivery requires starting over |
| Service → productive asset | Another operator reproduces the result, including sales and quality control, at positive residual | The founder is indispensable, the employer owns the method or customer access is non-transferable |
| Asset → ownership income | Documented distributions after paid labour and reinvestment, or a realised transfer | Only revenue, a valuation, an unvested promise or a founder's draw is recorded |

Employee share ownership bypasses the middle steps but conveys a different claim. The business path remains an unproven sequence. Protect wages while testing it. Do not copy an employer's client list, code, confidential records or procedures into a private venture.

[SCF inputs](../data/snapshots/viability_scf.csv) · [Calculations](../src/viability/rights.py) · [Control of assets](52-value-capture.md)

## Phase IV · Can the holder keep the rights on leaving?

22 December 2026 · [EXP-045, replication and repeat-award study](../experiments/rights.md)

**For an employee, ask first what vests, who can transfer it and who owes future work.** An equity grant can eventually convey an economic claim even when a worker does not control the votes. A named inventor can receive proceeds while the institution holds title. A bonus or a position in a supplier's account team can pay well without either right. The [route register](../data/metadata/rights_routes.csv) examines 19 overlapping mechanisms. No general ranking or individual eligibility follows.

### Employment, control and lawful participation

| Record | What changed hands | Why reliance can fail |
|---|---|---|
| [Sea 2025 Form 20-F](https://www.sec.gov/Archives/edgar/data/1703399/000114036126015366/ef20067274_20f.htm), Item 6 and Note 14(a) | An RSU is a contractual right to receive a share under this plan. The combined restricted award and unit account shows 5,494,734 vested and 947,634 forfeited in 2025. | Almost all award recipients grant an irrevocable voting proxy under the reported agreements. Individual eligibility, liquidity and realised proceeds are unknown. |
| [GE Repair Solutions Singapore collective agreement](https://assets.egazette.gov.sg/2025/Other%20Supplements/Industrial%20Relations%20Supplement/039.pdf#page=7), clause 19 | The 2023–25 scheme linked a bonus capped at three months of basic salary to operating performance with a pool reduction below S$6m after-tax profit. | The cap is neither an observed payout nor a transferable interest. The agreement expired at the end of 2025. |
| [UK employee ownership trusts](https://www.gov.uk/government/publications/employee-ownership-trusts-and-capital-gains-tax-self-assessment-helpsheet-hs277/hs277-employee-ownership-trusts-and-capital-gains-tax-2026--2), HMRC HS277 | Trustees hold a controlling interest for staff benefit. | A collective benefit does not establish an amount an individual can redeem. This comparator provides no Singapore entitlement. |

The [five plan-year reconciliations](../tables/rights_awards.csv) add grants and adjustments to opening balances and subtract vested and forfeited units. Sea's 2025 vesting exceeded its 1,268,009 grants. Dividing those flows would exceed 100% because earlier grants are included. For a prospective job comparison, require written terms and compare disposable pay assuming unvested promises lapse. Stress the downside if a job loss also depresses the value of the shares. Treat the purchase plan above separately from employer grants.

Singapore's [MOM Employment Pass shareholder FAQ](https://www.mom.gov.sg/faq/employment-pass/can-an-ep-holder-be-a-shareholder-of-a-singapore-registered-company) allows such a holder to own shares in a Singapore-registered company. [MOM's general work-pass FAQ](https://www.mom.gov.sg/faq/work-pass-general/can-a-work-pass-holder-work-in-multiple-jobs) restricts additional work and income-earning activities. The former answer supplies no permission for management, paid development or consulting. Verify the specific status, role and current rules before acting. These examples provide no personal eligibility assessment.

### Low capital can also mean a small claim

[FairPrice's application terms](https://help.fairprice.com.sg/hc/en-us/articles/4412265338649-How-do-I-become-a-FairPrice-Member) specify 20 shares at S$1 each, a S$3 fee and prior NTUC union membership. Its [2023 accounts, note 27](https://www.fairpricegroup.com.sg/wp-content/uploads/2024/04/FPG-Financial-Report-2023.pdf#page=67) and [2025 accounts, notes 15 and 29–30](https://www.fairpricegroup.com.sg/wp-content/uploads/2026/04/FPG-Financial-Report-2025.pdf#page=61) report prior-year dividend distributions of 5.5%, 10%, 8.5% and 10% in 2022–25. Exclude the subsequent proposal and [patronage benefits](https://help.fairprice.com.sg/hc/en-us/articles/18212427049625-What-are-the-benefits-of-being-a-FairPrice-member).

Applying those historical rates to a hypothetical fully eligible S$20 holding each year yields **S$6.80 over four years**, or S$3.80 after one entrance fee before dues, changes in redemption value, tax or time value. This [replay](../tables/rights_member.csv) uses current application size. No observed household or future yield is implied. For someone joining solely for dividends, even the largest illustrated annual S$2 is far below [standard annual union dues of S$117](https://www.ntuc.org.sg/uportal/help-centre/be-a-member). For someone retaining membership anyway the incremental dues can be zero. Other union benefits can matter separately.

An [older exit FAQ](https://help.fairprice.com.sg/hc/en-us/articles/360021858471-I-joined-FairPrice-membership-when-I-was-a-union-member-but-I-have-since-withdrawn-Can-I-continue-to-be-a-FairPrice-member) describes a S$1 refund on union withdrawal. Note 15 records redemption at the lower of nominal and net asset value, with refusal rights. The FAQ may describe normal practice. The discrepancy remains unresolved. Do not assume par or immediate exit. Members can participate in votes subject to the rules, while additional applications require approval. This gives a real participation channel with weak evidence for scaling income.

### Can technical work deliver income without starting a company?

[NTU's January 2026 IP policy, §5.3.4](https://www.ntu.edu.sg/docs/nielibraries/oaas/here4f4e3c21-dba8-41c5-aa6d-4aba927c9c9c.pdf#page=7) allocates one-third to a covered staff and student pool after up to 20% expense recovery, subject to third-party terms. With 100 eligible revenue units, that is **26.67–33.33 units for the pool**, before any allocation among contributors. With zero receipts it is zero. If shares are received for a licence, NTUitive holds them on trust for the university and contributors can participate in sale proceeds under the policy. No automatic personal title follows. This precise institutional example cannot be transferred to another university, programme or employer.

For software, [IPOS](https://www.ipos.gov.sg/about-ip/copyright/ownership-and-commercialisation/) explains employer ownership of work created in employment, the commissioned-work default subject to agreement, and how assignment differs from licensing. Check the contract, scope of duties, third-party libraries and rights to reuse code. A portfolio alone cannot demonstrate ownership.

Even verified title leaves a commercial test. [Shopify's standard store terms](https://shopify.dev/docs/apps/launch/distribution/revenue-share) specify US$19 registration and 2.9% processing under a standard scenario below the applicable gross threshold. At **hypothetical** US$100 monthly billing for twelve months with no churn or refunds, US$1,146.20 remains after these two costs. Replacing five hours of monthly support at US$20/hour reduces it to **−US$53.80** before acquisition, hosting, development, tax or capital costs. The sign reverses with two hours. The [stress table](../tables/rights_boundaries.csv) is a rejection test for thin margins, not a market quote or sales forecast.

### Can a proven operator buy in?

- At [Varcon](https://www.bdc.ca/en/about/mediaroom/news-releases/management-buyout-telecoms-engineering-firm-varcon-financing-bdc-capital), the Canadian engineering buyout included two executives with six and nineteen years at the firm. C$2m of mezzanine financing accompanied a senior lender and buyer and vendor investments. No guarantee terms or subsequent distributions were disclosed in that announcement. A [seller note](https://www.bdc.ca/en/articles-tools/start-buy-business/buy-business/how-vendor-financing-can-help-your-acquisition) would defer a debt rather than eliminate it. The form of vendor investment here is unspecified.
- [IESE's 2026 study](https://www.iese.edu/media/research/pdfs/ST-0689-E?trk=article-ssr-frontend-pulse_little-text-block#page=16), Figures 1 and 3 and §§2, 4 and 6, tracks 492 known first-time core search funds outside the US and Canada through 2025. Only one is in Singapore. The 2024–25 median search involved 15 investors and about US$502,000 of **search capital**, before financing the purchase. Investor backing can reduce personal cash requirements but adds a fundraising hurdle.
- [The reconstructed counts](../tables/rights_search.csv) show 80/296 concluded searches ended without acquisition. Of 216 acquisitions, 167 remained in operation. Positive exits comprise 38/49 observed exits (77.6%) and 38/492 raised funds (7.7%). Neither estimates ultimate success. The latter includes active searches. An exit requires sale of at least half the investors' cumulative stake in the study definition. Reported investor returns can include estimated valuations and cannot be assigned to individual operators.
- Equipment title alone leaves idle capacity risk. [United Rentals' 2025 10-K](https://www.sec.gov/Archives/edgar/data/1047166/000106770126000007/uri-20251231.htm) reports US$2.736bn of net rental capital payments after disposals. Scale precludes any inference about the cost of a small shop. [ACRA](https://www.acra.gov.sg/register/business/choosing-business-structure/) also distinguishes personal liability in general partnerships from LLP structure. Before valuing a buy-in, obtain actual terms for debt, guarantees, customer consent, loss sharing and exit. Defer if these are unknown.

### How did the first order arrive?

The [case evidence](../data/snapshots/rights_buyers.csv) separates a lead, a contract and a payment. A [machining operator](https://www.cnc-west.com/synchro-design-leveraging-haas-and-fusion-360-for-an-innovative-and-efficient-advantage/) had already secured supplier access through a former workplace and supplied contract labour before receiving prototype overflow. Copying the equipment purchase omits the scarce relationship. A [Singapore hardware team](https://www.jtc.gov.sg/about-jtc/news-and-stories/feature-stories/starting-up-in-singapores-largest-living-lab) reports a first contract in 2013 after demonstrating a prototype, before the cited 2014 grant. A [separate cooling venture](53-small-business.md) encountered roughly 10–20 rejections and needed a reference site.

[Plausible](https://plausible.io/blog/open-source-saas) reports a public beta in January 2019, 60 active beta users at paid launch and US$64 in monthly recurring revenue by the end of May. Reaching US$400 took 324 days after paid launch. [IMDA](https://www.imda.gov.sg/-/media/imda/files/about/resources/corporate-publications/annual-report/imda-annual-report-2024.pdf#page=21) reports over 4,000 project awards to accredited companies. Neither source establishes the odds for someone with no customer relationships. A [consultancy still seeking its first paying customer](51-transition-atlas.md) is a counterexample to formation as a proxy for sales.

**Decision.** Review vesting and title within existing lawful employment before paying for customer acquisition or equipment. A prior award may indicate an organisation with customer access. In [two Singapore cohorts](../experiments/rights.md), adding item and interface records increased the second cohort's observed repeat share from 37.2% to 49.2% among suppliers absent in the previous fiscal year. Replacing that fiscal window with the 365 days before each index award lifts the share to 53.7%. Abandon the majority claim. The supplier's relationship may never transfer to its worker. Require a documented right, an observed payment and a positive balance after full replacement before treating an operating activity as a productive personal asset. Stop at the last demonstrated stage.
