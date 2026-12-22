"""Explicit credit for previous *sector* experience in the transport supplement."""

import pandas as pd


def measure(d):
    x = d[d.source_id.str.startswith("GT-R") & d.include.eq(1)].copy()
    assert len(x) == 35 and x.source_id.is_unique
    # Full reading. Exclude generic industry tenure, asset knowledge and OEM experience.
    strict = {"02", "03", "04", "09", "22", "26", "28", "34"}
    x["transport_preferred"] = x.source_id.str[-2:].isin(strict)
    x["broad"] = x.source_id.str[-2:].isin(strict | {"05", "06", "12", "36"})
    x["supplier"] = x.source_id.str[-2:].isin(
        {"02", "03", "04", "07", "08", "10", "15", "16", "20", "22", "25", "26", "27", "31", "32"}
    )
    x["blocked_experience"] = x.grade.eq("E")
    x["formal_pass"] = x.grade.eq("P")
    x["combined"] = x.transport_preferred & x.supplier & x.analytic.eq(1)
    return x[
        [
            "source_id",
            "employer",
            "grade",
            "analytic",
            "transport_preferred",
            "broad",
            "supplier",
            "blocked_experience",
            "formal_pass",
            "combined",
        ]
    ].sort_values("source_id")


def main():
    y = measure(pd.read_csv("data/processed/gates_new.csv"))
    y.to_csv("tables/options_bridge.csv", index=False)
    for name in ["transport_preferred", "broad", "combined"]:
        print(name, y[y[name]].groupby(["employer", "grade"]).size().to_dict())


if __name__ == "__main__":
    main()
