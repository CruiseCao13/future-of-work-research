"""Build a local decision exercise from masked requests. No account or live orders."""

from pathlib import Path
from string import Template
import math
import pandas as pd


def exercise():
    panel = pd.read_csv("data/snapshots/stock_panel.csv.gz").iloc[:, 1:]
    # Stable first tie. Rank only on weeks 157-208, irrespective of future outcomes.
    idx = panel.iloc[:, 156:208].sum(axis=1).idxmax()
    row = panel.loc[idx].tolist()
    history = row[200:208]
    issued = [min(3, x) for x in history]
    urgent = [x - y for x, y in zip(history, issued)]
    return dict(
        part=idx + 1,
        history=history,
        issued=issued,
        urgent=urgent,
        actual=row[208:212],
        incomplete=math.ceil(sum(issued) * 3 / 8) - 5,
        full=math.ceil(sum(history) * 3 / 8) - 5,
    )


def build():
    d = exercise()
    table = "".join(
        f"<tr><td>{201 + i}</td><td>{s}</td><td>{e}</td></tr>"
        for i, (s, e) in enumerate(zip(d["issued"], d["urgent"]))
    )
    return Template(Path("src/options/practice.template").read_text()).substitute(
        table=table, total=sum(d["history"]), count=sum(d["issued"]), **d
    )


if __name__ == "__main__":
    Path("docs/decision-lab.html").write_text(build())
