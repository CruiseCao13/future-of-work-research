"""Build a separate review packet for changed official sources. No release writes."""

import argparse
import json
from pathlib import Path
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from src.collectors.singapore import collect, digest, CATALOGUE, META, FROZEN
from src.singapore import clean, load, analyse


def compare(cache):
    baseline = json.loads((META / "sg_vintage.json").read_text())
    fresh = {k: json.loads((cache / f"{k}.json").read_text()) for k in CATALOGUE}
    for key, row in fresh.items():
        if digest((cache / f"{key}.csv").read_bytes()) != row["sha256"]:
            raise ValueError(f"Corrupt cached input: {key}")
    delta = {
        key: [name for name, value in row.items() if baseline[key].get(name) != value]
        for key, row in fresh.items()
    }
    return fresh, {k: v for k, v in delta.items() if v}


def run(cache, quarterly=False, output=Path("updates")):
    fresh, delta = compare(cache)
    print(json.dumps({"changed": delta, "quarterly": quarterly}))
    if not delta:
        return
    date = cache.name.removeprefix("sg-")
    dest = output / date
    dest.mkdir(parents=True, exist_ok=False)
    lines = [
        f"# Singapore {'quarterly review' if quarterly else 'monthly monitor'} · {date}",
        "",
        "**Candidate vintage.** Released observations and historical interpretations are unchanged.",
        "Compare source notes, eligibility rules and definitions before accepting any update.",
        "",
        "| Provider series | Changed fields | Coverage end |",
        "|---|---|---|",
    ]
    for k, fields in delta.items():
        lines.append(
            f"| [{k}](https://data.gov.sg/datasets/{CATALOGUE[k]}/view) | {', '.join(fields)} | {fresh[k]['end']} |"
        )
    (dest / "vintage.json").write_text(json.dumps(fresh, indent=2) + "\n")
    lines += [
        "",
        "Contains [Singapore government data](../../data/metadata/sg_sources.csv) under the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence).",
    ]
    if any("methodology" in fields or "title" in fields for fields in delta.values()):
        lines += [
            "",
            "**Review required.** Source description or title changed. Numerical publication suspended for this packet.",
        ]
    else:
        try:
            obs = clean(load(cache, check=False))
            old = clean(load(FROZEN))
            analyse(obs, dest)
            for k in delta:
                (dest / f"source_{k}.csv").write_bytes((cache / f"{k}.csv").read_bytes())
            q = obs["quarterly"].Total
            then = old["quarterly"].Total
            common = q.index.intersection(then.index)
            revised = q.loc[common].ne(then.loc[common]).sum()
            lines += [
                "",
                f"Latest unadjusted vacancies at {q.index[-1]} are {q.iloc[-1]:,.0f}. "
                f"{revised} overlapping quarterly totals differ from the released vintage.",
                "",
                "![Original versus candidate vacancy observations](vacancies.png)",
                "",
                "Study windows for employment and graduates stay fixed to isolate historical revisions. Review any new endpoint before rolling the window.",
            ]
            fig, ax = plt.subplots(figsize=(9, 4.5))
            for s, label in [(q, "Candidate"), (then, "Released")]:
                ax.plot(
                    pd.PeriodIndex([v[:4] + "Q" + v[4] for v in s.index], freq="Q").to_timestamp(),
                    s / 1000,
                    label=label,
                    ls="--" if label == "Released" else "-",
                )
            ax.set(
                title=f"Singapore vacancies, 2016 Q1 through {q.index[-1]}",
                ylabel="Thousands, unadjusted",
                xlabel="Source: MOM via SingStat M184071, quarter-end observations",
            )
            ax.legend()
            fig.tight_layout()
            fig.savefig(dest / "vacancies.png", dpi=140)
            plt.close(fig)
        except (ValueError, KeyError, IndexError, TypeError, AssertionError) as error:
            lines += [
                "",
                f"**Calculation blocked** by {type(error).__name__}. Review schema and inspect partial outputs before publication.",
            ]
    (dest / "README.md").write_text("\n".join(lines) + "\n")
    if output == Path("updates"):
        with Path("CHANGELOG.md").open("a") as f:
            f.write(
                f"\n- {date} · [Candidate vintage]({dest}/README.md) for review. No change to released series.\n"
            )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--quarterly", action="store_true")
    args = p.parse_args()
    run(collect(), args.quarterly)
