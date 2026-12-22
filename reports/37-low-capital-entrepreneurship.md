# 37 · When can a small supplier keep the proceeds?

22 December 2026 · Singapore and a US survival comparison · EXP-027

## Start with a purchasing constraint

A large award can require a balance sheet, equipment or an established delivery team. Of 9,294 GeBIZ decisions recorded as awarded to suppliers with one row, 7,296 carry a supplier label observed more than once in this subset. That uses the whole archive, so it cannot identify prior experience at the date of award. The median recorded amount is S$474,877.50. Excluding 369 entries below S$1,000 raises it to S$518,976. Small figures may represent rates or incomplete contract values. Item and interface awards were excluded from this value comparison.

The [MOF procurement process](https://www.mof.gov.sg/policies/government-procurement/procurement-processes/) distinguishes small purchases up to S$6,000 and a separate quotation route. The archive is a poor sampling frame for the smallest assignments. An equipment integrator or operations team that already has the customer is a plausible first buyer. Its own staff and bundled vendor software compete directly with any proposed service. None of these records establishes a margin for a subcontractor.

## What unsuccessful entry costs

[Singapore MTI, Exhibits 3A–3B](https://www.mti.gov.sg/-/media/MTI/Legislation/Public-Consultations/2018/Employment-Dynamics-of-Firms-in-Singapore-Young-Firms-vs-Older-Firms/ba1_2q18.pdf?la=en) tracks the 2011 cohort to 2016. Among young micro firms, about 9.4% grew into larger employment categories and 42.9% stayed micro. The residual of about 47.7% includes closures **and firms with no measured employment**. For old micro firms the corresponding residual was about 27.2%. Sizes and ages are selected. Neither percentage gives an individual failure probability. A [second cohort](../data/snapshots/mobility_survival.csv) in the US also shows substantial attrition, with 30.9% of professional, scientific and technical establishments surviving ten years.

## Illustrative unit economics

Consider an authorised operator who has an existing laptop, no paid advertising and no proprietary customer data. Count S$50 fixed cash expense, half an hour per approach, S$20 variable cash per delivery and S$20 per hour of effort. All are stress assumptions. The table assumes a S$500 trial and eight delivery hours per sale.

| Attempts | Wins | Acquisition cost per win including sales time | Cash left | Economic surplus |
|---:|---:|---:|---:|---:|
| 10 | 0 | Undefined | −50 | −150 |
| 10 | 1 | 150 | 430 | 170 |
| 30 | 1 | 350 | 430 | −30 |
| 30 | 3 | 117 | 1,390 | 610 |

At 30 approaches and one sale, break-even price is S$530. Cutting delivery to three hours reduces this to S$430. A competitor pushing price down to S$250 erases the improvement. Development, insurance, liability, taxes and late payment can make the real result worse. A 20-hour prototype adds S$400 to recover across future sales. Cash constraints can bind first.

## Ownership ladder and legal boundary

Retain an employment income while learning where errors recur. With permission, build generic test methods using open data. A service can become a repeatable product if a second buyer can onboard without bespoke rebuilding and a first buyer renews. Establish ownership of code, customer permissions and responsibility for errors before a commercial trial. Stop if the contract assigns away reusable methods or requires unsupported certification.

[Singapore MOM guidance](https://www.mom.gov.sg/faq/work-pass-general/can-a-work-pass-holder-work-in-multiple-jobs) limits work pass holders to the designated employer and prohibits additional income activities in Singapore. Where that restriction applies, exclude freelancing and outside sales. Use public educational work and employer-authorised internal tasks only. An employer's permission alone cannot override a legal restriction.

[36 illustrative sales cases](../tables/opportunity_funnel.csv) · [Award denominators](../tables/opportunity_awards.csv) · [Calculation](../src/opportunity/economics.py)
