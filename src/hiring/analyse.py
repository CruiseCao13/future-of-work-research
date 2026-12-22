"""Offline descriptive experiments for the frozen advertisement sample."""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .extract import DATA, DATE, META, read, write
from .rules import SKILLS, PATTERNS

TABLES = Path("tables")
FIGS = Path("figures")
CORE = ("Python", "SQL", "R", "C++", "Java", "Go", "AI", "ML", "AWS", "Docker")


def names(a, key="skills"):
    return set(filter(None, a[key].split("|")))


def share(n, d):
    return round(100 * n / d, 2) if d else ""


def present(rows, key):
    return sum(bool(a[key]) for a in rows)


def profile(name, rows):
    employers = Counter(a["employer"] for a in rows)
    top, n = employers.most_common(1)[0]
    counts = Counter(t for a in rows for t in names(a))
    return dict(
        sample=name,
        ads=len(rows),
        employers=len(employers),
        largest=top,
        largest_ads=n,
        top_share_pct=share(n, len(rows)),
        hhi=round(sum((v / len(rows)) ** 2 for v in employers.values()), 5),
        sg_only=sum(int(a["sg_only"]) for a in rows),
        candidate_or_minimum=sum(
            bool(names(a, "sections") & {"candidate", "minimum"}) for a in rows
        ),
        degree_mentions=present(rows, "degree_mentions"),
        experience_mentions=present(rows, "experience_floor_mention"),
        salary=present(rows, "salary_min"),
        annual_base=sum(a["pay_basis"] == "base" and a["frequency"] == "annual" for a in rows),
        filtered_ai=sum(int(a["ai_outside_notice"]) for a in rows),
        python_and_sql=sum({"Python", "SQL"} <= names(a) for a in rows),
        **{t: counts[t] for t in CORE},
    )


def split(rows, key):
    groups = defaultdict(list)
    for a in rows:
        groups[a[key]].append(a)
    return sorted(groups.items(), key=lambda p: (-len(p[1]), p[0]))


def skill_summary(rows):
    for t, category in SKILLS.items():
        matches = [a for a in rows if t in names(a)]
        employers = Counter(a["employer"] for a in matches)
        n = len(matches)
        yield dict(
            skill=t,
            category=category,
            ads=n,
            pct=share(n, len(rows)),
            minimum_section=sum(t in names(a, "minimum_section_skills") for a in matches),
            preferred_hint=sum(t in names(a, "preferred_hint_skills") for a in matches),
            employers=len(employers),
            segments=len({a["segment"] for a in matches}),
            largest_employer_pct=share(max(employers.values(), default=0), n),
            early=sum(a["level"] == "early" for a in matches),
            senior=sum(a["level"] == "senior" for a in matches),
        )


def audit(index):
    labels = read(META / "hiring_labels.csv")
    assert all(r["ad_id"] in index for r in labels)
    for t, group in [("Pooled", labels)] + split(labels, "token"):
        for phase in ["initial", "revised"]:
            values = Counter(
                (
                    int(r["reviewed"]),
                    int(r["initial_rule"]) if phase == "initial" else int(r["revised_rule"]),
                )
                for r in group
            )
            tp, fp, fn = values[1, 1], values[0, 1], values[1, 0]
            yield dict(
                token=t,
                phase=phase,
                n=len(group),
                tp=tp,
                fp=fp,
                fn=fn,
                tn=values[0, 0],
                precision_pct=share(tp, tp + fp),
                recall_pct=share(tp, tp + fn),
            )


def draw(samples, segments):
    FIGS.mkdir(exist_ok=True)
    matplotlib.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": "#10293f",
            "axes.labelcolor": "#10293f",
            "xtick.color": "#10293f",
            "ytick.color": "#10293f",
        }
    )
    picks = [
        "All",
        "Strict Singapore",
        "Technical",
        "Technical strict Singapore",
        "Early",
        "Senior",
    ]
    labels = [
        "All adverts",
        "Strict location",
        "Technical titles",
        "Technical · strict",
        "Early titles",
        "Senior titles",
    ]
    by_name = {d["sample"]: d for d in samples}
    fig, ax = plt.subplots(figsize=(8.8, 4.7))
    fig.subplots_adjust(left=0.28, right=0.90, top=0.74, bottom=0.21)
    fig.text(0.035, 0.91, "How often can we observe hiring criteria?", weight="bold", size=16)
    fig.text(
        0.035,
        0.85,
        "Share of adverts with a detected signal (%)   /   Singapore   /   22 Dec 2026",
        size=10,
    )
    y = np.arange(len(picks))
    for i, (feature, label, color) in enumerate(
        [
            ("degree_mentions", "Named degree", "#116661"),
            ("experience_mentions", "Years of experience", "#934825"),
            ("salary", "SGD pay", "#365199"),
        ]
    ):
        xs = [share(by_name[n][feature], by_name[n]["ads"]) for n in picks]
        ax.scatter(xs, y + (i - 1) * 0.18, s=48, color=color, label=label)
    ax.set_yticks(y, [f"{label} ({by_name[n]['ads']})" for label, n in zip(labels, picks)])
    ax.set_xlim(
        0,
        max(
            55,
            max(100 * s["experience_mentions"] / s["ads"] for s in samples if s["sample"] in picks)
            + 5,
        ),
    )
    ax.invert_yaxis()
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#e0e6eb")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, 1.19), ncol=3, frameon=False, fontsize=9)
    fig.text(
        0.035,
        0.068,
        "Greenhouse and Lever. Sample sizes in parentheses. Strict excludes non-standard and shared locations.",
        size=9,
    )
    fig.text(
        0.035,
        0.026,
        "Degree and years require recognised candidate sections. Pay includes numeric points and ranges.",
        size=9,
    )
    fig.savefig(FIGS / "hiring_coverage.png", dpi=170)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    fig.subplots_adjust(left=0.36, right=0.98, top=0.80, bottom=0.16)
    cols = ["Python", "SQL", "R", "C++", "Java", "Go", "AWS", "AI", "ML"]
    rates = np.array([[100 * s[t] / s["ads"] for t in cols] for s in segments])
    ax.imshow(rates, vmin=0, vmax=100, cmap="Blues", aspect="auto")
    ax.set_yticks(
        range(len(segments)), [f"{s['sample']} ({s['ads']})" for s in segments], fontsize=10
    )
    ax.set_xticks(range(len(cols)), cols, fontsize=9)
    ax.xaxis.tick_top()
    ax.tick_params(length=0, pad=6)
    ax.spines[:].set_visible(False)
    for i, j in np.ndindex(rates.shape):
        v = rates[i, j]
        ax.text(
            j,
            i,
            f"{v:.0f}" if v >= 1 or v == 0 else "<1",
            ha="center",
            va="center",
            color="#ffffff" if v > 60 else "#10293f",
            fontsize=9,
        )
    fig.text(0.03, 0.922, "Which terms appear in each employer segment?", size=15, weight="bold")
    fig.text(
        0.03,
        0.868,
        "Share of adverts mentioning each term (%)   /   Singapore-inclusive locations   /   22 Dec 2026",
        size=10,
    )
    fig.text(
        0.03,
        0.075,
        "Greenhouse and Lever. Analyst-defined employer segments, with advert counts in parentheses.",
        size=9,
    )
    fig.text(
        0.03,
        0.035,
        "Whole descriptions include boilerplate. AI and ML mentions may describe the employer or the hiring process.",
        size=9,
    )
    fig.savefig(FIGS / "hiring_skills.png", dpi=170)
    plt.close(fig)


def main():
    ads = read(DATA)
    tech = [a for a in ads if a["technical"] == "1"]
    strict = [a for a in ads if a["sg_only"] == "1"]
    largest = Counter(a["employer"] for a in tech).most_common(1)[0][0]
    groups = {
        "All": ads,
        "Strict Singapore": strict,
        "Technical": tech,
        "Technical strict Singapore": [a for a in tech if a["sg_only"] == "1"],
        "Technical excluding largest": [a for a in tech if a["employer"] != largest],
        "Before collapsing": ads + read(META / "hiring_excluded.csv"),
        "Published 2026": [a for a in ads if a["first_published"].startswith("2026")],
    }
    for key in ["early", "senior", "unclear"]:
        groups[key.title()] = [a for a in ads if a["level"] == key]
        groups["Technical " + key] = [a for a in tech if a["level"] == key]
    samples = [profile(name, rows) for name, rows in groups.items()]
    write(TABLES / "hiring_samples.csv", samples)
    for field in ["segment", "family", "employer"]:
        table = [profile(name, rows) for name, rows in split(ads, field)]
        write(TABLES / f"hiring_{field}.csv", table)
        if field == "segment":
            draw(samples, table)
    write(TABLES / "hiring_skills.csv", list(skill_summary(ads)))
    pairs = Counter(pair for a in ads for pair in combinations(sorted(names(a)), 2))
    write(
        TABLES / "hiring_pairs.csv",
        [
            dict(skill_1=a, skill_2=b, ads=n)
            for (a, b), n in sorted(pairs.items(), key=lambda t: (-t[1], t[0]))
        ],
    )
    write(
        TABLES / "hiring_missing.csv",
        [
            dict(
                field=k,
                recorded=present(ads, k),
                blank=len(ads) - present(ads, k),
                recorded_pct=share(present(ads, k), len(ads)),
            )
            for k in ads[0]
        ],
    )
    write(TABLES / "hiring_audit.csv", list(audit({a["ad_id"]: a for a in ads})))
    write(
        TABLES / "hiring_taxonomy.csv",
        [dict(category=c, skill=t, pattern=PATTERNS[t].pattern) for t, c in SKILLS.items()],
    )
    print(DATE, len(ads), "adverts analysed")


if __name__ == "__main__":
    main()
