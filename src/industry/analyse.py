"""Sector indicators from selected published statistics, industry-v1."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
IC = "Information and communications"
FAI = "fai_sgd_m"
TBE = "tbe_sgd_m_per_year"
JOBS = "expected_jobs"
VA = "expected_va_sgd_m"


def check(condition, context):
    if not condition:
        raise ValueError(f"Industry validation failed for {context}")


def read(key, keys, measures, size):
    """Validate the fixed release schema before producing any outputs."""
    frame = pd.read_csv(ROOT / f"data/snapshots/industry_{key}.csv")
    check(frame.columns.tolist() == ["source_id", *keys, *measures], f"{key} columns")
    check(len(frame) == size and not frame.duplicated(keys).any(), f"{key} rows")
    check(not frame.isna().any().any(), f"{key} missing values")
    check(
        np.isfinite(frame[measures]).all().all() and (frame[measures] > 0).all().all(),
        f"{key} measurement domain",
    )
    if key == "activity":
        source = "IEDB" + frame["cohort"].astype(str)
    elif key == "company":
        source = frame.fiscal_year.map({2025: "IAMAT;IAMAT25", 2026: "IAMAT"})
    else:
        source = {
            "commitments": "IEDB2025",
            "groups": "IEDB2025",
            "robots": "IIFR25",
            "energy": "IEMAS",
            "segments": "IAMAT",
            "ai": "IIMDA",
            "tech": "IIMDA",
            "adoption": "IIMDA",
            "skills": "IIMDA",
        }[key]
    check(frame.source_id.eq(source).all(), f"{key} attribution")
    return frame


def concordance(series):
    """Count sign matches among adjacent pairs only, including after dropping a year."""
    differences = series[[FAI, TBE, JOBS]].diff().loc[series.index.to_series().diff() == 1]
    rows = []
    for var in (FAI, TBE):
        product = differences[var] * differences[JOBS]
        rows.append(
            dict(
                indicator=var,
                same=int((product > 0).sum()),
                opposite=int((product < 0).sum()),
                ties=int((product == 0).sum()),
            )
        )
    return pd.DataFrame(rows)


def composition(ai, omit_others=False):
    """Outside-I&C share and sensitivity to perturbing each reported count by five."""
    if omit_others:
        ai = ai.drop("Others")
    outside = ai.drop(IC)
    rows = []
    for year in [2019, 2024]:
        col = f"posts_{year}"
        n = outside[col].sum()
        ic = ai.loc[IC, col]
        delta = 5 * len(outside)
        rows.append(
            dict(
                year=year,
                omit_others=omit_others,
                total=n + ic,
                outside_ic=n,
                outside_pct=100 * n / (n + ic),
                stress_low=100 * (n - delta) / (n - delta + ic + 5),
                stress_high=100 * (n + delta) / (n + delta + ic - 5),
            )
        )
    return pd.DataFrame(rows)


def calculate():
    series = read("commitments", ["cohort"], [FAI, TBE, JOBS], 10).set_index("cohort").sort_index()
    check(list(series.index) == list(range(2016, 2026)), "cohort continuity")
    changes = series[[FAI, TBE, JOBS]].pct_change(fill_method=None).mul(100).add_suffix("_yoy_pct")
    sensitivity = pd.concat(
        [concordance(series).assign(omitted="none")]
        + [concordance(series.drop(year)).assign(omitted=str(year)) for year in series.index],
        ignore_index=True,
    )
    panel = read("activity", ["cohort", "activity"], [FAI, JOBS], 20)
    check(
        panel.groupby("cohort").size().to_dict() == dict.fromkeys(range(2022, 2026), 5),
        "annual sample size",
    )
    check(panel.activity.nunique() == 5, "activities")
    rest = series.loc[2022:, [FAI, JOBS]] - panel.groupby("cohort")[[FAI, JOBS]].sum()
    check((rest > 0).all().all(), "residual inputs")
    rest = rest.reset_index()
    rest["activity"] = "Residual including rounding"
    rest["source_id"] = rest.cohort.map(
        lambda year: f"IEDB2025;IEDB{year}" if year != 2025 else "IEDB2025"
    )
    panel = pd.concat(
        [
            panel,
            rest,
        ],
        ignore_index=True,
    ).sort_values(["activity", "cohort"])
    panel["expected_jobs_per_sgd_bn_fai"] = panel[JOBS] * 1000 / panel[FAI]
    panel[["change_fai_sgd_m", "change_jobs"]] = panel.groupby("activity")[[FAI, JOBS]].diff()

    groups = read("groups", ["cohort", "activity"], [FAI, JOBS, VA], 3)
    check(groups.cohort.eq(2025).all(), "group cohort")
    check(
        groups[[FAI, JOBS, VA]].sum().tolist()
        == [
            series.loc[2025, FAI],
            series.loc[2025, JOBS],
            17980,
        ],
        "group totals",
    )
    for field in (FAI, JOBS, VA):
        groups[field + "_share_pct"] = 100 * groups[field] / groups[field].sum()

    ai = read("ai", ["sector"], ["posts_2019", "posts_2024"], 8).set_index("sector")
    stress = pd.concat([composition(ai), composition(ai, True)], ignore_index=True)
    ai["change"] = ai.posts_2024 - ai.posts_2019
    ai["contribution_pct"] = 100 * ai.change / ai.change.sum()
    ai["annualised_change_pct"] = 100 * ((ai.posts_2024 / ai.posts_2019) ** 0.2 - 1)
    tech = read("tech", ["sector"], ["workers_2023", "workers_2024"], 2)
    tech["difference_workers"] = tech.workers_2024 - tech.workers_2023
    tech["contribution_pct"] = 100 * tech.difference_workers / tech.difference_workers.sum()
    skills = read("skills", ["skill"], ["pct_2019", "pct_2024"], 6)
    check(skills[["pct_2019", "pct_2024"]].max().max() <= 100, "skill rates")
    skills["change_pp"] = skills.pct_2024 - skills.pct_2019
    robots = read("robots", ["market"], ["robots_per_10000_manufacturing_workers_2025"], 8)
    robots["relative_to_global"] = (
        robots.iloc[:, 2] / robots.loc[robots.market == "World"].iloc[0, 2]
    )
    energy = read("energy", ["segment"], ["approx_growth_pct", "approx_additional_workers"], 2)
    check(
        energy.segment.tolist() == ["Clean energy", "Traditional power and gas"], "projection order"
    )
    energy["share_of_combined_approx_increase_pct"] = (
        100 * energy.approx_additional_workers / energy.approx_additional_workers.sum()
    )
    adoption = read("adoption", ["group", "unit"], ["pct_2023", "pct_2024"], 8)
    check(
        adoption.group.is_unique and adoption[["pct_2023", "pct_2024"]].max().max() <= 100,
        "firm adoption rates",
    )
    adoption["change_pp"] = adoption.pct_2024 - adoption.pct_2023
    segments = read(
        "segments", ["fiscal_year", "segment"], ["revenue_usd_m", "operating_income_usd_m"], 6
    )
    check(segments.groupby("segment").size().tolist() == [3, 3], "segment coverage")
    segments["margin_pct"] = 100 * segments.operating_income_usd_m / segments.revenue_usd_m
    cols = ["revenue_usd_m", "capex_usd_m", "rde_usd_m", "approx_regular_full_time_employees"]
    company = read("company", ["fiscal_year"], cols, 2).sort_values("fiscal_year")
    company = company.join(
        company[cols].pct_change(fill_method=None).mul(100).add_suffix("_yoy_pct")
    )
    return dict(
        adoption=adoption,
        segments=segments,
        company=company,
        commitments=series.join(changes).reset_index(),
        concordance=sensitivity,
        activity=panel,
        groups=groups,
        ai=ai.reset_index(),
        composition=stress,
        skills=skills,
        tech=tech,
        robots=robots,
        energy=energy,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--figures", action="store_true", help="Draw charts instead of writing tables"
    )
    args = parser.parse_args()
    results = calculate()
    if args.figures:
        from .figures import draw

        draw(results)
    else:
        for key, data in results.items():
            data.to_csv(ROOT / f"tables/industry_{key}.csv", index=False, float_format="%.5f")


if __name__ == "__main__":
    main()
