"""Show what a planner would need to measure before paying for a new review rule."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def run():
    rows = pd.read_csv("tables/stock_contrasts.csv").set_index("policy")
    fig, ax = plt.subplots(figsize=(8, 5.1))
    fig.subplots_adjust(left=0.16, right=0.94, top=0.73, bottom=0.29)
    fig.text(
        0.05,
        0.9,
        "When does a weekly review cost less?",
        weight="bold",
        fontsize=17,
        color="#163650",
    )
    fig.text(
        0.05,
        0.82,
        "Simulated cost difference against a four-week review without safety stock",
        fontsize=11,
    )
    p = np.linspace(0.05, 0.40, 101)
    row = rows.loc["weekly"]
    y = row.added_regular - p * row.avoided_rush_value
    ax.axhline(0, linewidth=1, color="#647381")
    ax.plot(p * 100, y, color="#076a77", linewidth=3)
    ax.scatter(row.premium_at_parity * 100, 0, s=60, color="#aa4824", zorder=4)
    ax.annotate(
        f"Parity at {row.premium_at_parity * 100:.1f}%",
        (row.premium_at_parity * 100, 0),
        xytext=(12, 18),
        textcoords="offset points",
        color="#aa4824",
        weight="bold",
        fontsize=11,
    )
    ax.text(0.11, 0.12, "Weekly costs less", transform=ax.transAxes, fontsize=10, color="#076a77")
    ax.text(0.63, 0.84, "Weekly costs more", transform=ax.transAxes, fontsize=10, color="#444")
    ax.set_xlim(5, 40)
    ax.set_ylim(-5000, 5500)
    ax.set_xlabel("Emergency premium (% of each part’s proxy value)", labelpad=7)
    ax.set_ylabel("Difference (index units)", labelpad=7)
    ax.grid(axis="y", color="#e3e8ea")
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=5)
    fig.text(
        0.05,
        0.055,
        "B2B-Parts-Rec v1 · Masked weeks 209–312 · EXP-044 · 2,694 industrial parts\nWeekly rule includes a buffer. Fixed orders and two-week lead time. One index unit equals\nthe median part price proxy. Emergency terms and stock paths are simulated.",
        fontsize=9,
        color="#314560",
    )
    fig.savefig("figures/stock_threshold.png", dpi=165)
    plt.close(fig)


if __name__ == "__main__":
    run()
