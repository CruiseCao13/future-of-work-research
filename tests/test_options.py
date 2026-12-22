import pytest
from src.options.education import online, evaluate, Plan


def test_parallel_crossover():
    assert evaluate(online(), 5, 7, 500)["cash_npv"] == pytest.approx(57.9, abs=0.1)
    assert evaluate(online(), 5, 25, 500)["cash_npv"] < -8600
    assert evaluate(online(), 10, 25, 500)["payback"] == 81


def test_no_attribution():
    base = evaluate(online(other_gain=500), 10, 7, 500)
    zero = evaluate(online(), 10, 25, 0)
    assert base["cash_npv"] == pytest.approx(zero["cash_npv"])
    assert base["payback"] is None
    assert evaluate(online(), 3, 55, 1000)["threshold"] is None


def test_time_and_gap_are_independent():
    z = evaluate(online(time_value=20, real_rate=0, gap_months=2), 10, 25, 500)
    assert z["reserve"] == 33500
    assert z["cash_npv"] - z["economic_npv"] == 19200
    assert z["threshold"] == pytest.approx(33500 / 96)
    with pytest.raises(ValueError):
        evaluate(online(gap_months=7), 10, 7, 500)


def test_payback_must_survive_later_bills():
    z = evaluate(Plan(((1, 100), (10, 2000)), real_rate=0), 3, 1, 100)
    assert z["payback"] == 21
    assert z["reserve"] == 1200


def test_nominal_workload_does_not_reduce_cash():
    x = evaluate(online(hours=1800, time_value=20), 10, 25, 500)
    assert x["cash_npv"] == pytest.approx(15421.44, abs=0.01)
    assert x["economic_threshold"] == pytest.approx(742.18, abs=0.01)


def test_combined_costs():
    z = evaluate(online(other_gain=500, hours=1800, time_value=20), 10, 25, 500)
    assert z["economic_threshold"] == pytest.approx(1349.82, abs=0.01)
    assert z["economic_npv"] == pytest.approx(-68399, abs=0.01)


def test_budget_and_failure_boundary():
    from src.options.budget import frontiers, regrets

    rows = list(frontiers())
    assert len(rows) == 120

    def ok(h, route):
        return next(
            r["feasible"]
            for r in rows
            if r["weekly_free"] == h
            and r["study_total"] == 1800
            and not r["paid_release"]
            and r["route"] == route
        )

    assert ok(18, "protect") and not ok(18, "single decision")
    assert ok(20, "add review") and not ok(20, "extended research")
    r = list(regrets())
    assert len(r) == 144
    assert all(i["regret"] >= 0 for i in r)
    assert (
        max(
            i["regret"] for i in r if i["signal"] == "perfect" and i["action"] == "test then choose"
        )
        == 80
    )


def test_exercise_and_offline_boundary():
    from src.options.practice import exercise, build

    d = exercise()
    assert d["part"] == 1746
    assert sum(d["urgent"]) == 7 and d["incomplete"] == 4 and d["full"] == 6
    assert d["actual"] == [0, 3, 2, 1]
    html = build()
    assert "default-src 'none'" in html
    assert all(x not in html for x in ["fetch(", "localStorage", "XMLHttpRequest", "<script src="])
