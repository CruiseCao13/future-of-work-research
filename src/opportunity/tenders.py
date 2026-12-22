"""Decision counts and within-buyer retrieval, with no future-year archive terms."""

from collections import defaultdict
import pandas as pd
from src.opportunity.prepare import OUTPUT, PATTERNS


def similarity(x, y):
    overlap = len(x & y)
    return overlap / (len(x) + len(y) - overlap) if overlap else 0


def compare(data):
    sets = {r.tender: set(r.tokens.split()) for r in data.itertuples()}
    archive = defaultdict(list)
    rows = []
    for year, g in data.sort_values(["fy", "date", "tender"]).groupby("fy"):
        if year >= 2024:
            for r in g.itertuples():
                words = sets[r.tender]
                valid = len(words) >= 5
                candidates = archive[r.buyer] if valid else []
                pairs = [(similarity(words, sets[p.tender]), p) for p in candidates]
                high = max(pairs, key=lambda t: (t[0], t[1].date, t[1].tender), default=(0, None))
                score, found = high
                joint = [q for val, q in pairs if val == score and val > 0]
                p = found if score > 0 else None
                rows.append(
                    dict(
                        tender=r.tender,
                        fy=year,
                        eligible=int(valid),
                        tied_best=len(joint),
                        earliest_days=(
                            pd.Timestamp(r.date) - pd.Timestamp(min(q.date for q in joint))
                        ).days
                        if joint
                        else "",
                        two_awards=int(r.won and p.won) if p else "",
                        prior=p.tender if p else "",
                        exact=int(any(q.normal == r.normal for _, q in pairs)),
                        best=round(score, 8),
                        recent=round(max((s for s, q in pairs if q.fy == year - 1), default=0), 8),
                        same_vendor=int(p.vendor == r.vendor)
                        if p and p.vendor and r.vendor
                        else "",
                        lag_days=(pd.Timestamp(r.date) - pd.Timestamp(p.date)).days if p else "",
                    )
                )
        for r in g.itertuples():
            if len(sets[r.tender]) >= 5:
                archive[r.buyer].append(r)
    return pd.DataFrame(rows)


def run():
    d = pd.read_csv(OUTPUT, keep_default_na=False)
    d["amount"] = pd.to_numeric(d.amount, errors="coerce")
    rows = []
    for name in ["All", *PATTERNS]:
        g = (
            d
            if name == "All"
            else d[d.topics.str.split("|", regex=False).map(lambda tags: name in tags)]
        )
        w = g[g.won == 1]
        counts = w.buyer.value_counts()
        single = w[w.vendor != ""]
        amounts = single.amount
        # Select one reproducible label when multiple buyers share the largest count.
        leaders = sorted(counts.index[counts == counts.max()])
        top = leaders[0] if leaders else None
        rest = w[w.buyer != top]
        rows.append(
            dict(
                topic=name,
                decisions=len(g),
                awards=len(w),
                none=len(g) - len(w),
                buyers=len(counts),
                years=w.fy.nunique(),
                bundled=w.bundle.sum(),
                largest_buyer=top,
                buyers_tied_at_max=len(leaders),
                without_largest=len(rest),
                remaining_years=rest.fy.nunique(),
                single=len(single),
                vendors=single.vendor.nunique(),
                repeat_vendor_awards=single.vendor.duplicated(keep=False).sum(),
                median_sgd=amounts.median() if len(amounts) else None,
                below_1k=(amounts < 1000).sum(),
                median_excl_below_1k=amounts[amounts >= 1000].median()
                if (amounts >= 1000).any()
                else None,
            )
        )
    pd.DataFrame(rows).to_csv("tables/opportunity_awards.csv", index=False)
    links = compare(d)
    links.to_csv("tables/opportunity_retrieval.csv", index=False)
    grid = []
    for fy, g in links.groupby("fy"):
        for threshold in [0.45, 0.60, 0.75]:
            hit = g[g.best >= threshold]
            matched = hit[hit.same_vendor != ""]
            grid.append(
                dict(
                    fy=fy,
                    threshold=threshold,
                    decisions=len(g),
                    eligible=g.eligible.sum(),
                    exact=g.exact.sum(),
                    archive=len(hit),
                    previous_only=(g.recent >= threshold).sum(),
                    nonexact=(hit.exact == 0).sum(),
                    vendor_pairs=len(matched),
                    same_vendor=matched.same_vendor.sum(),
                    multiple_best=(hit.tied_best > 1).sum(),
                    earliest_median=hit.earliest_days.median(),
                    distinct_prior=hit.prior.nunique(),
                    both_awarded=hit.two_awards.sum(),
                    median_days=hit.lag_days.median(),
                )
            )
    pd.DataFrame(grid).to_csv("tables/opportunity_backtest.csv", index=False)
    mask = (links.fy == 2025) & (links.exact == 0) & (links.best >= 0.6)
    audit = links[mask].sample(n=min(30, mask.sum()), random_state=628)
    audit[["tender", "prior", "best"]].to_csv("tables/opportunity_review.csv", index=False)


if __name__ == "__main__":
    run()
