"""EXP-023 to EXP-025. Industry cohorts, entry evidence and conditional break-even tests."""

from pathlib import Path
import itertools

import matplotlib.pyplot as plt
import pandas as pd

DATA = Path("data/snapshots")
SG = DATA / "sg-2026-12-22"
HORIZONS = (1, 3, 5, 10, 20)


def survival(data):
    """Implied exit fractions from published rates rounded to one decimal place."""
    base = data.set_index("age")
    assert list(base.index) == list(range(11)) and not base.isna().any().any()
    assert base.loc[0].eq(100).all() and base.diff().iloc[1:].le(0).all().all()
    rows = []
    for name, s in base.items():
        for start, end in [(0, 1), (1, 5), (5, 10), (0, 5), (0, 10)]:
            rows.append(
                {
                    "sector": name,
                    "from_age": start,
                    "to_age": end,
                    "original_remaining_pct": s[end],
                    "conditional_exit_pct": 100 * (1 - s[end] / s[start]),
                    "first_age_below_half": s[s < 50].index.min(),
                }
            )
    return pd.DataFrame(rows)


def hurdle(cost, delay, years, decay):
    """Flat or geometrically decaying gain. Decay is an assumption, not an estimate."""
    if cost < 0 or delay < 0 or years < 0 or not 0 <= decay < 1:
        raise ValueError("Invalid cost, duration or decay")
    active = years * 12 - delay
    if active <= 0:
        return None
    equivalent = sum((1 - decay) ** (m / 12) for m in range(active))
    return cost / equivalent


def thresholds(fees):
    checks = fees.filter(regex=r"^(acceptance|semester\d)_sgd$")
    assert checks.shape[1] == 5 and checks.sum(axis=1).eq(fees.fee_sgd).all()
    rows = []
    for s in fees.itertuples():
        for completion, lag, horizon, fade in itertools.product(
            [s.min_months, s.max_months], (0, 6), HORIZONS, (0, 0.10)
        ):
            # The full-time stress assumes lost monthly cash persists through search.
            for lost in (0, 3000) if s.study == "FT" else (0,):
                delay = completion + lag
                total = s.fee_sgd + delay * lost
                rows.append(
                    dict(
                        programme=s.programme,
                        group=s.group,
                        study=s.study,
                        tuition=s.fee_sgd,
                        months_studying=completion,
                        months_searching=lag,
                        assumed_monthly_cash_lost=lost,
                        horizon_years=horizon,
                        annual_premium_decay=fade,
                        total_at_risk_sgd=total,
                        earning_months=max(0, 12 * horizon - delay),
                        first_month_net_gain_required_sgd=hurdle(total, delay, horizon, fade),
                    )
                )
    return pd.DataFrame(rows)


SCHOOLS = {
    "NUS": "National University of Singapore",
    "NTU": "Nanyang Technological University",
    "SUSS": "Singapore University of Social Sciences",
    "SMU": "Singapore Management University",
    "SIT": "Singapore Institute of Technology",
}

PROGRAMMES = {
    "NUS": [
        "Bachelor of Science (Data Science and Analytics)",
        "Bachelor of Science (Business Analytics)",
        "Bachelor of Computing (Computer Science)",
        "Bachelor of Engineering (Mechanical Engineering)",
        "Bachelor of Engineering (Electrical Engineering)",
        "Bachelor of Engineering (Industrial and Systems Engineering)",
    ],
    "NTU": [
        "Computer Science",
        "Data Science and Artificial Intelligence",
        "Mathematical Sciences",
        "Electrical and Electronic Engineering",
        "Mechanical Engineering",
        "Economics",
    ],
    "SMU": ["Computer Science", "Economics"],
    "SUSS": [
        "Bachelor of Science in Supply Chain Management",
        "Bachelor of Science in Business Analytics",
        "Bachelor of Science in Finance",
    ],
    "SIT": ["Bachelor of Engineering with Honours in Electrical Power Engineering"],
}


def graduates():
    survey = pd.read_csv(SG / "graduates.csv")
    cpi = pd.read_csv(SG / "cpi.csv", index_col=0).loc["All Items"]
    rows = []
    for school, degrees in PROGRAMMES.items():
        for degree, year in itertools.product(degrees, (2022, 2023, 2024)):
            s = survey.loc[
                (survey.university == SCHOOLS[school])
                & (survey.degree.str.strip() == degree)
                & (survey.year == year)
            ]
            assert len(s) <= 1
            row = dict(university=school, programme=degree, year=year, exact_match=len(s))
            if not s.empty:
                r = s.iloc[0]
                gross = float(r.gross_monthly_median)
                row.update(
                    full_time_permanent_pct=float(r.employment_rate_ft_perm),
                    gross_median=gross,
                    gross_2024_sgd=gross * 100 / float(cpi[str(year)]),
                    gross_p25=float(r.gross_mthly_25_percentile),
                    gross_p75=float(r.gross_mthly_75_percentile),
                )
            rows.append(row)
    return pd.DataFrame(rows)


def skill_reach():
    """Count employer segments that retain an independent second source for each label."""
    ads = pd.read_csv("data/processed/hiring_ads.csv")
    terms = pd.read_csv("tables/hiring_taxonomy.csv").skill
    rows = []
    for label, sample in {
        "all": ads,
        "strict": ads[ads.sg_only == 1],
        "technical": ads[ads.technical == 1],
        "exclude_finance": ads[
            ~ads.segment.isin(["Financial technology", "Trading and investment"])
        ],
    }.items():
        eligible = sample.groupby("segment").employer.nunique()
        seen = sample.assign(skill=sample.skills.str.split("|", regex=False)).explode("skill")
        for skill in terms:
            mentions = seen[seen.skill == skill]
            if skill == "AI":
                mentions = mentions[mentions.ai_outside_notice == 1]
            by = mentions.groupby("segment").employer.nunique()
            rows.append(
                dict(
                    sample=label,
                    skill=skill,
                    ads=len(sample),
                    employers=sample.employer.nunique(),
                    segments_available=int((eligible >= 2).sum()),
                    mentions=len(mentions),
                    distinct_employers=mentions.employer.nunique(),
                    segment_count=int((by >= 2).sum()),
                    segment_count_3=int((by >= 3).sum()),
                    segments="|".join(by[by >= 2].index),
                )
            )
    return pd.DataFrame(rows)


def tax_comparison(data):
    """Use the published average personal rate including employee contributions."""
    discrepancy = data.avg_personal_rate_pct - data.income_tax_pct - data.employee_ssc_pct
    assert discrepancy.abs().max() < 0.100001
    y = data.assign(
        after_tax_proxy_ppp_usd=data.gross_ppp_usd * (1 - data.avg_personal_rate_pct / 100)
    )
    rows = []
    for a, b in itertools.combinations(
        y.sort_values("gross_ppp_usd", ascending=False).itertuples(), 2
    ):
        gap = a.after_tax_proxy_ppp_usd - b.after_tax_proxy_ppp_usd
        rows.append(
            dict(
                higher_gross=a.iso,
                lower_gross=b.iso,
                annual_gross_gap=a.gross_ppp_usd - b.gross_ppp_usd,
                annual_after_tax_proxy_gap=gap,
                order_reversed=int(gap < 0),
                monthly_abs_gap_ppp_usd=abs(gap) / 12,
                half_rounding_bound=(a.gross_ppp_usd + b.gross_ppp_usd) * 0.0005 + 1,
            )
        )
    return y, pd.DataFrame(rows)


def intervals(d):
    """Normal intervals on the published interaction estimates, in percentage points."""
    assert d.column.tolist() == list(range(1, 9)) and (d.cluster_se > 0).all()
    return d.assign(
        estimate_pp=100 * d.coefficient,
        low_pp=100 * (d.coefficient - 1.96 * d.cluster_se),
        high_pp=100 * (d.coefficient + 1.96 * d.cluster_se),
    )


def draw(cohort, op, payback):
    colours = ["#006A71", "#9F4C10", "#364688"]

    def style(ax):
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_axisbelow(True)

    fig, ax = plt.subplots(figsize=(8, 4.6))
    for i, (mode, sample) in enumerate(op.groupby("fixed_effects", sort=False)):
        ax.errorbar(
            sample.estimate_pp,
            [3 - j + (0.10 if i == 0 else -0.10) for j in range(4)],
            xerr=196 * sample.cluster_se,
            fmt="o" if i == 0 else "s",
            color=colours[i],
            label=mode + " fixed effects",
            capsize=3,
        )
    ax.set_yticks([3, 2, 1, 0], ["All ages", "16–20", "21–25", "26+"])
    ax.set(
        xlabel="Change in occupational and industry persistence (percentage points)",
        title="US telephone operators • outcomes at the next census",
    )
    ax.set_ylabel("Age at initial census")
    ax.axvline(0, color="#26364c", lw=1)
    ax.set_ylim(-0.9, 3.5)
    ax.legend(ncol=2, loc="lower left", frameon=False, fontsize=9)
    ax.grid(axis="x", alpha=0.20)
    style(ax)
    fig.subplots_adjust(left=0.17, right=0.96, bottom=0.29, top=0.88)
    fig.text(
        0.06,
        0.055,
        "Source   Feigenbaum and Gross (2024), Table VI A, pp. 1918–20. US cutovers, 1920–40.\n"
        "Conditional on continued work. Approximate 95% intervals from rounded city-clustered errors.",
        fontsize=9,
    )
    fig.savefig("figures/mobility_operators.png", dpi=160)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 4.6))
    for name, color in zip(["private", "information", "manufacturing"], colours):
        ax.plot(cohort.age, cohort[name], color=color, label=name.title(), lw=2.2, marker="o", ms=3)
    ax.set(
        xlabel="Years since March 2013",
        ylabel="Still operating (%)",
        ylim=(0, 105),
        title="Survival of US private establishments born in March 2013",
    )
    ax.legend(loc="lower left", frameon=False, fontsize=9, ncol=3)
    style(ax)
    ax.grid(axis="y", alpha=0.22)
    fig.subplots_adjust(left=0.12, right=0.97, bottom=0.25, top=0.89)
    fig.text(
        0.075,
        0.05,
        "Source   US Bureau of Labor Statistics, Business Employment Dynamics, March observations 2013–23.\n"
        "Private includes all sectors. The unit is an establishment, which may belong to a larger firm.",
        fontsize=9,
    )
    fig.savefig("figures/mobility_survival.png", dpi=160)
    plt.close(fig)
    fig, axes = plt.subplots(1, 2, figsize=(10, 5), sharey=True)
    subset = payback.query(
        "study=='PT' and months_studying==24 and months_searching==0 and annual_premium_decay==0"
    )
    for ax, (programme, part) in zip(axes, subset.groupby("programme", sort=False)):
        for idx, (group, g) in enumerate(part.groupby("group", sort=False)):
            ax.bar(
                [x + idx * 0.26 for x in range(4)],
                g.dropna().first_month_net_gain_required_sgd,
                width=0.24,
                color=colours[idx],
                label=group,
            )
        ax.set_xticks([x + 0.26 for x in range(4)], ["3", "5", "10", "20"])
        ax.set(
            title="MSc "
            + ("Data Science and Machine Learning" if programme == "DSML" else programme),
            xlabel="Years from enrolment",
        )
        style(ax)
        ax.grid(axis="y", alpha=0.2)
    axes[0].set_ylabel("Monthly cash gain needed (SGD)")
    axes[0].legend(frameon=False, fontsize=9)
    fig.subplots_adjust(wspace=0.1, bottom=0.26, top=0.78, left=0.09, right=0.98)
    fig.suptitle(
        "Tuition recovery after two years of part-time study in Singapore", fontsize=14, y=0.94
    )
    fig.text(
        0.07,
        0.07,
        "Source   NUS fee schedules, AY2027/28 regular admission, published discounts for eligible students.\n"
        "Tuition only, no delay after study, constant net gains. A one-year horizon leaves no repayment months.",
        fontsize=9,
    )
    fig.savefig("figures/mobility_time.png", dpi=170)
    plt.close(fig)


def run():
    cohort = pd.read_csv(DATA / "mobility_survival.csv")
    payback = thresholds(pd.read_csv(DATA / "mobility_fees.csv"))
    tax, gaps = tax_comparison(pd.read_csv(DATA / "mobility_tax.csv"))
    op = intervals(pd.read_csv(DATA / "mobility_operator.csv"))
    for name, data in dict(
        operators=op,
        exits=survival(cohort),
        hurdles=payback,
        programmes=graduates(),
        reach=skill_reach(),
        tax=tax,
        contrasts=gaps,
    ).items():
        data.to_csv(f"tables/mobility_{name}.csv", index=False, float_format="%.6f")
    draw(cohort, op, payback)


if __name__ == "__main__":
    run()
