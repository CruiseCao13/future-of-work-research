"""Check share movements and stress-test seller dependence on the owner's labour."""

from itertools import product
import pandas as pd


def contract(price, repeats, labour, replacement, materials=20, outreach=15):
    # A single account. Include ongoing sales support inside delivery hours.
    direct = (price - materials) * repeats - 50
    after = direct - replacement * (labour * repeats + outreach)
    return dict(
        price=price,
        deliveries=repeats,
        hours_per_delivery=labour,
        hourly_replacement=replacement,
        owner_cash=direct,
        after_labour=after,
        floor_price=materials + replacement * labour + (50 + replacement * outreach) / repeats,
    )


def run():
    plan = pd.read_csv("data/snapshots/viability_equity.csv")
    assert (
        plan.opening + plan.grant + plan.adjustment - plan.vested - plan.forfeit == plan.closing
    ).all()
    assert plan.closing.iloc[0] == plan.opening.iloc[1]
    scf = pd.read_csv("data/snapshots/viability_scf.csv")
    assert abs(scf.share_pct.sum() - 100) < 1e-6
    data = [contract(*args) for args in product([250, 500], [1, 2, 4, 12], [3, 8], [20, 40, 60])]
    pd.DataFrame(data).to_csv("tables/viability_owner.csv", index=False, float_format="%.2f")
    rows = []
    for vested, shock in product([0, 1], [-0.4, -0.2, 0, 0.2]):
        annual = 12 * 50
        value = annual * (1 + 0.25 * vested) * (1 + shock)
        rows.append(
            dict(
                vested=vested,
                shock=shock,
                contributed=annual,
                value=value,
                difference=value - annual,
            )
        )
    pd.DataFrame(rows).to_csv("tables/viability_vesting.csv", index=False, float_format="%.2f")


if __name__ == "__main__":
    run()
