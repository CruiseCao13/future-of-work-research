"""Fetch into a new cache only. Never replace a released vintage."""

import hashlib
import json
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

DATE = "2026-12-22"
META = Path("data/metadata")
CATALOGUE = json.loads((META / "sg_catalogue.json").read_text())
FROZEN = Path(f"data/snapshots/sg-{DATE}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(meta, raw):
    return dict(
        sha256=digest(raw),
        updated=meta["lastUpdatedAt"][:10],
        methodology=digest(meta["description"].encode()),
        title=meta["name"],
        organisation=meta["managedBy"],
        start=meta["coverageStart"][:10],
        end=meta["coverageEnd"][:10],
    )


def collect():
    today = datetime.now(ZoneInfo("Asia/Singapore")).date().isoformat()
    out = Path("data/raw") / f"sg-{today}"
    out.mkdir(exist_ok=True, parents=True)
    client = requests.Session()
    client.mount(
        "https://",
        HTTPAdapter(
            max_retries=Retry(
                total=3,
                backoff_factor=3,
                status_forcelist=[429, 500, 502, 503, 504],
                allowed_methods={"GET"},
            )
        ),
    )
    client.headers.update({"User-Agent": "FutureOfWorkResearch/0.1 (public statistics)"})

    def request(url):
        time.sleep(4)
        r = client.get(url, timeout=40)
        r.raise_for_status()
        return r

    issues = []
    for key, code in CATALOGUE.items():
        dest = out / f"{key}.csv"
        meta = dest.with_suffix(".json")
        try:
            if (
                dest.exists()
                and meta.exists()
                and digest(dest.read_bytes()) == json.loads(meta.read_text())["sha256"]
            ):
                print(json.dumps(dict(source=key, status="cached")))
                continue
            info = request(
                f"https://api-production.data.gov.sg/v2/public/api/datasets/{code}/metadata"
            ).json()["data"]
            if info["datasetId"] != code or info["isDeprecated"]:
                raise ValueError("Review catalogue entry")
            result = request(
                f"https://api-open.data.gov.sg/v1/public/api/datasets/{code}/poll-download"
            ).json()["data"]
            if not result or result["status"] != "DOWNLOAD_SUCCESS":
                raise ValueError("Unavailable download")
            raw = request(result["url"]).content
            if not raw.startswith((b"quarter,", b"year,", b"DataSeries,")):
                raise ValueError("Unexpected schema")
            info = fingerprint(info, raw)
            if dest.exists() and digest(dest.read_bytes()) != info["sha256"]:
                raise FileExistsError("Conflicting intraday cache")
            dest.write_bytes(raw)
            meta.write_text(json.dumps(info, indent=2) + "\n")
            print(json.dumps(dict(source=key, status="collected", sha256=info["sha256"])))
        except (requests.RequestException, KeyError, ValueError, TypeError, OSError) as error:
            issues.append(key)
            print(json.dumps(dict(source=key, error=type(error).__name__)))
    if issues:
        raise SystemExit("Incomplete sources: " + ", ".join(issues))
    return out


if __name__ == "__main__":
    collect()
