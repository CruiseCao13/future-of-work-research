"""Re-awards attached to named supplier labels in a fixed, censored frame."""

from itertools import product

import pandas as pd


def repeat(raw, rolling=False):
    if raw.tender.duplicated().any():
        raise ValueError("Need distinct tenders")
    d = raw.loc[raw.vendor.fillna("").ne("")].copy()
    if not (d.lines.eq(1) & d.status.eq("Awarded to Suppliers")).all():
        raise ValueError("Supplier label in ambiguous tender")
    if not d.buyer.fillna("").str.strip().ne("").all():
        raise ValueError("Missing buyer")
    d["date"] = pd.to_datetime(d.date)
    end = pd.Timestamp("2026-03-31")
    rows = []
    for fy in (2022, 2023):
        annual = d[d.fy.eq(fy)]
        start = annual[annual.date.eq(annual.groupby("vendor").date.transform("min"))]
        start = start[["vendor", "buyer", "date"]].drop_duplicates()
        unique = start.drop_duplicates("vendor", keep=False)
        if unique.empty or unique.date.max() + pd.Timedelta(days=730) > end:
            raise ValueError("Missing or censored index")
        observed = unique.merge(
            d[["vendor", "buyer", "date"]], on="vendor", suffixes=("_index", "")
        )
        observed["lag"] = (observed.date - observed.date_index).dt.days
        for lookback in [0] if rolling else range(1, fy - 2021 + 1):
            previous = d.loc[d.fy.between(fy - lookback, fy - 1), "vendor"]
            if rolling:
                last = d[d.fy.lt(fy)].groupby("vendor").date.max()
                delta = (start.date - start.vendor.map(last)).dt.days
                previous = start.loc[delta.between(1, 365), "vendor"]
            for seen, (delay, days) in product([False, True], [(0, 365), (0, 730), (30, 730)]):
                group = unique.loc[unique.vendor.isin(previous).eq(seen), "vendor"]
                excluded = start.loc[
                    start.vendor.isin(previous).eq(seen), "vendor"
                ].nunique() - len(group)
                after = observed[
                    observed.vendor.isin(group) & observed.lag.between(delay + 1, days)
                ]
                same = after.buyer.eq(after.buyer_index)
                original = set(after.loc[same, "vendor"])
                other = set(after.loc[~same, "vendor"])
                n = len(group)
                rows.append(
                    (
                        fy,
                        lookback,
                        int(seen),
                        delay,
                        days,
                        excluded,
                        n,
                        len(original),
                        len(other),
                        len(original & other),
                        n - len(original | other),
                        len(original | other),
                    )
                )
    z = pd.DataFrame(
        rows,
        columns=[
            "fy",
            "prior_fys",
            "seen",
            "excluded_days",
            "to_day",
            "multiple_buyers_excluded",
            "labels",
            "same",
            "other",
            "both",
            "neither",
            "any_repeat",
        ],
    )
    z["repeat_pct"] = 100 * z.any_repeat / z.labels
    return z


def run():
    raw = pd.read_csv("data/snapshots/opportunity_tenders.csv", keep_default_na=False)
    table = repeat(raw)
    narrow = table.query("prior_fys==1 and excluded_days==0 and to_day==730")
    rolling = repeat(raw, rolling=True).query("excluded_days==0 and to_day==730")
    narrow = pd.concat([narrow.assign(lookback="fiscal"), rolling.assign(lookback="rolling365")])
    broad = pd.read_csv("data/snapshots/rights_followup.csv")
    check = broad.merge(
        narrow[["fy", "lookback", "seen", "labels", "any_repeat"]],
        on=["fy", "lookback", "seen", "labels"],
        how="left",
        validate="many_to_one",
    )
    if len(check) != 12 or not check.expanded_repeat.between(check.any_repeat, check.labels).all():
        raise ValueError("Expanded follow-up does not nest the primary counts")
    check["expanded_pct"] = check.expanded_repeat * 100 / check.labels
    check["additional"] = check.expanded_repeat - check.any_repeat
    check.to_csv("tables/rights_coverage.csv", index=False, float_format="%.6f")
    table.to_csv("tables/rights_repeat.csv", index=False, float_format="%.6f")
