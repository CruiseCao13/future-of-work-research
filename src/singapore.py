"""Rebuild Singapore tables from pinned open government extracts."""

import argparse
from pathlib import Path
import json
import duckdb
import numpy as np
import pandas as pd
from src.collectors.singapore import FROZEN, META, digest

TABLES = Path("tables")
PMET = "professionals, managers, executives and technicians"
KEY = ["university", "school", "degree"]
NAMES = [
    "Manufacturing",
    "Construction",
    "Wholesale Trade",
    "Retail Trade",
    "Transportation & Storage",
    "Accommodation",
    "Food & Beverage Services",
    "Information & Communications",
    "Financial & Insurance Services",
    "Professional Services",
    "Real Estate Services",
    "Administrative & Support Services",
    "Public Administration & Education",
    "Health & Social Services",
]


def load(root=FROZEN, check=True):
    spec = json.loads((META / "sg_vintage.json").read_text())
    result = {}
    for k, m in spec.items():
        path = root / f"{k}.csv"
        if check and digest(path.read_bytes()) != m["sha256"]:
            raise ValueError(f"Unexpected vintage for {k}")
        result[k] = pd.read_csv(path, na_values=["na", "N.A.", "-"])
    return result


def panel(d):
    return (
        d.assign(DataSeries=d.DataSeries.str.strip().str.replace(" And ", " & "))
        .set_index("DataSeries")
        .T.apply(pd.to_numeric)
    )


def clean(raw):
    annual = panel(raw["change"]).sort_index().loc["2016":]
    quarterly = panel(raw["quarterly"]).sort_index().loc["20161Q":]
    rates = raw["rates"]
    by = (
        raw["vacancies"]
        .query("occupation==@PMET")
        .merge(
            raw["recruitment"].query("occupation==@PMET"),
            on=["quarter", "industry", "occupation"],
            validate="1:1",
        )
        .merge(rates, on=["quarter", "industry"], validate="1:1")
    )
    by = by[by.quarter >= "2016-Q1"].copy()
    wages = raw["wages"].copy()
    graduates = raw["graduates"].query("year>=2016").copy()
    for c in KEY:
        graduates[c] = graduates[c].fillna("").str.strip()
    for c in ["employment_rate_ft_perm", "gross_monthly_median"]:
        graduates[c] = pd.to_numeric(graduates[c])
    graduates["regular"] = ~graduates.degree.str.contains(
        r"Cum Laude|#|\^|\*\*|\bLaws?\b|Pharmacy|Medicine|Architecture", case=False
    )
    cpi = panel(raw["cpi"])["All Items"]
    graduates["gross_real"] = (
        graduates.gross_monthly_median * 100 / graduates.year.astype(str).map(cpi)
    )
    if graduates.duplicated(["year"] + KEY).any() or not quarterly.index.is_unique:
        raise ValueError("Ambiguous cell")
    if not graduates.employment_rate_ft_perm.dropna().between(0, 100).all():
        raise ValueError("Unexpected graduate rate")
    if wages.occ_desc.duplicated().any() or not (wages.iloc[:, 2:].to_numpy() > 0).all():
        raise ValueError("Check wage records")
    for i in [2, 5]:
        if (np.diff(wages.iloc[:, i : i + 3].values) > 0).any():
            raise ValueError("Reversed wage range")
    return dict(annual=annual, quarterly=quarterly, rates=by, graduates=graduates, wages=wages)


def matched(g, a, b, regular=True):
    frames = [
        g[(g.year == t) & (g.regular | (not regular))]
        .set_index(KEY)[["employment_rate_ft_perm", "gross_monthly_median", "gross_real"]]
        .dropna()
        for t in (a, b)
    ]
    x = frames[0].join(frames[1], how="inner", lsuffix="_start", rsuffix="_end")
    x["change_pp"] = x.employment_rate_ft_perm_end - x.employment_rate_ft_perm_start
    x["real_pct"] = 100 * (x.gross_real_end / x.gross_real_start - 1)
    x["nominal_pct"] = 100 * (x.gross_monthly_median_end / x.gross_monthly_median_start - 1)
    return x.reset_index()


def compare(g):
    stats = []

    def add(frame, start, end, sample):
        stats.append(
            dict(
                sample=sample,
                start=start,
                end=end,
                cells=len(frame),
                declines=(frame.change_pp < 0).sum(),
                median_change_pp=frame.change_pp.median(),
                median_nominal_pct=frame.nominal_pct.median(),
                median_real_pct=frame.real_pct.median(),
            )
        )

    for start in (2019, 2021, 2022, 2023):
        add(matched(g, start, 2024), start, 2024, "regular")
    add(matched(g, 2022, 2024, False), 2022, 2024, "all labels")
    relaxed = g[
        ~g.degree.str.contains(r"Cum Laude|\bLaws?\b|Pharmacy|Medicine|Architecture", case=False)
    ].copy()
    relaxed.degree = relaxed.degree.str.replace(r"[#^*]", "", regex=True).str.strip()
    if relaxed.duplicated(["year"] + KEY).any():
        raise ValueError("Ambiguous relaxed link")
    add(matched(relaxed, 2022, 2024, False), 2022, 2024, "ignore footnote markers")
    x = matched(g, 2022, 2024)
    for uni in sorted(x.university.unique()):
        add(x[x.university != uni], 2022, 2024, "exclude " + uni)
    return pd.DataFrame(stats), x


def screen(annual, quarterly):
    rows = []
    for name in NAMES:
        a = annual[name].loc["2017":"2025"].to_numpy().reshape(3, 3)
        if np.isnan(a).any():
            raise ValueError(f"Missing sector change: {name}")
        sums = a.sum(axis=1)
        robust = bool(((sums - a.max(axis=1)) > 0).all())
        q = quarterly[name]
        rows.append(
            [
                name,
                *sums,
                (a[2] > 0).sum(),
                bool((sums > 0).all() and (a[2] > 0).all()),
                robust,
                q.loc[["20173Q", "20183Q", "20193Q"]].mean(),
                q["20253Q"],
                q["20263Q"],
            ]
        )
    return pd.DataFrame(
        rows,
        columns=[
            "sector",
            "net_2017_19",
            "net_2020_22",
            "net_2023_25",
            "recent_positive_years",
            "persistent",
            "positive_ex_peak",
            "baseline_q3",
            "q3_2025",
            "q3_2026",
        ],
    )


def save(frame, name, out=TABLES, index=False):
    frame.to_csv(out / f"sg_{name}.csv", index=index, float_format="%.6f")


def analyse(frames, out=TABLES):
    out.mkdir(parents=True, exist_ok=True)
    a, q, g = frames["annual"], frames["quarterly"], frames["graduates"]
    save(screen(a, q), "sectors", out)
    save(q.rename_axis("period"), "vacancies", out, True)
    save(a.rename_axis("year"), "employment", out, True)
    stats, pairs = compare(g)
    save(stats, "sensitivity", out)
    save(pairs, "pairs", out)
    w = frames["wages"]
    save(
        w.rename(columns={"occ_desc": "occupation"}).assign(gross_iqr=w.iloc[:, 2] - w.iloc[:, 4]),
        "wages",
        out,
    )
    with duckdb.connect() as con:
        for key, frame in frames.items():
            con.register(key, frame)
        for query in ("graduate_cells", "quarterly_rates", "wage_summary"):
            save(con.sql(Path(f"sql/{query}.sql").read_text()).df(), query, out)
    from src.forecasting.baseline import evaluate

    predictions, loss = evaluate(q.Total)
    save(predictions, "rolling", out)
    save(loss, "errors", out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("step", choices=["clean", "analyse"])
    args = p.parse_args()
    frames = clean(load())
    if args.step == "clean":
        path = Path("data/interim")
        path.mkdir(exist_ok=True)
        with duckdb.connect(str(path / "sg.duckdb")) as db:
            for name, frame in frames.items():
                db.register("input_data", frame.reset_index())
                db.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM input_data")
    else:
        analyse(frames)


if __name__ == "__main__":
    main()
