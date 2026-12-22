"""Optional expansion of follow-up only. Keep supplier names in the local licensed archive."""

import hashlib
import re
from pathlib import Path

import pandas as pd

from src.opportunity.prepare import ROOT, SHA


def examine(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected procurement vintage")
    d = pd.read_csv(path, keep_default_na=False)
    d = d.loc[d.tender_detail_status.ne("Awarded to No Suppliers")].copy()
    d["name"] = d.supplier_name.str.strip().str.upper()
    if d.name.eq("").any():
        raise ValueError("Missing suppliers")
    d["day"] = pd.to_datetime(d.award_date, format="%d/%m/%Y")
    d["fy"] = d.day.dt.year - d.day.dt.month.lt(4)
    d["compact"] = d.name.map(lambda s: re.sub(r"[\W_]", "", s))
    single = d[d.tender_detail_status.eq("Awarded to Suppliers")].sort_values("day")
    if single.tender_no.duplicated().any():
        raise ValueError("Single-line frame changed")
    rows = []
    for year in (2022, 2023):
        annual = single[single.fy.eq(year)]
        first = annual[annual.day.eq(annual.groupby("name").day.transform("min"))]
        first = first.loc[first.groupby("name").agency.transform("nunique").eq(1)]
        first = first.drop_duplicates("name").copy()
        first["seen"] = first.name.isin(single.loc[single.fy.eq(year - 1), "name"]).astype(int)
        last = single[single.fy.lt(year)].groupby("name").day.max()
        first["rolling"] = (first.day - first.name.map(last)).dt.days.between(1, 365).astype(int)
        for key in ["name", "compact"]:
            a = first[["name", "compact", "day", "seen"]].merge(
                d[[key, "day"]], on=key, suffixes=("_index", "")
            )
            repeat = a.loc[(a.day - a.day_index).dt.days.between(1, 730), "name"]
            for seen, g in first.groupby("seen"):
                rows.append((year, "fiscal", seen, key, len(g), g.name.isin(repeat).sum()))
            if key == "name":
                for seen, g in first.groupby("rolling"):
                    rows.append((year, "rolling365", seen, key, len(g), g.name.isin(repeat).sum()))
    return pd.DataFrame(
        rows, columns=["fy", "lookback", "seen", "match", "labels", "expanded_repeat"]
    )


if __name__ == "__main__":
    out = Path("data/interim/rights_followup.csv")
    out.parent.mkdir(exist_ok=True)
    examine(ROOT / "awards.csv").to_csv(out, index=False)
    print(out)
