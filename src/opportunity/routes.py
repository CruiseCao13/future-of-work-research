"""Measure literal title and bridge evidence without assigning offer probabilities."""

import pandas as pd
from src.expansion.analyse import route


def run():
    b = pd.read_csv("data/processed/hiring_ads.csv")
    a = pd.read_csv("tables/expansion_fields.csv")
    a = a.merge(
        pd.read_csv("data/processed/expansion_ads.csv", usecols=["ad_id", "employment_type"]),
        on="ad_id",
        validate="1:1",
    )
    b["internship"] = b.title.str.contains(r"\binterns?\b|internship", case=False)
    b["entry_any"] = (b.level == "early").astype(int)
    b["frame"] = "legacy"
    a["frame"] = "archive"
    ads = pd.concat([b, a], ignore_index=True)
    ads["route"] = ads.title.map(route)
    # Remove software uptime roles and financial-asset ambiguity from physical matches.
    reject = (
        ads.route.eq("Reliability engineer")
        & ads.title.str.contains(
            "trading|integration|software|system|AI |site |network", case=False
        )
    ) | ads.route.eq("Asset management analyst")
    ads["review"] = ~reject & ads.sg_only.eq(1) & ads.internship.eq(0) & ads.level.ne("senior")
    ads["signal"] = ads.review & ads.entry_any.eq(1)
    recent = ads.feed_date.ge("2026-01-01") & ads.frame.eq("archive")
    ads["tight"] = (
        recent
        & ads.review
        & ads.contract.eq(0)
        & ads.employment_type.ne("Part-time")
        & ~ads.title.str.contains(r"\b(?:manager|managerial|freelance)\b", case=False)
    )
    paths = pd.read_csv("data/metadata/opportunity_routes.csv").fillna("")
    wages = pd.read_csv("tables/sg_wages.csv").set_index("occupation")
    out = []
    for q in paths.itertuples():
        subset = ads.route.eq(q.route)
        row = dict(route=q.route, ambiguous_excluded=(subset & reject).sum())
        for f in ["legacy", "archive"]:
            mask = subset & ads.frame.eq(f)
            review = mask & ads.review
            row[f + "_titles"] = mask.sum()
            row[f + "_strict"] = review.sum()
            row[f + "_posters"] = ads[review].employer.nunique()
            row[f + "_unknown_years"] = ads[review].experience_floor_mention.isna().sum()
            row[f + "_cue"] = (mask & ads.signal).sum()
        row["archive_2026_cue"] = (recent & subset & ads.signal).sum()
        row["archive_tight"] = (subset & ads.tight).sum()
        row["archive_tight_cue"] = (subset & ads.tight & ads.signal).sum()
        row["archive_confirmed_fulltime_tag"] = (
            subset & ads.tight & ads.employment_type.eq("Full-time")
        ).sum()
        row.update(pay_reference=q.pay_reference, match=q.match)
        for n in [25, 50, 75]:
            row[f"sgd_{n}"] = (
                wages.at[q.pay_reference, f"mthly_gross_wage_{n}_pctile"]
                if q.pay_reference
                else None
            )
        out.append(row)
    pd.DataFrame(out).to_csv("tables/opportunity_routes.csv", index=False, float_format="%.0f")
    ads[ads.route.isin(paths.route)][
        ["ad_id", "frame", "route", "review", "signal", "tight"]
    ].sort_values("ad_id").to_csv("tables/opportunity_links.csv", index=False)


if __name__ == "__main__":
    run()
