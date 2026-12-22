"""Ordinal mechanism checks, never projected numbers of jobs."""

import pandas as pd


def compare():
    d = pd.read_csv("data/metadata/scenarios.csv", dtype=str)
    keys = list("ABCDE")
    x = d[keys]
    if not x.isin(["+", "-", "0"]).all().all() or not d.task.is_unique:
        raise ValueError("Scenario grid must be complete and unambiguous")
    d["positive"] = (x == "+").sum(axis=1)
    d["negative"] = (x == "-").sum(axis=1)
    d["survives_one_positive_removed"] = (d.positive >= 3) & (d.negative == 0)
    d.to_csv("tables/scenario_directions.csv", index=False)
    return d


if __name__ == "__main__":
    compare()
