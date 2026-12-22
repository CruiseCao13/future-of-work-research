"""Retrieve two open national comparator series, preserving separate vintages."""

from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
from urllib.parse import urlsplit
from src.opportunity.collect import get

SERIES = {
    "temperature": "d_755290a24afe70c8f9e8bcbf9f251573",
    "occupancy": "d_a728577abbe4ff3f3409b9129be28a53",
}


def collect():
    date = datetime.now(ZoneInfo("Asia/Singapore")).date().isoformat()
    dest = Path("data/raw/validation") / date
    dest.mkdir(exist_ok=True, parents=True)
    errors = []
    for name, code in SERIES.items():
        p = dest / (name + ".csv")
        try:
            if not p.exists():
                base = f"https://api-open.data.gov.sg/v1/public/api/datasets/{code}/"
                get(base + "initiate-download")
                link = get(base + "poll-download").json()["data"]["url"]
                dest_url = urlsplit(link)
                assert dest_url.scheme == "https" and dest_url.hostname.endswith(
                    (".amazonaws.com", ".data.gov.sg")
                )
                data = get(link).content
                assert len(data.splitlines()) >= 2
                p.with_suffix(".part").write_bytes(data)
                p.with_suffix(".part").rename(p)
            print(name, hashlib.sha256(p.read_bytes()).hexdigest(), flush=True)
        except Exception as err:
            errors.append((name, type(err).__name__))
    if errors:
        raise RuntimeError(errors)


if __name__ == "__main__":
    collect()
