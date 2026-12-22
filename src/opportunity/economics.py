"""Transparent stress cases. No frequencies or treatment effects assumed."""

from itertools import product
from math import ceil
import pandas as pd
import numpy as np

HORIZONS = [1, 3, 5, 10, 20]
TABLE = "tables/opportunity_"


def evaluate(fee, hours, wait, window, uplift, hour_cost=20, loss=0):
    # Month one of the full gain follows the waiting interval.
    active = max(0, window - wait)
    total = fee + hours * hour_cost + loss
    cash_cost = fee + loss

    def crossing(cost):
        if uplift <= 0:
            return None
        month = wait + ceil(cost / uplift)
        return month if month <= window else None

    return dict(
        active=active,
        economic_cost=total,
        net_cash=uplift * active - cash_cost,
        net_economic=uplift * active - total,
        cash_payback=crossing(cash_cost),
        economic_payback=crossing(total),
        capital_10k=crossing(cash_cost + 10000),
        cash_hurdle=cash_cost / active if active else None,
        hurdle=total / active if active else None,
    )


def mobility():
    plans = pd.read_csv("data/metadata/opportunity_paths.csv")
    rows = []
    for p in plans.itertuples():
        for years, uplift, delay, clock, loss in product(
            HORIZONS, [-250, 0, 250, 500, 1000, 2000], [0, 6], [0, 20, 40], [0, 3000]
        ):
            wait = p.training + p.search + p.ramp + delay
            rows.append(
                dict(
                    path=p.path,
                    years=years,
                    uplift=uplift,
                    additional_delay=delay,
                    hour_value=clock,
                    lost_income=loss,
                    wait=wait,
                    **evaluate(p.tuition, p.hours, wait, years * 12, uplift, clock, loss),
                )
            )
    df = pd.DataFrame(rows)
    df.to_csv(TABLE + "simulation.csv", index=False, float_format="%.4f")
    centre = df.query("additional_delay==0 and hour_value==20 and lost_income==0 and uplift==500")
    centre.to_csv(TABLE + "thresholds.csv", index=False, float_format="%.2f")
    # Reverse the comparison. How much more than an already viable sample route?
    alt = centre[centre.path == "Work sample"].set_index("years").net_economic.clip(lower=0)
    out = centre[centre.path != "Work sample"].copy()
    out["baseline"] = out.years.map(alt)
    out["required_over_stay"] = (out.baseline + out.economic_cost) / out.active.replace(0, np.nan)
    out[["path", "years", "baseline", "required_over_stay"]].to_csv(
        TABLE + "alternative.csv", index=False, float_format="%.2f"
    )


def funnel():
    rows = []
    for trials, wins, price, hours in product([10, 30], [0, 1, 3], [250, 500, 1000], [3, 8]):
        sales_hours = trials * 0.5
        fixed = 50
        variable = 20
        labour = 20
        cost = fixed + sales_hours * labour
        margin = price - variable - labour * hours
        rows.append(
            dict(
                attempts=trials,
                wins=wins,
                fee=price,
                delivery_hours=hours,
                cash=wins * (price - variable) - fixed,
                acquisition_per_sale=cost / wins if wins else None,
                economic=wins * margin - cost,
                minimum_price=variable + hours * labour + cost / wins if wins else None,
                minimum_wins=ceil(cost / margin) if margin > 0 else None,
            )
        )
    pd.DataFrame(rows).to_csv(TABLE + "funnel.csv", index=False, float_format="%.2f")


def rank():
    src = pd.read_csv("tables/comparison_sensitivity.csv").sort_values("nem")
    scheme = ["balanced", "pay", "entry", "expansion", "observed"]
    # Preserve original utility units, including the two binary thresholds.
    out = src[["nem", "occupation", "frontier", "short_training_rank", "rank_span"]].copy()
    for s in scheme:
        out[s + "_loss"] = src[s].max() - src[s]
    out["worst_loss"] = out[[s + "_loss" for s in scheme]].max(axis=1)
    out["regret_rank"] = out.worst_loss.round(5).rank(method="min").astype(int)
    out["entry_rank"] = src.entry_rank
    out["pay_rank"] = src.pay_rank
    out["short"] = src.short_training_rank.notna()
    # Restrict the set first, then re-anchor each maximum with fixed original scores.
    subset = src.loc[out.short, scheme]
    out["short_loss"] = (subset.max() - subset).max(axis=1)
    out["short_regret_rank"] = out.short_loss.round(5).rank(method="min").astype("Int64")
    # Mechanism audit: changing one priority at a time.
    rows = []
    keys = ["wage", "openings", "growth", "below_bachelor", "no_experience"]
    for k in keys:
        # The other criteria retain their relative weights.
        view = src[keys].drop(columns=k).sum(axis=1)
        for label, factor in [("omit", 0), ("emphasise", 6)]:
            test = (view + src[k] * factor).round(6).rank(ascending=False, method="min")
            move = (test - src.balanced_rank).abs()
            rows.append(
                dict(
                    field=k,
                    case=label,
                    median_abs=move.median(),
                    max_abs=move.max(),
                    retained=((test <= 10) & (src.balanced_rank <= 10)).sum(),
                    count=(test <= 10).sum(),
                )
            )
    pd.DataFrame(rows).to_csv(TABLE + "weights.csv", index=False)
    out.sort_values(["regret_rank", "nem"]).to_csv(
        TABLE + "regret.csv", index=False, float_format="%.6f"
    )


if __name__ == "__main__":
    mobility()
    funnel()
    rank()
