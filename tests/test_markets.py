"""Regression and sensitivity tests for the Singapore markets module."""

import numpy as np
from src.markets.analyse import (
    distribution,
    customers,
    operator,
    sectors,
    reallocation,
    case_audit,
    pathways,
)


def test_shares_and_loss_making_industries():
    d = distribution()
    assert d.code.nunique() == 107
    assert d[d.change_excluding_industry_pp.gt(0)].code.tolist() == ["054", "057"]
    assert d.loc[d.code.eq("075"), "employee_pct"].item() > 100
    growing = d[d.rising_va & d.rising_compensation]
    assert len(growing) == 69 and growing.employee_pp.lt(0).sum() == 31
    z = reallocation(d)
    np.testing.assert_allclose(z.end_pct - z.base_pct, z.within_pp + z.mix_pp, atol=1e-12)


def test_buyer_denominators():
    b = customers()
    assert b.hhi.count() == 104 and b.largest_pct.gt(50).sum() == 25
    assert b.loc[b.outside_m == 0, "outside_hhi"].isna().all()
    assert b.loc[b.outside_m > 0, "outside_hhi"].between(1 / 106, 1).all()
    r = b[b["product"].str.startswith("069")].iloc[0]
    assert r.largest_pct > 64 and r.outside_largest_pct < 17
    assert r.largest_external == "054 Wholesale trade"


def test_cash_and_access():
    assert operator().remaining_cash.tolist() == [436, 183, -400]
    s = sectors()
    assert s.groupby("start").jointly_positive.sum().tolist() == [2, 2]
    assert set(s[s.with_vacancies].sector) == {"Manufacturing", "Professional Services"}
    assert not s.groupby("sector").with_vacancies.all().any()


def test_keep_unmatched_and_audit_original_ads():
    p = pathways(distribution(), customers())
    assert p.activity.nunique() == 35
    assert p.employee_pct.isna().sum() == 8 and p.vacancy_proxy.isna().sum() == 6
    a = case_audit()
    assert a.field_floor_status.value_counts().to_dict() == {
        "unscored": 3,
        "agrees": 3,
        "different scope": 1,
        "missed": 1,
    }


def test_services_avoid_nonidentical_industry_keys():
    from src.markets.analyse import services

    s = services()
    assert len(s) == 207
    assert not s.ssic.str.startswith("SSIC 47533/").any()
    for y, n, k in [(2019, 145, 51), (2022, 118, 41)]:
        growing = s.loc[s[f"more_units_sales_{y}"]]
        assert len(growing) == n and growing[f"lower_surplus_{y}"].sum() == k


def test_frozen_markets_digests():
    import hashlib
    import csv
    from pathlib import Path

    with Path("data/metadata/markets_snapshots.csv").open() as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 5
    for row in rows:
        assert hashlib.sha256(Path(row["path"]).read_bytes()).hexdigest() == row["sha256"]
