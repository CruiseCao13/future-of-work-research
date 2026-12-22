from pathlib import Path
import pandas as pd
import pytest
from src.opportunity.economics import evaluate
from src.opportunity.tenders import similarity
from src.opportunity.prepare import OUTPUT, features
from src.opportunity.lookup import search


def test_committed_cost_beyond_window():
    d = evaluate(22562, 960, 54, 36, 500)
    assert d["hurdle"] is None and d["cash_payback"] is None
    assert d["net_economic"] == -41762 and d["active"] == 0


@pytest.mark.parametrize("income", [-250, 0])
def test_no_gain(income):
    assert evaluate(100, 60, 6, 120, income)["capital_10k"] is None


def test_binding_crossing():
    d = evaluate(22562, 960, 54, 120, 500)
    assert (d["capital_10k"], d["cash_payback"], d["economic_payback"]) == (120, 100, None)


def test_lookup_abstention_and_previous_exclusion():
    d = pd.read_csv(OUTPUT, keep_default_na=False)
    k = "Building and Construction Authority"
    t = "Maintenance of BCA tremor monitoring system TMS for buildings"
    assert search(d, k, t, 2025)[0][0] == "BCA000ETT21000013"
    assert not search(d, k, t, 2021)
    assert not search(d, k, "building", 2026)
    assert similarity(set(), set()) == 0
    assert "Robotics" not in features("Robotic process automation")["topics"]


def test_tender_integrity():
    d = pd.read_csv(OUTPUT)
    assert d.tender.is_unique and len(d) == 12052 and d.lines.sum() == 18464
    awards = d[d.won == 1].iloc[::-1]
    summary = pd.read_csv("tables/opportunity_awards.csv", keep_default_na=False)
    for row in summary.itertuples():
        matches = awards.topics.fillna("").str.split("|", regex=False).map(
            lambda tags: row.topic in tags
        )
        pool = awards if row.topic == "All" else awards[matches]
        totals = pool.groupby("buyer").size()
        leaders = sorted(totals.index[totals.eq(totals.max())])
        assert row.buyers_tied_at_max == len(leaders)
        assert row.largest_buyer == (leaders[0] if leaders else "")
        for buyer in leaders:
            remaining = pool[pool.buyer != buyer]
            assert len(remaining) == row.without_largest
            assert remaining.fy.nunique() == row.remaining_years
    assert (d.won == 0).sum() == 639
    assert d.loc[d.amount.notna(), "status"].eq("Awarded to Suppliers").all()
    keys = ["tender", "prior"]
    a = pd.read_csv("data/metadata/opportunity_review.csv")
    b = pd.read_csv("tables/opportunity_review.csv")
    assert a[keys].equals(b[keys]) and a.assessment.eq("close").sum() == 11


def test_tuition_scenarios_use_published_schedule():
    d = pd.read_csv("data/snapshots/mobility_fees.csv")
    plans = pd.read_csv("data/metadata/opportunity_paths.csv")
    for r in plans[plans.path.str.startswith("MSc")].itertuples():
        fee = d[
            (d.programme == "Statistics")
            & (d.group.isin(["Local eligible", "International list"]))
            & (d.study == "PT")
            & (d.source_id == r.basis.split()[0])
        ]
        assert fee.fee_sgd.item() == r.tuition and fee.max_months.item() == r.training


def test_separate_screen_and_reference():
    paths = pd.read_csv("tables/opportunity_routes.csv")
    assert len(paths) == 26
    assert paths.iloc[:20].eval("legacy_strict+archive_strict>0").sum() == 4
    assert paths.loc[paths.match.isna(), "sgd_50"].isna().all()
    assert paths.loc[paths.route == "Reliability engineer", "legacy_strict"].item() == 0


def test_archive_data_not_raw():
    d = pd.read_csv("data/snapshots/opportunity_energy.csv")
    assert not {"buildingaddress", "buildingname"} & set(d.columns)
    assert len(d) == 2633
    assert Path("data/metadata/opportunity_services.csv").exists()


def test_dated_retrieval_and_scope_sensitivity():
    x = pd.read_csv("tables/opportunity_backtest.csv").query("fy==2025 and threshold==0.6").iloc[0]
    assert (x.archive, x.both_awarded, x.multiple_best, x.median_days, x.earliest_median) == (
        535,
        490,
        147,
        692,
        896,
    )
    d = pd.read_csv("tables/opportunity_routes.csv")
    assert d.archive_strict.sum() == 62 and d.archive_tight.sum() == 30
    assert d.archive_tight_cue.sum() == 8 and d.archive_confirmed_fulltime_tag.sum() == 27
    q = pd.read_csv("tables/opportunity_awards.csv").set_index("topic")
    assert q.at["Model checks", "awards"] == 0 and q.at["Wider model screen", "awards"] == 3


def test_release_totals_require_numeric_pay():
    import json

    x = json.loads(Path("research_state.json").read_text())
    combined = pd.concat(
        [pd.read_csv(f"data/processed/{k}_ads.csv") for k in ("hiring", "expansion")]
    )
    count = (
        combined.query("currency=='SGD'")
        .dropna(how="all", subset=["salary_min", "salary_max"])
        .shape[0]
    )
    assert x["jobs"]["sgd_numeric"] == count == 73
    assert x["jobs"]["ads"] == combined.ad_id.nunique() == 2724
    assert len(x["reports"]) == 50
