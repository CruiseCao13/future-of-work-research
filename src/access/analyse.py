"""EXP-033. Compare verified postings with a dated, anonymous entry profile."""

from pathlib import Path

import pandas as pd

META = Path("data/metadata")
ADS = Path("data/processed/access_ads.csv")
OLDER = Path("data/processed/hiring_ads.csv")
DATE = "2026-12-22"
ADJACENT = ["Commodity adjacent", "Trading adjacent"]


def screen(d):
    """Codes 2, 4 and 5 only. No row verifies every gate for the reference profile."""
    x = d.copy()
    x["junior_title"] = x.title.str.contains(
        r"\b(?:entry|graduate|trainee|junior|apprentice|fresh)\b", case=False
    ).astype(int)
    x["contract_flag"] = x.employment_type.str.contains(
        "contract|part-time", case=False
    ).astype(int)
    x["fresh_90"] = x.first_published.between("2026-09-24", DATE).astype(int)
    x["class_unknown_rights"] = 2
    x.loc[pd.to_numeric(x.years, errors="coerce").gt(1), "class_unknown_rights"] = 4
    # Two unnumbered requirements supported by the manual register.
    x.loc[x.ad_id.isin(["HG-carta-8234954003", "HG-datadog-8442250"]), "class_unknown_rights"] = 4
    # An existing graduate without another programme cannot meet the graduation window.
    x.loc[x.ad_id.eq("HG-drweng-8461535"), "class_unknown_rights"] = 5
    x["class_needs_new_pass"] = x.class_unknown_rights
    x.loc[x.citizenship.ne(""), "class_needs_new_pass"] = 5
    return x


def validate(x, visits, old):
    assert visits.source_id.is_unique and visits.status.dropna().eq(200).all()
    assert visits.checked.str.startswith(DATE).all()
    assert visits.reviewed.sum() == len(x)
    assert set(x.source_id) <= set(visits.source_id)
    assert x.first_published.le(DATE).all()
    assert (x.deadline.eq("") | x.deadline.ge(DATE)).all()
    assert x.ad_id.is_unique and x.url.is_unique
    verified = x[~x.ad_id.str.startswith("PL-")]
    assert verified.text_fingerprint.is_unique
    assert not x.duplicated(["employer", "title"]).any()
    assert x.url.str.startswith("https://").all()
    assert verified.text_fingerprint.str.fullmatch("[0-9a-f]{64}").all()
    assert x.loc[x.ad_id.str.startswith("PSA-"), "deadline"].ne("").all()
    matched = x.merge(old, on="ad_id", validate="one_to_one")
    assert len(matched) == x.previous_cluster.ne("").sum()
    assert matched.text_fingerprint_x.eq(matched.text_fingerprint_y).all()
    assert matched.ad_id.eq(matched.previous_cluster).all()


def summary(x):
    out = []
    for k, d in x.groupby("path"):
        out.append(
            dict(
                path=k,
                ads=len(d),
                employers=d.employer.nunique(),
                numeric_years=d.years.ne("").sum(),
                two_plus=pd.to_numeric(d.years, errors="coerce").gt(1).sum(),
                unknown=d.class_unknown_rights.eq(2).sum(),
                experience=d.class_unknown_rights.eq(4).sum(),
                conflict=d.class_unknown_rights.eq(5).sum(),
                pass_conflict=d.class_needs_new_pass.eq(5).sum(),
                invitations=d.invitation.sum(),
                junior_titles=d.junior_title.sum(),
                pay=d.salary_max.ne("").sum(),
                excluding_psa=d.employer.ne("PSA Singapore").sum(),
                documented_deadline=d.deadline.ne("").sum(),
                previous_ids=d.previous_cluster.ne("").sum(),
                recent=d.fresh_90.sum(),
                unknown_recent=(
                    d.class_unknown_rights.eq(2) & d.fresh_90.eq(1) & d.contract_flag.eq(0)
                ).sum(),
            )
        )
    return pd.DataFrame(out)


def disclosure(d):
    """Industry composition in the first board file only, including multi-site posts."""
    p = d.assign(pay=d.currency.eq("SGD") & (d.salary_min.ne("") | d.salary_max.ne("")))
    return (
        p.groupby("segment")
        .agg(ads=("ad_id", "size"), pay=("pay", "sum"), employers=("employer", "nunique"))
        .join(p[p.pay].groupby("segment").employer.nunique().rename("disclosing_employers"))
        .fillna(0)
        .astype(int)
        .reset_index()
    )


def main():
    ads = pd.read_csv(ADS, keep_default_na=False)
    old = pd.read_csv(OLDER, keep_default_na=False)
    visits = pd.read_csv(META / "access_visits.csv")
    validate(ads, visits, old)
    results = screen(ads)
    results.to_csv("tables/access_cases.csv", index=False)
    summary(results).to_csv("tables/access_paths.csv", index=False)
    disclosure(old).to_csv("tables/access_disclosure.csv", index=False)
    print(f"Checked {len(ads)} adverts, {ads.employer.nunique()} employer labels.")


if __name__ == "__main__":
    main()
