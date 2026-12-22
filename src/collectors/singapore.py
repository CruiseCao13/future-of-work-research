"""Fetch into a new cache only. Never replace a released vintage."""

import hashlib
import json
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from urllib.parse import urlsplit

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
    client.headers.update({"User-Agent": "FutureOfWorkResearch/0.1 (public statistics)"})

    def request(url):
        for attempt in range(3):
            time.sleep(6 * (2**attempt))
            try:
                r = client.get(url, timeout=45)
            except (requests.Timeout, requests.ConnectionError):
                if attempt == 2:
                    raise
                continue
            if r.status_code in (429, 500, 502, 503, 504) and attempt < 2:
                wait = r.headers.get("Retry-After", "0")
                if not wait.isdigit() or int(wait) > 120:
                    r.raise_for_status()
                time.sleep(int(wait))
                continue
            r.raise_for_status()
            return r
        raise ValueError("No response")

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
            request(f"https://api-open.data.gov.sg/v1/public/api/datasets/{code}/initiate-download")
            result = request(
                f"https://api-open.data.gov.sg/v1/public/api/datasets/{code}/poll-download"
            ).json()["data"]
            if not result or result["status"] != "DOWNLOAD_SUCCESS":
                raise ValueError("Unavailable download")
            target = urlsplit(result["url"])
            if target.scheme != "https" or not (target.hostname or "").endswith(
                (".amazonaws.com", ".data.gov.sg")
            ):
                raise ValueError("Review provider download host")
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
