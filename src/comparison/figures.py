"""Rebuild the comparison figures with fixed colours, labels and scales."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .singapore import wage_links, MEDIAN
from .analyse import TABLES, read

NAVY = "#152e49"
TEAL = "#007268"
OCHRE = "#b34b0d"
GRAY = "#536877"
plt.rcParams.update(
    {
        "font.size": 11,
        "text.color": NAVY,
        "axes.labelcolor": GRAY,
        "xtick.color": NAVY,
        "ytick.color": NAVY,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.grid": False,
        "axes.axisbelow": True,
    }
)


def start(title, sub, height=5.5):
    fig, ax = plt.subplots(figsize=(9, height))
    fig.subplots_adjust(left=0.10, right=0.95, bottom=0.23, top=0.78)
    fig.text(0.055, 0.90, title, weight="bold", fontsize=17)
    fig.text(0.055, 0.835, sub, fontsize=11, color=GRAY)
    ax.tick_params(length=0)
    return fig, ax


def save(fig, name, source, notes):
    fig.text(0.055, 0.084, source, fontsize=9, color=GRAY)
    fig.text(0.055, 0.043, notes, fontsize=9, color=GRAY)
    fig.savefig(
        Path("figures") / f"comparison_{name}.png",
        dpi=180,
        metadata={"Software": "Future of Work Research"},
    )
    plt.close(fig)


def cycle():
    w = read("wdi")
    fig, ax = start(
        "Employment recovered at different speeds",
        "Change in employment-to-population ratio, ages 15+  ·  percentage points from 2019",
    )
    for iso, color in [("WLD", NAVY), ("SGP", TEAL), ("USA", OCHRE)]:
        v = w[w.iso == iso].set_index("year").employment_ratio_pct
        v = v - v.loc[2019]
        ax.plot(v.index, v, color=color, lw=2.2, marker="o", ms=5)
        ax.text(
            2025.13,
            v.loc[2025],
            iso + " " + f"{v.loc[2025]:+.2f}",
            color=color,
            va="center",
            weight="bold",
        )
    ax.set_xlim(2015.8, 2026.5)
    ax.set_xticks(range(2016, 2026))
    ax.axhline(0, color=GRAY, lw=1, zorder=0)
    ax.grid(axis="y", color="#e6eaef")
    save(
        fig,
        "cycle",
        "Source   World Bank WDI  ·  SL.EMP.TOTL.SP.ZS  ·  ILO modelled estimates  ·  December 2026 vintage",
        "Annual data. WLD is the published world aggregate. The ratio can change when the population mix shifts.",
    )


def prices():
    v = (
        read("markets", TABLES)
        .query('iso in ["SGP","USA","DEU","CHE","KOR","JPN","CHN","MYS","GBR","AUS","IND","HKG"]')
        .sort_values("relative_price_pct")
    )
    fig, ax = start(
        "Moving a wage across borders changes its meaning",
        "Household consumption price level in 2025  ·  United States = 100",
        6.1,
    )
    y = np.arange(len(v))
    fig.subplots_adjust(left=0.26, right=0.92, bottom=0.16, top=0.78)
    ax.barh(
        y,
        v.relative_price_pct,
        color=[TEAL if key == "SGP" else NAVY for key in v.iso],
        height=0.65,
    )
    ax.set_yticks(y, v.economy.replace("Hong Kong SAR, China", "Hong Kong"))
    for i, a in enumerate(v.relative_price_pct):
        ax.text(a + 1.6, i, f"{a:.1f}", va="center", fontsize=10)
    ax.set_xlim(0, 145)
    ax.set_xticks([])
    save(
        fig,
        "prices",
        "Source   World Bank WDI  ·  PA.NUS.PRVT.PP and PA.NUS.FCRF  ·  selected markets",
        "100 × private consumption PPP / annual exchange rate. Includes NPISHs. Excludes personal tax and housing adjustments.",
    )


def ranks():
    matrix = read("sensitivity", TABLES).set_index("nem")
    labels = {
        "49-9051": "Power-line installation",
        "49-9041": "Machinery mechanics",
        "15-1252": "Software development",
        "15-2051": "Data science",
        "17-2112": "Industrial engineering",
        "15-2031": "Operations research",
        "15-2041": "Statistics",
        "15-1251": "Computer programming",
    }
    values = matrix.loc[
        list(labels),
        ["balanced_rank", "pay_rank", "entry_rank", "expansion_rank", "observed_rank", "flat_rank"],
    ]
    fig, ax = start(
        "Rankings change with the question",
        "US occupations  ·  rank among 115 eligible categories  ·  darker cells indicate higher positions",
        5.7,
    )
    fig.subplots_adjust(left=0.30, right=0.97, bottom=0.17, top=0.705)
    ax.imshow(values, cmap="Blues_r", vmin=1, vmax=115, aspect="auto")
    ax.set_yticks(range(len(labels)), labels.values())
    ax.set_xticks(range(6), ["Equal", "Pay", "Entry", "Growth", "Base", "Flat"])
    ax.xaxis.tick_top()
    for (i, j), x in np.ndenumerate(values.to_numpy()):
        ax.text(
            j,
            i,
            str(x),
            ha="center",
            va="center",
            fontweight="bold",
            color="white" if x <= 55 else NAVY,
        )
    save(
        fig,
        "ranks",
        "Source   BLS Table 1.2  ·  2025 wages and typical entry conditions  ·  2025–35 projected growth and openings",
        "Base omits forecasts. Flat holds net growth at zero with implied separations fixed. Illustrative preferences only.",
    )


def transitions():
    v = read("transitions", TABLES).dropna(subset=["largest_gap"]).sort_values("largest_gap")
    fig, ax = start(
        "Which skills differ most between occupations?",
        "Largest increase in importance, destination minus origin  ·  1–5 scale points",
        6.2,
    )
    fig.subplots_adjust(left=0.485, right=0.93, bottom=0.20, top=0.78)
    y = np.arange(len(v))
    ax.barh(y, v.largest_gap, color=TEAL, height=0.63)
    ax.set_yticks(y, v.path, fontsize=10)
    for i, x in enumerate(v.largest_gap):
        ax.text(x + 0.045, i, f"{x:.2f}", va="center", fontsize=10)
    ax.set_xlim(0, 2.8)
    ax.set_xticks([0, 0.5, 1, 1.5, 2, 2.5])
    ax.grid(axis="x", color="#e6eaef")
    save(
        fig,
        "transfers",
        "Source   O*NET® 31.1 Database  ·  USDOL/ETA  ·  CC BY 4.0  ·  project calculations across 35 skills",
        "US occupation proxies, mixed rating years. Statistics to risk lacks a skills profile. Differences do not measure training time.",
    )


def singapore():
    labels = wage_links()
    fig, ax = start(
        "A common code can hide a wide pay range",
        "Singapore  ·  median gross monthly wages by occupation, SGD  ·  June 2025",
        6.2,
    )
    fig.subplots_adjust(left=0.405, right=0.88, bottom=0.21, top=0.79)
    ticks = []
    names = []
    for i, (code, color) in enumerate([("2141", TEAL), ("2120", NAVY)]):
        rows = labels[labels.isco_08.eq(code)].sort_values(MEDIAN)
        for _, r in rows.iterrows():
            pos = len(ticks) + i * 0.75
            ticks.append(pos)
            names.append(r.occ_desc.capitalize())
            ax.barh(pos, r[MEDIAN], height=0.62, color=color)
            ax.text(r[MEDIAN] + 180, pos, f"{r[MEDIAN]:,}", va="center", weight="bold", color=color)
    ax.set_yticks(ticks, names, fontsize=10.5)
    ax.set_xlim(0, 11400)
    ax.set_xticks([])
    for code, y, color in [("2141", 2, TEAL), ("2120", 7.25, NAVY)]:
        ax.text(
            12100,
            y,
            "ISCO " + code,
            rotation=90,
            color=color,
            ha="center",
            va="center",
            fontsize=10,
            weight="bold",
        )
    save(
        fig,
        "ssoc",
        "Sources   Singapore MOM, Resident Occupational Wages  ·  SingStat, SSOC 2024 to ISCO-08",
        "Two selected groups. Covered private establishments with 25+ employees. Bonuses excluded. No pooling across labels.",
    )


if __name__ == "__main__":
    cycle()
    prices()
    ranks()
    transitions()
    singapore()
