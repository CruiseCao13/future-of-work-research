"""Recompute three descriptive experiments from frozen national and firm accounts."""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt

DATA = Path("data/snapshots")
OUT = Path("tables")
ALIASES = {
    "Financial & Insurance Services": "Finance & Insurance",
    "Real Estate Services": "Real Estate",
}


def load(key):
    return pd.read_csv(DATA / f"markets_{key}.csv")


def write(frame, key):
    frame.to_csv(OUT / f"markets_{key}.csv", float_format="%.6f", index=False)


def distribution():
    a = load("accounts")
    residual = a.value_added_m - a.compensation_m - a.net_tax_m - a.surplus_m
    assert a.value_added_m.gt(0).all() and residual.abs().max() < 0.00021
    assert a.groupby("industry").year.nunique().eq(2).all() and len(a) == 214
    a["employee_pct"] = 100 * a.compensation_m / a.value_added_m
    a["surplus_pct"] = 100 * a.surplus_m / a.value_added_m
    a["va_input_pct"] = 100 * a.value_added_m / a.inputs_m
    head = a[a.year == 2019].set_index("industry")
    end = a[a.year == 2023].set_index("industry")
    z = end.drop(columns="year").join(
        head[
            ["employee_pct", "surplus_pct", "value_added_m", "compensation_m", "surplus_m"]
        ].add_suffix("_2019")
    )
    z["employee_pp"] = z.employee_pct - z.employee_pct_2019
    z["surplus_pp"] = z.surplus_pct - z.surplus_pct_2019
    z["rising_compensation"] = z.compensation_m > z.compensation_m_2019
    z["rising_va"] = z.value_added_m > z.value_added_m_2019
    z["both_surpluses_positive"] = (z.surplus_m > 0) & (z.surplus_m_2019 > 0)

    def omitted_share(comp, va):
        return 100 * (comp.sum() - comp) / (va.sum() - va)

    z["change_excluding_industry_pp"] = omitted_share(
        z.compensation_m, z.value_added_m
    ) - omitted_share(z.compensation_m_2019, z.value_added_m_2019)
    z["code"] = z.index.str[:3]
    return z.reset_index()


def reallocation(d):
    """Exact midpoint decomposition, reweighting within each retained industry set."""
    frames = []
    for label, subset in [
        ("all", d),
        ("positive_surplus", d[d.both_surpluses_positive]),
        ("no_dwellings", d[d.code != "079"]),
        ("no_shipping_wholesale", d[~d.code.isin(["054", "057"])]),
    ]:
        q = subset[["code", "industry"]].copy()
        w1 = subset.value_added_m / subset.value_added_m.sum()
        w0 = subset.value_added_m_2019 / subset.value_added_m_2019.sum()
        q["universe"] = label
        q["base_pct"] = w0 * subset.employee_pct_2019
        q["end_pct"] = w1 * subset.employee_pct
        q["within_pp"] = (w0 + w1) * subset.employee_pp / 2
        q["mix_pp"] = (w1 - w0) * (subset.employee_pct + subset.employee_pct_2019) / 2
        frames.append(q)
    return pd.concat(frames, ignore_index=True)


def case_audit():
    ads = pd.read_csv("data/processed/hiring_ads.csv")
    review = pd.read_csv("data/metadata/markets_review.csv")
    audit = review.merge(
        ads[["ad_id", "url", "title", "sg_only", "experience_floor_mention"]],
        on="ad_id",
        how="left",
        validate="1:1",
    )
    assert audit.url.notna().all()
    audit["field_floor_status"] = np.select(
        [
            audit.field_min_years.isna(),
            audit.experience_floor_mention.isna(),
            audit.experience_floor_mention.eq(audit.field_min_years),
        ],
        ["unscored", "missed", "agrees"],
        default="different scope",
    )
    return audit


def customers():
    s = load("domestic").set_index("product")
    x = s[[f"{i:03}" for i in range(1, 108)]]
    assert (x.columns == s.index.str[:3]).all() and x.min().min() >= 0
    # Up to 107 independently rounded four-decimal purchases plus the published row sum.
    assert (x.sum(axis=1) - s.published_total_m).abs().max() < 0.00541
    out = []
    for k, (name, row) in enumerate(x.iterrows()):
        total = row.sum()
        outside = row.drop(row.index[k])
        remain = outside.sum()
        j = int(row.argmax())
        out.append(
            dict(
                product=name,
                intermediate_m=total,
                fixed_capital_m=s.fixed_capital_m.loc[name],
                largest_industry=s.index[j] if total else None,
                largest_pct=row.max() / total * 100 if total else None,
                same_industry_pct=row.iloc[k] / total * 100 if total else None,
                hhi=((row / total) ** 2).sum() if total else None,
                after_largest_m=total - row.max(),
                outside_m=remain,
                outside_hhi=((outside / remain) ** 2).sum() if remain else None,
                largest_external=s.index[int(outside.idxmax()) - 1] if remain else None,
                outside_largest_pct=outside.max() / remain * 100 if remain else None,
            )
        )
    return pd.DataFrame(out)


def sectors():
    annual = load("annual").set_index(["sector", "year"])
    annual["employee_pct"] = 100 * annual.compensation_m / annual.value_added_m
    cpi = pd.read_csv(DATA / "sg-2026-12-22" / "cpi.csv", index_col=0).loc["All Items"]
    selected = pd.read_csv(OUT / "sg_sectors.csv")
    out = []
    for row in selected.itertuples():
        label = ALIASES.get(row.sector, row.sector)
        if label == "Public Administration & Education":
            continue
        q = annual.loc[label]
        assert q.index.tolist() == list(range(2016, 2026))
        for start in [2019, 2022]:
            net = row.net_2023_25 + (row.net_2020_22 if start == 2019 else 0)
            series = q.loc[start + 1 : 2025, "productivity_growth_pct"]
            assert series.notna().all()
            productivity = 100 * ((series / 100 + 1).prod() - 1)
            lower = 100 * ((1 + (series - 0.05) / 100).prod() - 1)
            ratio = q.loc[2025, "compensation_m"] / q.loc[start, "compensation_m"]
            real_comp = 100 * (ratio * float(cpi[str(start)]) / float(cpi["2025"]) - 1)
            diff = q.loc[2025, "employee_pct"] - q.loc[start, "employee_pct"]
            growth = min(net, productivity, real_comp, diff) > 0
            out.append(
                dict(
                    sector=label,
                    start=start,
                    end=2025,
                    net_employment=net,
                    real_va_worker_pct=productivity,
                    real_compensation_pct=real_comp,
                    employee_pct=q.loc[2025, "employee_pct"],
                    employee_pp=diff,
                    vacancies_sep25=row.q3_2025,
                    vacancies_sep26=row.q3_2026,
                    jointly_positive=growth,
                    low_real_va_worker_pct=lower,
                    no_share_filter=min(net, productivity, real_comp) > 0
                    and row.q3_2026 > row.q3_2025,
                    with_vacancies=growth and row.q3_2026 > row.q3_2025,
                )
            )
    return pd.DataFrame(out)


def services():
    observations = (
        load("services")
        .dropna(subset=["establishments", "revenue_m", "surplus_m"])
        .set_index(["ssic", "year"])
    )
    base, mid, end = [observations.xs(y, level="year") for y in (2019, 2022, 2024)]
    assert (base.establishments > 0).all() and (base.revenue_m > 0).all()
    s = end[["establishments", "revenue_m", "surplus_m"]].copy()
    for year, f in [(2019, base), (2022, mid)]:
        for col in ["establishments", "revenue_m", "surplus_m"]:
            s[f"{col}_{year}"] = f[col]
        s[f"more_units_sales_{year}"] = (s.establishments > f.establishments) & (
            s.revenue_m > f.revenue_m
        )
        s[f"lower_surplus_{year}"] = s.surplus_m < f.surplus_m
    s["surplus_revenue_pct"] = 100 * s.surplus_m / s.revenue_m
    return s.reset_index()


def operator():
    f = load("operator")
    f["gross_pct"] = 100 * (1 - f.cost_of_revenue / f.revenue)
    f["operating_pct"] = 100 * f.operating_income / f.revenue
    f["before_impairment_pct"] = 100 * (f.operating_income + f.impairment) / f.revenue
    f["other_ppe_pct"] = 100 * f.other_ppe / f.revenue
    f["remaining_cash"] = f.operating_cash - f.other_ppe
    f["after_real_estate"] = f.remaining_cash - f.real_estate
    return f


def pathways(d, b):
    mapping = pd.read_csv("data/metadata/markets_scope.csv", dtype={"io": "string"})
    wages = pd.read_csv(OUT / "sg_wages.csv")
    post = pd.read_csv(OUT / "sg_quarterly_rates.csv").query("quarter=='2026-Q2'")
    cols = ["occupation"] + [f"mthly_gross_wage_{p}_pctile" for p in (25, 50, 75)]
    z = mapping.merge(wages[cols], on="occupation", how="left", validate="m:1")
    z = z.merge(
        post[["industry", "pmet_vacancies", "pmet_monthly_recruitment_pct"]],
        how="left",
        left_on="vacancy_proxy",
        right_on="industry",
        validate="m:1",
    )
    assert z.occupation.notna().equals(z[cols[1]].notna()) and z.vacancy_proxy.notna().equals(
        z.industry.notna()
    )
    z = z.drop(columns="industry").merge(
        d[["code", "industry", "employee_pct", "surplus_pct"]],
        left_on="io",
        right_on="code",
        how="left",
        validate="m:1",
    )
    assert z.io.notna().equals(z.industry.notna())
    z = z.merge(
        b[["product", "intermediate_m", "largest_pct"]],
        left_on="industry",
        right_on="product",
        how="left",
        validate="m:1",
    )
    return z.drop(columns=["code", "product"])


def figures(d, b):
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.spines.left": False,
            "axes.edgecolor": "#98a7b1",
            "text.color": "#183249",
            "xtick.color": "#183249",
            "ytick.color": "#183249",
        }
    )
    for name, frame, key, data, header, source, foot, legend in [
        (
            "distribution",
            d,
            "industry",
            {
                "026": "Chips and boards",
                "037": "Chip equipment",
                "038": "Machinery installation",
                "047": "Electricity",
                "062": "Cargo and warehousing",
                "069": "Programming and IT",
                "070": "Banking and finance",
                "077": "Fund management",
                "084": "Architecture and engineering",
                "085": "Research and development",
                "087": "Specialised design",
            },
            "Where does employee compensation account for more value?",
            "SingStat total use tables 17833 and C060017 • Singapore • 2019 and 2023",
            "Gross employee compensation as % of basic-price value added. Selected industries span multiple value chains.",
            ("2019", "2023"),
        ),
        (
            "customers",
            b,
            "product",
            {
                "026": "Chips and boards",
                "037": "Chip equipment",
                "038": "Machinery installation",
                "047": "Electricity",
                "062": "Cargo and warehousing",
                "069": "Programming and IT",
                "081": "Accounting and audit",
                "083": "Consultancy",
                "084": "Architecture and engineering",
                "085": "Research and development",
                "087": "Specialised design",
            },
            "How concentrated is demand across buyer industries?",
            "SingStat domestic use table C060018 • Singapore • 2023",
            "Largest buyer industry's % of intermediate use at basic prices. Firms and final demand are outside this measure.",
            ("All buyer industries", "Excluding own industry"),
        ),
    ]:
        q = frame[frame[key].str[:3].isin(data)].copy()
        a, c = (
            ("employee_pct_2019", "employee_pct")
            if name == "distribution"
            else ("largest_pct", "outside_largest_pct")
        )
        q = q.sort_values(c).reset_index(drop=True)
        fig, ax = plt.subplots(figsize=(10, 6.2))
        fig.subplots_adjust(left=0.307, right=0.95, top=0.78, bottom=0.17)
        ax.set_xlim(-1, 102)
        ax.set_xticks(range(0, 101, 20), [str(n) + "%" for n in range(0, 101, 20)])
        ax.tick_params(axis="both", length=0, pad=7)
        ax.grid(axis="x", color="#e1e6eb")
        ax.set_axisbelow(True)
        ax.hlines(q.index, q[a], q[c], color="#afbcc7", lw=2)
        ax.scatter(q[a], q.index, s=54, label=legend[0], color="#006a86", zorder=3)
        ax.scatter(q[c], q.index, s=46, label=legend[1], marker="D", color="#c15820", zorder=4)
        ax.set_yticks(q.index, q[key].str[:3].map(data))
        ax.legend(
            loc="lower left", bbox_to_anchor=(-0.03, 1.01), ncol=2, frameon=False, fontsize=10
        )
        fig.text(0.035, 0.935, header, fontsize=15, weight="bold")
        fig.text(0.035, 0.888, source, fontsize=10)
        fig.text(0.035, 0.046, foot, fontsize=9)
        fig.savefig(f"figures/markets_{name}.png", dpi=175)
        plt.close(fig)


if __name__ == "__main__":
    accounts = distribution()
    buyers = customers()
    write(reallocation(accounts), "reallocation")
    write(case_audit(), "review")
    write(accounts, "distribution")
    write(buyers, "customers")
    write(operator(), "operator")
    write(services(), "services")
    write(sectors(), "sectors")
    write(pathways(accounts, buyers), "pathways")
    figures(accounts, buyers)
