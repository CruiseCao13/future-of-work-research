"""Offline demonstration of the past-tender lookup, with rejection for weak matches."""

import argparse
import pandas as pd
from src.opportunity.tenders import similarity
from src.opportunity.prepare import OUTPUT, features


def search(archive, buyer, description, before, threshold=0.60):
    if not 0 <= threshold <= 1:
        raise ValueError("Threshold outside [0,1]")
    words = set(features(description)["tokens"].split())
    if len(words) < 5:
        return []
    candidates = archive[archive.buyer.eq(buyer) & archive.fy.lt(before)]
    scored = [
        (r.tender, similarity(words, set(r.tokens.split())), r.date, r.status)
        for r in candidates.itertuples()
        if len(r.tokens.split()) >= 5
    ]
    return sorted(
        [s for s in scored if s[1] >= threshold], key=lambda s: (s[1], s[2], s[0]), reverse=True
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("buyer")
    parser.add_argument("description")
    parser.add_argument("--before", type=int, default=2026, help="First excluded fiscal year")
    args = parser.parse_args()
    rows = search(
        pd.read_csv(OUTPUT, keep_default_na=False), args.buyer, args.description, args.before
    )
    print("Potential comparables only. Review scope and status against MOF before use.")
    if not rows:
        print("No sufficiently similar title, insufficient detail or unknown agency.")
    for tid, score, date, status in rows[:5]:
        print(f"{tid}  {date}  {score:.2f}  {status}")
