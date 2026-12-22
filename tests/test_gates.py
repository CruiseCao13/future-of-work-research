"""No employment or applicant outcomes can follow from these ad screens."""

import pytest
from src.gates.analyse import assemble, review, samples, screen, summarize


def test_reachable_grades_are_distinct_from_permissions():
    x = assemble()
    assert len(x) == 180 and x.technically_eligible_verified.sum() == 0
    d = x.set_index("ad_id")
    assert d.loc["GT-R10", "formal_screen"] == "FORMAL SCREEN PASS"
    assert d.loc["GT-R10", "technical"] == "INSUFFICIENT INFORMATION"
    conditional = screen(x, demonstrated={"GT-R10", "GT-S01"}).set_index("ad_id")
    assert conditional.loc["GT-R10", "technical"] == "TECHNICALLY ELIGIBLE"
    assert conditional.loc["GT-S01", "technical"] == "EXPERIENCE GAP"
    assert conditional.loc["GT-R10", "sponsorship"] == "SPONSORSHIP UNRESOLVED"
    assert conditional.loc["GT-R10", "work_authorisation"] == "WORK AUTHORISATION UNRESOLVED"
    with pytest.raises(ValueError):
        screen(x, demonstrated={"missing"})


def test_hidden_invitations_are_not_verified_leads():
    x = assemble()
    sub = dict(samples(x))
    f = summarize("Focused", sub["Focused"])
    h = summarize("Hidden", sub["Invitation outside title rule"])
    assert (f["ads"], f["groups"], f["employers"]) == (161, 159, 37)
    assert (h["ads"], h["U"], h["T"], h["P"]) == (12, 11, 1, 0)
    assert "GT-R21" not in set(x.ad_id)
    assert len(sub["E without adjacent trading"]) == 28
    recent = sub["Listed in last 90 days without SIA"]
    assert len(recent) == 65
    assert not recent.grade.eq("P").any()
    assert recent.hidden_invitation.sum() == 0
    assert f["new_pass_conflict"] == 4
    assert not sub["Focused"].query('grade=="P"').pay_cue.sum()


def test_prior_zero_was_conditional():
    x = assemble()
    d = x[x.class_unknown_rights.eq("2")]
    assert d.grade.value_counts().to_dict() == {"P": 1, "U": 40, "T": 3, "E": 1}
    assert review(x).grade_agreement.sum() == 5
    assert review(x).invitation_agreement.sum() == 6
