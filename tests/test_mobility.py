"""Checks on empirical outputs and separate arithmetic boundary cases."""

import hashlib
from pathlib import Path

import pandas as pd
import pytest

from src.mobility.analyse import DATA, hurdle, intervals, survival, tax_comparison, thresholds


def test_mobility_manifest():
    files = pd.read_csv("data/metadata/mobility_hashes.csv")
    assert set(files.path) == {str(p) for p in DATA.glob("mobility_*.csv")}
    for row in files.itertuples():
        assert hashlib.sha256(Path(row.path).read_bytes()).hexdigest() == row.sha256


def test_wholesale_age_is_indexed_from_zero():
    data = pd.read_csv(DATA / "mobility_survival.csv")
    assert data.loc[data.age == 9, "wholesale"].item() == 32.1
    d = survival(data)
    assert (
        d.loc[
            (d.sector == "wholesale") & (d.from_age == 0) & (d.to_age == 10),
            "original_remaining_pct",
        ].item()
        == 30.1
    )
    with pytest.raises(AssertionError):
        survival(data.drop(0))


def test_fee_timing_and_instalment_coverage():
    f = pd.read_csv(DATA / "mobility_fees.csv")
    assert len(f) == 12 and not f.duplicated(["programme", "group", "study"]).any()
    h = thresholds(f)
    assert len(h) == 720
    assert h.first_month_net_gain_required_sgd.isna().eq(h.earning_months.eq(0)).all()
    assert hurdle(52320, 24, 5, 0) == pytest.approx(1453.333333)
    assert hurdle(52320, 24, 5, 0.1) > hurdle(52320, 24, 5, 0)
    assert hurdle(52320, 36, 3, 0) is None
    with pytest.raises(ValueError):
        hurdle(1, 0, 1, 1)


def test_personal_tax_reversals():
    _, gaps = tax_comparison(pd.read_csv(DATA / "mobility_tax.csv"))
    assert len(gaps) == 36 and gaps.order_reversed.sum() == 5
    assert (gaps.annual_after_tax_proxy_gap.abs() > gaps.half_rounding_bound).all()


def test_oldest_linked_sample_interval_sensitive():
    d = intervals(pd.read_csv(DATA / "mobility_operator.csv"))
    assert d[d.high_pp > 0].column.tolist() == [8]
    assert d.loc[d.column.eq(2), "estimate_pp"].item() == pytest.approx(-10.7)
