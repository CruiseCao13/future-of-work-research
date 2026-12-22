"""Optional new Workable transfer, no automatic retry or release replacement."""

from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from time import time
import json
from urllib.robotparser import RobotFileParser
import requests

ROOT = Path("data/raw/expansion")
FEED = "https://www.workable.com/boards/workable.xml"
AGENT = "FutureOfWorkResearch/0.2 (+https://github.com/CruiseCao13/future-of-work-research)"


def fetch():
    """Checkpoint attempts, respect rate limits across dates, isolate partial files."""
    folder = ROOT / "vintages"
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    now = datetime.now(timezone.utc)
    # The initial failed compression retry yielded a one-day cooldown.
    resume = datetime.fromisoformat("2026-12-23T08:29:26+00:00").timestamp()
    for file in folder.glob("*.json"):
        resume = max(resume, json.loads(file.read_text())["retry_after"])
    if now.timestamp() < resume:
        raise RuntimeError("Acquisition paused by source cooldown")
    stem = now.strftime("%Y-%m-%d")
    log = folder / f"{stem}.json"
    tmp = folder / f"{stem}.xml.gz.partial"
    entry = {
        "timestamp": now.isoformat(),
        "url": FEED,
        "retry_after": time() + 86400,
        "complete": False,
    }
    with log.open("x") as f:
        json.dump(entry, f)
    policy = requests.get(
        "https://www.workable.com/robots.txt", headers={"User-Agent": AGENT}, timeout=30
    )
    policy.raise_for_status()
    parser = RobotFileParser()
    parser.parse(policy.text.splitlines())
    if not parser.can_fetch(AGENT, FEED) or parser.crawl_delay(AGENT):
        raise RuntimeError("Review the changed publisher policy before collecting")
    checksum = sha256()
    try:
        with requests.get(
            FEED,
            headers={"User-Agent": AGENT, "Accept-Encoding": "gzip"},
            stream=True,
            timeout=(20, 90),
            allow_redirects=False,
        ) as response:
            entry["status"] = response.status_code
            entry["last_modified"] = response.headers.get("Last-Modified", "")
            retry = response.headers.get("Retry-After")
            if retry:
                from email.utils import parsedate_to_datetime

                requested = (
                    time() + int(retry)
                    if retry.isdigit()
                    else parsedate_to_datetime(retry).timestamp()
                )
                entry["retry_after"] = max(entry["retry_after"], requested)
            response.raise_for_status()
            if response.status_code != 200 or response.headers.get("Content-Encoding") != "gzip":
                raise ValueError("Review transfer format")
            with tmp.open("xb") as target:
                for part in response.raw.stream(65536, decode_content=False):
                    target.write(part)
                    checksum.update(part)
            tmp.rename(folder / f"{stem}.xml.gz")
            entry["complete"] = True
    finally:
        entry["sha256"] = checksum.hexdigest()
        log.write_text(json.dumps(entry, indent=2) + "\n")
    return log


if __name__ == "__main__":
    print(fetch())
