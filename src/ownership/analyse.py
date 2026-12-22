"""Inspect employment, enterprise survival and the residual after replacing an owner."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt
import pandas as pd

DATA = Path("data/snapshots")
TABLES = Path("tables")


def read(key):
    return pd.read_csv(DATA / f"ownership_{key}.csv")


def save(frame, key):
    frame.to_csv(TABLES / f"ownership_{key}.csv", index=False, float_format="%.6f")


def map_paths():
    """Analogues use different units. Never calculate income flows between these tables."""
    links = pd.read_csv("data/metadata/ownership_map.csv", dtype={"io": str})
    income = pd.read_csv(TABLES / "markets_distribution.csv", dtype={"code": str})
    use = pd.read_csv(TABLES / "markets_customers.csv")
    use["code"] = use["product"].str[:3]
    wages = pd.read_csv(TABLES / "sg_wages.csv")
    pay = {f"mthly_gross_wage_{k}_pctile": f"gross_month_p{k}" for k in (25, 50, 75)}
    labels = links[["path", "io", "occupation"]].rename(columns={"io": "code"})
    for key, fields, data in [
        ("code", ["industry", "compensation_m", "employee_pct", "surplus_m"], income),
        ("code", ["largest_industry", "largest_pct", "hhi"], use),
        ("occupation", list(pay), wages),
    ]:
        labels = labels.merge(data[[key, *fields]], on=key, validate="one_to_one")
    assert len(labels) == len(links) == 7
    save(labels.rename(columns=pay), "paths")


def accounts():
    a = read("firm")
    assert a.revenue.sub(a.cost_sales).eq(a.gross).all()
    a["wc_cash"] = a.wc_receivables + a.wc_contract_inventory + a.wc_payables
    assert (a.fund_before_wc + a.wc_cash == a.fund_after_wc).all()
    assert (
        a.fund_after_wc - a.interest_paid + a.interest_received - a.tax_paid == a.operating_cash
    ).all()
    a["personnel"] = a.compensation + a.shares + a.provident + a.personnel_other
    a["sales_growth_pct"] = 100 * a.revenue.pct_change()
    a["gross_pct"] = 100 * a.gross / a.revenue
    a["operating_pct"] = 100 * a.operating / a.revenue
    a["cash_after_purchases"] = a.operating_cash - a.ppe_cash - a.intangibles_cash
    a["invested_proxy"] = a.equity + a.loans + a.leases - a.cash
    a["return_proxy_pct"] = (
        100 * a.operating * (1 - a.tax / a.pbt) / a.invested_proxy.rolling(2).mean()
    )
    save(a, "cash")
    t = read("transfers")
    assert (t.assets - t.liabilities + t.goodwill == t.consideration).all()
    t["relationships_pct"] = 100 * t.customer_relationships / t.consideration
    t["goodwill_pct"] = 100 * t.goodwill / t.consideration
    save(t, "deals")


def replace():
    """Trial limits using nominal wage anchors, without assuming a sale or paid leave."""
    wage = pd.read_csv(TABLES / "sg_wages.csv").set_index("occupation")
    rows = []
    for percentile in [25, 50, 75]:
        gross = wage[f"mthly_gross_wage_{percentile}_pctile"]
        for hours in [120, 160]:
            sales = gross["technical sales professional"] / hours
            delivery = gross["statistical officer/data analyst"] / hours
            for contacts in [10, 30]:
                acquisition = contacts * 0.5 * sales
                rows.append(
                    dict(
                        wage_percentile=percentile,
                        productive_hours=hours,
                        attempts=contacts,
                        deliveries=0,
                        hours_per_delivery=None,
                        price=None,
                        cash=-50,
                        labour_proxy=acquisition,
                        residual=-50 - acquisition,
                        minimum_price=None,
                    )
                )
                for repetitions in [1, 2, 4, 12]:
                    for effort in [3, 8]:
                        for price in [250, 500]:
                            uncosted = repetitions * (price - 20) - 50
                            labour = acquisition + effort * repetitions * delivery
                            rows.append(
                                dict(
                                    wage_percentile=percentile,
                                    productive_hours=hours,
                                    attempts=contacts,
                                    deliveries=repetitions,
                                    hours_per_delivery=effort,
                                    price=price,
                                    cash=uncosted,
                                    labour_proxy=labour,
                                    residual=uncosted - labour,
                                    minimum_price=(labour + 50) / repetitions + 20,
                                )
                            )
    save(pd.DataFrame(rows), "replacement")


def transitions():
    flows = read("canada")
    assert flows.filter(regex="^from_").sum(axis=1).sub(100).abs().max() < 0.002
    assert flows.filter(regex="^to_").sum(axis=1).sub(100).abs().max() < 0.002
    flows["via_pay_per_100k_population"] = 10 * flows.entry_pct_prior_population * flows.from_wages
    save(flows, "flows")
    cohort = read("csp").query("start == 'Nonemployer'")
    total = cohort.total.sum()
    crossed = cohort.loc[cohort.ever_employer.eq(1)].iloc[0]
    both = crossed.active_at_end
    rates = [
        ("Reached employer status", crossed.total, total),
        ("Active at end", cohort.active_at_end.sum(), total),
        ("Reached employer status and active at end", both, total),
        ("Active at end among movers", both, crossed.total),
        ("Reached employer status among those active at end", both, cohort.active_at_end.sum()),
    ]
    staged = pd.DataFrame(rates, columns=["condition", "count", "base"])
    staged["pct"] = 100 * staged["count"] / staged.base
    save(staged, "hiring")
    s = read("matched")
    s["hired_and_survived_pct_of_nonemployers"] = (
        100 * s.nonemployer_to_employer_survived_pct / s.started_nonemployer_pct
    )
    save(s, "capital")
    d = read("departures")
    d["scaled_pct"] = 10000 * d.estimate / (d.comparison_mean * d.ownership_pct)
    d["low_usd_per_worker"] = d.estimate - 1.96 * d.se
    d["high_usd_per_worker"] = d.estimate + 1.96 * d.se
    save(d, "departures")


def survival():
    d = read("uk")
    for k in range(1, 6):
        d[f"active_pct_{k}"] = 100 * d[f"y{k}"] / d.births
    d["lost_after_three_pct"] = 100 * (1 - d.y5 / d.y3)
    market = d.query("sic == 'Total'").set_index("cohort").active_pct_5
    d["vs_economy_pp"] = d.active_pct_5 - d.cohort.map(market)
    save(d, "survival")
    return d


def figure(d):
    # Long labels stay horizontal. Compare cohort contrasts on the same 0 to 100 scale.
    names = {
        "Total": "All activities",
        "331": "Machinery and metal repair",
        "332": "Industrial installation",
        "466": "Machinery wholesale",
        "522": "Transport support",
        "620": "Programming and consulting",
        "631": "Hosting and web portals",
        "712": "Technical testing",
        "951": "Computer and telecom repair",
    }
    fig, ax = plt.subplots(figsize=(8.6, 5.3))
    fig.subplots_adjust(left=0.36, bottom=0.26, top=0.81, right=0.95)
    fig.text(
        0.035,
        0.92,
        "How many registered enterprises were still active after five years?",
        weight="bold",
        fontsize=13,
    )
    for i, (cohort, col, shape) in enumerate(
        [(2014, "#193756", "o"), (2019, "#b34712", "s"), (2020, "#087c70", "^")]
    ):
        sample = d.query("cohort == @cohort").set_index("sic").loc[list(names)]
        ax.scatter(
            sample.active_pct_5,
            [y + (i - 1) * 0.22 for y in range(len(names))],
            label=f"Born in {cohort}",
            marker=shape,
            color=col,
            s=33,
        )
    ax.set_yticks(range(len(names)), list(names.values()))
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of births active at year five (%)")
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#d9dfe6")
    ax.spines[:].set_visible(False)
    ax.legend(ncols=3, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 0.99))
    fig.text(
        0.035,
        0.073,
        "UK Office for National Statistics · Business demography, Table 5.2a · 2019, 2024 and 2025 editions",
        fontsize=9,
    )
    fig.text(
        0.035,
        0.029,
        "Selected SIC 2007 groups. Turnover or employment qualifies. Counts rounded to five. No earnings test.",
        fontsize=9,
    )
    fig.savefig("figures/ownership_survival.png", dpi=165, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    map_paths()
    accounts()
    replace()
    transitions()
    figure(survival())
