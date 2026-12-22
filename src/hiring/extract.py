"""Reduce a local point-in-time cache to public facts and non-reversible indicators."""

from collections import Counter
import csv
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

from .collect import FRAME, LFRAME, ZONE, source_id
from .rules import classify, features, sections

DATE = "2026-12-22"
ROOT = Path("data/raw/hiring")
INPUT = ROOT / DATE
META = Path("data/metadata")
DATA = Path("data/processed/hiring_ads.csv")


def read(path):
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def write(path, rows):
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def canonical(url):
    parts = urlsplit(url)
    query = urlencode(
        [(k, v) for k, v in parse_qsl(parts.query) if k.lower() in {"gh_jid", "id"} and v.isdigit()]
    )
    return urlunsplit((parts.scheme, parts.netloc.lower(), parts.path.rstrip("/"), query, ""))


def normal(text):
    return " ".join(re.findall(r"[a-z0-9+#]+", unicodedata.normalize("NFKD", text).lower()))


def sg_date(stamp):
    return datetime.fromisoformat(stamp).astimezone(ZONE).date().isoformat() if stamp else ""


def prepare(j, origin, meta):
    """Standardise fields from two platforms without treating creation as publication."""
    lever = origin.startswith("HL-")
    if lever:
        c = j["categories"]
        locations = c.get("allLocations") or [c.get("location") or ""]
        loc = "; ".join(locations)
        chunks = [j.get("description") or ""]
        for bullet in j.get("lists", []):
            chunks.extend([f"<h3>{bullet['text']}</h3>", bullet["content"]])
        chunks.append(j.get("additional") or "")
        text = "\n".join(chunks)
        url = j["hostedUrl"]
        title = j["text"]
        employer = meta["employer"]
        contract = c.get("commitment") or ""
        remote = j.get("workplaceType", "")
        if remote == "unspecified":
            remote = ""
    else:
        loc = j["location"]["name"]
        text = j["content"]
        title = j["title"]
        employer = j["company_name"].strip()
        url = j["absolute_url"]
        contract = remote = ""
    if not re.search(r"\bsingapore\b", loc, re.I):
        return "outside"
    if not lever and not j["internal_job_id"]:
        return "prospect"
    if j.get("language", "en") != "en" or re.search(r"[\u3400-\u9fff]", title + loc):
        return "language"
    if re.search(
        r"talent (?:network|community|pool)|open application|expression of interest|future opportunities|general application|join our team|general intern opportunities|info day",
        title,
        re.I,
    ):
        return "pool"
    if sg_date(j.get("first_published")) > DATE or (
        j.get("application_deadline") and sg_date(j["application_deadline"]) < DATE
    ):
        return "date"
    if not url.startswith("https://") or str(j["id"]) not in url or not title or not employer:
        return "identifier"
    lines = list(sections(text))
    body = " ".join(line for _, line in lines)
    if len(body) < 100:
        return "short"
    if re.search(r"[\u3400-\u9fff]", body[:90]):
        return "language"
    local = bool(re.fullmatch(r"(?:remote\s*-\s*)?singapore(?:,\s*singapore)?", loc.strip(), re.I))
    out = dict(
        ad_id=origin + "-" + str(j["id"]),
        source_id=origin,
        url=canonical(url),
        employer=employer,
        title=unicodedata.normalize("NFKC", " ".join(title.split())),
        normal_title=normal(title),
        segment=meta["segment"],
        market="Singapore",
        locations=loc.strip(),
        sg_only=int(local),
        employment_type=contract,
        workplace=remote,
        first_published=sg_date(j.get("first_published")),
        collected=DATE,
        deadline=sg_date(j.get("application_deadline")),
        posting_group=j.get("internal_job_id") or "",
        verification="API",
        text_fingerprint=sha256(body.encode()).hexdigest(),
        **classify(title),
        **features(lines),
    )
    return out, body


def shingles(body):
    words = normal(body).split()
    return set(zip(words, words[1:], words[2:], words[3:], words[4:]))


def candidates(records):
    """Overlapping Singapore location by design. Group by employer, then compare text."""
    seen = {}
    for ad, body in records:
        adid = ad["ad_id"]
        grams = shingles(body)
        previous = seen.setdefault(ad["employer"], [])
        for other, other_grams in previous:
            inter = len(grams.intersection(other_grams))
            similarity = inter / max(1, len(grams) + len(other_grams) - inter)
            match = ad["normal_title"] == other["normal_title"]
            group = ad["posting_group"] and ad["posting_group"] == other["posting_group"]
            if similarity >= 0.85 or match or group:
                yield dict(
                    ad_a=other["ad_id"],
                    ad_b=adid,
                    similarity=round(similarity, 4),
                    same_title=int(match),
                    same_group=int(bool(group)),
                )
        previous.append((ad, grams))


def load():
    records = []
    coverage = []
    sources = []
    used = set()
    for frame in (FRAME, LFRAME):
        lever = frame == LFRAME
        for item in read(frame):
            board = item["board"]
            origin = source_id(board, lever)
            stem = origin if lever else board
            log = INPUT / (stem + ".meta")
            if not log.exists():
                raise FileNotFoundError(log)
            info = json.loads(log.read_text())
            assert info["time"][:10] == DATE
            count = Counter()
            names = set()
            if info["status"] == 200:
                content = (INPUT / (stem + ".json")).read_bytes()
                assert sha256(content).hexdigest() == info["sha256"]
                response = json.loads(content)
                for j in response if lever else response["jobs"]:
                    result = prepare(j, origin, item)
                    if isinstance(result, str):
                        count[result] += 1
                        continue
                    ad, _ = result
                    names.add(ad["employer"])
                    keys = (ad["ad_id"], ad["url"])
                    if used.intersection(keys):
                        count["duplicate"] += 1
                    else:
                        records.append(result)
                        count["candidate"] += 1
                        used.update(keys)
                if count["candidate"]:
                    org = " and ".join(sorted(names))
                    sources.append(
                        dict(
                            id=origin,
                            title=org + " public job postings",
                            organisation=org,
                            published="",
                            period=DATE,
                            retrieved=DATE,
                            url=info["url"],
                            doi="",
                            category="Employer job board",
                            geography="Singapore-inclusive locations",
                            version="Lever v0" if lever else "Greenhouse v1",
                            licence="Public read API. No blanket reuse assumed.",
                            redistribution="References, derived features and counts only",
                            reliability="First-party adverts via hiring platform",
                            limitations="Live endpoint changes. May include evergreen, multi-site or pooled openings. No hires observed.",
                            sha256=info["sha256"],
                        )
                    )
            coverage.append(
                dict(
                    board_id=origin,
                    endpoint=info["url"],
                    status=info["status"],
                    retrieved=info["time"],
                    sha256=info.get("sha256", ""),
                    total=info.get("total"),
                    **{
                        k: count[k]
                        for k in "outside prospect language pool date identifier short duplicate candidate".split()
                    },
                )
            )
    return sorted(records, key=lambda pair: pair[0]["ad_id"]), coverage, sources


def collapse(ads, pairs):
    """Retain a single representative per connected component."""
    by_id = {a["ad_id"]: a for a in ads}
    labels = {i: i for i in by_id}

    def root(i):
        while labels[i] != i:
            i = labels[i]
        return i

    for p in pairs:
        if int(p["collapse"]):
            labels[root(p["ad_a"])] = root(p["ad_b"])
    groups = {}
    for i in labels:
        groups.setdefault(root(i), []).append(i)
    for ids in groups.values():
        best = max(ids, key=lambda i: (int(by_id[i]["sg_only"]), by_id[i]["first_published"], i))
        for i in ids:
            by_id[i]["representative"] = best
    return [ad for ad in ads if ad["ad_id"] == ad["representative"]]


def main():
    records, coverage, sources = load()
    pairs = list(candidates(records))
    write(ROOT / "review.csv", pairs)
    with (ROOT / "audit.json").open("w") as h:
        json.dump({a["ad_id"]: dict(**a, body=b) for a, b in records}, h)
    decisions = read(META / "hiring_review.csv")
    lookup = {(r["ad_a"], r["ad_b"]): r for r in decisions}
    assert {(p["ad_a"], p["ad_b"]) for p in pairs} == set(lookup), (
        "Review new candidate pairs before release"
    )
    pay = {p["ad_id"]: p for p in read(META / "hiring_pay_review.csv")}
    items = []
    for a, _ in records:
        if a["ad_id"] in pay:
            a.update(pay[a["ad_id"]], currency="SGD")
        items.append(a)
    assert set(pay).issubset({a["ad_id"] for a in items})
    ads = collapse(items, decisions)
    write(DATA, ads)
    write(META / "hiring_excluded.csv", [a for a in items if a["ad_id"] != a["representative"]])
    write(META / "hiring_collection.csv", coverage)
    for code, org, url, version in [
        (
            "H-GUIDE-G",
            "Greenhouse",
            "https://docs.greenhouse.io/job-board.html",
            "Job Board API v1",
        ),
        ("H-GUIDE-L", "Lever", "https://github.com/lever/postings-api", "Postings API v0"),
    ]:
        sources.append(
            dict(
                id=code,
                title=version,
                organisation=org,
                published="",
                period="",
                retrieved=DATE,
                url=url,
                doi="",
                category="API documentation",
                geography="International",
                version=version,
                licence="Publisher terms",
                redistribution="Link only",
                reliability="Platform documentation",
                limitations="Access and identifier definitions. No guarantee of vacancy validity.",
                sha256="",
            )
        )
    write(META / "hiring_sources.csv", sources)
    print(len(ads), "ads from", len(sources) - 2, "boards")


if __name__ == "__main__":
    main()
