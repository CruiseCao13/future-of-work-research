"""Tests of ownership identity and time windows, including constructed boundary dates."""

from pathlib import Path

import pandas as pd
import pytest

from src.claims.analyse import INPUT, awards, boundaries, member, searches
from src.claims.awards import repeat
from src.claims.extract import examine


def test_award_history_discontinuity():
    data = pd.read_csv(INPUT / "rights_awards.csv")
    rows = awards(data)
    assert rows.net_unvested_change.sum() == 8610334 - 9652231
    data.loc[1, "vested"] += 1
    with pytest.raises(ValueError, match="reconcile"):
        awards(data)
    with pytest.raises(ValueError, match="Discontinuous"):
        awards(data.iloc[[0, 2]])


def test_search_denominators():
    d = pd.read_csv(INPUT / "rights_search.csv")
    s = searches(d)
    assert list(s.denominator) == [296, 49, 216, 49, 492, 296]
    with pytest.raises(ValueError, match="partition"):
        searches(d.assign(operating=168))


def test_replacement_and_rebate():
    m = member(pd.read_csv(INPUT / "rights_member.csv"))
    assert m.iloc[-1].cumulative_after_entry_before_dues_sgd == pytest.approx(3.8)
    b = boundaries()
    assert b[b.base == 0].conditional_balance.eq(0).all()
    long = b[b.base == 1200]
    assert long.conditional_balance.min() == pytest.approx(-53.80)
    assert long.conditional_balance.max() > 0


def test_individual_timing_and_ambiguous_buyers():
    # Synthetic sequence only. The two observed buyer names on one index date must be excluded.
    rows = []

    def add(v, day, agency="A"):
        now = pd.Timestamp("2022-04-01") + pd.Timedelta(days=day)
        rows.append(
            (len(rows), v, now, agency, now.year - int(now.month < 4), 1, "Awarded to Suppliers")
        )

    add("early", -1)
    add("early", 0)
    add("early", 0)
    add("early", 30, "B")
    add("early", 731)
    add("late", 0)
    add("late", 730, "B")
    add("mixed", 0)
    add("mixed", 0, "X")
    add("new", 400)
    data = pd.DataFrame(rows, columns="tender vendor date buyer fy lines status".split())
    r = repeat(data).query("fy==2022").set_index(["seen", "excluded_days", "to_day"])
    assert r.loc[(0, 0, 730), "multiple_buyers_excluded"] == 1
    assert r.loc[(0, 0, 730), "other"] == 1
    assert r.loc[(0, 0, 365), "other"] == 0
    assert r.loc[(1, 0, 730), "same"] == 0
    assert r.loc[(1, 0, 730), "other"] == 1
    assert r.loc[(1, 30, 730), "any_repeat"] == 0


def test_optional_source_cannot_silently_revise(tmp_path):
    changed = tmp_path / "arbitrary.csv"
    changed.write_text("a different source")
    with pytest.raises(ValueError, match="vintage"):
        examine(changed)


def test_observations_remain_distinct_from_cases():
    registry = Path("data/metadata")
    sources = {x for path in registry.glob("*_sources.csv") for x in pd.read_csv(path).id}
    paths = pd.read_csv(registry / "rights_routes.csv")
    cases = pd.read_csv(INPUT / "rights_buyers.csv")
    assert paths.route.nunique() == 19
    assert cases[["acquisition_cost", "time_to_cash", "repeat_share"]].isna().all().all()
    for table in (cases, paths):
        assert set(table.sources.str.split(";").explode()) <= sources


def test_roll_forward_counts():
    data = pd.read_csv(INPUT / "opportunity_tenders.csv", keep_default_na=False)
    d = repeat(data)
    assert (d.same + d.other - d.both == d.any_repeat).all()
    assert (d.any_repeat + d.neither == d.labels).all()
    x = d.query("fy==2023 & prior_fys==1 & seen==0 & excluded_days==0 & to_day==730").iloc[0]
    assert x.labels == 760 and x.any_repeat == 283


def test_horizon_definition_reverses_expanded_majority():
    d = pd.read_csv(INPUT / "rights_followup.csv")
    rows = d.query("fy==2023 and seen==0 and match=='name'").set_index("lookback")
    assert rows.loc["rolling365", "labels"] == 862
    assert rows.loc["rolling365", "expanded_repeat"] == 463
    assert rows.loc["fiscal", "expanded_repeat"] * 2 < rows.loc["fiscal", "labels"]
    single = repeat(pd.read_csv(INPUT / "opportunity_tenders.csv"), rolling=True)
    z = single.query("fy==2023 and seen==0 and excluded_days==0 and to_day==730").iloc[0]
    assert z.any_repeat == 363 and z.labels == 862
