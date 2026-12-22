"""Two-reader evaluation of earlier decision pairs on a finite, stratified frame."""

import hashlib
import re
from pathlib import Path

import numpy as np
import pandas as pd

from src.opportunity.prepare import ROOT, OUTPUT, SHA

PACK = Path("data/raw/validation")
LABELS = Path("data/snapshots/viability_judgments.csv")


def rank(key):
    return hashlib.sha256(key.encode()).hexdigest()


def draw():
    p = pd.read_csv("tables/opportunity_retrieval.csv", keep_default_na=False)
    old = pd.read_csv("data/metadata/opportunity_review.csv")
    p = p[(p.fy == 2025) & (p.best > 0) & (p.exact == 0) & ~p.tender.isin(old.tender)].copy()
    p["stratum"] = np.searchsorted([0.4, 0.6], p.best, side="right")
    p["population"] = p.groupby("stratum").tender.transform("size")
    p["draw"] = p.tender.map(lambda z: rank("v3" + z))
    p = p.sort_values("draw").groupby("stratum").head(24).copy()
    p["shuffle"] = p.tender.map(lambda z: rank("mix" + z))
    p = p.sort_values("shuffle").reset_index(drop=True)
    p["case"] = p.index + 1
    p["weight"] = p.population / p.groupby("stratum").tender.transform("size")
    words = pd.read_csv(OUTPUT, keep_default_na=False).set_index("tender").tokens.to_dict()
    p["shared"] = [
        len(set(words[a].split()) & set(words[b].split())) for a, b in zip(p.tender, p.prior)
    ]
    return p[["case", "tender", "prior", "stratum", "population", "weight", "best", "shared"]]


def packet():
    path = ROOT / "awards.csv"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA
    descriptions = pd.read_csv(path).set_index("tender_no").tender_description.to_dict()

    def title(k):
        return re.sub(r"\s+", " ", descriptions[k].lower()).strip()

    packet = []
    for r in draw().itertuples():
        pair = [title(r.tender), title(r.prior)]
        if rank(str(r.case))[0] < "8":
            pair.reverse()
        packet.append(f"{r.case}. {pair[0]} | {pair[1]}")
    PACK.mkdir(parents=True, exist_ok=True)
    (PACK / "pairs.txt").write_text("\n".join(packet) + "\n")


def differences(new, old):
    """Find explicit changes. A missing warning never establishes equivalence."""

    def parse(title):
        title = title.lower()
        amounts = {
            int(x)
            for x in re.findall(r"\b\d{1,4}\b", title.replace(",", ""))
            if not 1990 <= int(x) <= 2100
        }
        verbs = {
            k
            for k, v in {
                "lease": r"\b(leas|rent|hir)",
                "install": r"\binstall",
                "maintain": r"\bmaint",
                "advise": r"\bconsult",
                "audit": r"\b(audit|inspect)",
                "design": r"\bdesign",
                "train": r"\btrain",
                "replace": r"\breplac",
                "supply": r"\bsuppl",
            }.items()
            if re.search(v, title)
        }
        return amounts, verbs

    a, b = parse(new)
    c, d = parse(old)
    return int(a != c), "|".join(sorted(b - d)), "|".join(sorted(d - b))


def derive():
    path = ROOT / "awards.csv"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA
    titles = pd.read_csv(path).set_index("tender_no").tender_description.to_dict()
    pairs = draw()
    fields = [differences(titles[a], titles[b]) for a, b in zip(pairs.tender, pairs.prior)]
    return pd.concat(
        [
            pairs[["case", "tender", "prior"]],
            pd.DataFrame(fields, columns=["numbers", "added", "removed"]),
        ],
        axis=1,
    )


def metrics(y, keep, w):
    tp = w[y & keep].sum()
    fp = w[~y & keep].sum()
    fn = w[y & ~keep].sum()
    return [
        tp,
        fp,
        fn,
        tp / (tp + fp) if tp + fp else np.nan,
        tp / (tp + fn) if tp + fn else np.nan,
    ]


def run():
    p = draw().merge(
        pd.read_csv(LABELS, keep_default_na=False), on=["case", "tender", "prior"], validate="1:1"
    )
    assert len(p) == 72 and p.case.is_unique
    rules = {
        "three_words": p.shared >= 3,
        "similarity": p.best >= 0.6,
        "no_warning": (p.best >= 0.6) & p.numbers.eq(0) & p.added.eq("") & p.removed.eq(""),
    }
    # The contrast sample is balanced by score band. Keep that allocation fixed.
    rng = np.random.default_rng(3703)
    weights = []
    for _, group in p.groupby("stratum"):
        a = np.zeros((4000, len(p)))
        a[:, group.index] = rng.multinomial(len(group), np.repeat(1 / len(group), len(group)), 4000)
        weights.append(a)
    wboot = sum(weights) * p.weight.to_numpy()
    stress = []
    for rule, keep in rules.items():
        y = p["first"].eq("S")
        true = wboot[:, (keep & y).to_numpy()].sum(axis=1)
        for metric, mask in [("precision", keep), ("recall", y)]:
            total = wboot[:, mask.to_numpy()].sum(axis=1)
            rate = true[total > 0] / total[total > 0]
            stress.append([rule, metric, len(rate), *np.quantile(rate, [0.025, 0.975])])
    pd.DataFrame(stress, columns=["rule", "metric", "defined", "p025", "p975"]).to_csv(
        "tables/viability_resamples.csv", index=False, float_format="%.6f"
    )
    rows = []
    for reader in ["first", "second", "both", "either"]:
        for target, labels in [("strict", ["S"]), ("broad", ["S", "C"])]:
            a = p["first"].isin(labels)
            b = p["second"].isin(labels)
            y = {"first": a, "second": b, "both": a & b, "either": a | b}[reader]
            for rule, keep in rules.items():
                for mode, w in [("sample", np.ones(len(p))), ("weighted", p.weight.to_numpy())]:
                    rows.append([reader, target, rule, mode, *metrics(y, keep, w)])
    out = pd.DataFrame(
        rows, columns=["reader", "target", "rule", "mode", "tp", "fp", "fn", "precision", "recall"]
    )
    out.to_csv("tables/viability_performance.csv", index=False, float_format="%.6f")
    p.to_csv("tables/viability_pairs.csv", index=False, float_format="%.8f")
    pd.crosstab(p["first"], p["second"]).to_csv("tables/viability_agreement.csv")


if __name__ == "__main__":
    run()
