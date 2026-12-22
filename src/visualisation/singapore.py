"""Static figures use explicit period and data-source annotations."""

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.ticker import StrMethodFormatter

BLUE, TEAL, RED, INK = "#315485", "#087567", "#B6492F", "#172F46"
plt.rcParams.update(
    {
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.size": 11,
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": "#C0CBD0",
        "xtick.color": INK,
        "ytick.color": INK,
        "axes.axisbelow": True,
    }
)


def table(n):
    return pd.read_csv("tables/sg_" + n + ".csv")


def finish(fig, name, title, sub, note):
    fig.text(0.045, 0.949, title, weight="bold", size=16, va="top")
    fig.text(0.045, 0.877, sub, size=11, va="top")
    fig.text(0.045, 0.04, note, va="bottom", size=9, color="#3D5264")
    fig.savefig("figures/sg_" + name + ".png", dpi=165, facecolor="white")
    plt.close(fig)


def sectors():
    d = (
        table("sectors")
        .set_index("sector")
        .loc[
            [
                "Health & Social Services",
                "Financial & Insurance Services",
                "Public Administration & Education",
                "Information & Communications",
                "Manufacturing",
                "Transportation & Storage",
            ]
        ]
    )
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    fig.subplots_adjust(left=0.31, right=0.94, bottom=0.22, top=0.78)
    y = np.arange(len(d))
    for i, (c, color) in enumerate(
        zip(["net_2017_19", "net_2020_22", "net_2023_25"], ["#91A3BC", BLUE, TEAL])
    ):
        ax.barh(
            y + (i - 1) * 0.24,
            d[c] / 1000,
            0.21,
            label=["2017–19", "2020–22", "2023–25"][i],
            color=color,
        )
    ax.set_yticks(
        y,
        [
            "Health and social services",
            "Finance and insurance",
            "Public admin. and education",
            "Information and comms.",
            "Manufacturing",
            "Transport and storage",
        ],
    )
    ax.invert_yaxis()
    ax.axvline(0, color=INK, lw=0.8)
    ax.grid(axis="x", alpha=0.22)
    ax.legend(ncols=3, loc="upper center", bbox_to_anchor=(0.5, -0.105), frameon=False)
    finish(
        fig,
        "jobs",
        "Three industries added jobs in every recent year¹",
        "Singapore  /  Net change in employment, thousands of people per three-year period",
        "MOM via SingStat M183901, 2017–25.  ¹ Among these six selected industries, 2023–25.\nEach bar sums three end-year changes. Employment includes residents and non-residents.",
    )


def wages():
    labels = {
        "artificial intelligence/machine learning engineer": "AI / ML engineer",
        "data scientist": "Data scientist",
        "automation engineer": "Automation engineer",
        "operations research analyst": "Operations research analyst",
        "data engineer": "Data engineer",
        "software developer": "Software developer",
        "statistician": "Statistician",
        "semi-conductor engineer": "Semiconductor engineer",
        "rolling stock engineer": "Rolling stock engineer",
        "statistical officer/data analyst": "Statistical officer / analyst",
    }
    w = table("wages").set_index("occupation").loc[list(labels)]
    fig, ax = plt.subplots(figsize=(9.5, 5.9))
    fig.subplots_adjust(left=0.31, right=0.93, top=0.78, bottom=0.20)
    y = np.arange(len(w))
    ax.hlines(y, w.mthly_gross_wage_25_pctile, w.mthly_gross_wage_75_pctile, lw=5, color="#A5CAD0")
    ax.scatter(w.mthly_gross_wage_50_pctile, y, color=BLUE, s=55, zorder=3)
    ax.set_yticks(y, list(labels.values()))
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.25)
    ax.set_xlim(0, 16000)
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    finish(
        fig,
        "wages",
        "Monthly wages within selected occupations",
        "Singapore residents  /  June 2025  /  SGD gross per month  /  Dot = median, line = middle 50%",
        "MOM Occupational Wage Survey and administrative records. Private establishments with 25+ employees.\nBonuses and employer CPF excluded. These are incumbent wages across levels of experience.",
    )


def vacancies():
    q = table("vacancies")
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    fig.subplots_adjust(left=0.11, right=0.94, top=0.79, bottom=0.22)
    x = np.arange(len(q))
    ax.plot(x, q.Total / 1000, color=BLUE, linewidth=2.7, label="All vacancies")
    ax.plot(x, q.iloc[:, -3] / 1000, color=TEAL, linewidth=2.7, label="PMET subset")
    ax.set_xticks(x[::4], [s[:4] for s in q.period[::4]])
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(frameon=False, ncols=2, loc="upper left")
    finish(
        fig,
        "vacancies",
        "Vacancies eased from the reopening peak",
        "Singapore  /  Quarter-end vacancies, thousands, unadjusted  /  Q1 2016 to Q3 2026",
        "MOM Labour Market Survey via SingStat M184071. Private establishments with 25+ employees and public sector.\nPMET covers professionals, managers, executives and technicians. Axis labels mark first quarters.",
    )


def cohorts():
    x = table("pairs")
    fig, ax = plt.subplots(figsize=(9.5, 5.9))
    fig.subplots_adjust(left=0.13, right=0.95, top=0.78, bottom=0.24)
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(0, color=INK, lw=0.8)
    ax.scatter(
        x.change_pp, x.real_pct, alpha=0.77, s=42, color=TEAL, edgecolors="white", linewidth=0.5
    )
    ax.set_ylabel("Change in real median pay (%)")
    ax.set_xlabel("Change in full-time permanent employment rate (percentage points)")
    ax.grid(alpha=0.18)
    finish(
        fig,
        "cohorts",
        "Employment rates fell more consistently than real pay",
        f"Singapore  /  2022 to 2024  /  {len(x)} matched programme cells, one point per cell",
        "MOE Graduate Employment Survey and SingStat annual CPI. Pay conditional on full-time permanent work.\nMatched on institution, school and degree. Exclusions in report 17. Points may overlap.",
    )


def scenarios():
    d = pd.read_csv("tables/scenario_directions.csv", dtype=str)
    z = d[list("ABCDE")].replace({"-": "0", "0": "1", "+": "2"}).astype(int).to_numpy()
    fig, ax = plt.subplots(figsize=(9.5, 6.2))
    fig.subplots_adjust(left=0.395, right=0.955, top=0.759, bottom=0.165)
    ax.imshow(z, aspect="auto", cmap=ListedColormap([RED, "#E1EAF0", TEAL]), vmin=0, vmax=2)
    ax.set_yticks(range(len(d)), d.task, fontsize=10)
    ax.set_xticks(
        range(5), ["A  Assist", "B  Replace", "C  Robotics", "D  Borders", "E  Slump"], fontsize=10
    )
    ax.xaxis.tick_top()
    ax.tick_params(length=0, pad=7)
    for (i, j), value in np.ndenumerate(z):
        ax.text(
            j,
            i,
            ["−", "·", "+"][value],
            ha="center",
            va="center",
            weight="bold",
            size=15,
            color=INK if value == 1 else "white",
        )
    finish(
        fig,
        "scenarios",
        "How task demand could change under five scenarios",
        "Singapore  /  2027–36  /  Analyst assumptions relative to continuation of current practice",
        "Source: scenario assumptions, report 20.  +  more demand     −  less demand     ·  no clear direction\nSigns are conditional judgements. They have no probability or headcount interpretation.",
    )


if __name__ == "__main__":
    sectors()
    wages()
    vacancies()
    cohorts()
    scenarios()
