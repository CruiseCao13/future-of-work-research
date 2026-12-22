"""Check portfolio accounting and conclusions against independently calculated values."""

from csv import DictReader

import numpy as np
import pandas as pd
import pytest

from src.industry.analyse import FAI, JOBS, ROOT, TBE, VA, calculate, concordance


@pytest.fixture(scope="module")
def results():
    return calculate()


def test_adjacent_changes_only_and_zero_ties():
    sample = pd.DataFrame(
        {FAI: [1, 1, 4, 3], TBE: [1, 2, 4, 6], JOBS: [1, 3, 6, 4]}, index=[2019, 2020, 2022, 2023]
    )
    counts = concordance(sample).set_index("indicator")
    assert counts.loc[FAI].to_dict() == {"same": 1, "opposite": 0, "ties": 1}
    assert counts.loc[TBE].to_dict() == {"same": 1, "opposite": 1, "ties": 0}


def test_commitments_and_sensitivity(results):
    signs = results["concordance"]
    assert signs[signs.omitted == "none"].same.tolist() == [3, 6]
    assert (signs.same.gt(signs.opposite) == signs.indicator.eq(TBE)).all()
    data = results["activity"]
    assert data[data.cohort == 2025].change_jobs.sum() == -3033
    assert data[data.cohort == 2025].change_fai_sgd_m.sum() == 708
    assert results["groups"][[FAI, JOBS, VA]].sum().tolist() == [14159, 15704, 17980]
    assert results["tech"].difference_workers.sum() == 5700


def test_ai_requirements_composition(results):
    shares = results["composition"]
    assert shares.total.tolist() == [3480, 9150, 3130, 8280]
    assert shares.outside_ic.tolist() == [2460, 5120, 2110, 4250]
    for _, group in shares.groupby("omit_others"):
        assert group.stress_low.iloc[0] > group.stress_high.iloc[1]
    np.testing.assert_allclose(results["ai"].contribution_pct.sum(), 100)


def test_issuer_recast_matches_printed_percentages(results):
    assert results["segments"].margin_pct.round(1).tolist() == [31.8, 25.9, 32.2, 26.9, 35.5, 29.5]
    assert results["company"].approx_regular_full_time_employees_yoy_pct.iloc[1] == pytest.approx(
        5000 / 365
    )


def test_sources_cover_all_industry_inputs_and_reports():
    folder = ROOT / "data/metadata"
    with (folder / "industry_sources.csv").open() as file:
        sources = {r["id"] for r in DictReader(file)}
    with (folder / "industry_claims.csv").open() as file:
        claims = list(DictReader(file))
    assert {s for r in claims for s in r["source_ids"].split(";")} == sources
    assert {r["report"] for r in claims} == {f"{i:02d}" for i in [*range(7, 17), 22]}
    for snapshot in (ROOT / "data/snapshots").glob("industry_*.csv"):
        with snapshot.open() as file:
            assert all(set(row["source_id"].split(";")) <= sources for row in DictReader(file))
