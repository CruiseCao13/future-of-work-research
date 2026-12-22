"""Recheck public listings without contacting applicants or opening forms."""

import json
import time
from contextlib import contextmanager
from pathlib import Path
from hashlib import sha256
from urllib.robotparser import RobotFileParser
from datetime import datetime

import requests

from src.hiring.collect import AGENT, ZONE

ROOT = Path("data/raw/access")
TODAY = datetime.now(ZONE).strftime("%Y-%m-%d")


@contextmanager
def lock():
    ROOT.mkdir(mode=0o700, parents=True, exist_ok=True)
    latch = ROOT / "active"
    latch.mkdir()
    try:
        yield
    finally:
        latch.rmdir()


def retrieve(urls):
    """Use an isolated cache for each daily visit. Stop on policy or rate signals."""
    folder = ROOT / TODAY
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    policy = {}
    agent = requests.Session()
    agent.headers["User-Agent"] = AGENT
    for key, url in urls:
        host = url.split("/")[2]
        dst = folder / (key + ".body")
        meta = dst.with_suffix(".json")
        if meta.exists():
            continue
        if host not in policy:
            response = agent.get(f"https://{host}/robots.txt", timeout=25)
            response.raise_for_status()
            parser = RobotFileParser()
            parser.parse(response.content.decode("utf-8-sig").splitlines())
            policy[host] = parser
        parser = policy[host]
        if not parser.can_fetch(AGENT, url):
            raise RuntimeError("Review permission for " + host)
        time.sleep(max(3, parser.crawl_delay(AGENT) or 0))
        try:
            r = agent.get(url, timeout=35, allow_redirects=False)
        except requests.RequestException as e:
            print(key, type(e).__name__)
            continue
        info = {
            "key": key,
            "checked": datetime.now(ZONE).isoformat(timespec="seconds"),
            "status": r.status_code,
            "url": url,
            "server_date": r.headers.get("date", ""),
        }
        if r.status_code == 200:
            info["sha256"] = sha256(r.content).hexdigest()
            dst.write_bytes(r.content)
        meta.write_text(json.dumps(info))
        print(key, info["status"], info["server_date"], flush=True)
        if r.status_code in [401, 403, 429]:
            raise RuntimeError("Check source access and rate limits")


if __name__ == "__main__":
    import csv

    with lock(), open("data/metadata/access_frame.csv") as handle:
        retrieve([(r["key"], r["url"]) for r in csv.DictReader(handle)])
