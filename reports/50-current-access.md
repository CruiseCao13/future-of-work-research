# 50 · Which Singapore openings survive an entry screen?

22 December 2026 · EXP-042 · Singapore · [Method and scope](../experiments/gates.md) · [Role-level evidence](../tables/gates_cases.csv) · [Sensitivity table](../tables/gates_samples.csv)

**Keep the inventory exercise as a test of analytical work. Withdraw any preference for inventory as a career on these data.** The strongest immediate alternatives to examine are an airport performance brief and a transport system requirements exercise. Both have examples where a general engineering degree fits and industry tenure is preferred. Both still require judgement and communication. These are observable entry conditions, with no applicant outcome or established pay improvement.

## Why the earlier screen gave zero

The [original function](../src/access/analyse.py) initialises every case to unresolved and can only change it to an experience gap or an explicit conflict. Its two positive states were unreachable. This reflected the rule requiring known work rights, but the code could never discover even a technical match. Interpreting zero as a measured absence of accessible jobs would be circular.

On the same 105 ads, the 45 unresolved cases split into **one formal screen pass, three narrow tool gaps, 40 unresolved and one additional experience gap**. The latter requires equipment assembly and server installation experience despite a merely preferred year range. The original 59 experience gaps and one graduation conflict remain. See the [revised readings](../data/processed/gates_audit.csv) alongside the unchanged [prior decisions](../tables/access_cases.csv).

## What survives a broader employer check?

Of 76 additional employer readings, one internship was excluded. Combine 75 additional ads with the same day's 105. Remove 19 adjacent comparisons to obtain 161 focused ads across 37 grouped employer labels. Two pairs share application links, leaving 159 application targets under that test. Only cluster A requires an analytical, planning or diagnostic duty. The other four include operational and implementation roles without analytical duties. These counts cannot establish the number of distinct posts or the probability of hiring.

| Focus | Ads | Employer groups | Formal pass | Experience gap | Tool exercise | Explicit conflict | Other unresolved |
|---|---:|---:|---:|---:|---:|---:|---:|
| A · Infrastructure and transport analysis or planning | 33 | 5 | 2 | 17 | 1 | 0 | 13 |
| B · Supply, procurement and inventory | 32 | 11 | 0 | 16 | 4 | 0 | 12 |
| C · Industrial engineering and reliability | 31 | 9 | 0 | 16 | 1 | 0 | 14 |
| D · Enterprise implementation and technical support | 33 | 17 | 1 | 27 | 1 | 0 | 4 |
| E · Energy, markets and controls | 32 | 12 | 1 | 22 | 0 | 1 | 8 |
| Total | 161 | 37 | 4 | 98 | 7 | 1 | 51 |

**Formal pass means the stated education and tenure filters appear compatible.** All four still lack observed evidence of one or more abilities. With that stricter requirement, 55 cases have insufficient information, seven have a testable tool gap and zero are technically verified. The result measures the limits of the available evidence. Assessments, work rights and actual applications are unobserved.

- [SMRT system integration and support](https://careers.smrt.com.sg/job/Singapore-Executive%2C-System-Integration-%26-Support/1210298801) accepts engineering, with three to four years preferred. Can a candidate translate an operations problem into a functional specification, budget and supplier acceptance test?
- [SIA airport operations](https://careers.singaporeair.com/sia/job/Executive-Snr-Executive-Asst-Manager-Airport-Operations-%28Development%2C-Procedures-%26-Performance%29/61339344) accepts any bachelor. Airport experience is preferred. Test a written response to a turnaround delay, including a passenger service trade-off.
- [SIA cargo revenue planning](https://careers.singaporeair.com/sia/job/Cargo-Revenue-Planning-Analyst/61932444/) accepts any bachelor. Explain a capacity and yield decision. The [second reader](../tables/gates_review.csv) rejected a pass without demonstrated commercial judgement. Five of six selected review roles came from the SIA group. Five grades and all six invitation judgements agreed. No external human assessment was obtained.
- [DV Trading](https://job-boards.greenhouse.io/dvtrading/jobs/4686253005) explicitly waives prior trading work. Engineering is listed and Python is preferred. Numerical ability, interest in markets and English communication are required. No specific graduation window appears in these requirements. A question about sponsorship provides no commitment. This is adjacent trading, not physical commodity operations. Removing four adjacent trading and data roles leaves **28 E cases, no formal passes**.

## Did reading beyond the title work?

Thirteen focused postings invited newcomers or waived specified experience. Twelve fell outside the junior title rule. **Eleven of those twelve remain unresolved and one is a tool exercise.** The exercise is the earlier PSA inventory role. None of the twelve passes the formal screen. Reading the text still matters. The three formal passes outside the title rule came from distinguishing preferred from mandatory experience without an explicit newcomer invitation. Human search time and eligible leads per hour are unobserved.

PSA supplied 46 of 105 earlier ads, 37 of 161 focused ads and 14 of 32 supply ads. Removing PSA retains all four formal passes and reduces tool exercises from seven to four. But 31 of the 75 additional ads came from SMRT. Only 84 focused cases have displayed dates in the last 90 days. **Remove the Singapore Airlines group from these 84 and the remaining 65 have zero formal passes and zero hidden invitations.** This joint sensitivity also drops undated roles. It diagnoses dependence on one group and on date coverage. It cannot show that undated roles were closed.

## What resource combinations are actually requested?

[SMRT procurement digitalisation](https://careers.smrt.com.sg/job/Singapore-Executive-%2C-Procurement-Projects-%26-Digitalization/1371016766/) explicitly values public transport exposure alongside procurement systems knowledge, analytics and communication. It welcomes fresh graduates while requesting one to three relevant years. A worker already employed cannot assume the exception. The [train material planner](https://careers.smrt.com.sg/job/Singapore-Material-Planner-%28Train%29-Executive/1364622166) also calls for management systems and inventory performance metrics. Prior attendance at a workplace does not demonstrate either skill.

[Airline purchasing](https://careers.singaporeair.com/sia/job/Engineering-Material-Management-Associate-%28Purchasing%29/60534744/) asks for SAP transactions, pivot analysis and shift availability. [Aircraft inventory analytics](https://careers.singaporeair.com/siaec/job/Assistant-Manager-Senior-Executive%2C-Supply-Chain-%28Inventory-Analytics-%26-Optimisation%29/62166744/) requires three years. A portfolio can test an analytical skill. It does not create this tenure. A different test is [first-line technical support](https://groupcareers.singtel.com/job/IT-Service-Desk-Engineer-Sing/945428710/), where Office literacy appears in the profile but a year in technology administration is preferred. No wage premium, commercial advantage or customer demand is identified.

## Pay and permission

Only four focused ads provided numeric pay cues. None of the four formal passes or seven tool exercises disclosed one. [Wise](https://wise.jobs/job/kyc-operations-analyst-platform-in-singapore-jid-4535) lists SGD 4,950 monthly, asks for two to three operations years and KYC knowledge, and treats finance education as desirable. The fixed component is unverified. Two gross ceilings and a cash range without an established period account for the other three observations.

Work authorisation remains unresolved for the reference profile. Four roles would conflict with a need for a new work pass. One explicitly excludes EP sponsorship. Preference for existing rights elsewhere is not a prohibition. The [MOM EP](https://www.mom.gov.sg/passes-and-permits/employment-pass/eligibility) and [S Pass](https://www.mom.gov.sg/passes-and-permits/s-pass/eligibility) age and sector thresholds in the archived section were rechecked. Even the youngest EP threshold exceeds the Wise cue. This arithmetic cannot establish S Pass availability. [MOM](https://www.mom.gov.sg/passes-and-permits/s-pass/key-facts) requires an employer or agent application and imposes quota and levy requirements. No claim of eligibility follows from silence.

**Decision rule.** Spend effort only on a transferable sample that tests a stated gap. Preserve existing income. Drop a lead when a binding requirement cannot be satisfied. Reopen sector comparisons only with comparable employers, observed skill assessments, work rights and documented after-cost offers.

---

## Archived EXP-033 reading

22 December 2026 · EXP-033 · Employer listings on the observation date only

## What changes a decision?

Start by checking **inventory planning and power plant maintenance** for explicit training routes. Treat customer-facing implementation work as a possible later move. Of 16 technology cases, 12 specified at least two years and one additional case described an established partner-facing track record. The two business analyst postings at Temus specified three and five years. Those thresholds make an unqualified recommendation to move directly into analytics unsafe.

The [105 inspected advertisements](../tables/access_cases.csv) came from 31 employer labels. Forty-six exact IDs and description fingerprints repeat the same day's initial board data. Do not add 105 to the historical archive. These were published listings observed through public APIs or visible employer job pages with application links. No one applied, checked a form, confirmed headcount or obtained a hiring decision. The study cannot say that any particular listing remains open after the cutoff.

## Which gates bind?

Assume a worker already holding a general engineering degree, a year in physical operations, no further enrolment and no demonstrated specialist tenure. The worker's citizenship, qualifications in a particular engineering branch, shift availability and rights to change employers are unresolved. The [protocol](../experiments/access.md) and [summary table](../tables/access_paths.csv) distinguish missing facts from compliance with a requirement.

| Work sought | Cases | Employers | Stated floor of 2+ years | Unresolved | Substantial experience gap | Explicit conflict if a new work pass is needed |
|---|---:|---:|---:|---:|---:|---:|
| Industrial equipment and facilities | 17 | 6 | 8 | 8 | 9 | 0 |
| Implementation, support and technical presales | 16 | 11 | 12 | 3 | 13 | 1 |
| Supply chain and commercial operations | 26 | 8 | 12 | 13 | 13 | 0 |
| Electrical systems and generation | 12 | 2 | 6 | 6 | 6 | 3 |
| Financial risk and controls | 15 | 6 | 13 | 1 | 14 | 0 |
| Infrastructure operations and deployment | 15 | 4 | 3 | 12 | 3 | 0 |
| Commodity data and tanker research, adjacent | 2 | 2 | 1 | 0 | 1 | 1 |
| Trading support and execution, adjacent | 2 | 2 | 0 | 2 | 0 | 0 |

The final column is a separate test. Across the sample, 45 cases had unresolved gates (class 2), 59 had substantial experience barriers (4) and one required graduation in a window incompatible with the reference case (5). No case verified every gate (1) or showed that only short training stood in the way (3). Requiring new permission changes the counts to 42, 58 and five, respectively. A vacancy with no explicit conflict may still be unavailable. Counting only quantitative floors identifies 55 barriers, four fewer than the reviewed experience screen.

A separate [commodity operations check](../tables/access_crosscheck.csv) after the main screen found [an advertised Singapore route](https://jobs.exxonmobil.com/ExxonMobil/job/Singapore-Trading-Operator-98633/1453288500/). An engineering degree is acceptable. The one-to-five-year criterion concerns relevant operating experience. A year in an unrelated setting cannot establish that condition. Check supply and transport exposure and SAP capability first. This single case stays outside all table totals. The two adjacent groups provide no estimate of demand for physical trading operators. The search fell short of 15 direct cases each in commodities and energy.

## Evidence that changes the route

- [PSA inventory planning](https://careers.pageuppeople.com/710/cw/en/job/493405/inventory-planner) welcomes graduates and asks for analysis and visualisation using Excel and Power BI or similar tools. ERP familiarity is helpful. [Purchasing assistance](https://careers.pageuppeople.com/710/cw/en/job/493785/procurement-assistant-assistant-procurement-executive) instead asks for one year in a related function. Both stated a 31 December 2026 deadline. Test inventory reconciliation before paying for procurement certification.
- [PacificLight controls maintenance](https://pacificlight.com.sg/our-team/job-details/14827) describes a funded year of workplace training, with possible direct placement for experienced applicants. Both this role and [electrical maintenance](https://pacificlight.com.sg/our-team/job-details/14828) welcome relevant newcomers but require citizens or permanent residents. Training sponsorship says nothing about immigration sponsorship. [Mechanical maintenance](https://pacificlight.com.sg/our-team/job-details/14538) pairs a no-experience invitation with practical repair requirements. Ask what supervised evidence suffices before treating this as attainable.
- [DRW trade support](https://job-boards.greenhouse.io/drweng/jobs/8168988) explicitly credits projects or internships toward its technical experience screen. A Linux troubleshooting example with an automation script is worth testing. This is a trading technology route. It cannot establish physical cargo experience.
- The [Senoko market role](https://www.senokoenergy.com/join-senoko/career-opportunities/trader---trading-n-portfolio-management) had an analyst title but specified a full-time internship and graduate student status. It was excluded. Enrolment could open this gate while the hours conflict with keeping another job.

## Search quality and adverse checks

Nine role-specific invitations appeared across PacificLight, PSA, Lalamove and DV Trading. Only the [trading assistant](https://job-boards.greenhouse.io/dvtrading/jobs/4686253005) had a junior title. Its explicit waiver concerns trading experience. Three power roles required citizens or permanent residents. Among the 101 core cases, eight invited beginners, all outside the junior-title screen. Generic [Twilio encouragement](https://job-boards.greenhouse.io/twilio/jobs/8114393) would add one under a broader definition. A title search would miss meaningful leads, yet the result depends on source choice. Removing PSA leaves one unresolved infrastructure case out of three and one unresolved equipment case out of five. PSA alone supplied 46 listings and 29 unresolved cases. There is no basis for ranking the sectors by ease of hiring.

Only 46 records disclosed publication within the last 90 days. Excluding explicit contract and part-time flags leaves 11 unresolved cases among recent listings. None of the nine invitations had a documented publication in that interval. An undated live page and a newly posted vacancy answer different questions. Restricting observations to published closing dates leaves the 46 PSA cases alone.

The [field operations invitation](https://pacificlight.com.sg/our-team/job-details/12039) is conditional on technical preparation. Two pairs of PacificLight pages share application targets (14739/14740 and 14538/12039). Combining those pairs leaves 103 units and eight invitations. These are different specifications, so do not infer a single eligibility rule for each merged pair. No forms were opened.

A requirement for prior SCADA platform work or inbound and outbound freight experience counts as a specialist gap. A tighter reading of three other tool requirements raises the experience count to 62. This is a sensitivity test, not a claim that the employer excludes practice projects.

## Pay and work rights

Two PSA equipment postings with similar duties and differing shift terms advertised an upper starting gross amount of S$3,700 per month. One Carta posting reported a cash range with possible commission and no verified period. No comparison of fixed pay is defensible. Eleven PSA advertisements restricted a bonus by status. That condition alone was never coded as a hiring exclusion.

In the [original board sample](../tables/access_disclosure.csv), just 11 of 85 labels supplied the 22 numerical SGD disclosures. Logistics supplied two of 16, trading and investment zero of 143 and public technology zero of 105. Pay disclosure varies with employer and sector. Whether missing pay is systematically higher or lower within a role remains unidentified.

For new applications at age 23 or below, the [Employment Pass](https://www.mom.gov.sg/passes-and-permits/employment-pass/eligibility) fixed monthly minimum is S$5,600 outside financial services and S$6,200 in that sector. The corresponding [S Pass](https://www.mom.gov.sg/passes-and-permits/s-pass/eligibility) floors are S$3,300 and S$3,800. New applications from 1 January 2027 face S$6,000 and S$6,600 for EP and S$3,600 and S$4,000 for S Pass. Higher age thresholds and other rules apply, including COMPASS for non-exempt EP applicants. Neither a gross ceiling nor a job title establishes eligibility or employer willingness.

**Decision.** Test specific tasks with observable gates. Withhold claims of entry, income gain or ownership until actual offers, task access and rights to reuse work are documented. Selection was purposive and concentrated, with no verified SME sampling frame, applicant outcomes or random holdout.

[Evidence register](../data/metadata/access_claims.csv) · [Source visits](../data/metadata/access_visits.csv) · [Screen inputs](../data/processed/access_ads.csv)
