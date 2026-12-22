"""Fixed rules for one-quarter-ahead vintage-conditional diagnostic errors."""

import pandas as pd


def predict(history):
    if len(history) < 4 or history.isna().any():
        raise ValueError("Need four complete quarters")
    return dict(
        previous=history.iloc[-1], seasonal=history.iloc[-4], average=history.iloc[-4:].mean()
    )


def evaluate(y):
    assert y.index.is_monotonic_increasing
    rows = []
    for i, label in enumerate(y.index):
        if label < "20191Q":
            continue
        for method, estimate in predict(y.iloc[:i]).items():
            rows.append(
                dict(
                    period=label,
                    method=method,
                    observed=y.iloc[i],
                    estimate=estimate,
                    error=estimate - y.iloc[i],
                    regime="2019"
                    if label < "20201Q"
                    else ("2020–22" if label < "20231Q" else "2023–26 Q3"),
                )
            )
    p = pd.DataFrame(rows)
    scores = []
    for name, df in [("all", p), *p.groupby("regime")]:
        for method, r in df.groupby("method"):
            scores.append(
                dict(
                    window=name,
                    method=method,
                    n=len(r),
                    mae=r.error.abs().mean(),
                    bias=r.error.mean(),
                    rmse=(r.error.pow(2).mean()) ** 0.5,
                )
            )
    return p, pd.DataFrame(scores)
