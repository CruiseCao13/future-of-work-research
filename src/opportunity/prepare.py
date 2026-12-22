"""Build a privacy-reduced feature archive from the licensed MOF file."""

import hashlib
import re
import csv
from collections import defaultdict
from pathlib import Path
from datetime import datetime

ROOT = Path("data/raw/opportunity/2026-12-22")
OUTPUT = Path("data/snapshots/opportunity_tenders.csv")
SHA = "cff64371cb6d84348fb05f23068e9287a8bba6d7e7cb049c10226dc7f6afa30e"
STOP = set(
    "the for and from of or to in at by on an a is as with its including provision supply delivery provide services service quotation quotations invitation tender tenders contract year years month months period term optional option extend one two three four five six appointment singapore procurement seeking agency appointed required through renewal annual it this day days request proposal proposals".split()
)
PATTERNS = {
    "AI terms": r"\b(?:artificial intelligence|genai|generative ai|large language models?|ai)\b",
    "Model checks": r"\b(?:ai|model|llm|artificial intelligence) (?:test|evaluat|validat|assurance|audit|verif)|\b(?:test\w*|evaluat\w*|validat\w*|audit\w*|verif\w*) (?:of )?(?:ai|llm|artificial intelligence)\b",
    "Wider model screen": r"\b(?:validat|evaluat|audit|check|assess|test)\w*\b.{0,80}\bmodel\b|\bmodel\b.{0,80}\b(?:validat|evaluat|audit|check|assess|test)\w*\b",
    "Data checks": r"\bdata (?:quality|cleans|validat|matching|verification|reconcil)|\breconciliation\b",
    "Digitisation": r"\bdigiti[sz]ation\b|\bdocument scanning\b",
    "Data platforms": r"\bdata (?:analytics|migration|management|conversion|warehouse|platform)\b",
    "Process automation": r"\brobotic process automation\b|\brpa\b",
    "Robotics": r"\brobot(?:s|ic|ics)?\b(?! process automation)",
    "Monitoring systems": r"\bmonitoring systems?\b",
    "Calibration": r"\bcalibrat",
    "Energy work": r"\benergy (?:audit|efficien|management|perform|optim)",
    "Equipment upkeep": r"\b(?:preventive|preventative|predictive|corrective) maintenance\b",
    "Inventory": r"\b(?:inventory|warehouse|fleet|asset) management\b",
    "Financial data": r"\b(?:invoic\w*|financial reporting|accounts payable|accounts receivable)\b",
}


def code(s):
    return hashlib.sha256(s.encode()).hexdigest()[:16]


def features(title):
    title = " ".join(re.findall("[a-z0-9]+", title.lower()))
    words = {code(w)[:10] for w in title.split() if w.isalpha() and len(w) >= 3 and w not in STOP}
    return dict(
        normal=code(title),
        tokens=" ".join(sorted(words)),
        topics="|".join(k for k, pattern in PATTERNS.items() if re.search(pattern, title)),
        bundle=int(
            bool(
                re.search(
                    r"\b(?:install\w*|commission\w*|supply|equipment|licen[cs]\w*|construct\w*)\b",
                    title,
                )
            )
        ),
    )


def prepare():
    raw = ROOT / "awards.csv"
    if hashlib.sha256(raw.read_bytes()).hexdigest() != SHA:
        raise ValueError("Review upstream vintage before processing")
    groups = defaultdict(list)
    with raw.open() as f:
        for r in csv.DictReader(f):
            groups[r["tender_no"]].append(r)
    rows = []
    for tid, group in sorted(groups.items()):
        first = group[0]
        for k in ["tender_description", "agency", "award_date", "tender_detail_status"]:
            if len({r[k] for r in group}) != 1:
                raise ValueError((tid, k))
        date = datetime.strptime(first["award_date"], "%d/%m/%Y").date()
        status = first["tender_detail_status"]
        won = status != "Awarded to No Suppliers"
        single = status == "Awarded to Suppliers" and len(group) == 1
        rows.append(
            dict(
                tender=tid,
                buyer=first["agency"],
                date=date,
                fy=date.year - int(date.month < 4),
                lines=len(group),
                status=status,
                won=int(won),
                vendor=code(first["supplier_name"].strip().upper()) if single else "",
                amount=first["awarded_amt"] if single else "",
                **features(first["tender_description"]),
            )
        )
    with OUTPUT.open("w", newline="") as out:
        w = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    prepare()
