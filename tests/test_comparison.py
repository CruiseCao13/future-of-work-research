"""Frozen-vintage checks and independent arithmetic for the comparative research."""

from statistics import median
import numpy as np
import pytest

from src.comparison.analyse import TABLES, frame, markets, pareto, read, score, transfers


def test_bls_table_and_published_precision():
    d = read("bls").set_index("nem")
    assert d.index.is_unique
    assert d.loc["00-0000", "jobs_2025_k"] == 170280.8
    d = d.drop("00-0000")
    assert len(d) == 831 and d.wage_median_usd.count() == 825
    assert d.loc["15-2051", "experience"] == "None"
    assert (d.jobs_2035_k - d.jobs_2025_k - d.change_k).abs().max() < 0.101
    assert (
        (d.change_k - d.jobs_2025_k * d.growth_pct / 100).abs() <= 0.10 + 0.0005 * d.jobs_2025_k
    ).all()
    assert d.loc["15-1252", "openings_annual_k"] == 95.3
    assert d.loc["15-2051", "growth_pct"] == 34.6
    decline = d[d.growth_pct < 0]
    assert (len(decline), sum(decline.openings_annual_k > 0)) == (232, 231)
    assert decline.openings_annual_k.sum() == pytest.approx(4344.6)


def test_world_panel_and_periods():
    d = read("wdi")
    end = markets(d).set_index("iso").drop("WLD")
    assert len(end) == 25
    assert end.older_share_diff_pp.gt(0).sum() == 25
    assert end.labour_force_cagr_pct.gt(0).sum() == 23
    assert end.employment_ratio_diff_pp.gt(0).sum() == 13
    assert end.employment_ratio_pct_2020.lt(end.employment_ratio_pct_2019).all()
    assert end.employment_ratio_pct.gt(end.employment_ratio_pct_2019).sum() == 9
    assert np.isnan(end.loc["VNM", "relative_price_pct"])
    assert end.loc["USA", "relative_price_pct"] == pytest.approx(100)
    assert end.loc["SGP", "relative_price_pct"] == pytest.approx(78.306214, abs=1e-5)
    assert (1 + end.loc["SGP", "labour_force_cagr_pct"] / 100) ** 9 * 3396546 == pytest.approx(
        3760133, abs=1e-6
    )


def test_occupational_matching_and_skills():
    d = read("onet")
    s = read("skills")
    assert d.onet.is_unique and len(d) == 1016 and d.task_id.count() == 911
    assert s.importance.between(1, 5).all() and not s.duplicated(["onet", "element"]).any()
    roles = read("roles", TABLES)
    assert (roles.role.nunique(), roles.onet.nunique(), roles.candidate_parent.nunique()) == (
        50,
        33,
        26,
    )
    pairs = transfers(s, d, read("bls"))
    assert pairs.largest_gap.count() == 11
    assert pairs.loc[pairs.destination == "13-2054.00", "largest_gap"].isna().all()
    assert pairs.loc[pairs.destination == "17-2199.08", "largest_gap"].item() == pytest.approx(2.38)
    assert pairs.loc[pairs.destination == "17-2199.08", "education"].isna().all()


def test_automation_association():
    d = read("profiles", TABLES).dropna(subset=["automation_context"])
    assert len(d) == 738 and d.automation_context.between(1, 5).all()
    for group, expected in [("", -0.155377), ("17", 0.149009), ("15", -0.026339), ("49", 0.043226)]:
        x = d[d.nem.str.startswith(group)]
        assert x.growth_pct.rank().corr(x.automation_context.rank()) == pytest.approx(
            expected, abs=1e-6
        )


def test_pareto_ties_and_missing():
    assert pareto([[1, 2], [1, 2], [1, 1], [2, 1]]).tolist() == [True, True, False, True]
    with pytest.raises(ValueError):
        pareto([[1, np.nan]])


def test_sensitivity_with_independent_ranks():
    eligible = frame(read("bls"), read("onet"))
    x = score(eligible)
    assert len(x) == 115 and x.frontier.sum() == 20

    # Midranks calculated by pairwise comparisons, independent of pandas rank.
    def component(v, values):
        return (sum(t < v for t in values) + (sum(t == v for t in values) - 1) / 2) / (
            len(values) - 1
        )

    edu = {
        "High school diploma or equivalent",
        "Associate's degree",
        "No formal educational credential",
        "Some college, no degree",
        "Postsecondary nondegree award",
    }
    for row in eligible.itertuples():
        metrics = [
            component(row.wage_median_usd, eligible.wage_median_usd),
            component(row.openings_annual_k, eligible.openings_annual_k),
            component(row.growth_pct, eligible.growth_pct),
            row.education in edu,
            row.experience == "None",
        ]
        assert 20 * sum(metrics) == pytest.approx(x.loc[row.Index, "balanced"], abs=1e-8)
    published = read("sensitivity", TABLES).set_index("nem")
    assert median(published.rank_span) == 59
    assert published.loc[published.top10_schemes == 5].index.tolist() == ["49-9051"]
    assert published.loc["15-1252", "flat_rank"] == 16
    assert published.loc["15-1252", "entry_rank"] == 55
    assert published.loc["15-2051", "pay_rank"] == 4
    assert published.loc["49-9041", "larger_market_rank"] == 1
    assert published.short_training_rank.count() == 67


def test_currency_recovery_and_concept_mismatch():
    from src.comparison.analyse import earnings

    audit = earnings()
    assert len(audit) == 3 and audit.year.eq(2021).all()
    assert audit.abs_difference_ppp.max() < 0.0005
    assert audit.abs_difference_usd.max() < 0.0005
    assert audit.measure.nunique() == 3
    assert audit.set_index("iso").loc["SGP", "measure"] == "Median"


def test_ssoc_mapping_retains_all_labels_once():
    from src.comparison.singapore import wage_links, dispersion

    matched = wage_links()
    assert matched.occ_desc.nunique() == matched.ssoc_2024.nunique() == len(matched) == 523
    assert matched.ssoc_2024.str.fullmatch(r"\d{5}").all()
    assert matched.link_status.value_counts().to_dict() == {
        "single": 482,
        "multiple_partial": 38,
        "none": 3,
    }
    assert matched.set_index("ssoc_2024").loc["21231", "isco_08"] == "2120|3314"
    assert matched.loc[matched.link_status == "none", "isco_08"].isna().all()
    assert matched.loc[matched.link_status == "single", "isco_08"].nunique() == 244
    stats = dispersion(matched)
    assert len(stats) == 108 and stats.gross_ratio.ge(1.5).sum() == 38
    assert stats.gross_ratio.median() == pytest.approx(1.3295554384)
    assert stats.loc[stats.labels == 2, "gross_ratio"].median() == pytest.approx(1.2308392804)
    assert stats.loc[stats.high_gross < 20000, "gross_ratio"].median() == pytest.approx(
        1.3146100116
    )
    assert stats.loc[stats.isco_08 == "2141", "gross_ratio"].item() == pytest.approx(10019 / 5783)
