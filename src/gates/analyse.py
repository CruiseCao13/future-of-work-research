"""EXP-042. Compare stated technical conditions and legal uncertainty separately."""

from pathlib import Path

import pandas as pd

DATA = Path("data/processed")
AS_OF = "2026-12-22"
CLUSTER = {
    "Infrastructure": "A",
    "Supply": "B",
    "Equipment": "C",
    "Technology": "D",
    "Energy": "E",
    "Risk": "E",
    "Trading adjacent": "E",
    "Commodity adjacent": "E",
}
GRADE = {
    "P": "FORMAL SCREEN PASS",
    "E": "EXPERIENCE GAP",
    "T": "TRAINABLE GAP",
    "I": "EXPLICITLY INELIGIBLE",
    "U": "INSUFFICIENT INFORMATION",
}
TITLE = r"\b(?:entry|graduate|trainee|junior|apprentice|fresh)\b"


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def legacy():
    """Retain old observations exactly once and crosswalk by immutable ad ID."""
    old = read("tables/access_cases.csv")
    audit = read(DATA / "gates_audit.csv")
    d = old.merge(audit, on="ad_id", how="outer", validate="one_to_one", indicator=True)
    assert d._merge.eq("both").all()
    d = d.drop(columns="_merge")
    d["cluster"] = d.path.map(CLUSTER)
    d["employer_group"] = d.employer
    d["panel"] = "Same-day baseline"
    d["reason"] = d.reason.str.strip()
    d["mandatory"] = d.reviewed_requirement
    d["adjacent_trading"] = d.path.isin(["Commodity adjacent", "Trading adjacent"]).astype(int)
    d["language"] = d.additional_language.where(d.additional_language.ne(""), d.language)
    # Older rows often only have task cues. Never promote a cue into a hard requirement.
    d["prior_cues"] = d[["education", "task_or_skill", "licence"]].agg(
        lambda r: " / ".join(x for x in r if x), axis=1
    )
    d["pay"] = d[["currency", "salary_min", "salary_max", "frequency", "pay_basis"]].agg(
        lambda r: " ".join(x for x in r if x), axis=1
    )
    d["rights"] = d[["work_rights", "citizenship"]].agg(
        lambda r: " / ".join(x for x in r if x), axis=1
    )
    return d.rename(columns={"preferred_or_typical": "preferred", "sponsorship": "sponsor"})


def extension():
    d = read(DATA / "gates_new.csv")
    sources = read("data/metadata/gates_sources.csv").set_index("id", verify_integrity=True)
    assert d.source_id.is_unique
    assert d.url.tolist() == sources.loc[d.source_id, "url"].tolist()
    assert set(d.index_id) - {""} <= set(sources.index)
    assert d.loc[d.include.eq("0"), "title"].str.contains("Intern").all()
    assert d.include.isin(["0", "1"]).all()
    d = d[d.include.eq("1")].copy()
    d["panel"] = "Additional employer review"
    d["focus"] = "1"
    d.loc[d.cluster.eq("A") & d.analytic.eq("0"), "focus"] = "0"
    d["ad_id"] = d["target_group"] = d.source_id
    d["adjacent_trading"] = 0
    return d


def screen(d, *, demonstrated=frozenset()):
    """Optional role IDs represent separate evidence on every ability gate for that job."""
    x = d.copy()
    x["formal_screen"] = x.grade.map(GRADE)
    # Strict verification requires applicant-level evidence of skills, outside this release.
    x["technical"] = x.formal_screen.replace({"FORMAL SCREEN PASS": "INSUFFICIENT INFORMATION"})
    if not set(demonstrated) <= set(d.ad_id):
        raise ValueError("Unknown role in ability evidence")
    x["abilities_verified"] = x.ad_id.isin(demonstrated).astype(int)
    x.loc[x.grade.eq("P") & x.abilities_verified.eq(1), "technical"] = "TECHNICALLY ELIGIBLE"
    x["technically_eligible_verified"] = x.technical.eq("TECHNICALLY ELIGIBLE").astype(int)
    assert x.technical.notna().all()
    # Separate, conditional flags. A missing applicant right is never a hard rejection.
    x["work_authorisation"] = "WORK AUTHORISATION UNRESOLVED"
    x["sponsorship"] = "SPONSORSHIP UNRESOLVED"
    x.loc[x.sponsor.eq("No EP"), "sponsorship"] = "EXPLICIT EP RESTRICTION"
    x["new_pass_conflict"] = x.rights.str.contains(
        "Citizen or permanent resident", regex=False
    ).astype(int)
    x["junior_title"] = x.title.str.contains(TITLE, case=False).astype(int)
    x["hidden_invitation"] = ((x.invitation == "1") & x.junior_title.eq(0)).astype(int)
    x["listed_date_known"] = x.first_published.ne("").astype(int)
    x["pay_cue"] = x.pay.ne("").astype(int)
    x["audit_date"] = AS_OF
    return x


def assemble():
    both = pd.concat([legacy(), extension()], ignore_index=True).fillna("")
    assert both.ad_id.is_unique and both.url.is_unique
    assert both.first_published.le(AS_OF).all()
    assert (both.deadline.eq("") | both.deadline.ge(AS_OF)).all()
    assert both.cluster.isin(list("ABCDE")).all()
    assert both.invitation.isin(["0", "1"]).all()
    assert both.focus.isin(["0", "1"]).all()
    assert (
        both.loc[both.cluster.eq("A"), "analytic"].eq(both.loc[both.cluster.eq("A"), "focus"]).all()
    )
    assert both.reason.str.len().gt(0).all()
    fields = """panel ad_id target_group source_id index_id url employer employer_group title
    first_published deadline cluster focus analytic adjacent_trading mandatory prior_cues preferred years language
    rights sponsor pay training progression commercial invitation grade reason class_unknown_rights"""
    return screen(both[fields.split()]).sort_values("ad_id", ignore_index=True)


def summarize(label, d):
    """Each observation is a published advertisement. Employer counts use grouped names."""
    counts = d.employer_group.value_counts()
    assert not counts.empty
    return dict(
        sample=label,
        ads=len(d),
        groups=d.target_group.nunique(),
        employers=len(counts),
        largest_n=counts.max(),
        hhi=(counts**2).sum() / len(d) ** 2,
        dated=d.listed_date_known.sum(),
        pay=d.pay_cue.sum(),
        verified_technical=d.technically_eligible_verified.sum(),
        title=d.junior_title.sum(),
        invited=d.invitation.eq("1").sum(),
        hidden=d.hidden_invitation.sum(),
        new_pass_conflict=d.new_pass_conflict.sum(),
        **{k: d.grade.eq(k).sum() for k in GRADE},
    )


def samples(d):
    yield "All", d
    for panel, g in d.groupby("panel"):
        yield panel, g
    for cls, g in d.groupby("cluster"):
        yield "Broad " + cls, g
    f = d[d.focus.eq("1")]
    yield "Focused", f
    for cls, g in f.groupby("cluster"):
        yield "Focused " + cls, g
    for label, g in [
        ("E without adjacent trading", f[f.cluster.eq("E") & f.adjacent_trading.eq(0)]),
        ("Title rule", f[f.junior_title.eq(1)]),
        ("Invitation in body", f[f.invitation.eq("1")]),
        ("Invitation outside title rule", f[f.hidden_invitation.eq(1)]),
        ("No PSA", f[f.employer.ne("PSA Singapore")]),
        ("Neither PSA nor SMRT", f[~f.employer.isin(["PSA Singapore", "SMRT"])]),
        ("Listed in last 90 days", f[f.first_published.between("2026-09-24", AS_OF)]),
        (
            "Listed in last 90 days without SIA",
            f[
                f.first_published.between("2026-09-24", AS_OF)
                & f.employer_group.ne("Singapore Airlines")
            ],
        ),
        ("Additional employers only", f[f.panel.eq("Additional employer review")]),
        ("No express rights conflict", f[f.new_pass_conflict.eq(0)]),
    ]:
        yield label, g


def review(d):
    blind = read(DATA / "gates_review.csv")
    r = blind.merge(
        d[["source_id", "grade", "invitation"]].loc[d.ad_id.str.startswith("GT-")],
        on="source_id",
        how="left",
        validate="one_to_one",
    )
    assert r.grade.notna().all()
    r["grade_agreement"] = r.grade.eq(r.blind_grade).astype(int)
    r["invitation_agreement"] = r.invitation.eq(r.blind_invitation).astype(int)
    return r


def main():
    d = assemble()
    out = pd.DataFrame([summarize(k, g) for k, g in samples(d)])
    d.to_csv("tables/gates_cases.csv", index=False)
    out.to_csv("tables/gates_samples.csv", index=False, float_format="%.6f")
    review(d).to_csv("tables/gates_review.csv", index=False)
    print(f"Screened {len(d)} ads with {d.focus.eq('1').sum()} in focus.")


if __name__ == "__main__":
    main()
