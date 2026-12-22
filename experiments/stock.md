# EXP-044 · Can a replenishment decision beat a simple review?

## Protocol · 22 December 2026

**Question.** Does modelling intermittent industrial requests justify changing orders? A candidate passes only if it beats a four-week mean replenishment rule on total relevant cost without reducing immediate fill, both in the central case and under each stated stress. Also compare against a buffered periodic rule and a simple frequent review. An advantage over an unbuffered rule alone does not justify adopting a more complex forecast.

Freeze the following choices before computing results. Use all six files of [B2B-Parts-Rec v1](https://doi.org/10.5281/zenodo.19492687), in shifted time. Form 312 complete seven-day periods beginning on the first day of the first file year. For each part retain one request per order. In the first 156 weeks require at least eight requests and four active weeks. Freeze membership and ABC by training value, XYZ by training variation. Allow 52 weeks to establish operating state. Score the last 104 in order, with no resets at the midpoint. Keep items that cease trading. Show the fraction of all later requests represented by the training cohort.

Use one hypothetical unit per request. Model regular deliveries in two weeks. Compare four-week periodic policies, frequent review, reorder points with safety stock, min–max, economic order quantities and intermittent forecasts. Keep the review rule fixed for forecast comparisons. Charge simulated order, holding and emergency costs. Stress supplier delays, cheaper emergency cover, more expensive capital, larger batches and possible unrecorded demand. Report fill, misses, interventions, stock, stability and sensitivity. No physical quantities, receipt dates, opening stock, rejected orders, procurement costs or transport premiums are observed. No commercial or Singapore savings claim is possible.

Separately measure repeats after the first *observed* order. This can test how much demand comes from previously seen accounts. It cannot establish the mechanism, cost or timing of acquiring a new customer.
