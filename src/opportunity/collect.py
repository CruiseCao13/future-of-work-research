"""Retrieve Singapore public procurement awards into a dated, resumable local cache."""

import json
import hashlib
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo
import requests

CODE = "d_acde1106003906a75c3fa052592f2fcb"
BASE = f"https://api-open.data.gov.sg/v1/public/api/datasets/{CODE}/"


def get(url):
    for trial in range(3):
        time.sleep(7 * 2**trial)
        try:
            res = requests.get(
                url,
                headers={"User-Agent": "FutureOfWorkResearch/0.2 (public statistics)"},
                timeout=60,
            )
        except (requests.Timeout, requests.ConnectionError):
            if trial == 2:
                raise
            continue
        if res.status_code in (429, 500, 502, 503, 504) and trial < 2:
            delay = res.headers.get("Retry-After", "0")
            if not delay.isdigit() or int(delay) > 120:
                res.raise_for_status()
            time.sleep(int(delay))
            continue
        res.raise_for_status()
        return res
    raise RuntimeError("Collection failed")


def collect():
    date = datetime.now(ZoneInfo("Asia/Singapore")).date().isoformat()
    dest = Path(f"data/raw/opportunity/{date}")
    dest.mkdir(parents=True, exist_ok=True)
    file = dest / "awards.csv"
    if file.exists():
        assert (
            hashlib.sha256(file.read_bytes()).hexdigest() == (dest / "checksum").read_text().strip()
        )
        return file
    metadata = get(
        f"https://api-production.data.gov.sg/v2/public/api/datasets/{CODE}/metadata"
    ).json()["data"]
    assert metadata["datasetId"] == CODE and not metadata["isDeprecated"]
    (dest / "metadata.json").write_text(json.dumps(metadata, indent=2))
    get(BASE + "initiate-download")
    info = get(BASE + "poll-download").json()["data"]
    assert info["status"] == "DOWNLOAD_SUCCESS"
    target = urlsplit(info["url"])
    assert target.scheme == "https" and (target.hostname or "").endswith(
        (".amazonaws.com", ".data.gov.sg")
    )
    content = get(info["url"]).content
    assert content.startswith(b"tender_no,tender_description,agency,")
    (dest / "checksum").write_text(hashlib.sha256(content).hexdigest())
    temp = dest / "incoming.part"
    temp.write_bytes(content)
    temp.rename(file)
    return file


if __name__ == "__main__":
    print(collect())
