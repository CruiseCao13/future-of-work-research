from pathlib import Path
import json
import pandas as pd
import pytest
from src.viability.scope import differences, draw, LABELS
from src.viability.capital import hurdle, run_path, schedule
from src.viability.rights import contract


def test_reviewer_frame_and_dates():
    p = draw()
    a = pd.read_csv(LABELS)
    assert p.groupby("stratum").size().tolist() == [24] * 3
    assert p.groupby("stratum").population.first().sum() == 1883
    assert p.tender.tolist() == a.tender.tolist()
    old = pd.read_csv("data/metadata/opportunity_review.csv")
    assert not set(a.tender) & set(old.tender)
    m = pd.read_csv("data/snapshots/opportunity_tenders.csv").set_index("tender")
    assert (m.loc[a.tender].fy == 2025).all() and (m.loc[a.prior].fy < 2025).all()
    assert list(m.loc[a.tender].buyer) == list(m.loc[a.prior].buyer)
    assert (a["first"] == a["second"]).sum() == 66


def test_qualitative_difference_limits():
    assert differences("install 4 pumps", "maintain 6 pumps") == (1, "install", "maintain")
    assert differences("tennis officials", "floorball officials") == (0, "", "")
    rates = pd.read_csv("tables/viability_performance.csv")
    d = rates.query("reader=='first' and target=='strict' and mode=='sample'").set_index("rule")
    assert d.at["similarity", "tp"] == 11 and d.at["no_warning", "fp"] == 6


def test_hurdle_and_unavailable_months():
    assert hurdle("Local eligible", 1, 24, 6, 0, 0)["cash"] is None
    assert hurdle("International list", 10, 24, 6, 20, 0)["economic"] == 745
    assert sum(schedule("International list").values()) == 52320
    assert round(hurdle("Local eligible", 10, 48, 0, 20, 0, 55700)["economic"]) == 1477
    assert 250 * (120 - 24 - 8) - 22562 == -562


def test_cash_before_earnings():
    r = list(run_path("B", "A"))[3]
    assert r["first_gap"] == 1 and r["lowest"] == -5900 and r["funded"] == 0
    assert r["liquid"] - list(run_path("A", "A"))[3]["liquid"] == 1438
    assert list(run_path("G", "F"))[3]["months_zero"] == 12
    for code in "FG":
        with pytest.raises(PermissionError):
            list(run_path(code, "C", permission=False))


def test_labour_and_transfer():
    once = contract(500, 1, 3, 40)
    assert once["owner_cash"] == 430 and once["after_labour"] == -290
    assert contract(500, 2, 3, 40)["after_labour"] == 70
    s = pd.read_csv("tables/viability_vesting.csv")
    assert s.query("vested==1 and shock==-0.2").difference.item() == 0
    x = pd.read_csv("tables/viability_reversal.csv")
    assert x.ratio.iloc[0] > 1 > x.ratio.iloc[1]


def test_energy_cell_weighting():
    d = pd.read_csv("tables/viability_energy_errors.csv")
    g = d.pivot(index="use", columns="model", values="mae")
    assert (g.persistence < g.lag_change).all() and (g.persistence < g.two_year_mean).all()
    a = pd.read_csv("tables/viability_energy.csv")
    row = a.query("grouping=='type' and start==2022 and end==2025").iloc[0]
    assert row["always"] == 125 and row["both"] == 138 and row.n == 693


def test_decision_boundary():
    q = pd.read_csv("tables/viability_problems.csv")
    assert len(q) == 14 and q.won.sum() == 13
    s = pd.read_csv("data/metadata/viability_decisions.csv")
    assert s.notna().all().all() and set(s.status) == {
        "PURSUE",
        "TEST",
        "MONITOR",
        "REJECT",
        "INSUFFICIENT EVIDENCE",
    }
    state = json.loads(Path("research_state.json").read_text())
    assert state["validation"]["advert_pages"] == 105
    assert state["validation"]["sales_observed"] is None
