"""Create a source index and citation exports from the domain registries."""

import csv
import json
import re
from pathlib import Path
from urllib.parse import urlparse
from datetime import date
import jsonschema

ROOT = Path("data/metadata")


def records(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def items(kind, key):
    rows = [row for path in sorted(ROOT.glob("*_" + kind + ".csv")) for row in records(path)]
    assert rows and len({r[key] for r in rows}) == len(rows)
    return rows


def validate():
    sources = items("sources", "id")
    claims = items("claims", "claim_id")
    ids = {r["id"] for r in sources}
    for kind, rows in [("source", sources), ("ad", records(Path("data/processed/hiring_ads.csv")))]:
        schema = json.loads(Path(f"data/schemas/{kind}.json").read_text())
        validator = jsonschema.Draft202012Validator(schema)
        for r in rows:
            validator.validate(r)
            url = urlparse(r["url"])
            assert url.hostname and url.scheme == "https" and not url.username
            if kind == "ad":
                assert r["source_id"] in ids and (
                    not r["first_published"] or r["first_published"] <= r["collected"]
                )
                assert r["collected"] == "2026-12-22"
            else:
                assert date.fromisoformat(r["retrieved"]) <= date(2026, 12, 22)
    for r in claims:
        assert set(r["source_ids"].split(";")) <= ids, r["claim_id"]
        assert r["claim"] and r["locator"] and r["calculation"]
    print(f"{len(sources)} sources, {len(claims)} claims, all source keys resolved")
    return sources, claims


def publish():
    sources, claims = validate()
    out = Path("references")
    out.mkdir(exist_ok=True)
    for name, rows in [("sources", sources), ("claims", claims)]:
        with (out / f"{name}.csv").open("w") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    csl = []
    lines = [
        "# Sources and data credits",
        "",
        "Contains information from the data.gov.sg datasets listed below, accessed 22 December 2026, made available under the [Singapore Open Data Licence 1.0](https://data.gov.sg/open-data-licence). See [classification credits](../methodology/classification.md) for O*NET, SSOC, ILOSTAT, BLS and WDI. Job board entries identify feeds. They are not independent probability samples.",
        "",
        "[Source details](sources.csv) · [Claim locators](claims.csv) · [CSL-JSON](bibliography.json)",
        "",
    ]
    for row in sources:
        entry = {
            "id": row["id"],
            "title": row["title"],
            "type": "webpage" if "board" in row["category"].lower() else "report",
            "author": [{"literal": row["organisation"]}],
            "URL": row["url"],
            "accessed": {"date-parts": [[2026, 12, 22]]},
        }
        if row["doi"]:
            entry["DOI"] = row["doi"]
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["published"]):
            entry["issued"] = {"date-parts": [list(map(int, row["published"].split("-")))]}
        if (
            row["id"].startswith(("C-W", "S-"))
            and row["category"].startswith("Official stat")
            or row["category"] == "Official indicator"
        ):
            entry["type"] = "dataset"
        csl.append(entry)
        lines.append(
            f"- **{row['id']}** · {row['organisation']}. [{row['title']}]({row['url']}). {row['period'] or row['version']}."
        )
    (out / "README.md").write_text("\n".join(lines) + "\n")
    (out / "bibliography.json").write_text(json.dumps(csl, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    publish()
