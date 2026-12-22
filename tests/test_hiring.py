"""Public feature checks and isolated hand-written extractor counterexamples."""

from collections import Counter
import re
from urllib.parse import urlsplit, parse_qsl

from src.hiring.extract import DATA, META, canonical, collapse, read
from src.hiring.rules import SKILLS, classify, features, sections, skills


def test_short_terms():
    assert not skills("Go-to-market. R&D and C-level. C#.")
    assert not skills("Objective-C and coding. ML/TF controls")
    assert skills("C/C++") == {"C", "C++"}
    assert skills("R, Go and Python") == {"R", "Go", "Python"}
    assert skills("AI / ML, GenAI and machine learning") == {"AI", "ML"}
    assert not skills("go live, embedded email and html")
    assert skills("Cloud on AWS, JavaScript and MySQL") == {"AWS", "JavaScript", "MySQL"}


def test_limits_and_sections():
    lines = list(
        sections(
            "&lt;h2&gt;Minimum qualifications&lt;/h2&gt;<p>3–5 years of relevant experience using SQL.</p><p>Bachelor's degree.</p><h3>Preferred qualifications</h3><li>Python preferred</li>"
        )
    )
    m = features(lines)
    assert m["experience_floor_mention"] == 3 and m["experience_upper_mention"] == 5
    assert m["degree_mentions"] == "bachelor"
    assert m["minimum_section_skills"] == "SQL" and m["preferred_hint_skills"] == "Python"
    assert m["salary_min"] is None and m["salary_max"] is None
    assert (
        features([("other", "An organisation with 20 years of experience.")])[
            "experience_floor_mention"
        ]
        is None
    )
    assert (
        features([("other", "Using artificial intelligence (AI) in the hiring process.")])[
            "ai_outside_notice"
        ]
        == 0
    )


def test_link_and_title():
    assert (
        canonical("https://EXAMPLE.ORG/path/?gh_src=0&gh_jid=35#apply")
        == "https://example.org/path?gh_jid=35"
    )
    assert classify("Senior Software Engineer")["technical"] == 1
    assert classify("Data Engineering Intern")["level"] == "early"
    assert classify("Data Analytics Instructor")["family"] == "Teaching"


def test_transitive_clusters():
    ads = [dict(ad_id=i, sg_only=int(i == "a"), first_published="") for i in "abcd"]
    pairs = [
        dict(ad_a=a, ad_b=b, collapse=c)
        for a, b, c in [("a", "b", 1), ("b", "c", 1), ("c", "d", 0)]
    ]
    assert [a["ad_id"] for a in collapse(ads, pairs)] == ["a", "d"]


def test_public_ads():
    rows = read(DATA)
    source_ids = {
        s["id"] for s in read(META / "hiring_sources.csv") if s["category"] == "Employer job board"
    }
    assert len(rows) == len({r["ad_id"] for r in rows}) == len({r["url"] for r in rows}) == 1017
    assert len({a["employer"] for a in rows}) == 85
    assert {a["source_id"] for a in rows} == source_ids
    assert len({a["family"] for a in rows} - {"Unclassified"}) == 58
    for a in rows:
        assert a["title"] and a["employer"] and a["verification"] == "API"
        assert a["market"] == "Singapore" and "singapore" in a["locations"].lower()
        assert a["first_published"] <= a["collected"] == "2026-12-22"
        assert not a["deadline"] or a["deadline"] >= a["collected"]
        assert (
            urlsplit(a["url"]).scheme == "https"
            and a["ad_id"].removeprefix(a["source_id"] + "-") in a["url"]
        )
        assert set(filter(None, a["skills"].split("|"))) <= set(SKILLS)
        assert a["representative"] == a["ad_id"]
        assert not re.search(r"[\u3400-\u9fff]", str(a))
        assert bool(a["salary_min"]) == bool(a["salary_max"])
        if a["salary_min"]:
            assert 0 < int(a["salary_min"]) <= int(a["salary_max"]) and a["currency"] == "SGD"
        assert re.fullmatch(r"[0-9a-f]{64}", a["text_fingerprint"])


def test_snapshot_reconciliation():
    rows = read(DATA)
    rejected = read(META / "hiring_excluded.csv")
    attempted = read(META / "hiring_collection.csv")
    assert len(attempted) == 176
    for a in attempted:
        if a["status"] == "200":
            assert int(a["total"]) == sum(
                int(a[k])
                for k in "outside prospect language pool date identifier short duplicate candidate".split()
            )
    assert len(rows) + len(rejected) == sum(int(a["candidate"]) for a in attempted) == 1122
    assert {a["representative"] for a in rejected} <= {a["ad_id"] for a in rows}
    rebuilt = collapse(rows + rejected, read(META / "hiring_review.csv"))
    assert {a["ad_id"] for a in rebuilt} == {a["ad_id"] for a in rows}


def test_independent_counts():
    rows = read(DATA)
    tech = [a for a in rows if a["technical"] == "1"]
    assert len(tech) == 334
    assert Counter(a["employer"] for a in tech).most_common(1)[0][1] == 59
    assert sum(int(a["sg_only"]) for a in rows) == 719
    assert sum(bool(a["salary_min"]) for a in rows) == 22
    assert sum(a["pay_basis"] == "base" and a["frequency"] == "annual" for a in rows) == 8
    assert sum("AI" in a["skills"].split("|") for a in rows) == 538
    assert sum(int(a["ai_outside_notice"]) for a in rows) == 473
    assert sum("Python" in a["skills"].split("|") for a in tech) == 191
    assert sum("SQL" in a["skills"].split("|") for a in tech) == 64
    assert sum("R" in a["skills"].split("|") for a in tech) == 8


def test_public_privacy():
    for a in read(DATA) + read(META / "hiring_excluded.csv"):
        url = urlsplit(a["url"])
        assert not (url.username or url.password or url.fragment)
        assert all(k in {"id", "gh_jid"} and v.isdigit() for k, v in parse_qsl(url.query))
        assert all(ch.isascii() or ch in "–—" for ch in "".join(a.values()))
        assert "@" not in str(a)
        for field in ("title", "employer", "locations", "workplace", "employment_type"):
            assert not re.search(r"\d{7,}", a[field])
            assert not a[field].startswith(("=", "+", "-", "@"))
