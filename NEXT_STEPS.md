# Resume the study

## Current instruction · pause after v0.4.0

Do not start a new broad study. Preserve the existing monitoring workflow and validate material revisions. A schedule definition is not evidence of execution. No scheduled run was found at release.

1. Download [one exercise](docs/decision-lab.html), open it offline and log the initial decision before revealing the outcome. Keep any saved copy and [journal](docs/decision-journal.csv) outside the project. Use only public or authorised examples.
2. Review the [decision memo](reports/59-validation-decisions.md) after the exercise or within 30 days. Do not add research hours to compensate for a lack of results. No outreach, applications, purchase or enrolment are part of this workflow.
3. Only reopen a specific test after a new task assessment, opportunity, feedback, demonstrated improvement, change in net pay, documented right or decision-changing source revision. Record date, denominator, effort, evidence, counterfactual and the decision changed. If nothing changed, close the review.

Reproduce with Python 3.13 and base R using `make setup`, `make reproduce` and `make verify-r`. Verify the tag and [73-input manifest](data/metadata/frozen_inputs.json). Earlier plans below are archived and do not authorise more collection.

## Resume from v0.3.0

Read [the release](updates/release-0.3.0.md), [decisions](reports/59-validation-decisions.md), [open problems](RESEARCH_BACKLOG.md) and [corrections](updates/review-0.3.0.md). Verify the published tag, branches, reviews and actual workflow events. Clone the release and run the three commands below. Compare 62 frozen inputs, 76 tests and 12 R scripts. Do not refresh the ledger during replication.

**EXP-042** should predeclare a new employer roster and measure eligible leads per search hour against title-only search. Record unavailable pages, permissions, rule conflicts, repeated targets, SMEs and closing dates separately. Reuse [the dated screen protocol](experiments/access.md) with a fresh labelled file. No outreach, form submissions or paid work. The public aggregate BCA release cannot replace the restricted original model input. Preserve the [input boundaries](experiments/validation.md).

## Archived instructions from earlier releases

## Resume from v0.2.0

Check [the release](updates/release-0.2.0.md), [current experiments](RESEARCH_STATUS.md) and [decision priorities](RESEARCH_BACKLOG.md). Repeat the baseline steps below against the current branch. Confirm a clean pre-run Git tree and the 40-input ledger. The [Phase II method](methodology/opportunities.md) describes optional dated collection. Current Workable data are incomplete. Check access terms and supplier rate limits before a fresh transfer. The three HRP snapshots lack worksites and remain outside ad totals.

The next experiment number is **EXP-033**. Before viewing new results, freeze dated buyer or employer eligibility, an explicit benchmark and a rule for abandoning the test. The first priority is a held-out review of access signals with comparable current employers. Never infer sponsor willingness. No outreach is authorised by the automated workflow.

## Reproduction and vintage controls

1. Read [the checkpoint](research_state.json), [coverage](RESEARCH_STATUS.md) and [open problems](RESEARCH_BACKLOG.md). Check the current branch and the latest release before editing. Create a feature branch for a new vintage.
2. Use Python 3.13. Run `make setup`, `make reproduce` and `make verify-r` with base R installed. Confirm tables and registries are unchanged. See [validation tolerances](methodology/validation.md).
3. Use `make monitor` to compare the current eight open datasets with the released vintage. Review methodology fingerprints and all historical revisions. Move the reviewed packet into a new dated snapshot only after approval and update the pinned catalogue, scripts, tests, reports and changelog together. Preserve the previous version.
4. Before another employer wave, review [collection permissions](methodology/hiring.md), record the roster, and run `.venv/bin/python -m src.hiring.collect` only for authorised boards. Its cache is private. The extractor is pinned to the first date. Parameterise its output paths and replace the dated manual-review registers for the new wave before extraction. Never replay the old decisions against new descriptions.
5. Compare continued, removed, added and relisted IDs. Measure employer attrition and selection before estimating a trend. Keep unit-test data outside the empirical directories.
6. Re-run all checks, inspect the privacy diff, record the exact data revision, open a PR and verify the hosted check. Scheduled PR generation is untested. No background agent is required.
