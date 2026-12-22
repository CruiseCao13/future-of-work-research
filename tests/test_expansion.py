"""Offline research regression checks. No network or restricted raw files required."""

from pathlib import Path
import pandas as pd
from src.expansion.analyse import read_ads, route
from src.expansion.archive import active_hrp, tally
from src.expansion.extract import dedup

M = Path("data/metadata")


def test_linkage():
    x = read_ads()
    legacy = pd.read_csv("data/processed/hiring_ads.csv")
    for key in ["ad_id", "url", "text_fingerprint"]:
        assert x[key].is_unique and not set(x[key]) & set(legacy[key])
    assert not set(x.employer) & set(legacy.employer)
    assert not x.duplicated(["employer", "normal_title"]).any()
    assert not x.title.str.contains("internal use", case=False).any()
    assert x.representative.eq(x.ad_id).all()
    assert (x.feed_date <= x.collected).all()
    assert (x.sg_only + x.other_country <= 1).all()
    assert all(a.endswith(i[3:]) for a, i in zip(x.url, x.ad_id))
    assert set(pd.read_csv(M / "expansion_access.csv").ad_id) <= set(x.ad_id)
    ex = pd.read_csv(M / "expansion_excluded.csv")
    ids = dict(zip(ex.ad_id, ex.representative))
    assert not set(ids) & set(x.ad_id)
    assert set(ids.values()) <= set(x.ad_id)
    for a, b in pd.read_csv(M / "expansion_edges.csv")[["ad_a", "ad_b"]].itertuples(index=False):
        assert ids.get(a, a) == ids.get(b, b)


def test_units_and_screen():
    x = read_ads()
    assert len(x) == 1707 and x.employer.nunique() == 154
    assert x.pay_sgd.sum() == 51
    assert x.loc[x.pay_basis.eq("base"), "frequency"].eq("annual").sum() == 0
    assert x.sponsorship.str.startswith("affirmative").sum() == 3
    assert x.loc[x.ad_id.eq("XW-581FE6206B"), "experience_floor_mention"].item() == ""
    assert x.loc[x.ad_id.eq("XW-2F4AC69761"), "sponsorship"].item() == "negative"
    read = pd.read_csv(M / "expansion_context.csv")
    v = x.merge(read, on="ad_id", validate="1:1")
    assert len(v) == 50
    assert ((v.meaning == "invitation") & (v.tag_entry == 0) & (v.level != "early")).sum() == 26


def test_archive_coverage():
    p = pd.read_csv("data/snapshots/expansion_public.csv")
    y = p[p.group == "All HRP"]
    assert y.n.tolist() == [2012, 2005, 1920]
    assert all(y.unknown_location == y.n)
    assert all(p.ordinary_zero >= p.ordinary_tag)
    assert all(p.ordinary >= p.ordinary_zero)
    assert all(p.permanent >= p.permanent_zero)
    assert y.tag.iloc[1] > y.tag.iloc[0] and y.ordinary_tag.iloc[1] < y.ordinary_tag.iloc[0]
    f = pd.read_csv("data/snapshots/expansion_overlap.csv")
    assert (f.final == f.continuing + f.newly_seen).all()
    assert (f.initial == f.continuing + f.absent).all()
    assert not active_hrp([{"platform": "other"}], "2026-12-22")
    row = dict(experienceRequired="", experienceYearsMin=0, employmentType="Permanent", location="")
    assert tally([row], "test", "2026-12-22")["zero"] == 0


def test_title_and_duplicate_rules():
    assert route("Site Reliability Engineer") == ""
    assert route("Credit Risk Analyst") == "Credit risk analyst"
    a = dict(ad_id="test-a", employer="Firm", text_fingerprint="a", normal_title="engineer")
    b = dict(a, ad_id="test-b", text_fingerprint="b")
    assert (
        dedup([(a, "one two three four five"), (b, "five six seven eight nine")])[0]["basis"]
        == "same title"
    )
