"""EXP-044. Compare orders on common demand paths without observing future requests."""

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

DIR = Path("data/snapshots")
TRAIN, SCORE, END = 156, 208, 312
POLICIES = (
    "periodic",
    "buffered",
    "weekly",
    "minmax",
    "event_eoq",
    "croston",
    "sba",
    "ridge",
)


@dataclass(frozen=True)
class Case:
    name: str
    actual_lead: int = 2
    annual_carry: float = 0.26
    premium: float = 0.25
    fee: float = 0.25
    batch: int = 1
    hidden: bool = False
    equal_values: bool = False
    sales_only: bool = False
    buffer: float = 1.28


CASES = [
    Case("central"),
    Case("lead_four", actual_lead=4),
    Case("cheap_cover", premium=0.05),
    Case("high_carry", annual_carry=0.52),
    Case("double_batch", batch=2),
    Case("censored", hidden=True),
    Case("equal_values", equal_values=True),
    Case("low_order_fee", fee=0.025),
]


def labels(train, value):
    """Rank cumulative training request value and dispersion, counting zero weeks."""
    spend = value * train.sum(axis=0)
    order = np.argsort(-spend, kind="stable")
    before = np.cumsum(spend[order]) - spend[order]
    abc = np.empty(len(spend), dtype="U1")
    abc[order] = np.select(
        [before < 0.8 * spend.sum(), before < 0.95 * spend.sum()], ["A", "B"], default="C"
    )
    cv = train.std(axis=0) / train.mean(axis=0)
    xyz = np.select([cv <= 1, cv <= 2], ["X", "Y"], default="Z")
    return np.char.add(abc, xyz)


def features(x, t):
    return np.column_stack(
        (
            np.ones(x.shape[1]),
            x[t - 1],
            x[t - 4 : t].mean(axis=0),
            x[t - 13 : t].mean(axis=0),
            x[t - 52 : t].mean(axis=0),
            (x[t - 52 : t] > 0).mean(axis=0),
        )
    )


def fit(x):
    """Pooled ridge regression frozen at week 156, lambda one, unscaled inputs."""
    a = np.diag([0.0, 1, 1, 1, 1, 1])
    b = np.zeros(6)
    for t in range(52, TRAIN):
        h = features(x, t)
        a += h.T @ h
        b += h.T @ x[t]
    return np.linalg.solve(a, b)


def predictions(x):
    """Date t forecast uses the history through t-1. No update on zero for Croston."""
    beta = fit(x[:TRAIN])
    size = np.zeros(x.shape[1])
    interval = np.ones_like(size)
    last = np.full_like(size, -1)
    models = {name: np.zeros_like(x, dtype=float) for name in ("mean", "sd", "croston", "ridge")}
    for t, d in enumerate(x):
        if t >= TRAIN:
            models["mean"][t] = x[t - 52 : t].mean(axis=0)
            models["sd"][t] = x[t - 52 : t].std(axis=0)
            models["croston"][t] = size / interval
            models["ridge"][t] = (features(x, t) @ beta).clip(min=0)
        pos = d > 0
        alpha = np.where(last[pos] < 0, 1.0, 0.1)
        size[pos] += alpha * (d[pos] - size[pos])
        interval[pos] += alpha * (t - last[pos] - interval[pos])
        last[pos] = t
    return models


def units(level):
    """Stabilise integer boundaries across BLAS implementations."""
    return np.ceil(np.round(level, 9)).astype(int)


def play(x, value, pred, policy, case):
    """Weekly reviews precede requests. The event rule uses one trigger per lot."""
    n = len(value)
    if case.sales_only and policy not in ("weekly", "periodic", "buffered", "minmax"):
        raise ValueError("Censored feedback check covers mean-based rules only")
    visible = x.copy() if case.sales_only else None
    level = pred.get(policy, pred["mean"])
    if policy == "sba":
        level = 0.95 * pred["croston"]
    ref = x[:TRAIN].mean(axis=0)
    reorder = units(2 * ref + 1.28 * np.sqrt(2) * x[:TRAIN].std(axis=0))
    lot = np.maximum(
        1, np.rint(np.sqrt(2 * ref * 52 * case.fee / (case.annual_carry * value))).astype(int)
    )
    window = 4 if policy in ("periodic", "buffered") else 1
    lead = case.actual_lead
    pipeline = np.zeros((lead, n), dtype=int)
    onhand = np.zeros(n, dtype=int)
    previous = np.zeros(n, dtype=int)
    log = []
    breakdown = np.zeros((n, 4))
    for t in range(TRAIN, END):
        opening = onhand + pipeline.sum(axis=0)
        # Receipts due this morning are available to meet today's demand.
        onhand += pipeline[t % lead]
        pipeline[t % lead] = 0
        position = onhand + pipeline.sum(axis=0)
        mu, sigma = level[t], pred["sd"][t]
        history_mean = pred["mean"][t]
        if case.sales_only and t >= SCORE:
            recent = visible[t - 52 : t]
            mu = history_mean = recent.mean(axis=0)
            sigma = recent.std(axis=0)
        if policy == "event_eoq":
            # Fixed trigger. All request events between weekly receipts can be
            # batched exactly because emergency units never deplete stock.
            events = np.maximum(0, (reorder - position) // lot + 1)
            order = events * lot
        else:
            if policy == "minmax":
                eligible = position <= units(2 * mu + 1.28 * np.sqrt(2) * sigma)
                target = units(6 * mu + 1.28 * np.sqrt(6) * sigma)
            else:
                eligible = (t - TRAIN) % window == 0
                h = 2 + window
                safety = 0 if policy == "periodic" else case.buffer * np.sqrt(h) * sigma
                target = units(h * mu + safety)
            order = np.where(eligible, (target - position).clip(min=0), 0)
            events = order > 0
        pipeline[t % lead] = order
        alert = onhand < units(history_mean + 1.28 * sigma)
        # Observation boundary. No request or missed-demand stress is used
        # in this week's decision. Feedback stress excludes urgent fulfilment.
        d = x[t].copy()
        if case.hidden and t >= SCORE:
            d += (d == 0) & ((np.arange(n) + t) % 52 == 0)
        short = (d - onhand).clip(min=0)
        if case.sales_only and t >= SCORE:
            visible[t] = d - short
        onhand = onhand + short - d
        assert (onhand >= 0).all() and (order >= 0).all()
        assert np.array_equal(opening + order + short - d, onhand + pipeline.sum(axis=0))
        if t >= SCORE:
            missed = short > 0
            stock = onhand * value
            holding = stock * case.annual_carry / 52
            rush = short * value * case.premium
            setup = events * case.fee
            total = holding + rush + setup
            breakdown += np.column_stack((d, short, total, stock))
            log.append(
                dict(
                    period=t + 1,
                    requests=d.sum(),
                    shortage=short.sum(),
                    shortage_weeks=missed.sum(),
                    rush=rush.sum(),
                    holding=holding.sum(),
                    setup=setup.sum(),
                    cost=total.sum(),
                    stock=stock.sum(),
                    pipeline=value @ pipeline.sum(axis=0),
                    excess=value @ np.maximum(0, onhand - 13 * ref),
                    orders=events.sum(),
                    units=order.sum(),
                    order_change=np.abs(order - previous).sum(),
                    false_alerts=(alert & ~missed).sum(),
                    missed_alerts=(~alert & missed).sum(),
                    dead_stock=stock[x[SCORE : t + 1].sum(axis=0) == 0].sum()
                    if t == END - 1
                    else np.nan,
                    inactive_block=stock[x[t - 51 : t + 1].sum(axis=0) == 0].sum()
                    if (t + 1 - SCORE) % 52 == 0
                    else np.nan,
                    abs_error=np.abs(mu - d).sum(),
                )
            )
        previous = order
    return pd.DataFrame(log), breakdown


def summary(df, n):
    totals = df.sum()
    return dict(
        requests=totals.requests,
        emergency_units=totals.shortage,
        fill=1 - totals.shortage / totals.requests,
        shortages=totals.shortage_weeks,
        shortage_share=totals.shortage_weeks / (n * len(df)),
        emergency=totals.rush,
        holding=totals.holding,
        ordering=totals.setup,
        cost=totals.cost,
        average_stock=df.stock.mean(),
        average_pipeline=df.pipeline.mean(),
        average_excess=df.excess.mean(),
        closing_inactive=df.dead_stock.iloc[-1]
        if len(df) == END - SCORE
        else df.inactive_block.iloc[-1],
        orders=totals.orders,
        ordered_units=totals.units,
        order_change=totals.order_change / len(df),
        false_alerts=totals.false_alerts,
        missed_alerts=totals.missed_alerts,
        mae=totals.abs_error / (n * len(df)),
    )


def contrasts(results, item_cost):
    """Value each fixed decision path at the break-even emergency premium."""
    table = pd.DataFrame(results)
    base = table.query('policy=="periodic"').set_index("case")
    for policy in POLICIES[1:]:
        alt = table[table.policy == policy].set_index("case")
        delta = alt.cost - base.cost
        change = alt.fill - base.fill
        added_regular = (alt.ordering + alt.holding - base.ordering - base.holding).loc["central"]
        avoided_rush_value = (base.emergency - alt.emergency).loc["central"] / CASES[0].premium
        per_item = item_cost[policy] - item_cost["periodic"]
        yield dict(
            policy=policy,
            central_delta=delta.loc["central"],
            central_fill_change=change.loc["central"],
            passes=int(((delta < 0) & (change >= 0)).sum()),
            cases=len(alt),
            more_expensive=int((per_item > 1e-8).sum()),
            less_expensive=int((per_item < -1e-8).sum()),
            sign_flips_dropping_one=int(((per_item.sum() - per_item) * per_item.sum() < 0).sum()),
            added_regular=added_regular,
            avoided_rush_value=avoided_rush_value,
            premium_at_parity=added_regular / avoided_rush_value,
        )


def run():
    raw = pd.read_csv(DIR / "stock_panel.csv.gz")
    x = raw.iloc[:, 1:].to_numpy(dtype=int).T.copy()
    typical = raw.median_positive.median()
    value = raw.median_positive.fillna(typical).to_numpy() / typical
    assert x.shape == (312, 2694) and x.min() >= 0 and value.min() > 0
    assert (x[:TRAIN].sum(axis=0) >= 8).all() and ((x[:TRAIN] > 0).sum(axis=0) >= 4).all()
    group = labels(x[:TRAIN], value)
    results, groups, halves, feedback = [], [], [], []
    item_cost = {}
    for batch in (1, 2):
        path = x * batch
        pred = predictions(path)
        for case in CASES:
            if batch != case.batch:
                continue
            v = np.ones_like(value) if case.equal_values else value
            for policy in POLICIES:
                log, detail = play(path, v, pred, policy, case)
                results.append(dict(case=case.name, policy=policy, **summary(log, len(v))))
                if case.name != "central":
                    continue
                item_cost[policy] = detail[:, 2]
                if policy in ("weekly", "periodic", "buffered", "minmax"):
                    censored, _ = play(path, v, pred, policy, Case("sales_only", sales_only=True))
                    feedback.append(dict(policy=policy, **summary(censored, len(v))))
                for j in [0, 52]:
                    first = SCORE + j + 1
                    halves.append(
                        dict(
                            first=first,
                            last=first + 51,
                            policy=policy,
                            **summary(log.iloc[j : j + 52], len(v)),
                        )
                    )
                for key in sorted(set(group)):
                    selected = group == key
                    d, e, c, s = detail[selected].sum(axis=0)
                    groups.append(
                        dict(
                            segment=key,
                            policy=policy,
                            parts=selected.sum(),
                            requests=d,
                            emergency_units=e,
                            cost=c,
                            average_stock=s / (END - SCORE),
                        )
                    )
    # Review challenges fixed after seeing central scores. Never pick a winning buffer here.
    audit = []
    pred = predictions(x)
    for policy, multiplier in [
        ("periodic", 0),
        ("weekly", 1.28),
        ("buffered", 0.5),
        ("buffered", 1),
        ("buffered", 1.28),
    ]:
        log, _ = play(x, value, pred, policy, Case("challenge", buffer=multiplier))
        for stop in (311, 312):
            window = log.loc[log.period <= stop]
            audit.append(
                dict(
                    policy=policy,
                    multiplier=multiplier,
                    last=stop,
                    requests=window.requests.sum(),
                    cost=window.cost.sum(),
                    fill=1 - window.shortage.sum() / window.requests.sum(),
                    stock=window.stock.mean(),
                    orders=window.orders.sum(),
                )
            )
    # Review sensitivity. Only training measurements choose dropped or capped parts.
    spend = x[:TRAIN].sum(axis=0) * value
    all_parts = np.ones(len(value), dtype=bool)
    concentrations = []
    for frame, keep, price in [
        ("all", all_parts, value),
        ("exclude top spend", spend <= np.quantile(spend, 0.99), value),
        ("cap unit value", all_parts, np.minimum(value, np.quantile(value, 0.95))),
    ]:
        contrast = {}
        for pol in ("periodic", "weekly"):
            _, by_part = play(x, price, pred, pol, CASES[0])
            contrast[pol] = by_part[keep].sum(axis=0)
        base, test = contrast.values()
        concentrations.append(
            dict(
                frame=frame,
                parts=keep.sum(),
                requests=base[0],
                cost_delta=test[2] - base[2],
                fill_change=(base[1] - test[1]) / base[0],
                zero_mae=base[0] / keep.sum() / (END - SCORE),
            )
        )
    for name, rows in [
        ("concentration", concentrations),
        ("challenge", audit),
        ("results", results),
        ("feedback", feedback),
        ("segments", groups),
        ("stability", halves),
        ("contrasts", list(contrasts(results, item_cost))),
    ]:
        pd.DataFrame(rows).to_csv(f"tables/stock_{name}.csv", index=False, float_format="%.6f")


if __name__ == "__main__":
    run()
