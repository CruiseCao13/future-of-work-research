"""Diagnostic phrase audit against original descriptions, with no listing text output."""

import re
from bs4 import BeautifulSoup

from src.hiring.extract import read, write
from src.expansion.extract import META, XML, field_rows
from src.expansion.analyse import read_ads

SUPPLEMENT = r"\b(?:no (?:\w+ ){0,3}experience|without (?:\w+ ){0,2}experience|experience (?:is )?not (?:necessary|required|needed)|new(?:ly)? grad\w*|fresh\w* grad\w*|graduates? (?:are )?(?:welcome|encouraged|may)|school leavers?|career switchers?|freshers?\b)"


def run():
    d = read_ads()
    pool = d[d.sg_only.eq(1) & d.internship.eq(0) & d.feed_date.str.startswith("2026")]
    rows, _, _ = field_rows(XML)
    alt = {r["ad_id"]: r["alternate"] for r in read(META / "expansion_alternate.csv")}
    out = []
    for a in pool.itertuples():
        plain = " ".join(
            BeautifulSoup(rows[a.ad_id[3:]]["description"], "html.parser").get_text(" ").split()
        )
        if a.entry_cue:
            # Context review of all 36 initial matches uncovered a certification label.
            code = "certification" if a.ad_id == "XW-DD21B9B0AF" else "invitation"
            out.append(dict(ad_id=a.ad_id, screen="initial", meaning=code))
        elif re.search(SUPPLEMENT, plain, re.I):
            out.append(dict(ad_id=a.ad_id, screen="supplement", meaning=alt[a.ad_id]))
    assert set(alt) == {x["ad_id"] for x in out if x["screen"] == "supplement"}
    write(META / "expansion_context.csv", out)


if __name__ == "__main__":
    run()
