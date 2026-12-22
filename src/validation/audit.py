# Independent SG numerical checks from CSV, stdlib only.
from pathlib import Path
import json
import hashlib
import re
import csv
import math
import statistics as st
from collections import Counter

root = Path("data/snapshots/sg-2026-12-22")

spec = json.loads(Path("data/metadata/sg_vintage.json").read_text())


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


frames = {}
for k, v in spec.items():
    file = root / (k + ".csv")

    assert hashlib.sha256(file.read_bytes()).hexdigest() == v["sha256"]

    frames[k] = read(file)
print(len(frames), "matched raw-source checksums")


def table(k):
    return read(Path("tables/sg_" + k + ".csv"))


def close(x, y):
    if str(x) in ["-", "na", "N.A.", ""] and str(y) in ["-", "na", "N.A.", ""]:
        return
    assert abs(float(x) - float(y)) <= 5.01e-7, (x, y)


def xpose(k, export, label):
    d = {r["DataSeries"].strip().replace(" And ", " & "): r for r in frames[k]}
    totals = table(export)
    count = 0
    for row in totals:
        for series in d:
            close(d[series][row[label]], row[series])
            count += 1
    print(export, len(totals), count)
    return d


employment = xpose("change", "employment", "year")
vacancies = xpose("quarterly", "vacancies", "period")
print(
    "common labels",
    sorted((employment.keys() & vacancies.keys()) - {r["sector"] for r in table("sectors")}),
)


def compare(name):
    seq = [int(employment[name][str(y)]) for y in range(2017, 2026)]
    return seq


print("omitted art", list(employment["Arts, Entertainment & Recreation"].values())[:11])
passed = []
for row in table("sectors"):
    label = row["sector"]
    s = compare(label)
    blocks = [s[i : i + 3] for i in [0, 3, 6]]
    for i, key in enumerate(["net_2017_19", "net_2020_22", "net_2023_25"]):
        close(sum(blocks[i]), row[key])
    recent = sum(n > 0 for n in blocks[-1])
    persistent = recent == 3 and all(sum(group) > 0 for group in blocks)
    robust = all(sum(sorted(group)[:2]) > 0 for group in blocks)
    assert str(robust) == row["positive_ex_peak"]
    assert str(persistent) == row["persistent"]
    if persistent:
        passed.append(label)
    close(recent, row["recent_positive_years"])
    close(
        st.mean([int(vacancies[label][str(year) + "3Q"]) for year in (2017, 2018, 2019)]),
        row["baseline_q3"],
    )
    for year in [2025, 2026]:
        close(row["q3_" + str(year)], vacancies[label][str(year) + "3Q"])
print("passing criteria", passed)
print(
    "Quarterlies",
    [(y, vacancies["Total"][y]) for y in ["20253Q", "20254Q", "20261Q", "20262Q", "20263Q"]],
)
# Recompute all errors from earlier data, including subsamples
y = vacancies["Total"]
dates = sorted(k for k in y if k.endswith("Q") and k >= "20161Q")
assert dates == [str(y) + str(q) + "Q" for y in range(2016, 2027) for q in (1, 2, 3, 4)][:-1]
seen = {}
for ix in range(12, len(dates)):
    hist = [int(y[d]) for d in dates[ix - 4 : ix]]
    for name, pred in zip(["seasonal", "previous", "average"], [hist[0], hist[3], sum(hist) / 4]):
        seen[(dates[ix], name)] = pred - int(y[dates[ix]])
for row in table("rolling"):
    close(row["error"], seen[row["period"], row["method"]])
for row in table("errors"):
    lower, upper = {
        "all": ("2019", "2027"),
        "2019": ("2019", "2020"),
        "2020–22": ("2020", "2023"),
        "2023–26 Q3": ("2023", "2027"),
    }[row["window"]]
    group = [
        v for (date, model), v in seen.items() if model == row["method"] and lower <= date < upper
    ]
    close(row["n"], len(group))
    close(row["mae"], st.mean(map(abs, group)))
    close(row["bias"], st.mean(group))
    close(row["rmse"], math.sqrt(st.mean(e**2 for e in group)))
    if row["window"] == "all":
        print("MAE", row["method"], st.mean(map(abs, group)))
# Wage quartiles and distributions
wages = frames["wages"]
assert len(wages) == 523
summary = table("wage_summary")[0]
medians = [int(r["mthly_gross_wage_50_pctile"]) for r in wages]
for key, val in zip(
    ["p25_median", "median_median", "p75_median", "mean_median", "sd_median"],
    st.quantiles(medians, method="inclusive") + [st.mean(medians), st.stdev(medians)],
):
    close(summary[key], val)
print("wage quartiles", st.quantiles(medians, method="inclusive"))
for r, t in zip(wages, table("wages"), strict=True):
    assert r["occ_desc"] == t["occupation"]
    close(
        t["gross_iqr"], int(r["mthly_gross_wage_75_pctile"]) - int(r["mthly_gross_wage_25_pctile"])
    )
    for c in r:
        if c != "occ_desc":
            close(r[c], t[c])
# Alternative GES matching
cpi = next(r for r in frames["cpi"] if r["DataSeries"] == "All Items")


def gr(year, version="exact"):
    result = {}
    for row in frames["graduates"]:
        if row["year"] != str(year):
            continue
        key = tuple(
            "" if row[k] in ["na", "-", "NA", "N.A."] else row[k].strip()
            for k in ["university", "school", "degree"]
        )
        if (
            version != "all"
            and version != "flagless"
            and re.search(
                r"Cum Laude|#|\^|\*\*|\bLaws?\b|Pharmacy|Medicine|Architecture", key[-1], re.I
            )
        ):
            continue
        if version == "flagless":
            if re.search(r"Cum Laude|\bLaws?\b|Pharmacy|Medicine|Architecture", key[-1], re.I):
                continue
            key = (*key[:-1], re.sub(r"[#^*]", "", key[-1]).strip())
        assert key not in result
        try:
            result[key] = float(row["employment_rate_ft_perm"]), float(row["gross_monthly_median"])
        except ValueError:
            continue
    return result


def comp(start, end, version="exact", omit=""):
    a, b = gr(start, version), gr(end, version)
    keys = [k for k in a if k in b and k[0] != omit]
    diffs = [b[k][0] - a[k][0] for k in keys]
    nom = [100 * (b[k][1] / a[k][1] - 1) for k in keys]
    real = [
        100 * ((b[k][1] * float(cpi[str(start)])) / (a[k][1] * float(cpi[str(end)])) - 1)
        for k in keys
    ]
    return len(keys), sum(v < 0 for v in diffs), st.median(diffs), st.median(nom), st.median(real)


for row in table("sensitivity"):
    stats = comp(
        row["start"],
        row["end"],
        "flagless"
        if row["sample"] == "ignore footnote markers"
        else "all"
        if row["sample"] == "all labels"
        else "exact",
        row["sample"].removeprefix("exclude "),
    )
    for x, y in zip(list(row.values())[3:], stats, strict=True):
        close(x, y)
for version in ["exact", "all", "flagless"]:
    print("2022–24", version, comp(2022, 2024, version))
for label, col, field in [
    ("vacancies", "job_vacancy", "pmet_vacancies"),
    ("recruitment", "recruitment_rate", "pmet_monthly_recruitment_pct"),
    ("rates", "job_vacancy_rate", "all_vacancy_pct"),
]:
    actual = {
        (r["quarter"], r["industry"]): r[col]
        for r in frames[label]
        if r.get("occupation", "technicians").endswith("technicians")
        and r["quarter"] >= "2016-Q1"
        and r["quarter"].endswith("Q2")
    }
    output = {(r["quarter"], r["industry"]): r[field] for r in table("quarterly_rates")}
    assert actual.keys() == output.keys()
    for k, v in output.items():
        close(v, actual[k])
    print(
        label,
        len(actual),
        len(output),
        len(actual.keys() - output.keys()),
        Counter(v for v in actual.values() if v in ["na", "-", "N.A."]),
    )
print("audited")
for row in table("graduate_cells"):
    year = row["year"]
    entries = [r for r in frames["graduates"] if r["year"] == year]
    norm = [
        r
        for r in entries
        if not re.search(
            r"Cum Laude|#|\^|\*\*|\bLaws?\b|Pharmacy|Medicine|Architecture", r["degree"], re.I
        )
    ]

    def numeric(data, k):
        return [float(r[k]) for r in data if r[k] not in ("na", "N.A.", "-", "")]

    close(row["rows_published"], len(entries))
    close(row["cells_with_pay"], len(numeric(entries, "gross_monthly_median")))
    close(row["regular_observed"], len(numeric(norm, "gross_monthly_median")))
    close(row["ft_rate_median"], st.median(numeric(norm, "employment_rate_ft_perm")))
    m = st.median(numeric(norm, "gross_monthly_median"))
    close(row["gross_median"], m)
    close(row["real_median"], m * 100 / float(cpi[year]))
print("GES yearly checks passed")
ga, gb = gr("2022"), gr("2024")
items = []
for row in table("pairs"):
    key = tuple(row[k] for k in ("university", "school", "degree"))
    r0, p0 = ga[key]
    r1, p1 = gb[key]
    vals = [
        r0,
        p0,
        p0 * 100 / float(cpi["2022"]),
        r1,
        p1,
        p1,
        r1 - r0,
        100 * (p1 / p0 * float(cpi["2022"]) / 100 - 1),
        100 * (p1 / p0 - 1),
    ]
    for x, y in zip(vals, list(row.values())[3:], strict=True):
        close(x, y)
    items.append(
        (r1 - r0, 100 * (p1 / p0 * float(cpi["2022"]) / 100 - 1), 100 * (p1 / p0 - 1), key)
    )
print("exact 84 cells all 756 numerical measures passed")
a = [r[0] for r in items if r[3][1]]
b = [r[1] for r in items if r[3][1]]
print("excluding 3 blank-school keys:", len(a), sum(v < 0 for v in a), st.median(a), st.median(b))
