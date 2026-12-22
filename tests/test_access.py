import pandas as pd

from src.access.analyse import ADS, META, OLDER, disclosure, screen, summary, validate


def test_dated_access():
    d = pd.read_csv(ADS, keep_default_na=False)
    visits = pd.read_csv(META / "access_visits.csv")
    old = pd.read_csv(OLDER, keep_default_na=False)
    validate(d, visits, old)
    assert len(d) == 105 and d.employer.nunique() == 31
    assert d.previous_cluster.ne("").sum() == 46
    assert visits.digest.notna().sum() == 79
    assert d.loc[d.bonus_restricted.eq(1), "citizenship"].eq("").all()
    assert d.loc[d.invitation.eq(1), "employer"].nunique() == 4
    assert d.loc[d.ad_id.eq("PSA-493685"), "years"].item() == ""
    p = disclosure(old)
    assert p.pay.sum() == 22 and p.disclosing_employers.sum() == 11


def test_eligibility_uncertainty_and_sensitivity():
    x = screen(pd.read_csv(ADS, keep_default_na=False))
    assert x.class_unknown_rights.value_counts().to_dict() == {2: 45, 4: 59, 5: 1}
    assert x.class_needs_new_pass.value_counts().to_dict() == {2: 42, 4: 58, 5: 5}
    invited = x.loc[x.invitation.eq(1)]
    assert len(invited) == 9 and invited.junior_title.sum() == 1
    assert x.class_strict_tools.eq(4).sum() == 62
    assert invited.class_needs_new_pass.eq(5).sum() == 3
    assert x.target_group.nunique() == 103 and invited.target_group.nunique() == 8
    core = summary(x[x.employer.ne("PSA Singapore")]).set_index("path")
    assert core.at["Infrastructure", "unknown"] == 1
    assert core.at["Equipment", "unknown"] == 1
