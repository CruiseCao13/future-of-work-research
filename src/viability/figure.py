"""Visualise the timing and funding assumptions without forecast probabilities."""

import matplotlib.pyplot as plt
import pandas as pd


def run():
    d = pd.read_csv("tables/viability_hurdles.csv")
    d = d.query("years==10 and project_gain==0 and shadow==20 and lost==0")
    fig, ax = plt.subplots(figsize=(8, 4.85))
    fig.subplots_adjust(top=0.73, bottom=0.26, left=0.25, right=0.94)
    fig.text(
        0.04,
        0.90,
        "What must a degree add each month?",
        fontsize=18,
        weight="bold",
        color="#163650",
    )
    fig.text(
        0.04,
        0.82,
        "Required extra disposable income over ten years from enrolment · S$ per month",
        fontsize=11,
    )
    for j, (tier, training, overlap) in enumerate(
        [
            ("Local eligible", 24, 6),
            ("Local eligible", 48, 0),
            ("International list", 24, 6),
            ("International list", 48, 0),
        ]
    ):
        r = d[d.tier.eq(tier) & d.training.eq(training) & d.parallel.eq(overlap)].iloc[0]
        ax.plot([r.cash, r.economic], [j, j], color="#b0bfcb", linewidth=3)
        for x, color, dx, label in [
            (r.cash, "#076a77", -10, "Cash only"),
            (r.economic, "#a34a20", 10, "Cash and time"),
        ]:
            ax.scatter(x, j, color=color, s=65, zorder=3, label=label if j == 0 else None)
            ax.annotate(
                f"{x:,.0f}",
                (x, j),
                xytext=(dx, 0),
                textcoords="offset points",
                ha="right" if dx < 0 else "left",
                va="center",
                weight="bold",
                fontsize=11,
                color=color,
            )
    ax.set_yticks(
        range(4), ["Local · 24 months", "Local · 54 months", "List · 24 months", "List · 54 months"]
    )
    ax.set_xlim(0, 1250)
    ax.set_ylim(3.5, -0.5)
    ax.grid(axis="x", color="#e5e9ec")
    ax.tick_params(length=0, pad=7)
    ax.spines[:].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.16), ncol=2, frameon=False)
    fig.text(
        0.04,
        0.06,
        "NUS Statistics AY2027/28 fee schedules · EXP-039 · No lost pay or alternative gains.\nTime valued at S$20 × 960 hours. Local support is conditional. Months include entry delay.",
        fontsize=9,
        color="#314560",
    )
    fig.savefig("figures/viability_cash.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    run()
