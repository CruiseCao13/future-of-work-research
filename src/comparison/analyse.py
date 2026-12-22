"""Rebuild comparison tables from frozen primary-source extracts."""

from pathlib import Path
import pandas as pd
import numpy as np

from .singapore import dispersion, wage_links
from .world import ISO

SNAP = Path("data/snapshots")
META = Path("data/metadata")
TABLES = Path("tables")
CRITERIA = ["wage", "openings", "growth", "below_bachelor", "no_experience"]
WEIGHTS = {
    "balanced": [20, 20, 20, 20, 20],
    "pay": [60, 10, 10, 10, 10],
    "entry": [10, 10, 10, 35, 35],
    "expansion": [10, 20, 50, 10, 10],
    "observed": [50, 0, 0, 25, 25],
}
GROUPS = ("13-", "15-", "17-", "49-")


def read(key, folder=SNAP):
    # Literal "None" means BLS assigns no typical requirement.
    return pd.read_csv(folder / f"comparison_{key}.csv", na_values=[""], keep_default_na=False)


def write(key, data):
    data.to_csv(TABLES / f"comparison_{key}.csv", index=False, float_format="%.8g")


def pareto(values):
    """Flag candidates for which no other option is weakly better and strictly better somewhere."""
    x = np.asarray(values, dtype=float)
    if not np.isfinite(x).all():
        raise ValueError("missing or non-finite criteria")
    return np.array([not np.any(np.all(x >= row, axis=1) & np.any(x > row, axis=1)) for row in x])


def frame(bls, directory, floor=10):
    matches = directory.onet[directory.onet.str.endswith(".00")].str[:7]
    group = (
        bls.nem.str.startswith(GROUPS)
        & bls.nem.isin(matches)
        & ~bls.occupation.str.lower().str.endswith("all other")
    )
    required = ["wage_median_usd", "openings_annual_k", "growth_pct", "education", "experience"]
    return bls[group & (bls.jobs_2025_k >= floor)].dropna(subset=required).copy().set_index("nem")


def score(candidates, replacement=False):
    x = candidates.copy()
    if replacement:
        x["openings_annual_k"] = (x.openings_annual_k - x.change_k / 10).clip(lower=0)
    metrics = pd.DataFrame(index=x.index)
    for key, col in zip(
        CRITERIA[:3], ["wage_median_usd", "openings_annual_k", "growth_pct"], strict=True
    ):
        metrics[key] = (x[col].rank(method="average") - 1) / (len(x) - 1)
    metrics["below_bachelor"] = ~x.education.isin(
        ["Bachelor's degree", "Master's degree", "Doctoral or professional degree"]
    )
    metrics["no_experience"] = x.experience.eq("None")
    if metrics.isna().any().any():
        raise ValueError("Missing score inputs")
    scores = metrics.astype(float)
    scores["frontier"] = pareto(scores)
    for label, weights in WEIGHTS.items():
        if sum(weights) != 100:
            raise ValueError(label)
        scores[label] = scores[CRITERIA].mul(weights, axis=1).sum(axis=1).round(9)
        scores[label + "_rank"] = scores[label].rank(ascending=False, method="min").astype(int)
    return scores


def rankings(bls, directory):
    candidates = frame(bls, directory)
    write("inputs", candidates.reset_index())
    results = score(candidates)
    results["flat_rank"] = (
        score(candidates, True)
        .drop(columns="growth")[["wage", "openings", "below_bachelor", "no_experience"]]
        .mean(axis=1)
        .round(9)
        .rank(ascending=False, method="min")
        .astype(int)
    )
    results["larger_market_rank"] = score(frame(bls, directory, 50)).balanced_rank.astype("Int64")
    short = candidates.training.isin(["None", "Short-term on-the-job training"])
    results["short_training_rank"] = (
        results.balanced.where(short).rank(ascending=False, method="min").astype("Int64")
    )
    ranks = results[[key + "_rank" for key in WEIGHTS]]
    results["rank_span"] = ranks.max(axis=1) - ranks.min(axis=1)
    results["top10_schemes"] = (ranks <= 10).sum(axis=1)
    write(
        "sensitivity",
        candidates[["occupation"]]
        .join(results)
        .sort_values(["balanced_rank", "occupation"])
        .reset_index(),
    )


def transfers(skills, directory, bls):
    paths = read("paths", META)
    skills = skills[skills.domain != "knowledge"]
    profiles = skills.pivot(index="onet", columns="element", values="importance")
    names = skills.drop_duplicates("element").set_index("element").name
    for i, row in paths.iterrows():
        code = row.destination[:7]
        broad = bls[bls.nem == code]
        if len(broad) == 1 and not broad.iloc[0].occupation.lower().endswith("all other"):
            for key in ["education", "experience", "training"]:
                paths.at[i, key] = broad.iloc[0][key]
        if not {row.origin, row.destination} <= set(profiles.index):
            continue
        source, target = profiles.loc[row.origin], profiles.loc[row.destination]
        delta = target - source
        if len(delta.dropna()) != 35:
            continue
        # Differentiate ties in the published table by stable element ID.
        shared = pd.concat([source, target], axis=1).min(axis=1).nlargest(2)
        high = delta.nlargest(2)
        paths.at[i, "top_shared"] = " / ".join(names.loc[shared.index])
        paths.at[i, "top_gaps"] = " / ".join(names.loc[high.index])
        paths.at[i, "largest_gap"] = high.iloc[0]
        paths.at[i, "sum_positive_gap"] = delta.clip(lower=0).sum()
        paths.at[i, "sum_negative_magnitude"] = (-delta).clip(lower=0).sum()
        paths.at[i, "mean_absolute_difference"] = delta.abs().mean()
    return paths.merge(
        directory[["onet", "title", "task_id"]],
        how="left",
        left_on="destination",
        right_on="onet",
        validate="many_to_one",
    ).drop(columns="onet")


def coverage(bls, directory):
    roles = read("roles", META).merge(directory, on="onet", validate="many_to_one")
    if len(roles) != 50:
        raise ValueError("Unmatched role")
    roles["candidate_parent"] = roles.onet.str[:7]
    write(
        "roles",
        roles[
            [
                "role",
                "onet",
                "title",
                "candidate_parent",
                "candidate_basis",
                "other_task_or_boundary",
                "task_id",
            ]
        ],
    )
    linked = bls.assign(onet=bls.nem + ".00").merge(
        directory, on="onet", how="left", validate="one_to_one"
    )
    write(
        "profiles",
        linked[
            ["nem", "occupation", "onet", "title", "task_id", "automation_context", "growth_pct"]
        ].assign(onet=lambda x: x.onet.where(x.title.notna())),
    )
    write("transitions", transfers(read("skills"), directory, bls))
    summary = []
    for group, subset in bls.groupby(bls.nem.str[:2]):
        decline = subset[subset.growth_pct < 0]
        summary.append(
            dict(
                group=group,
                occupations=len(subset),
                declining=len(decline),
                annual_openings_k=subset.openings_annual_k.sum(),
                openings_decline_k=decline.openings_annual_k.sum(),
                net_growth_k=subset.change_k.sum(),
            )
        )
    write("groups", pd.DataFrame(summary))


def markets(data):
    if data.duplicated(["iso", "year"]).any() or set(data.iso) != set(ISO) or len(data) != 260:
        raise ValueError("unexpected market-year coverage")
    data = data.copy()
    data["relative_price_pct"] = 100 * data.consumption_ppp / data.fx_lcu_per_usd
    annual = data.set_index(["year", "iso"]).sort_index()
    end = annual.loc[2025].copy()
    start = annual.loc[2016]
    end["labour_force_cagr_pct"] = 100 * ((end.labour_force / start.labour_force) ** (1 / 9) - 1)
    end["older_share_diff_pp"] = end.age65plus_pct - start.age65plus_pct
    end["employment_ratio_diff_pp"] = end.employment_ratio_pct - start.employment_ratio_pct
    end["relative_price_2016_pct"] = start.relative_price_pct
    end["fx_pct_change"] = 100 * (end.fx_lcu_per_usd / start.fx_lcu_per_usd - 1)
    for year in [2019, 2020, 2021, 2024]:
        for indicator in [
            "manufacturing_pct_gdp",
            "unemployment_pct",
            "employment_ratio_pct",
            "gdp_growth_pct",
        ]:
            end[f"{indicator}_{year}"] = annual.loc[year][indicator]
    return end.reset_index()


def earnings():
    combined = read("earnings").merge(
        read("wdi"), on=["iso", "year"], validate="one_to_one", how="left"
    )
    out = combined[["iso", "year", "measure", "ilo_ppp", "ilo_usd"]].copy()
    for num, den in [("ppp", "consumption_ppp"), ("usd", "fx_lcu_per_usd")]:
        out["derived_" + num] = combined.local / combined[den]
        out["abs_difference_" + num] = (out["derived_" + num] - out["ilo_" + num]).abs()
    return out


def main():
    bls = read("bls")
    bls = bls[bls.nem != "00-0000"]
    directory = read("onet")
    coverage(bls, directory)
    rankings(bls, directory)
    write("markets", markets(read("wdi")))
    write("earnings_audit", earnings())
    matched = wage_links()
    write("ssoc", matched)
    write("isco", dispersion(matched))


if __name__ == "__main__":
    main()
