# Resume the study

1. Read [the checkpoint](research_state.json), [coverage](RESEARCH_STATUS.md) and [open problems](RESEARCH_BACKLOG.md). Check the current branch and the latest release before editing. Create a feature branch for a new vintage.
2. Use Python 3.13. Run `make setup`, `make reproduce` and `make verify-r` with base R installed. Confirm tables and registries are unchanged. See [validation tolerances](methodology/validation.md).
3. Use `make monitor` to compare the current eight open datasets with the released vintage. Review methodology fingerprints and all historical revisions. Move the reviewed packet into a new dated snapshot only after approval and update the pinned catalogue, scripts, tests, reports and changelog together. Preserve the previous version.
4. Before another employer wave, review [collection permissions](methodology/hiring.md), record the roster, and run `.venv/bin/python -m src.hiring.collect` only for authorised boards. Its cache is private. The extractor is pinned to the first date. Parameterise its output paths and replace the dated manual-review registers for the new wave before extraction. Never replay the old decisions against new descriptions.
5. Compare continued, removed, added and relisted IDs. Measure employer attrition and selection before estimating a trend. Keep unit-test data outside the empirical directories.
6. Re-run all checks, inspect the privacy diff, record the exact data revision, open a PR and verify the hosted check. Scheduled PR generation is untested. No background agent is required.
