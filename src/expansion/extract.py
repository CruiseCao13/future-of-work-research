"""Build a private screening record from the dated Workable XML transfer."""

from collections import defaultdict, Counter
from datetime import date
from email.utils import parsedate_to_datetime
import gzip
from hashlib import sha256
from pathlib import Path
import re
import unicodedata
import xml.etree.ElementTree as ET
from src.hiring.extract import normal, write, read, collapse, shingles, ZONE
from src.hiring.rules import sections, classify, features

BASE = Path("data/raw/expansion")
META = Path("data/metadata")
XML = BASE / "workable.xml.gz"
HASH = "8a1b51bb5d84a338a5a1a1086e774c892fd2d67caf87facbee405408c4c1634e"
DAY = "2026-12-22"
ENTRY = r"\b(?:fresh graduates?|recent graduates?|new graduates?|no (?:prior |previous |working )?experience (?:is )?(?:necessary|required|needed)|without (?:any )?(?:prior |working )?experience|entry[- ]level)\b"
POOLS = r"\b(?:open application|expressions? of interest|general application|talent (?:pool|community|network)|spontaneous application|future opportunities|join our team|job fair|open house|walk[- ]in interview|career fair|speculative application|register your interest)\b"
LANG = r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]"


def field_rows(path):
    """Only consume fully delimited records. A partial response never establishes absence."""
    rows = {}
    sites = defaultdict(set)
    n = Counter()
    with gzip.open(path, "rb") as stream:
        try:
            for _, el in ET.iterparse(stream):
                if el.tag != "job":
                    continue
                r = {item.tag: (item.text or "").strip() for item in el}
                el.clear()
                k = r["referencenumber"]
                sites[k].add((r["country"], r["city"]))
                n["all_closed"] += 1
                if r["country"] == "SG":
                    n["singapore"] += 1
                    if k in rows:
                        n["same_id"] += 1
                    else:
                        rows[k] = r
        except EOFError:
            n["interrupted"] = 1
    return rows, sites, n


def format_row(r, sites, review, sponsor):
    title = unicodedata.normalize("NFKC", " ".join(r["title"].split()))
    ref = r["referencenumber"]
    if (
        not title
        or not r["company"]
        or not re.fullmatch("[A-Z0-9]+", ref)
        or r["url"] != "https://apply.workable.com/j/" + ref
    ):
        return "identifier"
    if re.search(r"\binternal (?:use|only)\b", title, re.I):
        return "internal"
    if review.get(ref) == "referral programme":
        return "referral"
    if review.get(ref) == "uncertain country":
        return "geography"
    if re.search(POOLS, title, re.I) or review.get(ref) == "pool":
        return "pool"
    when = parsedate_to_datetime(r["date"]).astimezone(ZONE).date()
    if when.isoformat() > DAY:
        return "date"
    lines = list(sections(r["description"]))
    body = " ".join(t for _, t in lines)
    if len(body) < 100:
        return "short"
    if re.search(LANG, title + r["company"] + r["city"] + body[:100]):
        return "language"

    def hit(rx):
        return int(bool(re.search(rx, body, re.I)))

    sites_issued = sites[ref]
    multi = int(len(sites_issued) > 1 or review.get(ref) == "multiple countries")
    loc = int(r["city"].lower() == "singapore" and not multi)
    ad = dict(
        ad_id="XW-" + ref,
        source_id="X-W",
        url=r["url"],
        frame="Workable",
        employer=r["company"],
        sector=r["category"],
        title=title,
        normal_title=normal(title),
        market="Singapore",
        locations=r["city"],
        sg_only=loc,
        multiple_sites=multi,
        other_country=int(
            any(c != "SG" for c, _ in sites_issued) or review.get(ref) == "multiple countries"
        ),
        employment_type=r["jobtype"],
        remote=int(r["remote"] == "true"),
        feed_date=when.isoformat(),
        first_published=when.isoformat(),
        collected=DAY,
        age_days=(date.fromisoformat(DAY) - when).days,
        education_tag=r["education"],
        experience_tag=r["experience"],
        internship=int(
            r["experience"] == "Internship"
            or bool(re.search(r"\b(?:interns?|internships?)\b", title, re.I))
        ),
        contract=int(
            r["jobtype"] in ("Contract", "Temporary")
            or bool(re.search(r"\b(?:contract|temporary|fixed[ -]term)\b", title, re.I))
        ),
        entry_cue=hit(ENTRY),
        regional_title=int(
            bool(re.search(r"\b(?:regional|apac|asia|asean|southeast asia)\b", title, re.I))
        ),
        communication=hit(
            r"\b(?:communication|interpersonal|written and (?:verbal|oral)|verbal and written)\b"
        ),
        staff_management=hit(
            r"\b(?:leads?|manage[sd]?|supervises?|managing|leading) (?:a |the |your )?(?:\w+ ){0,2}(?:team|staff|employees|direct reports)\b"
        ),
        sponsorship=sponsor.get(ref, ""),
        sponsor_token=hit(r"\bsponsor(?:s|ship|ing|ed)?\b"),
        sponsorship_cue=hit(
            r"\b(?:visa|pass|work permit|work authori[sz]ation|employment) sponsor(?:ship)?\b|\bsponsor(?:ing)? (?:a |the |your )?(?:work |employment )?(?:visa|pass|permit)"
        ),
        status_cue=hit(
            r"\b(?:Singaporeans?|Singapore citizens?|permanent residents?|right to work|work permits?|work authori[sz]ation|employment pass|S pass)\b"
        ),
        numeric_experience=int(
            bool(
                re.search(
                    r"\b\d{1,2}[ +\-–to\d]*\s*(?:years?|yrs?)\b.{0,55}\bexperience\b", body, re.I
                )
            )
        ),
        text_fingerprint=sha256(body.encode()).hexdigest(),
        **classify(title),
        **features(lines),
    )
    # A maximum in an eligibility clause is not an experience minimum.
    if ref == "581FE6206B":
        ad["experience_floor_mention"] = None
    return ad, body


def dedup(records):
    seen_text = {}
    prev = defaultdict(list)
    pairs = []
    for ad, body in records:
        aid = ad["ad_id"]
        fingerprint = ad["text_fingerprint"]
        if fingerprint in seen_text:
            pairs.append(
                dict(
                    ad_a=seen_text[fingerprint],
                    ad_b=aid,
                    basis="identical text",
                    similarity=1,
                    collapse=1,
                )
            )
        else:
            seen_text[fingerprint] = aid
        words = shingles(body)
        for other, grams in prev[normal(ad["employer"])]:
            if fingerprint == other["text_fingerprint"]:
                continue
            inter = len(words & grams)
            sim = inter / max(1, len(words) + len(grams) - inter)
            eq = ad["normal_title"] == other["normal_title"]
            if sim >= 0.85 or eq:
                pairs.append(
                    dict(
                        ad_a=other["ad_id"],
                        ad_b=aid,
                        basis="same title" if eq else "text overlap",
                        similarity=round(sim, 5),
                        collapse=1,
                    )
                )
        prev[normal(ad["employer"])].append((ad, words))
    return pairs


def main():
    assert sha256(XML.read_bytes()).hexdigest() == HASH, (
        "Review new transfers before changing the dated release"
    )
    rows, sites, n = field_rows(XML)
    review = {r["id"]: r["decision"] for r in read(META / "expansion_review.csv")}
    sponsor = {r["id"]: r["sponsorship"] for r in read(META / "expansion_sponsorship.csv")}
    records = []
    for k in sorted(rows):
        v = format_row(rows[k], sites, review, sponsor)
        if isinstance(v, str):
            n[v] += 1
        else:
            records.append(v)
    ads = [ad for ad, _ in records]
    n["eligible"] = len(ads)
    pairs = dedup(records)
    n["identical_text_groups"] = len({a["text_fingerprint"] for a in ads})
    write(META / "expansion_edges.csv", pairs)
    pay = {r["ad_id"]: r for r in read(META / "expansion_pay.csv")}
    for a in ads:
        if a["ad_id"] in pay:
            a.update(pay[a["ad_id"]], currency="SGD")
    reps = collapse(ads, pairs)
    for a in reps:
        del a["first_published"]
    n["clusters"] = len(reps)
    n["unique_titles"] = len({(a["employer"], a["normal_title"]) for a in ads})
    write(Path("data/processed/expansion_ads.csv"), reps)
    write(
        META / "expansion_excluded.csv",
        [
            dict(ad_id=a["ad_id"], representative=a["representative"])
            for a in ads
            if a["ad_id"] != a["representative"]
        ],
    )
    write(META / "expansion_screen.csv", [dict(n)])
    print(n, flush=True)


if __name__ == "__main__":
    main()
