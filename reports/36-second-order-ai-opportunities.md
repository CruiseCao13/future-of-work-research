# 36 · Who pays for the work left after automation?

22 December 2026 · Singapore public procurement, FY2021–25 · EXP-026

## The distinction that matters

A vendor may automate document extraction yet still need somebody to decide which line item is wrong, who should fix it and whether a release is safe. The most testable entry point is to help an existing supplier with that decision. A new standalone AI verification business has much weaker direct evidence.

We grouped [MOF open tender decisions](https://data.gov.sg/datasets/d_acde1106003906a75c3fa052592f2fcb/view) by tender number. There are 18,464 supplier or status rows, 12,052 unique decisions and 639 without an award. Each tender has one description, buyer, status and date. The other 11,413 carry award statuses. Each overlapping phrase screen counts a decision once. Calendar coverage runs from April 2021 through March 2026.

| Title screen | Awarded | No award | Agency labels with awards | Awards after dropping largest buyer | Years remaining |
|---|---:|---:|---:|---:|---:|
| Preventive, corrective or predictive maintenance | 56 | 4 | 15 | 48 | 5 |
| Robotics | 35 | 2 | 16 | 29 | 5 |
| Monitoring systems | 33 | 4 | 13 | 24 | 5 |
| Inventory, asset, fleet or warehouse management | 26 | 1 | 18 | 22 | 4 |
| Data platforms and related terms | 19 | 3 | 17 | 17 | 5 |
| Calibration | 19 | 0 | 7 | 11 | 4 |
| Selected energy terms | 15 | 0 | 5 | 5 | 4 |
| Model checks, narrow phrase rule | 0 | 0 | 0 | 0 | 0 |
| Data checks, narrow phrase rule | 0 | 0 | 0 | 0 | 0 |

Four screens have tied leaders, including data platforms and equipment upkeep. The [award table](../tables/opportunity_awards.csv) gives the number at the maximum and names the first in alphabetical order. Dropping any one tied leader yields the same remaining award count and year coverage in this vintage. This test does not remove all leading buyers together.

![Evidence of repeated work](../figures/opportunity_awards.png)

## Buyer evidence and its limits

- **Operations after deployment.** EMA000ETT24000019 combines data-centre maintenance with monitoring changes. HSA000ETT25000001 covers pipette upkeep and calibration. An engineer could investigate missed service dates or inconsistent records inside a supplier. Neither buyer separately priced that task.
- **Software integration.** AGC000ETT22000003 records S$1.535 million for a supported AI classification project. IRA000ETT23000004 concerns invoice data collection. The separate [domestic input study](../tables/markets_customers.csv) identifies wholesale trade as a large external purchaser of programming and related services. These observations justify testing exception handling with integrators. They cannot price a small trial.
- **False positives.** Of 37 awards with AI terminology, DST000ETT24000014 is event management. Energy wording includes equipment testing. Some inventory jobs include physical delivery. Zero exact screening hits can reflect procurement language, bundling or internal provision.

[Upwork and OpenAI](https://cdn.openai.com/pdf/openai-upwork-full-report.pdf) find about 41% more recorded hours on hired AI-related hourly contracts during the first 90 days among positive-hour contracts, controlling for month and subcategory. The adjusted posted hourly price difference is small. Buyers may buy a larger scope without raising the unit price. Platform selection, the exclusion of unsuccessful proposals and the authors' commercial interests limit generalisation.

## Counterexample from a wider search

A reviewer found that word order hides a real buyer. Looking for a model and a validation, evaluation, test, assessment, check or audit term within 80 characters in either order yields three awards. CPF000ETT22000018 procured validation of a MediShield Life model for S$137,600. BCA000ETT24000010 purchased BIM modelling for an automated checker for S$426,000. NHB000ETT25000015 concerns equipment on a lease model, a false positive. CPF000ETT20300017 separately concerns fact checking **using** AI. None establishes recurring stand-alone demand to evaluate generative models. The expanded search was constructed after inspection and is not a prevalence estimate.

## What to test

The [19-service register](../data/metadata/opportunity_services.csv) identifies the counterparty, current alternative, loss unit, minimum input, possible use of AI and reason imitation could erase margins. Every downstream service starts with unknown acquisition cost and unknown demand at its proposed price. Measure avoidable cost as verified errors times avoidable loss plus hours released times the buyer's actual alternative cost, net of checking and integration. Use zero value for unverified savings. Never value a prevented outage by assuming it would have occurred.

The strongest next test is to compare a cheap rule, a person and an assisted reviewer on identical authorised cases. Keep labels hidden until scoring. Stop if accuracy or total effort deteriorates. Existing service demand predates generative AI. There is no identified AI-induced increment.

[Counts and exclusions](../tables/opportunity_awards.csv) · [Literal rules](../src/opportunity/prepare.py) · [Tender features](../data/snapshots/opportunity_tenders.csv) · [Prototype results](45-opportunity-discovery-and-commercial-validation.md)
