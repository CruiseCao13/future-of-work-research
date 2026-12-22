# 58 · A costly exception is only the first link

22 December 2026 · EXP-040 · Singapore procurement, capacity and service economics

## Where is a valuable problem already documented?

[Auditor-General, FY2024/25, Part II paragraphs 39–42](https://www.ago.gov.sg/files/ARs/ar_fy2024_25.pdf) documents a chemical supply contract. Six purchase orders worth S$2.93m in total were raised when stocks were 26–56% below the reorder trigger. Four required air instead of sea freight at an additional **S$302,600**. The same six orders lacked specified information on certificates of analysis. Treat this as one control failure episode. The orders do not constitute six independent market observations.

| Question | Evidence or boundary |
|---|---|
| How large was the problem? | S$75,650 additional freight per affected order on average. Dividing by the value of all six orders gives about 10.3%. Neither figure is a recurring loss rate. |
| What should a planner test first? | Reconstruct on-hand plus confirmed arrivals minus reservations against lead-time demand. Check order approvals, expiry, storage limits and deliberate overrides before changing a rule. |
| Could a supplier charge for this? | An existing team can add a report to its ERP. An outside tool has to improve on that baseline and pass integration and access checks. The fraction recoverable and the amount available to a vendor are both unknown. |
| What could invalidate the idea? | The team already remedied the issue, ordered late for a defensible reason, lacked authority to act on an alert or had no separable software budget. |

Another case in paragraphs 27–36 concerns a waste facility's payment model. NEA estimated S$530,000 of overpayment from December 2021 through January 2025 because actual land and connection costs were not substituted. It requested independent audit of the updated models. That supports a need for controlled revisions and sign-off. A junior analyst could prepare a change log under supervision. The evidence does not confer authority to certify the model or a right to the recovery.

The [buyer database](../tables/viability_problems.csv) lists 14 problems, likely budget holders, current solutions, direct or adjacent decisions, substitutes and stop rules. Thirteen illustrative procurement IDs resolve to awards. This is a deliberately selected set. Frequency and loss remain unknown unless stated. The MOF amount, where present, may be a unit price or whole contract. It never stands for the cost of an error. Tender selection, incidence and purchase decisions have different denominators.

## How many links separate a plausible trend from a sale?

~~~mermaid
flowchart LR
    A[Enterprise adoption] --> B[Local compute load] --> C[Facility] --> D[Grid] --> E[Equipment] --> F[Local service] -.-> G[Independent revenue]
    H[Inventory risk] --> I[Freight cost] -.-> J[Order intervention] -.-> K[External budget] -.-> L[Transferable contract]
    M[Generated output] -.-> N[Costly errors] -.-> O[External testing] -.-> P[Repeat margin]
~~~

Arrows are hypotheses. Dashed edges emphasise purchase or intervention questions. The [edge ledger](../data/metadata/viability_edges.csv) records each dependency, its evidence class, exposure and fastest disconfirming observation. Depth counts necessary transitions under these particular descriptions. It is sensitive to how the path is divided. No probabilities are multiplied.

**Compute, six links.** The [IMDA enterprise guide](https://www.imda.gov.sg/-/media/imda/files/infocomm-media-landscape/emerging-technologies-and-research/green-computing/imda-practical-green-software-guide-for-enterprises.pdf) describes at least 200 MW to be made available. It also advocates efficient hardware, software and workload placement. Capacity offered differs from energised load. [EMA](13-energy-and-electrification.md) places grid expansion on a multi-year timetable with competing sources of demand. [Realised global operator investment](35-data-centres.md) cannot be attributed to local AI orders. Award EMA000ETT24000019 combines 36 months of equipment maintenance with a monitoring upgrade. A warranty or an established service team can capture the entire work package. No evidence bridges this particular grid investment to an independent specialist.

**Procurement, four links.** The audit establishes a loss. Award CCY000ETT25000004 buys inventory, storage and delivery together from a different buyer. An existing provider may control all access. A contract can embody transferable relationships, as [acquisition disclosures](52-value-capture.md) show, but an employee's relationships cannot be assumed portable.

**Assurance, three links.** The [IMDA pilot](https://www.imda.gov.sg/-/media/imda/files/news-and-events/media-room/media-releases/2025/02/singapore-ai-safety-initiatives-global-ai-summit-france/annex-a-global-ai-assurance-pilot.pdf) explicitly matches deployers with testers and explores external value. This weakens any inference that a zero from the [narrow tender screen](36-second-order-ai-opportunities.md) proves no activity. It still establishes neither independent pricing nor repeat margins. Free testing tools and vendor controls could absorb the work.

## Stage commitments and price failure

Start with an open-data review capped at ten hours. At a chosen S$20 shadow rate this risks S$200 of time and no added cash. An immediate S$1,500 course and 240 hours would put S$6,300 at risk on those assumptions. If the initial review fails and prevents that purchase, the difference in committed resources is S$6,100. If it passes and both are purchased, the review adds S$200 plus delay. There is no estimated probability of either outcome. Preserve the reusable testing method, subject to rights. Reject spending on tools or inventory before confirming the gate. Where external work is restricted, only authorised internal testing and non-commercial public practice are in scope.

## Interview and validation protocol for future authorised work

No contacts, offers or solicitation occurred. After separate authorisation and consent, ask for the last exception, who spotted it, the actual alternative, time to action and unredacted data restrictions. Ask what the incumbent solution already handles, who can approve a change, what would count as a repeat order and who controls derived work. Record refusals and negative cases. Request aggregate timing and error categories only. Never request client lists or confidential documents. Compare equal workloads on a locked set, including difficult cases and rejected recommendations. Record minutes, false releases, missed critical conditions, investigator disagreements and switching costs. A compliment does not pass the budget test.

[Source decisions](https://data.gov.sg/datasets/d_acde1106003906a75c3fa052592f2fcb/view) · [Evidence by chain](../tables/viability_chains.csv) · [Owner residuals](57-ownership-tests.md)
