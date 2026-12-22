"""Map each MOM wage label once and audit dispersion within common ISCO groups."""

import hashlib
from pathlib import Path
import warnings
import pandas as pd

WAGES = Path("data/snapshots/sg-2026-12-22/wages.csv")
MEDIAN = "mthly_gross_wage_50_pctile"
BASIC = "mthly_basic_wage_50_pctile"


def label_id(label):
    return hashlib.sha256(label.casefold().encode("utf8")).hexdigest()


def codes(raw):
    """Read only workbook cells, preserving leading zeroes and partial-code flags."""
    with warnings.catch_warnings():
        warnings.filterwarnings(
            "ignore", message="Print area cannot be set.*", category=UserWarning
        )
        warnings.filterwarnings(
            "ignore", message="Cannot parse header or footer.*", category=UserWarning
        )
        directory = pd.read_excel(
            raw / "ssoc.xlsx",
            sheet_name="SSOC 2024 Structure",
            skiprows=4,
            dtype=str,
            usecols="A:B",
        )
        links = pd.read_excel(
            raw / "isco.xlsx", sheet_name="SSOC2024-ISCO08", skiprows=4, dtype=str
        )
    directory = directory.loc[directory["SSOC 2024"].str.len().eq(5)].copy()
    directory["label_id"] = directory["SSOC 2024 Title"].map(label_id)
    wages = pd.read_csv(WAGES)
    wages["label_id"] = wages.occ_desc.map(label_id)
    matched = wages[["label_id"]].merge(directory, on="label_id", how="left", validate="one_to_one")
    if matched["SSOC 2024"].isna().any() or len(matched) != 523:
        raise ValueError("Incomplete exact-match coverage. Check title and dictionary vintages.")
    result = []
    for label, code, title in matched.itertuples(index=False, name=None):
        key = links.loc[links["SSOC 2024"] == code]
        if key.empty or not key["SSOC 2024 Title"].str.casefold().eq(title.casefold()).all():
            raise ValueError(f"Review workbook conflict for {code}")
        isco = key["ISCO-08"]
        if isco.tolist() == ["-"]:
            result.append((label, code, None, "none"))
        elif not isco.str.fullmatch(r"[0-9]{4}").all() or not isco.is_unique:
            raise ValueError(f"Invalid destinations for {code}")
        elif len(isco) == 1 and key["ISCO-08 Part"].isna().all():
            result.append((label, code, isco.iloc[0], "single"))
        elif len(isco) > 1 and key["ISCO-08 Part"].eq("p").all():
            result.append((label, code, "|".join(sorted(isco)), "multiple_partial"))
        else:
            raise ValueError(f"Review partial flags for {code}")
    return pd.DataFrame(result, columns=["label_id", "ssoc_2024", "isco_08", "link_status"])


def wage_links():
    wages = pd.read_csv(WAGES)
    lookup = pd.read_csv("data/snapshots/comparison_codes.csv", dtype=str)
    wages["label_id"] = wages.occ_desc.map(label_id)
    merged = wages.merge(lookup, on="label_id", how="outer", validate="one_to_one", indicator=True)
    if not merged._merge.eq("both").all() or not merged.ssoc_2024.is_unique:
        raise ValueError("MOM label set or SSOC structure has changed")
    return merged[["occ_desc", "ssoc_2024", "isco_08", "link_status", MEDIAN, BASIC]].sort_values(
        "ssoc_2024"
    )


def dispersion(matched):
    """Compare label medians, preserving a single row per ISCO destination."""
    unambiguous = matched[matched.link_status.eq("single")]
    if not unambiguous.isco_08.str.fullmatch(r"[0-9]{4}").all():
        raise ValueError("Expected a single four-digit ISCO destination")
    groups = unambiguous.groupby("isco_08")
    out = groups.agg(
        labels=("ssoc_2024", "size"),
        low_gross=(MEDIAN, "min"),
        high_gross=(MEDIAN, "max"),
        low_basic=(BASIC, "min"),
        high_basic=(BASIC, "max"),
    )
    out = out[out.labels > 1].copy()
    for concept in ["gross", "basic"]:
        out[concept + "_ratio"] = out["high_" + concept] / out["low_" + concept]
    return out.reset_index()
