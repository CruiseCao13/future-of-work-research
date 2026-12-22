import pandas as pd
import pytest
from src.singapore import clean, load, screen, matched
from src.forecasting.baseline import evaluate, predict


@pytest.fixture(scope="module")
def data():
    return clean(load())


def test_sectors(data):
    x = screen(data["annual"], data["quarterly"])
    assert len(x) == 14 and x.persistent.sum() == 3
    assert x.loc[x.sector == "Information & Communications", "net_2023_25"].item() == -11200
    assert x.loc[x.persistent, "positive_ex_peak"].all()
    assert x.loc[x.persistent, "q3_2026"].lt(x.loc[x.persistent, "q3_2025"]).all()


def test_levels(data):
    q = data["quarterly"]
    assert q.Total.loc[["20253Q", "20262Q", "20263Q"]].tolist() == [67800, 69900, 66200]
    assert len(q) == 43
    assert data["rates"].job_vacancy.isna().any()


def test_cohorts(data):
    x = matched(data["graduates"], 2022, 2024)
    assert len(x) == 84 and (x.change_pp < 0).sum() == 79
    assert x.change_pp.median() == pytest.approx(-8.4)
    assert x.real_pct.median() == pytest.approx(-0.020195, abs=1e-6)
    assert not x.degree.str.contains("Cum Laude").any()


def test_quartiles(data):
    w = data["wages"].set_index("occ_desc")
    assert len(w) == 523
    assert w.loc["data scientist", "mthly_gross_wage_50_pctile"] == 10111
    assert w.mthly_gross_wage_50_pctile.median() == 4534


def test_history(data):
    q = data["quarterly"].Total
    base, err = evaluate(q)
    changed = q.copy()
    changed.iloc[-2:] = 0
    revised, _ = evaluate(changed)
    pd.testing.assert_series_equal(base.estimate.iloc[:-3], revised.estimate.iloc[:-3])
    assert err.query("window=='all' and method=='previous'").mae.item() == pytest.approx(
        7322.580645
    )
    with pytest.raises(ValueError):
        predict(q.iloc[:2])


def test_malformed():
    raw = load()
    raw["wages"].iloc[1, 3] = 1
    with pytest.raises(ValueError, match="Reversed"):
        clean(raw)
