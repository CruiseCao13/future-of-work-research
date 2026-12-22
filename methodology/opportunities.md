# Phase II sources and reproducibility

22 December 2026 · Analysis release 0.2.0 · Dataset 2026.12.22-2

## Offline path

After setup, run `make reproduce` and `make verify-r`. Analysis uses frozen derived inputs and metadata. [The input ledger](../data/metadata/frozen_inputs.json) records every public snapshot and processed feature file. Validation rejects additions, deletions and revisions. Never refresh the manifest as part of automated analysis. Only after explicitly reviewing a new dated release, use `.venv/bin/python -m src.validation.frozen --record-reviewed` in its own branch. The material in the [evidence register](../references/claims.csv) points to source IDs, including providers whose original documents cannot be bundled.

## Procurement and buildings

`make collect-opportunity` obtains the open Singapore MOF and three BCA files with dated directories, 7-second request spacing, transient-error retries, partial-file staging, cached checksums and source isolation. Delivered through [data.gov.sg](https://data.gov.sg/collections/22/view) under the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence), accessed 22 December 2026. The main offline run never downloads external files.

To reproduce features with the **same** local raw vintage, run `.venv/bin/python -m src.opportunity.prepare` and `.venv/bin/python -c 'from src.opportunity.buildings import prepare; prepare()'` on a disposable checkout and compare with the ledger. These extractors target the dated original. A later retrieval needs separate paths, checks against [the input hashes](../data/metadata/opportunity_sources.csv) and review for schema changes. A revised source cannot stand in for the original.

Procurement observations are tender decisions. Lowercase title strings use ASCII letters and digits with normalised spacing. To omit full descriptions, publish a digest of the normalised string and short token digests, plus theme indicators from [the rules](../src/opportunity/prepare.py). Supplier labels use upper case and trimmed ends. Digests are equality keys, not a privacy guarantee. No attempt is made to identify individuals. Name changes and spelling can split a supplier. The bundle flag is a broad scope cue for installation, equipment, construction, supply, licensing or commissioning. Only single-row supplier awards retain amounts. Count item and interface statuses without estimating totals. Use decisions with no supplier to study selection. They do not necessarily represent business failure.

For building screens, exclude locations and names, preserve within-file row pairing and use each vintage's own building grouping. Missing energy values remain unknown. The 2019 workbook has a generic commercial class. Separate cohorts cannot be combined into a longer panel. No survey weights or causal inference apply.

## Joining evidence without combining incompatible units

1. [Hiring expansion](../experiments/expansion.md) has different source clocks from the 2026 baseline. Keep public HRP aggregates out of individual ad counts. Exact ID and URL tests do not rule out separate agencies posting the same vacancy.
2. [Industry comparisons](../experiments/markets.md) measure economic activities and products. Employer ads and official wage labels are separate evidence. The 35 activities can share broad parents.
3. [History and mobility](../experiments/mobility.md) use published results and comparable subgroups where available. Fees vary by intake and eligibility. The [economic cases](../data/metadata/opportunity_paths.csv) are transparent stress assumptions using two of those fee schedules.
4. [Opportunity experiments](../experiments/opportunity.md) keep scenario rows in output tables. They never enter empirical counts. Tie choices, title false positives and price sensitivity are tested separately. The [review register](../reports/48-independent-critique.md) distinguishes findings from unresolved objections.

Outputs use four decimal places for the cost grid, two for monetary summaries, six for ranking scores and eight for archive similarities. The R checks permit less than 0.000001 point of regret rounding error and 0.0000000051 in link similarity. Categorical counts must agree exactly. Numerical replication within this project is not external peer review.
