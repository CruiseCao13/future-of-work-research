"""Side-by-side evidence at three different resolutions. No pay imputation."""

from pathlib import Path
import re
import pandas as pd


def read(path):
    return pd.read_csv(path, keep_default_na=False, dtype=str)


def build():
    ad = read("data/processed/hiring_ads.csv")
    roles = read("tables/comparison_roles.csv")
    us = read("data/snapshots/comparison_onet.csv")
    bls = read("data/snapshots/comparison_bls.csv")
    sg = read("tables/comparison_ssoc.csv")
    wages = read("tables/sg_wages.csv")
    merged = roles.merge(
        us[["onet", "definition", "task", "automation_context", "task_date", "automation_date"]],
        on="onet",
        validate="m:1",
    )
    merged = merged.merge(
        bls[
            [
                "nem",
                "occupation",
                "education",
                "experience",
                "training",
                "growth_pct",
                "openings_annual_k",
            ]
        ].add_prefix("us_parent_"),
        left_on="candidate_parent",
        right_on="us_parent_nem",
        how="left",
        validate="m:1",
    )
    obs = []
    for role in merged.role:
        label = role.lower()
        hits = ad[ad.normal_title.str.contains(r"\b" + re.escape(label) + r"\b")]
        row = dict(
            role=role,
            phrase_ads=len(hits),
            distinct_employers=hits.employer.nunique(),
            strict_location=(hits.sg_only == "1").sum(),
            early_title=(hits.level == "early").sum(),
            senior_title=(hits.level == "senior").sum(),
            degree_mention=(hits.degree_mentions != "").sum(),
            experience_number=(hits.experience_floor_mention != "").sum(),
            numeric_sgd=(hits.salary_min != "").sum(),
            phrase_ad_ids="|".join(hits.ad_id),
        )
        # Preserve blanks unless the whole official label matches, allowing one spelling variant.
        exact = sg[sg.occ_desc.str.replace("semi-conductor", "semiconductor") == label]
        if len(exact) == 1:
            code = exact.iloc[0]
            pay = wages[wages.occupation == code.occ_desc].iloc[0]
            row.update(
                sg_label=code.occ_desc,
                ssoc=code.ssoc_2024,
                isco=code.isco_08,
                isco_status=code.link_status,
                gross_p25_sgd=pay.mthly_gross_wage_25_pctile,
                gross_median_sgd=pay.mthly_gross_wage_50_pctile,
                gross_p75_sgd=pay.mthly_gross_wage_75_pctile,
            )
        obs.append(row)
    output = merged.merge(pd.DataFrame(obs), on="role", validate="1:1")
    assert len(output) == 50
    output.to_csv(Path("tables/role_evidence.csv"), index=False)
    return output


if __name__ == "__main__":
    build()
