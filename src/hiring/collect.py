"""Snapshot selected public Greenhouse and Lever boards locally. Never store ad text in Git."""

import csv
import hashlib
import json
import time
from datetime import datetime
from pathlib import Path
from urllib.robotparser import RobotFileParser
from zoneinfo import ZoneInfo

import requests

BASE = "https://boards-api.greenhouse.io"
AGENT = "FutureOfWorkResearch/1.0 (+https://github.com/CruiseCao13/future-of-work-research)"
FRAME = Path("data/metadata/hiring_frame.csv")
ZONE = ZoneInfo("Asia/Singapore")


def endpoint(board):
    return f"{BASE}/v1/boards/{board}/jobs?content=true"


LEVER = "https://api.lever.co"
LFRAME = Path("data/metadata/hiring_lever.csv")


def source_id(board, lever):
    return ("HL-" if lever else "HG-") + board


def fetch(lever=False):
    base = LEVER if lever else BASE
    frame = LFRAME if lever else FRAME
    folder = Path("data/raw/hiring") / datetime.now(ZONE).date().isoformat()
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    folder.parent.chmod(0o700)
    session = requests.Session()
    session.headers["User-Agent"] = AGENT
    policy = session.get(base + "/robots.txt", timeout=20)
    policy.raise_for_status()
    parser = RobotFileParser()
    parser.parse(policy.text.splitlines())
    for row in csv.DictReader(frame.open()):
        board = row["board"]
        stem = source_id(board, lever) if lever else board
        path = folder / (stem + ".json")
        log = folder / (stem + ".meta")
        if path.exists() or log.exists():
            continue
        url = f"{LEVER}/v0/postings/{board}?mode=json" if lever else endpoint(board)
        if not parser.can_fetch(AGENT, url):
            raise RuntimeError("Check board permissions")
        record = {"board": board, "url": url}
        for attempt in range(2):
            time.sleep(max(2, parser.crawl_delay(AGENT) or 0) + 6 * attempt)
            try:
                response = session.get(url, timeout=45, allow_redirects=False)
                record.update(status=response.status_code, time=datetime.now(ZONE).isoformat())
                if response.status_code in (401, 403, 429):
                    log.write_text(json.dumps(record))
                    raise RuntimeError("Stop and review access policy")
                if response.status_code == 200:
                    jobs = response.json() if lever else response.json()["jobs"]
                    record.update(
                        sha256=hashlib.sha256(response.content).hexdigest(),
                        total=len(jobs),
                        singapore=sum(
                            "singapore"
                            in str(
                                j["categories"].get("allLocations", j["categories"].get("location"))
                                if lever
                                else j["location"]
                            ).lower()
                            for j in jobs
                        ),
                    )
                    path.write_bytes(response.content)
                if response.status_code < 500:
                    break
            except (requests.RequestException, ValueError, KeyError) as err:
                record.update(status=type(err).__name__, time=datetime.now(ZONE).isoformat())
        log.write_text(json.dumps(record))
        print(json.dumps(record), flush=True)


if __name__ == "__main__":
    fetch()
    fetch(True)
