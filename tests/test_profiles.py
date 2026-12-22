import pandas as pd
from src.profiles import build


def test_literal_links():
    d = build().set_index("role")
    assert d.index.is_unique
    assert d.loc["Data Scientist", "gross_median_sgd"] == "10111"
    assert pd.isna(d.loc["Data Analyst", "gross_median_sgd"])
    assert (d.strict_location <= d.phrase_ads).all()
    assert (d.early_title + d.senior_title <= d.phrase_ads).all()
    assert d.ssoc.dropna().is_unique
    assert d.loc["Data Scientist", "ssoc"] == "21222"
