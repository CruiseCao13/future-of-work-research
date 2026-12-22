"""Re-extract the selected ONS groups to a candidate file from reviewed workbooks."""

import csv
import hashlib
from pathlib import Path

import openpyxl

# Selected three-digit SIC activities and the entire published economy.
GROUPS = {
    "331",
    "332",
    "351",
    "421",
    "461",
    "466",
    "467",
    "521",
    "522",
    "582",
    "620",
    "631",
    "661",
    "702",
    "711",
    "712",
    "811",
    "951",
    "Total",
}
VINTAGES = {2014: "v11", 2019: "v19", 2020: "survival"}


def extract():
    registry = Path("data/metadata/ownership_sources.csv")
    hashes = {r["id"]: r["sha256"] for r in csv.DictReader(registry.read_text().splitlines())}
    rows = []
    for cohort, name in VINTAGES.items():
        path = Path("data/raw/ownership") / f"{name}.xlsx"
        if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[f"OWN-UK{cohort}"]:
            raise ValueError(f"Unreviewed ONS workbook for cohort {cohort}")
        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
        data = list(workbook["Table 5.2a"].values)
        workbook.close()
        assert str(cohort) in str(data[:4])
        batch = []
        for row in data:
            label = str(row[0]).strip()
            key = label.split(" : ")[0]
            if key in GROUPS:
                batch.append([cohort, key, label, *[row[i] for i in (1, 2, 4, 6, 8, 10)]])
        assert len(batch) == len(GROUPS)
        rows.extend(batch)
    dest = Path("data/interim/ownership_uk.csv")
    dest.parent.mkdir(exist_ok=True)
    with dest.open("x", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["cohort", "sic", "activity", "births", "y1", "y2", "y3", "y4", "y5"])
        out.writerows(rows)


if __name__ == "__main__":
    extract()
