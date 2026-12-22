"""Cache SingStat responses outside Git and produce a new review directory, never a revision in place."""

import argparse
import json
from datetime import datetime
from pathlib import Path
from time import sleep
from zoneinfo import ZoneInfo

import pandas as pd
import requests

ACCOUNTS = {"17833": 2019, "C060017": 2023}
DOMESTIC = "C060018"
ANNUAL = {
    "M015731": "value_added_m",
    "M016011": "compensation_m",
    "M015771": "productivity_growth_pct",
    "M015811": "nominal_va_worker",
}
SERVICES = "M601481"
IDS = [*ACCOUNTS, DOMESTIC, *ANNUAL, SERVICES]
KEYS = ["compensation_m", "net_tax_m", "surplus_m", "value_added_m", "inputs_m"]
LABELS = [
    "Compensation of employees",
    "Other taxes less subsidies on production",
    "Gross operating surplus",
    "Value added at basic prices",
    "Total inputs at basic prices",
]


def fetch(cache):
    cache.mkdir(exist_ok=True, parents=True)
    for code in IDS:
        target = cache / f"tabledata{code}.json"
        if target.exists():
            continue
        for attempt in range(3):
            sleep(2 ** (attempt + 1))
            r = requests.get(
                f"https://tablebuilder.singstat.gov.sg/api/table/tabledata/{code}",
                params={"timeFilter": "2019,2022,2024"} if code == SERVICES else None,
                headers={
                    "User-Agent": "FutureofWorkResearch/0.2 (https://github.com/CruiseCao13/future-of-work-research)",
                    "Accept": "application/json",
                },
                timeout=60,
            )
            if r.status_code >= 500 and attempt < 2:
                continue
            r.raise_for_status()
            if r.json()["Data"]["id"] != code:
                raise ValueError("Unrecognised dataset")
            with target.open("xb") as file:
                file.write(r.content)
            break


def read(cache, code):
    d = json.loads((cache / f"tabledata{code}.json").read_bytes())["Data"]
    assert code == d["id"]
    return d


def amount(s):
    return 0.0 if s == "-" else float(s)


def industry(row):
    col = row["columns"][0]
    assert col["key"] == "Purchases by Industry" and row["uoM"] == "Million Dollars"
    return pd.Series({z["key"]: amount(z["value"]) for z in col["columns"]})


def accounts(data):
    rows = data["row"][-5:]
    assert [r["rowText"] for r in rows] == LABELS
    return pd.DataFrame({key: industry(r) for key, r in zip(KEYS, rows, strict=True)})


def extract(cache, output):
    panel = []
    for code, year in ACCOUNTS.items():
        data = read(cache, code)
        assert data["title"].endswith(str(year))
        a = accounts(data)
        if year == 2023:
            domestic = read(cache, DOMESTIC)
            assert domestic["title"].endswith("2023")
            pd.testing.assert_frame_equal(a, accounts(domestic))
        panel.append(a.assign(year=year))
    p = pd.concat(panel).rename_axis("industry").reset_index()
    assert len(p) == 214 and p.industry.nunique() == 107
    matrix = []
    for r in domestic["row"][:107]:
        assert r["columns"][2]["columns"][0]["key"] == "Total intermediate use at basic prices"
        assert r["columns"][1]["columns"][2]["key"] == "Gross fixed capital formation"
        row = industry(r)
        row.index = [v[:3] for v in row.index]
        row["published_total_m"] = amount(r["columns"][2]["columns"][0]["value"])
        row["fixed_capital_m"] = amount(r["columns"][1]["columns"][2]["value"])
        row["product"] = r["rowText"]
        matrix.append(row)
    sales = pd.DataFrame(matrix).set_index("product")
    assert sales.index.tolist() == a.index.tolist()
    series = []
    for code, name in ANNUAL.items():
        rows = read(cache, code)["row"]
        series.append(
            pd.Series(
                {
                    (r["rowText"], int(c["key"])): float(c["value"])
                    for r in rows
                    for c in r["columns"]
                    if 2016 <= int(c["key"]) <= 2025 and c["value"] not in ("na", "-")
                },
                name=name,
            )
        )
    annual = (
        pd.concat(series, axis=1)
        .rename_axis(["sector", "year"])
        .dropna(subset=["value_added_m", "compensation_m"])
        .sort_index()
    )
    detail = read(cache, SERVICES)["row"]
    names = ["establishments", "revenue_m", "expenditure_m", "surplus_m", "value_added_m"]
    matches = []
    # Nested series numbers change when a block omits financial services.
    # Match on exact SSIC 2025 code and title instead.
    for n, name in enumerate(names, 1):
        values = {}
        for r in detail:
            if not (r["seriesNo"].startswith(f"{n}.") and r["seriesNo"].count(".") == 2):
                continue
            assert r["uoM"] == ("Number" if n == 1 else "Million Dollars")
            for c in r["columns"]:
                k = (r["rowText"], int(c["key"]))
                assert k not in values
                values[k] = float(c["value"])
        matches.append(pd.Series(values, name=name))
    services = pd.concat(matches, axis=1).rename_axis(["ssic", "year"]).sort_index()
    assert len(services) == 627 and len(services.dropna(subset=names[:4])) == 621
    output.mkdir(exist_ok=False, parents=True)
    services.to_csv(output / "markets_services.csv")
    p.to_csv(output / "markets_accounts.csv", index=False)
    sales.to_csv(output / "markets_domestic.csv")
    annual.to_csv(output / "markets_annual.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    today = datetime.now(ZoneInfo("Asia/Singapore")).date().isoformat()
    parser.add_argument("--cache", type=Path, default=Path("data/raw/markets") / today)
    parser.add_argument("--output", type=Path, default=Path("data/interim/markets") / today)
    args = parser.parse_args()
    fetch(args.cache)
    extract(args.cache, args.output)
