"""Reproduce advertisement-friction contrasts offline from released features."""

from pathlib import Path
import re

import pandas as pd

TABLES = Path("tables")
DATA = Path("data/processed/expansion_ads.csv")
ROUTES = {
    "Power market analyst": r"(?:power|electricity) market analyst",
    "Credit risk analyst": r"credit risk analyst",
    "Risk analyst": r"risk analyst",
    "Financial analyst": r"financial analyst|finance analyst|fp&a analyst",
    "Commodity analyst": r"commodit(?:y|ies) analyst",
    "Asset management analyst": r"asset management analyst",
    "Infrastructure analyst": r"infrastructure analyst",
    "Industrial data scientist": r"industrial data scientist",
    "Manufacturing analytics engineer": r"manufacturing analytics engineer",
    "AI implementation specialist": r"AI (?:deployment|implementation) (?:specialist|engineer)",
    "Technical product specialist": r"technical product specialist",
    "Commercial analyst": r"commercial analyst",
    "Energy analyst": r"energy analyst",
    "Reliability engineer": r"(?<!site )reliability engineer",
    "Supply chain analyst": r"supply chain analyst",
    "Procurement analyst": r"procurement analyst",
    "Operations research analyst": r"operations research analyst",
    "Operations analyst": r"operations? analyst",
    "Business analyst": r"business (?:systems? )?analyst",
    "Data analyst": r"data analyst",
    "Field service engineer": r"(?:field )?service engineer",
    "Project engineer": r"project engineer",
    "Process technician": r"process technician",
    "Laboratory analyst": r"laboratory analyst",
    "Project coordinator": r"project coordinator",
    "Procurement officer": r"procurement (?:officer|executive|specialist)|purchasing (?:officer|executive|specialist)",
    "Quality engineer": r"quality (?:assurance )?(?:QA )?engineer",
    "IT support": r"(?:desktop|IT|network) support (?:engineer|technician|specialist|analyst)",
    "Data scientist": r"data scientist",
    "Data engineer": r"data engineer",
    "Operations executive": r"operations? (?:executive|coordinator|associate)",
}


def route(title):
    return next(
        (
            label
            for label, expr in ROUTES.items()
            if re.search(r"\b(?:" + expr + r")\b", title, re.I)
        ),
        "",
    )


def read_ads():
    df = pd.read_csv(DATA, keep_default_na=False)
    df["route"] = df.title.map(route)
    df["tag_entry"] = df.experience_tag.eq("Entry level").astype(int)
    df["entry_any"] = (df.entry_cue.eq(1) | df.tag_entry.eq(1)).astype(int)
    df["years3"] = pd.to_numeric(df.experience_floor_mention, errors="coerce").ge(3).astype(int)
    df["pay_sgd"] = df.currency.eq("SGD").astype(int)
    return df


def output(d, key):
    d.to_csv(TABLES / f"expansion_{key}.csv", index=False, lineterminator="\n")


def tally(group, x):
    c = x.employer.value_counts()
    return dict(
        group=group,
        n=len(x),
        posters=len(c),
        largest=c.index[0],
        largest_n=int(c.iloc[0]),
        hhi=float(((c / len(x)) ** 2).sum()),
        entry_tag=x.tag_entry.sum(),
        body_cue=x.entry_cue.sum(),
        either=x.entry_any.sum(),
        agreed=(x.tag_entry * x.entry_cue).sum(),
        either_pct=100 * x.entry_any.mean(),
        equal_poster_pct=100 * x.groupby("employer").entry_any.mean().mean(),
        title_early=x.level.eq("early").sum(),
        senior=x.level.eq("senior").sum(),
        numeric_text=x.numeric_experience.sum(),
        candidate_floor=x.experience_floor_mention.ne("").sum(),
        candidate_floor_ge3=x.years3.sum(),
        bachelor_tag=x.education_tag.eq("Bachelor's Degree").sum(),
        degree_text=x.degree_mentions.ne("").sum(),
        communication=x.communication.sum(),
        management=x.staff_management.sum(),
        certifications=x.certification_mentions.ne("").sum(),
        sgd=x.pay_sgd.sum(),
        contract=x.contract.sum(),
        internship=x.internship.sum(),
        remote=x.remote.sum(),
        regional=x.regional_title.sum(),
        strict=x.sg_only.sum(),
        multi=x.other_country.sum(),
        pass_or_status_text=x.status_cue.sum(),
        affirmative=x.sponsorship.str.startswith("affirmative").sum(),
        explicit_restriction=x.sponsorship.str.startswith(
            ("negative", "existing", "conditional")
        ).sum(),
    )


def trials(df):
    strict = df[df.sg_only.eq(1) & df.feed_date.str.startswith("2026") & df.internship.eq(0)]
    new = df[df.feed_date.between("2026-09-01", "2026-10-31")]
    top = set(df.employer.value_counts().iloc[:4].index)
    groups = {
        "All Workable": df,
        "2026 only": df[df.feed_date.str.startswith("2026")],
        "September and October 2026": new,
        "Strict city, 2026, no internship": strict,
        "Strict subset without top four posters": strict[~strict.employer.isin(top)],
        "Strict subset excluding contracts and remote": strict[
            strict.contract.eq(0) & strict.remote.eq(0)
        ],
        "2026 with other country": df[df.feed_date.str.startswith("2026") & df.other_country.eq(1)],
        "Sponsorship token": df[df.sponsor_token.eq(1)],
    }
    stats = pd.DataFrame([tally(k, x) for k, x in groups.items()])
    output(stats.round(6), "sensitivity")
    by_route = pd.DataFrame([tally(k, x) for k, x in strict[strict.route.ne("")].groupby("route")])
    output(by_route.round(6), "routes")
    review = pd.read_csv("data/metadata/expansion_context.csv")
    assert review.ad_id.is_unique and set(review.ad_id) <= set(strict.ad_id)
    matches = strict.merge(review, how="left", on="ad_id")
    matches["invitation"] = matches.meaning.eq("invitation")
    matches["outside"] = matches.invitation & matches.tag_entry.eq(0)
    matches["outside_title"] = matches.outside & matches.level.ne("early")
    matches["initial_correct"] = matches.invitation & matches.screen.eq("initial")
    matches["alt"] = matches.invitation & matches.screen.eq("supplement")
    rows = []
    for name, j in [
        ("Strict", matches),
        ("Without top four", matches[~matches.employer.isin(top)]),
        ("September and October", matches[matches.ad_id.isin(new.ad_id)]),
        ("Exclude contracts and remote", matches[matches.contract.eq(0) & matches.remote.eq(0)]),
    ]:
        rows.append(
            dict(
                subset=name,
                n=len(j),
                tag=j.tag_entry.sum(),
                initial=j.entry_cue.sum(),
                initial_correct=j.initial_correct.sum(),
                supplement=j.alt.sum(),
                invited=j.invitation.sum(),
                outside_tag=j.outside.sum(),
                outside_tag_and_early_title=j.outside_title.sum(),
                posters_outside_both=j[j.outside_title].employer.nunique(),
            )
        )
    output(pd.DataFrame(rows), "invitations")
    mixed = pd.read_csv("data/snapshots/expansion_public.csv")
    mixed["tag_pct"] = 100 * mixed.tag / mixed.n
    mixed["ordinary_tag_pct"] = 100 * mixed.ordinary_tag / mixed.ordinary
    mixed["ordinary_zero_pct"] = 100 * mixed.ordinary_zero / mixed.ordinary
    mixed["ordinary_permanent_zero_pct"] = 100 * mixed.permanent_zero / mixed.ordinary
    output(mixed.round(6), "public")
    return mixed


def plot(mixed):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    f, axes = plt.subplots(1, 2, figsize=(10, 5.4))
    f.subplots_adjust(left=0.07, right=0.973, bottom=0.26, top=0.76, wspace=0.44)
    f.text(
        0.055,
        0.91,
        "A label can hide an entry route",
        fontsize=19,
        fontweight="bold",
        color="#132f46",
    )
    f.text(
        0.055,
        0.84,
        "Singapore public-sector posting IDs  /  2026  /  Share of postings (%)",
        fontsize=11,
        color="#435768",
    )
    blue = "#065f79"
    amber = "#af4a13"
    x = mixed[mixed.group.eq("All HRP")]
    ax = axes[0]
    for col, color, mark, offset in [
        ("tag_pct", amber, "o", 0.68),
        ("ordinary_tag_pct", blue, "s", -1.23),
    ]:
        ax.plot([0, 1, 2], x[col], color=color, marker=mark, lw=2, ms=7)
        for i, value in enumerate(x[col]):
            ax.text(
                i,
                value + offset,
                f"{value:.1f}",
                ha="center",
                fontsize=10,
                color=color,
                fontweight="bold",
            )
    ax.set_xticks([0, 1, 2], ["19 Jun", "22 Sep", "22 Dec"])
    ax.set(ylim=(0, 18), xlim=(-0.25, 2.25))
    ax.set_yticks([0, 5, 10, 15])
    ax.set_title("Entry tag by snapshot", loc="left", fontsize=12, pad=9)
    ax.text(0, 0.05, "● All", color=amber, transform=ax.transAxes, fontsize=10)
    ax.text(
        0.24,
        0.05,
        "■ Excluding interns and trainees",
        color=blue,
        transform=ax.transAxes,
        fontsize=9,
    )
    ax = axes[1]
    x = mixed[
        mixed.date.eq("2026-12-22")
        & mixed.group.isin(["Technology", "Engineering", "Analytics", "Finance"])
    ].sort_values("ordinary_zero_pct")
    for i, r in enumerate(x.itertuples()):
        ax.plot([r.ordinary_tag_pct, r.ordinary_zero_pct], [i, i], color="#a8b7c2", lw=3)
        for val, color, m, off in [
            (r.ordinary_tag_pct, amber, "o", 0.17),
            (r.ordinary_zero_pct, blue, "s", 0.17),
        ]:
            ax.plot(val, i, color=color, marker=m, ms=7)
            ax.text(
                val, i + off, f"{val:.1f}", ha="center", color=color, fontsize=9, fontweight="bold"
            )
    ax.set_yticks(range(len(x)), x.group)
    ax.set(ylim=(-0.69, 3.64), xlim=(-0.8, 44))
    ax.set_xticks([0, 10, 20, 30, 40])
    ax.set_title("22 Dec, excluding interns and trainees", loc="left", fontsize=12, pad=9)
    ax.text(0, 0.04, "● Entry tag", color=amber, transform=ax.transAxes, fontsize=10)
    ax.text(0.37, 0.04, "■ Zero-year lower bound", color=blue, transform=ax.transAxes, fontsize=10)
    for ax in axes:
        ax.grid(axis="y" if ax == axes[0] else "x", color="#e8ebed")
        ax.set_axisbelow(True)
        ax.spines[:].set_visible(False)
        ax.tick_params(labelsize=10, length=0, pad=6)
    f.text(
        0.055,
        0.115,
        "A zero lower bound includes ranges starting at zero. Specific skills, education and other barriers may still apply.",
        fontsize=9,
    )
    f.text(
        0.055,
        0.064,
        "Source  Open Government Products archive, HRP records only. Mirrors may be stale. No confirmed worksites or hires.",
        fontsize=9,
        color="#435768",
    )
    f.savefig("figures/expansion_public.png", dpi=180)
    plt.close(f)


def main():
    df = read_ads()
    output(
        df[
            [
                "ad_id",
                "frame",
                "employer",
                "sector",
                "title",
                "family",
                "sg_only",
                "internship",
                "contract",
                "experience_floor_mention",
                "numeric_experience",
                "skills",
                "level",
                "route",
                "entry_cue",
                "tag_entry",
                "entry_any",
                "feed_date",
                "other_country",
                "remote",
                "experience_tag",
                "education_tag",
                "sponsorship",
                "pay_sgd",
                "communication",
                "staff_management",
                "status_cue",
            ]
        ],
        "fields",
    )
    plot(trials(df))
    print(len(df), df.employer.nunique())


if __name__ == "__main__":
    main()
