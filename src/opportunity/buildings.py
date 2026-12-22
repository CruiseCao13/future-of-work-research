"""Screen owner-declared energy intensities in separate historical BCA frames."""

import hashlib
import pandas as pd
from src.opportunity.collect import FILES
from src.opportunity.prepare import ROOT, OUTPUT

DEST = OUTPUT.with_name("opportunity_energy.csv")


def prepare():
    rows = []
    for year in [2018, 2019, 2020]:
        fn = next(n for n in FILES if str(year) in n)
        path = ROOT / f"energy{year}" / fn
        assert (
            hashlib.sha256(path.read_bytes()).hexdigest() == (path.parent / "checksum").read_text()
        )
        a = pd.read_excel(path) if year == 2019 else pd.read_csv(path)
        b = a[["buildingsize"]].rename(columns={"buildingsize": "size"}).copy()
        b["function"] = a["mainbuildingfunction" if year == 2020 else "buildingtype"]
        b["vintage"] = year
        for y in range(2018 if year == 2019 else 2017, year + 1):
            col = next(c for c in a if str(c).startswith(str(y)))
            b[str(y)] = pd.to_numeric(a[col], errors="coerce")
        rows.append(b)
    pd.concat(rows, ignore_index=True).to_csv(DEST, index=False, float_format="%.6f")


def screen(g, year, cols):
    df = g.copy()
    for j, c in enumerate(["initial", "next"]):
        v = df[str(year + j)].where(df[str(year + j)] > 0)
        peers = v.groupby([df[x] for x in cols])
        valid = (peers.transform("count") >= 20) & v.notna()
        df[c] = (v >= peers.transform("quantile", q=0.75)).astype(float).where(valid)
    evaluable = df.dropna(subset=["initial", "next"])
    flagged = evaluable[evaluable.initial == 1]
    return dict(
        frame=len(g),
        start_valid=df.initial.count(),
        end_valid=df.next.count(),
        pairs=len(evaluable),
        lost=df.initial.count() - len(evaluable),
        flags=len(flagged),
        confirmed=int(flagged.next.sum()),
        base_high=int(evaluable.next.sum()),
        precision=flagged.next.mean(),
        peer_rate=evaluable.next.mean(),
        median_change_pct=100 * (evaluable[str(year + 1)] / evaluable[str(year)] - 1).median(),
    )


def run():
    d = pd.read_csv(DEST)
    rows = []
    for vintage, g in d.groupby("vintage"):
        s = g[g["size"].isin(["Large", "Small"])].copy()
        if vintage == 2018:
            s = s[s.function.isin(["Office", "Retail", "Hotel", "Mixed Development"])]
        for start in range(2018 if vintage == 2019 else 2017, vintage):
            for cols in (["function", "size"], ["size"]):
                if vintage == 2019 and len(cols) > 1:
                    continue
                rows.append(
                    dict(
                        vintage=vintage,
                        from_year=start,
                        grouping="+".join(cols),
                        source_rows=len(g),
                        **screen(s, start, cols),
                    )
                )
    pd.DataFrame(rows).to_csv("tables/opportunity_energy.csv", index=False, float_format="%.6f")


if __name__ == "__main__":
    run()
