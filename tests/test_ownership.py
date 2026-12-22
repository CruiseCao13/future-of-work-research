"""Guard the difference between acquiring assets, employing people and earning profits."""

from pathlib import Path

import pandas as pd
import pytest


def get(name):
    return pd.read_csv(Path("tables") / f"ownership_{name}.csv")


def test_owner_denominator():
    h = get("hiring")
    assert h.iloc[2]["count"] == h.iloc[3]["count"] == 109400
    assert h.iloc[2].pct == pytest.approx(1.374303)
    assert h.iloc[3].pct == pytest.approx(68.632371)
    assert h.iloc[2].base == 7960400
    assert get("flows").via_pay_per_100k_population.mean() == pytest.approx(263.23487)


def test_replacement_interpretation():
    costs = get("replacement")
    assert len(costs) == 204
    no_work = costs[~costs.deliveries.astype(bool)]
    assert len(no_work) == 12 and no_work.minimum_price.isna().all()
    assert no_work.cash.eq(-50).all()
    trial = costs.query(
        "attempts == 30 and wage_percentile == 50 and price == 500 and hours_per_delivery == 3"
    )
    first = trial.query("deliveries == 1 and productive_hours == 160").iloc[0]
    assert first.cash == 430 and first.residual == pytest.approx(-236.54375)
    assert (
        trial.query("deliveries == 2").residual.min()
        < 0
        < trial.query("deliveries == 2").residual.max()
    )


def test_financial_boundaries():
    deals = get("deals")
    assert deals.provisional.tolist() == [0, 1]
    cash = get("cash")
    assert pd.isna(cash.return_proxy_pct.iloc[0])
    assert cash.cash_after_purchases.tolist() == [12308, -95793]
    assert cash.operating.gt(0).all()
    assert get("paths").occupation.nunique() == 7


def test_conditional_survival():
    frame = get("survival")
    assert frame.groupby("cohort").sic.nunique().eq(19).all()
    assert frame.loc[frame.sic == "Total", "vs_economy_pp"].eq(0).all()
    assert frame[frame.sic == "620"].vs_economy_pp.gt(0).tolist() == [True, False, True]
    depart = get("departures")
    assert depart.scaled_pct.sub(depart.reported_pct).abs().max() < 0.08
    assert depart.high_usd_per_worker.gt(0).tolist() == [False, True, False, False]
