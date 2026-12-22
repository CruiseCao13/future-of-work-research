"""Recreate labelled figures for the opportunity experiments."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

INK = "#17334d"
GREEN = "#007868"
GOLD = "#a34a12"


def start(height, title, subtitle):
    fig, ax = plt.subplots(figsize=(9.4, height))
    fig.text(0.04, 0.933, title, size=17, weight="bold", color=INK)
    fig.text(0.04, 0.872, subtitle, size=11, color=INK)
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=10, colors=INK)
    return fig, ax


def save(fig, name, note):
    fig.text(0.04, 0.035, note, size=9, color=INK, linespacing=1.4)
    fig.savefig("figures/opportunity_" + name + ".png", dpi=165)
    plt.close(fig)


def run():
    df = pd.read_csv("tables/opportunity_awards.csv").iloc[1:].sort_values("awards")
    fig, ax = start(
        6.5,
        "What remains when the largest buyer leaves?",
        "Singapore open tenders with award status, April 2021 to March 2026",
    )
    fig.subplots_adjust(left=0.26, right=0.94, bottom=0.22, top=0.82)
    ax.grid(axis="x", color="#e3e9ee")
    ax.barh(df.topic, df.without_largest, color=GREEN, label="Other buyers")
    ax.barh(
        df.topic,
        df.awards - df.without_largest,
        left=df.without_largest,
        color="#adc6da",
        label="Largest buyer",
    )
    for i, v in enumerate(df.awards):
        ax.text(v + 0.65, i, str(v), va="center", color=INK)
    ax.set_xlim(0, 61)
    ax.legend(ncols=2, bbox_to_anchor=(0.93, -0.08), loc="upper right", frameon=False)
    save(
        fig,
        "awards",
        "Source: Singapore MOF, Government Procurement via GeBIZ. Distinct tender numbers.\nLiteral topic screens overlap. A zero means no phrase match. Awards can bundle several services.",
    )
    fig, ax = start(
        5.8,
        "High relative energy use often persists",
        "Next-year share in the upper quartile of energy intensity, by building use and size",
    )
    fig.subplots_adjust(left=0.10, right=0.95, bottom=0.28, top=0.80)
    d = pd.read_csv("tables/opportunity_energy.csv").query(
        "vintage==2020 and grouping=='function+size'"
    )
    ax.grid(axis="y", color="#e3e9ee")
    x = np.arange(3)
    for values, offset, label, col in [
        (d.peer_rate, -0.18, "All paired observations", INK),
        (d.precision, 0.18, "Previously high", GREEN),
    ]:
        bars = ax.bar(x + offset, 100 * values, width=0.34, label=label, color=col)
        ax.bar_label(bars, fmt="%.1f%%", padding=4)
    ax.set_xticks(
        x, [f"{r.from_year} to {r.from_year + 1}   (n = {r.pairs})" for r in d.itertuples()]
    )
    ax.set_ylim(0, 108)
    ax.set_yticks(range(0, 101, 25), [f"{s}%" for s in range(0, 101, 25)])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), frameon=False, ncols=2)
    save(
        fig,
        "energy",
        "Source: BCA 2020 building energy file. Use and size groups need 20 observations per year.\nRetrospective within-file screen. High intensity does not measure waste or achievable savings.",
    )
    fig, ax = start(
        6,
        "How much would a longer qualification have to add?",
        "Required monthly gain over staying, at ten years from the decision (S$)",
    )
    fig.subplots_adjust(left=0.22, right=0.94, bottom=0.29, top=0.80)
    a = pd.read_csv("tables/opportunity_thresholds.csv").query("years==10").iloc[1:]
    b = pd.read_csv("tables/opportunity_alternative.csv").query("years==10")
    y = np.arange(3)
    for data, dy, label, c in [
        (a.hurdle, 0.17, "Recover time and fees", INK),
        (b.required_over_stay, -0.17, "Match the shorter route", GOLD),
    ]:
        bars = ax.barh(y + dy, data, height=0.30, label=label, color=c)
        ax.bar_label(bars, fmt="%.0f", padding=4)
    ax.set_yticks(y, ["Applied course", "MSc supported", "MSc list fee"])
    ax.set_xlim(0, 2150)
    ax.grid(axis="x", color="#e3e9ee")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.12), ncols=2, frameon=False)
    save(
        fig,
        "returns",
        "Source: NUS Statistics fees for AY2027/28 and EXP-028 assumptions. No observed returns.\nWork sample assumes SGD 500 extra per month after month six. Study time valued at SGD 20 per hour.",
    )


if __name__ == "__main__":
    run()
