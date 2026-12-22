"""Rebuild analytical figures with fixed colour, size and timestamp metadata."""

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import StrMethodFormatter

from .analyse import FAI, JOBS, ROOT, VA

INK, MUTED, BLUE, TEAL, GOLD = "#162b40", "#466478", "#305d9c", "#007264", "#a4541a"


def layout(title, unit, rows=6):
    fig, ax = plt.subplots(figsize=(8, 2.3 + rows * 0.44))
    fig.subplots_adjust(left=0.34, right=0.95, bottom=0.26, top=0.79)
    fig.text(0.04, 0.925, title, size=16, weight="bold", va="center")
    fig.text(0.04, 0.85, unit, size=11, color=MUTED, va="center")
    ax.grid(axis="x", color="#dce4ea", linewidth=0.7)
    ax.tick_params(length=0, pad=7)
    ax.invert_yaxis()
    return fig, ax


def save(fig, name, note, source):
    fig.text(0.04, 0.09, note, size=9.5, color=MUTED)
    fig.text(0.04, 0.04, source, size=9.5, color=MUTED)
    fig.savefig(ROOT / f"figures/industry_{name}.svg", metadata={"Date": None})
    plt.close(fig)


def paired(table, key, earlier, later, title, units, note, source, name):
    fig, ax = layout(title, units, len(table))
    lines = np.arange(len(table))
    ax.hlines(lines, table[earlier], table[later], color="#abbec9", lw=2)
    ax.scatter(table[earlier], lines, s=55, color=BLUE, marker="s", zorder=3, label=earlier[-4:])
    ax.scatter(table[later], lines, s=70, color=GOLD, zorder=3, label=later[-4:])
    labels = table[key].replace({"Information and communications": "Info. and comms."})
    ax.set_yticks(lines, labels)
    ax.set_ylim(len(table) - 0.5, -0.5)
    ax.set_xlim(left=0)
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.legend(
        loc="upper right", bbox_to_anchor=(1, 0.68 if name == "skills" else 0.78), frameon=False
    )
    save(fig, name, note, source)


def draw(data):
    with mpl.rc_context(
        {
            "font.size": 11,
            "font.family": "DejaVu Sans",
            "svg.hashsalt": "industry-v1",
            "text.color": INK,
            "xtick.color": MUTED,
            "ytick.color": INK,
            "axes.axisbelow": True,
            **{f"axes.spines.{s}": False for s in ("top", "bottom", "left", "right")},
        }
    ):
        paired(
            data["ai"].sort_values("posts_2024", ascending=False),
            "sector",
            "posts_2019",
            "posts_2024",
            "Singapore technology ads requiring AI skills",
            "Number of online postings by employer sector, 2019 and 2024",
            "Includes machine learning, computer vision and robotics. Coverage can change.",
            "Source · IMDA, Singapore Digital Economy Report 2025, Fig. 19 (Lightcast).",
            "ai",
        )
        paired(
            data["skills"].sort_values("pct_2024", ascending=False),
            "skill",
            "pct_2019",
            "pct_2024",
            "Singapore technology ads changed their skill mix",
            "Share of technology job postings requiring each skill (%), 2019 and 2024",
            "Skills overlap. Python and SQL baselines use IMDA’s rounded changes.",
            "Source · IMDA, Singapore Digital Economy Report 2025, pp. 23–25 (Lightcast).",
            "skills",
        )
        paired(
            data["adoption"].query("unit == 'sector'"),
            "group",
            "pct_2023",
            "pct_2024",
            "AI adoption among Singapore firms",
            "Share of firms reporting AI use in selected sectors (%), 2023 and 2024",
            "Adoption includes AI embedded in software. No measure of use intensity.",
            "Source · IMDA, Singapore Digital Economy Report 2025, Fig. 8.",
            "adoption",
        )
        panel = data["activity"].query("activity in ['Electronics', 'Precision engineering']")
        fig, axes = plt.subplots(ncols=2, figsize=(8, 5))
        fig.subplots_adjust(left=0.10, right=0.97, bottom=0.30, top=0.71, wspace=0.29)
        fig.text(
            0.04, 0.9, "Electronics and precision engineering in Singapore", size=16, weight="bold"
        )
        fig.text(0.04, 0.81, "EDB project cohorts, 2022–2025", size=11, color=MUTED)
        for ax, field, label in zip(
            axes, [FAI, JOBS], ["Fixed assets (S$ billion)", "Expected jobs (count)"], strict=True
        ):
            for (name, rows), color, marker in zip(
                panel.groupby("activity"), [BLUE, GOLD], ["o", "s"], strict=True
            ):
                ax.plot(
                    rows.cohort,
                    rows[field] / (1000 if field == FAI else 1),
                    marker=marker,
                    lw=2,
                    label=name,
                    color=color,
                )
            ax.set_title(label, fontsize=11)
            ax.tick_params(length=0, pad=6)
            ax.yaxis.grid(True, color="#dce4ea")
            ax.set_xticks([2022, 2023, 2024, 2025])
            ax.set_ylim(bottom=0)
        axes[0].legend(loc="upper left", bbox_to_anchor=(0, -0.22), ncol=2, frameon=False)
        save(
            fig,
            "electronics",
            "Jobs refer to full project implementation. Nominal capital commitments vary with project mix.",
            "Source · Singapore EDB, annual Year in Review releases for 2022–2025, Table A.",
        )
        robots = data["robots"]
        fig, ax = layout(
            "Industrial robot density in selected markets",
            "Operating units per 10,000 manufacturing employees, 2025",
            len(robots),
        )
        ax.barh(
            robots.market,
            robots.iloc[:, 2],
            color=[TEAL if m == "Singapore" else BLUE for m in robots.market],
        )
        ax.set_xlim(0, 1200)
        ax.bar_label(ax.containers[0], padding=5, size=10)
        save(
            fig,
            "robots",
            "The workforce denominator varies with industry mix. The world row is the IFR aggregate.",
            "Source · International Federation of Robotics, 12 November 2026.",
        )
        groups = data["groups"]
        fig, ax = layout(
            "Singapore investment commitments in 2025",
            "Share of each EDB portfolio total by activity (%)",
            6,
        )
        for i, (col, label, colour) in enumerate(
            [(FAI, "Fixed assets", BLUE), (JOBS, "Jobs", TEAL), (VA, "Value added", GOLD)]
        ):
            ax.barh(
                np.arange(3) + 0.23 * (i - 1),
                groups[col + "_share_pct"],
                height=0.195,
                label=label,
                color=colour,
            )
        ax.set_yticks(np.arange(3), groups.activity)
        ax.set_ylim(2.5, -0.5)
        ax.set_xlim(0, 100)
        ax.legend(loc="lower right", frameon=False, fontsize=10)
        save(
            fig,
            "groups",
            "Jobs and value added are expected at implementation. R&D is a separate category.",
            "Source · Singapore EDB, 2025 Year in Review, Table A. Shares computed separately.",
        )
        series = data["commitments"]
        fig, ax = layout(
            "Singapore project cohorts, 2016–2025",
            "Annual change in commitments (%), by year of the later cohort",
            9,
        )
        fig.subplots_adjust(left=0.11, right=0.97, bottom=0.28, top=0.78)
        pos = np.arange(len(series) - 1)
        ax.set_axisbelow(True)
        ax.xaxis.grid(False)
        ax.yaxis.grid(True, color="#dce4ea")
        ax.axhline(0, color=INK, lw=0.8)
        for i, (field, label, colour) in enumerate(
            [(FAI, "Fixed assets", BLUE), (JOBS, "Expected jobs", GOLD)]
        ):
            ax.bar(
                pos + 0.19 * (2 * i - 1),
                series[field + "_yoy_pct"].iloc[1:],
                width=0.35,
                label=label,
                color=colour,
            )
        ax.set_xticks(pos, series.cohort.iloc[1:])
        ax.set_ylim(-50, 100)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, frameon=False)
        save(
            fig,
            "commitments",
            "Fixed assets are nominal. Expected jobs refer to full implementation of each cohort.",
            "Source · Singapore EDB, 2025 Year in Review, Charts 1 and 16.",
        )
        energy = data["energy"]
        fig, axes = plt.subplots(ncols=2, figsize=(8, 4.5))
        fig.subplots_adjust(left=0.07, right=0.97, bottom=0.29, top=0.70, wspace=0.29)
        fig.text(
            0.04, 0.9, "Projected workforce expansion in Singapore energy", size=16, weight="bold"
        )
        fig.text(
            0.04, 0.81, "EMA survey projections over the decade from 2024", size=11, color=MUTED
        )
        for ax, field, label in zip(
            axes,
            ["approx_growth_pct", "approx_additional_workers"],
            ["Workforce growth (%)", "Additional workers (count)"],
            strict=True,
        ):
            ax.bar(["Clean energy", "Power and gas"], energy[field], color=[TEAL, BLUE], width=0.57)
            ax.set_title(label, fontsize=11)
            ax.tick_params(length=0, pad=6)
            ax.yaxis.grid(True, color="#dce4ea")
            ax.set_ylim(0, energy[field].max() * 1.2)
            ax.bar_label(ax.containers[0], padding=4)
        save(
            fig,
            "energy",
            "Approximate published changes from different starting levels. Actual hiring may differ.",
            "Source · Energy Market Authority, 31 October 2025, para. 2.",
        )
