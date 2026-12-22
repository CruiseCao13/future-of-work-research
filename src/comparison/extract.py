"""Transform archived source files into portable comparison snapshots in a new folder."""

import argparse
from pathlib import Path
from zipfile import ZipFile
import hashlib
import json
import pandas as pd

from .singapore import codes
from .world import SERIES, ISO

CODE = "O*NET-SOC Code"
HEADERS = "occupation nem kind jobs_2025_k jobs_2035_k share_2025_pct share_2035_pct change_k growth_pct self_employed_pct openings_annual_k wage_median_usd education experience training".split()
RAW = Path("data/raw/comparison")
META = Path("data/metadata")


def matrix(path):
    frame = pd.read_csv(
        path, sep="\t", names=HEADERS, na_values=["—"], keep_default_na=False, thousands=","
    )
    frame = frame[(frame.kind == "Line item") | (frame.nem == "00-0000")]
    return frame.drop(columns="kind")


def profiles(path):
    with ZipFile(path) as archive:

        def read(name):
            with archive.open("db_31_1_csv/" + name + ".csv") as handle:
                return pd.read_csv(handle)

        directory = read("occupation_data").set_index(CODE)
        paths = pd.read_csv(META / "comparison_paths.csv")
        targets = (
            set(pd.read_csv(META / "comparison_roles.csv").onet)
            | set(paths.origin)
            | set(paths.destination)
        )
        if not targets.issubset(directory.index):
            raise ValueError(targets - set(directory.index))
        # Keep one task with the highest unsuppressed importance, resolving ties by ID.
        task = read("task_ratings")
        primary = (
            task[(task["Recommend Suppress"] != "Y") & (task["Scale ID"] == "IM")]
            .sort_values(["Data Value", "Task ID"], ascending=[False, True])
            .drop_duplicates(CODE)
            .set_index(CODE)[
                ["Task ID", "Task", "Data Value", "Date", "Domain Source", "Recommend Suppress"]
            ]
        )
        context = read("work_context")
        auto = context[
            (context["Element ID"] == "4.C.3.b.2")
            & (context["Scale ID"] == "CX")
            & (context["Recommend Suppress"] != "Y")
        ].set_index(CODE)[["Data Value", "N", "Date", "Domain Source", "Recommend Suppress"]]
        auto.columns = [
            "automation_context",
            "automation_n",
            "automation_date",
            "automation_source",
            "automation_suppress",
        ]
        profiles = directory.join(primary).join(auto).rename_axis("onet").reset_index()
        profiles.columns = [
            "onet",
            "title",
            "definition",
            "task_id",
            "task",
            "task_importance",
            "task_date",
            "task_source",
            "task_suppress",
            *auto.columns,
        ]
        profiles["task_id"] = profiles.task_id.astype("Int64")
        data = []
        for filename in ["essential_skills", "transferable_skills", "knowledge"]:
            x = read(filename)
            x = x[
                x[CODE].isin(targets) & (x["Scale ID"] == "IM") & (x["Recommend Suppress"] != "Y")
            ]
            x = x[
                [
                    CODE,
                    "Element ID",
                    "Element Name",
                    "Data Value",
                    "Date",
                    "Domain Source",
                    "Recommend Suppress",
                ]
            ].copy()
            x.columns = ["onet", "element", "name", "importance", "date", "source", "suppress"]
            x["domain"] = filename
            data.append(x)
        return profiles, pd.concat(data)


def wdi(folder):
    series = []
    for key, name in SERIES.items():
        meta, rows = json.loads((folder / (key + ".json")).read_text())
        if (
            meta["pages"] != 1
            or len(rows) != 10 * len(ISO)
            or any(r["indicator"]["id"] != key for r in rows)
        ):
            raise ValueError(key)
        index = ["iso", "economy", "year"]
        partial = pd.DataFrame(
            [(r["countryiso3code"], r["country"]["value"], r["date"], r["value"]) for r in rows],
            columns=index + [name],
        )
        series.append(partial.set_index(index, verify_integrity=True))
    data = pd.concat(series, axis=1).sort_index().reset_index()
    data["labour_force"] = data["labour_force"].astype("Int64")
    return data


def monthly(path):
    # Only factual estimates and concise derived scope indicators for an audit of units.
    data = pd.read_csv(path)
    markets = {"China": "CHN", "Japan": "JPN", "Singapore": "SGP"}
    use = data[(data["sex.label"] == "Total") & data["ref_area.label"].isin(markets)]
    year = use.loc[use["ref_area.label"] == "Singapore", "time"].max()
    if year != 2021:
        raise ValueError("Latest Singapore earnings year changed. Review the edition.")
    use = use[use.time == year].copy()
    use["iso"] = use["ref_area.label"].map(markets)
    use["measure"] = (
        use["note_indicator.label"].str.extract(r"Central tendency measure: ([^|]+)")[0].str.strip()
    )
    for label in ["Gross", "Full-time workers"]:
        if not use["note_indicator.label"].str.contains(label, regex=False).all():
            raise ValueError("ILO earnings concept changed")
    coverage = {
        "CHN": "Urban areas only",
        "SGP": "Nationals, residents",
        "JPN": "at least 5 employees",
    }
    for key, needle in coverage.items():
        if not use[use.iso == key]["note_source.label"].str.contains(needle, regex=False).all():
            raise ValueError("ILO population coverage changed")
    use = use.pivot(index=["iso", "time", "measure"], columns="classif1.label", values="obs_value")
    return (
        use.rename(
            columns={
                "Currency: Local currency": "local",
                "Currency: 2021 PPP $": "ilo_ppp",
                "Currency: U.S. dollars": "ilo_usd",
            }
        )
        .rename_axis(index=["iso", "year", "measure"])
        .reset_index()[["iso", "year", "measure", "local", "ilo_ppp", "ilo_usd"]]
    )


def run(raw, output, vintage):
    output.mkdir(parents=True, exist_ok=False)
    onet, skills = profiles(raw / "onet.zip")
    for key, frame in {
        "bls": matrix(raw / "bls.tsv"),
        "codes": codes(raw),
        "earnings": monthly(raw / "monthly.csv"),
        "onet": onet,
        "skills": skills,
        "wdi": wdi(raw / vintage),
    }.items():
        dest = output / f"comparison_{key}.csv"
        frame.to_csv(dest, index=False)
        print(dest, len(frame), hashlib.sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--raw", type=Path, default=RAW)
    parser.add_argument("--vintage", default="2026-12-22")
    args = parser.parse_args()
    run(args.raw, args.output, args.vintage)
