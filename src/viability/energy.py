"""Rebuild aggregate loss cells from a user-supplied BCA workbook or use frozen totals."""

import argparse
from hashlib import sha256
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path("data/raw/validation")
STORE = Path("data/snapshots")
Y = list(range(2022, 2026))
GROUPS = ["Hotel", "Mixed Development", "Office", "Retail"]
SHA = "419a94e8ba1a03e96a1e13a3934508976945dd6ea75bf9a28dcab600d7dd842e"


def inputs():
    path = ROOT / "energy.xlsx"
    if sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("The workbook has changed. Keep this vintage separate.")
    raw = pd.read_excel(path, sheet_name="Dataset")
    assert len(raw) == 996 and all(str(y) in raw.columns[i] for y, i in zip(Y, [4, 6, 8, 10]))
    d = raw.iloc[:, [3, 16, 18, 4, 6, 8, 10]].copy()
    d.columns = ["use", "area", "cooled", *Y]
    for v in ["area", "cooled", *Y]:
        d[v] = pd.to_numeric(d[v], errors="coerce")
    d = d[d.use.isin(GROUPS)].copy()
    totals = d.groupby("use").size()
    d = d[(d[Y] > 0).all(axis=1) & (d.area > 0)].copy()
    assert d.groupby("use").size().min() >= 20
    d["size"] = np.where(d.area >= 15000, "15k or more", "Below 15k")
    d["ac"] = np.select(
        [d.cooled.between(0.75, 1), d.cooled.between(0, 0.75, inclusive="left")],
        ["75% or more", "Below 75%"],
        default="Unknown",
    )
    return d, totals


def evaluate(d):
    # Estimate a common slope and type intercepts for the change, using the past only.
    def design(year):
        return np.column_stack(
            [*(d.use.eq(c).astype(float) for c in GROUPS), d[year], d[year] - d[year - 1]]
        )

    coef, _, rank, _ = np.linalg.lstsq(design(2023), d[2024] - d[2023], rcond=None)
    assert rank == 6
    return {
        "persistence": d[2024],
        "lag_change": d[2024] + design(2024) @ coef,
        "two_year_mean": (d[2023] + d[2024]) / 2,
    }


def raw_cells():
    d, totals = inputs()
    predictions = evaluate(d)
    losses = []
    for c, g in d.groupby("use"):
        row = dict(use=c, available=totals[c], n=len(g))
        for name, pred in predictions.items():
            error = (g[2025] - pred.loc[g.index]).abs()
            row[name] = error.sum()
            row[name + "_wins"] = (error < (g[2025] - g[2024]).abs()).sum()
        for year in Y:
            row[str(year)] = g[year].median()
        losses.append(row)
    ranks = []
    for extra in [None, "size", "ac"]:
        for key, g in d.groupby(["use"] + ([extra] if extra else [])):
            if len(g) < 20 or "Unknown" in key:
                continue
            flags = g[Y] >= g[Y].quantile(0.75)
            for start in Y[:-1]:
                for end in sorted({start + 1, 2025}):
                    ranks.append(
                        dict(
                            grouping=extra or "type",
                            use=key[0],
                            band=key[-1] if extra else "All",
                            start=start,
                            end=end,
                            n=len(g),
                            flagged=flags[start].sum(),
                            high=flags[end].sum(),
                            both=(flags[start] & flags[end]).sum(),
                            always=flags.loc[:, start:end].all(axis=1).sum(),
                        )
                    )
    return {"loss": pd.DataFrame(losses), "rank": pd.DataFrame(ranks)}


def context():
    root = ROOT / "2026-12-22"
    t = pd.read_csv(root / "temperature.csv")
    t["year"] = t.month.str[:4].astype(int)
    t = t[t.year.isin(Y)]
    assert t.month.nunique() == len(t) == 48
    o = pd.read_csv(root / "occupancy.csv", index_col=0).loc["Average Occupancy Rate"]
    return pd.DataFrame(
        [
            dict(year=y, temperature=t[t.year.eq(y)].mean_temp.mean(), hotel_occupancy=o[str(y)])
            for y in Y
        ]
    )


def freeze_or_check(record=False):
    for name, d in {**raw_cells(), "context": context()}.items():
        path = STORE / f"viability_energy_{name}.csv"
        blob = d.to_csv(index=False, float_format="%.6f")
        if record and not path.exists():
            path.write_text(blob)
        assert blob == path.read_text(), name


def run():
    d = pd.read_csv(STORE / "viability_energy_loss.csv")
    result = []
    for name, part in [*d.groupby("use"), ("All", d)]:
        for model in ["persistence", "two_year_mean", "lag_change"]:
            result.append(
                dict(
                    use=name,
                    model=model,
                    n=part.n.sum(),
                    mae=part[model].sum() / part.n.sum(),
                    wins=part[model + "_wins"].sum(),
                )
            )
    pd.DataFrame(result).to_csv(
        "tables/viability_energy_errors.csv", index=False, float_format="%.5f"
    )
    cells = pd.read_csv(STORE / "viability_energy_rank.csv")
    a = cells.groupby(["grouping", "start", "end"])[
        ["n", "flagged", "high", "both", "always"]
    ].sum()
    a["confirmed"] = a.both / a.flagged
    a["base"] = a.high / a.n
    a.to_csv("tables/viability_energy.csv", float_format="%.6f")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-local", action="store_true")
    if parser.parse_args().check_local:
        freeze_or_check()
    run()
