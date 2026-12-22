# EXP-045 · What survives the holder's departure?

22 December 2026 · Dataset 2026.12.22-4 · Singapore with selected international comparators

## Recorded before computing follow-up

**Primary question.** Does a majority of supplier labels without a recent observed Singapore open-tender award subsequently win another award within two years? The archive was used in earlier releases. This is a new retrospective event study, not an untouched validation set. A majority is a test of a claim that repeat awards are common, not a business hurdle rate.

For FY2022 and FY2023 separately (years starting April), index the first single-line award per supplier label in that fiscal year. Use only one row awarded to suppliers under the [frozen MOF data rules](../src/opportunity/prepare.py). Exclude labels with multiple buyer names on the index date. Compare those absent in the preceding fiscal year with labels present then. Record any subsequent single-line win at the same buyer, any other buyer, both and neither. Exclude same-day ties. Use fixed 365- and 730-day follow-up. Test sensitivity to using all available prior fiscal years and to dropping the first 30 days of follow-up, when simultaneous procurement decisions could dominate. Keep years separate because labels may recur. No revenue sums, probabilities of a new contract, firm formation rates or causal inference. The archive contains awards, not the number of bids or bidders.

Other components of this study are exploratory. Case sources were selected and read before specifying the comparisons. A legal right, actual payment and the ability to replace selling and delivery labour are distinct questions.
