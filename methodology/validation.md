# Validation ledger

## Phase II verification

The v0.1.0 baseline reproduced before analysis, with 33 tests, four R scripts and a clean working tree. The expanded release passes 59 tests and eight R scripts locally. The review checked all 133 populated source or extract digests at the analytical checkpoint, including three public archive revisions. Earlier and current records can describe the same survey. Eight additional SingStat datasets were independently reacquired. The [frozen manifest](../data/metadata/frozen_inputs.json) covers a different population of files, the 40 public observation inputs.

Separate reconstructions matched 115 overall regret ranks, 67 restricted ranks, the 1,440-case grid, 36 sales scenarios and the deduplicated Workable feature file. Before final additions an isolated offline run regenerated 80 tables and 30 figures identically. Rasterisation can differ across platforms. [Review outcomes](../reports/48-independent-critique.md) include the later tied-link, expanded phrase and employment-type sensitivities. [Methods and tolerances](opportunities.md). No independent academic endorsement is claimed.

## Baseline verification

Last checked 22 December 2026. Numerical replication and analysis review were performed within this project. There has been no external peer review.

## Provenance

Of 143 registered records, 85 identify public employer feeds and two describe the APIs. The other 56 include statistics, research, policy and corporate evidence. These records are not 143 independent estimates. The Q3 report, press release and SingStat vacancy table share an underlying survey. The WDI indicators also share data providers.

The eight government CSVs were freshly downloaded a second time with the automated collector. All eight matched the earlier snapshots byte for byte. Separately, SHA-256 recomputation matched all 111 available source or extract digests to local files, including 85 board responses. Hashes verify identity, not interpretation. Some digests refer to processed extracts as marked in the registry. Raw employer feeds, restricted workbooks and publication copies are outside the public replication set. No digest was invented for an unsaved webpage.

## Arithmetic

- `make validate` checks source and advertisement schemas, source keys, dates and Markdown targets. The standard-library [independent audit](../src/validation/audit.py) reconstructs 14 industry screens, 462 Q2 joins, wage summaries, 93 benchmark errors, graduate coverage and all 756 numeric fields of 84 programme pairs. Six-decimal tables allow absolute rounding error up to 0.000000501 in that audit.
- `make verify-r` runs four independent base R scripts. For the Singapore tables, the tolerance is 0.000001. For the US comparison the maximum score difference was 0.000000491 after rounding. All five preference rank sets and Pareto flags agreed. Price index differences were at most 0.00000468. Six currency conversion discrepancies were below 0.0005, consistent with published precision. R also verifies investment signs, portfolio shares, 38 advert fields and 13 subgroup summaries.
- Separate statistical checks test classification links, overlap and missing pay, and perturb future observations to ensure earlier estimates do not change. No fitted wage coefficients or confidence intervals exist to verify. The [accuracy audit](../tables/hiring_audit.csv) is in-sample.

## Review outcomes

The apparent September vacancy discrepancy of 1,800 was the difference between seasonally adjusted and raw counts. Report 02 labels both. A reviewer identified blank schools and sensitivity to footnotes. Report 17 now includes the institution removal and relaxed-label comparison. The revised AI notice filter reverses the majority claim, so both counts remain public.

For a clean check run `make setup`, `make reproduce`, `make verify-r` then inspect `git diff --stat`. Rasterisation may vary across systems. Look for table, claim and source changes separately. Static narrative reports are reviewed by hand. The reports target regenerates the bibliography, report index, release metrics and claim exports and validates links. It never auto-generates a conclusion from changed data.
