"""Count labour-entry signals in public OGP repository copies. Do not cache or republish listings."""

from datetime import datetime
from hashlib import sha256
from pathlib import Path
from time import sleep

import requests
from src.hiring.extract import ZONE, write

# Last available updates before 08:00 UTC on the 22nd of each quarter-end month.
# March used a different schema and is excluded.
REVS = {
    "2026-06-19": (
        "7c572d116f6efdbcd54fbe4dc2c5066b1c20a593",
        "eab3f92bba9dcc1f8cebf323f726cd28152974f459739ea2a8f848fa379306cd",
    ),
    "2026-09-22": (
        "e293034979858a01d43038838003a2719fd023c6",
        "c379e94de0da1f87af4296ab7beabcb21c92db8833795158502188ccfc56211d",
    ),
    "2026-12-22": (
        "33ce1d1c38e8ae573145cd442ecbfdb58d17d452",
        "9b7ccae92ab3eee99cbb2abe4e5d35dd51cdca3425f89dd3f01ed855837b219f",
    ),
}
ARCHIVE = "https://raw.githubusercontent.com/opengovsg/careersgovsg-jobs-data/"
FIELDS = {
    "Technology": "Infocomm Technology",
    "Engineering": "Science, Engineering & Technical",
    "Analytics": "Data Analysis & Data Mgt",
    "Finance": "Accounting & Finance",
}
AGENCIES = {
    "Transport authority": "Land Transport Authority",
    "Monetary authority": "Monetary Authority of Singapore",
    "Maritime authority": "Maritime and Port Authority of Singapore",
    "Energy regulator": "Energy Market Authority",
}


def active_hrp(ads, asof):
    day = datetime.fromisoformat(asof).replace(tzinfo=ZONE).timestamp() * 1000
    eligible = {}
    for row in ads:
        if row["platform"] != "hrp":
            continue
        if not row["startDate"] or row["startDate"] >= day + 86400000:
            continue
        if row["closingDate"] and row["closingDate"] < day:
            continue
        key = (row["jobId"], row["postingNo"])
        assert all(key) and key not in eligible
        eligible[key] = row
    return eligible


def tally(ads, group, date):
    rows = list(ads)
    ordinary = [r for r in rows if r["employmentType"] not in ("Internship", "Traineeship")]

    def zero(r):
        return bool(r["experienceRequired"]) and r["experienceYearsMin"] == 0

    def entry(r):
        return r["experienceRequired"] == "Entry level"

    return dict(
        date=date,
        group=group,
        n=len(rows),
        unknown_location=sum(not r["location"] for r in rows),
        tag=sum(map(entry, rows)),
        zero=sum(map(zero, rows)),
        ordinary=len(ordinary),
        ordinary_tag=sum(map(entry, ordinary)),
        ordinary_zero=sum(map(zero, ordinary)),
        permanent=sum(r["employmentType"] == "Permanent" for r in ordinary),
        permanent_zero=sum(zero(r) and r["employmentType"] == "Permanent" for r in ordinary),
        fixed_contract=sum(r["employmentType"] in ("Fixed Terms", "Contract") for r in ordinary),
    )


def main():
    archive = []
    flow = []
    panel = []
    for day, (sha, digest) in REVS.items():
        sleep(2)
        url = ARCHIVE + sha + "/data/job-listings.json"
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        assert sha256(response.content).hexdigest() == digest, "Unverified input"
        raw = response.json()
        rows = active_hrp(raw, day)
        print(day, len(raw), len(rows), flush=True)
        panel.append((day, rows))
        if len(panel) > 1:
            prev, prior = panel[-2]
            overlap = len(rows.keys() & prior.keys())
            flow.append(
                dict(
                    start=prev,
                    end=day,
                    initial=len(prior),
                    final=len(rows),
                    continuing=overlap,
                    absent=len(prior) - overlap,
                    newly_seen=len(rows) - overlap,
                )
            )
    common = set.intersection(*[{r["agency"] for r in rows.values()} for _, rows in panel])
    for day, rows in panel:
        archive.append(tally(rows.values(), "All HRP", day))
        archive.append(
            tally((r for r in rows.values() if r["agency"] in common), "Common agencies", day)
        )
        for specs, col in [(FIELDS, "field"), (AGENCIES, "agency")]:
            for name, item in specs.items():
                part = [r for r in rows.values() if r[col] == item]
                if part:
                    archive.append(tally(part, name, day))
    write(Path("data/snapshots/expansion_public.csv"), archive)
    write(Path("data/snapshots/expansion_overlap.csv"), flow)


if __name__ == "__main__":
    main()
