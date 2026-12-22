"""EXP-044. Small constructed cases stay in tests and never reach a released file."""

import numpy as np
import pandas as pd
import pytest

from src.stock.analyse import CASES, END, POLICIES, SCORE, Case, play, predictions
from src.stock.collect import accounts, panel


def test_freeze_roster_and_price_before_followup():
    a = pd.DataFrame(
        dict(
            ORDER_ID=range(18),
            ITEM_ID=["old"] * 8 + ["new"] * 9 + ["old"],
            week=list(range(8)) + list(range(209, 219)),
            price=[5.0] * 8 + [50.0] * 10,
        )
    )
    roster = panel(a)
    assert len(roster) == 1
    assert roster.loc[0, "median_positive"] == 5.0
    assert roster.loc[0, "w219"] == 1


def test_same_day_repeat_exclusion_and_right_censoring():
    d = pd.DataFrame({"CUSTOMER_ID": ["a", "a", "b", "b", "c"], "day": [1, 1, 5, 369, 500]})
    result = accounts(d, 520)
    assert result.followed.sum() == 2
    assert result.repeat_4w.sum() == 0
    assert result.repeat_52w.sum() == 1


def test_no_order_sees_current_or_later_demand():
    first = (np.arange(END * 3).reshape(END, -1) % 9 == 0).astype(int)
    later = first.copy()
    later[SCORE:] += 3
    a, b = predictions(first), predictions(later)
    for name in a:
        np.testing.assert_allclose(a[name][: SCORE + 1], b[name][: SCORE + 1])
    for rule in POLICIES:
        initial = [
            play(d, np.ones(3), pred, rule, CASES[0])[0].iloc[0]
            for d, pred in [(first, a), (later, b)]
        ]
        for key in ("orders", "units", "pipeline"):
            assert initial[0][key] == initial[1][key]


def test_exact_lag_and_overlapping_open_orders():
    d = np.ones((END, 1), dtype=int)
    pred = predictions(d)
    regular, _ = play(d, np.ones(1), pred, "weekly", CASES[0])
    assert (regular.units == 1).all() and (regular.shortage == 0).all()
    assert (regular.pipeline == 2).all() and (regular.stock == 0).all()
    delayed, _ = play(d, np.ones(1), pred, "weekly", Case("delay", actual_lead=4))
    assert delayed.shortage.sum() > 0
    with pytest.raises(ValueError):
        play(d, np.ones(1), pred, "sba", Case("hidden", sales_only=True))


def test_cost_service_and_segment_reconciliation():
    a = pd.read_csv("tables/stock_results.csv")
    b = pd.read_csv("tables/stock_segments.csv").groupby("policy").sum()
    c = a[a.case == "central"].set_index("policy").sort_index()
    assert len(a) == len(CASES) * len(POLICIES) == 64
    assert not a.duplicated(["policy", "case"]).any()
    assert c.requests.eq(49353).all() and c.loc["periodic", "emergency_units"] == 11198
    assert b.parts.eq(2694).all()
    for key in ("requests", "emergency_units", "cost", "average_stock"):
        np.testing.assert_allclose(c[key], b[key], rtol=0, atol=1e-5)
    np.testing.assert_allclose(a.ordering + a.holding + a.emergency, a.cost, rtol=0, atol=2e-6)
    np.testing.assert_allclose(1 - a.emergency_units / a.requests, a.fill, rtol=0, atol=1e-6)
    sensitivity = pd.read_csv("tables/stock_contrasts.csv").set_index("policy")
    assert sensitivity.passes.lt(sensitivity.cases).all()
    assert sensitivity.loc["weekly", "premium_at_parity"] == pytest.approx(0.231165, abs=1e-6)


def test_reviewer_challenges():
    import pandas as pd

    c = pd.read_csv("tables/stock_concentration.csv")
    assert list(c.parts) == [2694, 2667, 2694]
    assert list(c.cost_delta > 0) == [False, True, True]
    assert (c.fill_change > 0).all()
    assert abs(c.zero_mae.iloc[0] - 49353 / 280176) < 1e-6
    a = pd.read_csv("tables/stock_challenge.csv")
    assert a.groupby("last").requests.nunique().eq(1).all()
    assert (
        a.query("last==311 and policy=='weekly'").cost.item()
        < a.query("last==311 and policy=='periodic'").cost.item()
    )
