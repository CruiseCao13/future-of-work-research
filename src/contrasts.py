"""Exploratory title, segment and disclosure contrasts. No inferred pay or vacancies."""

from pathlib import Path
import duckdb
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from src.visualisation.singapore import finish, BLUE, TEAL


def analyse():
    with duckdb.connect() as db:
        frame = db.sql(Path("sql/contrasts.sql").read_text()).df()
        frame.to_csv("tables/sg_ad_contrasts.csv", index=False)
    policy = pd.read_csv("data/metadata/sg_policy.csv")
    policy["change_sgd"] = policy.iloc[:, 5] - policy.iloc[:, 4]
    policy["change_pct"] = (policy.change_sgd / policy.iloc[:, 4]) * 100
    policy.to_csv("tables/sg_thresholds.csv", index=False, float_format="%.4f")


def plot():
    data = pd.read_csv("tables/sg_thresholds.csv")
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    fig.subplots_adjust(left=0.26, right=0.945, top=0.78, bottom=0.22)
    for i, (k, g) in enumerate(data.groupby(["pass", "financial_services"], sort=False)):
        y = (3 - i) * 1.5
        for j, r in enumerate(g.itertuples()):
            ax.plot([r[5], r[6]], [y - j * 0.33] * 2, lw=3, color="#9FABB4")
            ax.scatter([r[5]], [y - j * 0.33], s=34, c=BLUE, zorder=3)
            ax.scatter([r[6]], [y - j * 0.33], s=43, marker="|", c=TEAL, zorder=4)
    ax.set_yticks(
        [4.17, 2.67, 1.17, -0.33],
        [
            "EP · general",
            "EP · financial services",
            "S Pass · general",
            "S Pass · financial services",
        ],
    )
    ax.set_xlim(2600, 13200)
    ax.grid(axis="x", alpha=0.3)
    ax.set_xlabel("Fixed salary in Singapore dollars per month")
    finish(
        fig,
        "policy",
        "Qualifying salaries depend on age and sector",
        "Singapore  /  Dot = December 2026, tick = January 2027 new applications",
        "MOM eligibility tables. Within each group, top to bottom: age 23 or below, 30, 45 or above.\nGeneral excludes financial services. New levels also apply to renewals expiring from 1 January 2028.",
    )


if __name__ == "__main__":
    analyse()
    plot()
