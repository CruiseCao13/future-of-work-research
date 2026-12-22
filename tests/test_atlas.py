import csv
from pathlib import Path

import pytest

from src.atlas.analyse import edges, identified_bounds, read, stress


def test_bounds_are_conditional():
    assert identified_bounds(66.9, 77.6) == (44.5, 66.9)
    assert identified_bounds(44.4, 53.9) == (0, 44.4)
    with pytest.raises(ValueError):
        identified_bounds(-5, 70)


def test_flow_denominators():
    links = list(edges())
    assert not any(r["share_pct"] for r in links if r["evidence"] in {"account", "ranked flow"})
    with Path("data/metadata/atlas_sources.csv").open() as f:
        ids = {r["id"] for r in csv.DictReader(f)}
    assert {r["source_id"] for r in links} <= ids | {"S-release"}
    assert sum(r["to_employee_thousands"] == "" for r in read("status")) == 2
    assert not any(
        r["destination"] == "Unemployed" and r["origin"].startswith("Installation") for r in links
    )
    assert any(r["status"] == "unpaid_at_interview" for r in links)
    assert sum(bool(r["unsuccessful_attempt"]) for r in read("cases")) == 4
    assert all(
        not r[k]
        for r in read("cases")
        for k in ["pay_before_sgd", "pay_after_sgd", "direct_cost_sgd"]
    )


def test_sector_and_income_contrasts():
    for row in read("industries") + read("movers"):
        if row["gain_pct"]:
            assert sum(
                float(row[k]) for k in ("gain_pct", "loss_pct", "similar_pct")
            ) == pytest.approx(100, abs=0.11)
    out = [r["value"] for r in stress(list(edges()))]
    assert out == pytest.approx([40.5748, 12, -9, 5.6, 5.8, -4.6, 3, -20.8])


def test_incompatible_joint_distribution():
    from src.atlas.analyse import check_population

    audit = list(check_population())
    assert min(r["gap_pp"] for r in audit) > 1.4
    assert audit[1]["implied_pmet_pct"] == pytest.approx(75.3784)
