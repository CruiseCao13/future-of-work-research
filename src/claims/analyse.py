"""Audit realised ownership events separately from models of conditional receipts."""

from itertools import product
from pathlib import Path

import pandas as pd

from src.claims.awards import run as follow_up

INPUT = Path("data/snapshots")


def awards(d):
    """Validate a plan-level roll-forward. Cohort rates cannot be inferred."""
    counts = ["opening", "grant", "adjustment", "vested", "forfeit", "closing"]
    if d.empty or d.source.nunique() != 1 or not d[counts].ge(0).all().all():
        raise ValueError("Invalid plan counts")
    if (
        not (d.year.diff().iloc[1:] == 1).all()
        or not (d.opening.iloc[1:].values == d.closing.iloc[:-1].values).all()
    ):
        raise ValueError("Discontinuous plan history")
    if not (d.opening + d.grant + d.adjustment == d.closing + d.vested + d.forfeit).all():
        raise ValueError("Share units do not reconcile")
    # Gross movement relative to the stock plus additions can be computed
    # from accounts. Individual award dates and tenure are not observed.
    return d.assign(net_unvested_change=d.closing - d.opening)


def searches(d):
    if len(d) != 1:
        raise ValueError("Expected a single survey cutoff")
    x = d.iloc[0]
    exits = x.exit_positive + x.exit_negative
    if (
        min(x.iloc[1:-1]) < 0
        or x.raised != x.searching + x.deviated + x.concluded
        or x.concluded != x.acquired + x.ended_no_purchase
        or x.acquired != x.operating + exits
    ):
        raise ValueError("Fund status partition fails")
    rows = [
        ("No purchase among concluded searches", x.ended_no_purchase, x.concluded),
        ("Negative exit among observed exits", x.exit_negative, exits),
        ("Still operating among acquisitions", x.operating, x.acquired),
        ("Positive exit among observed exits", x.exit_positive, exits),
        ("Observed positive exit among all funds", x.exit_positive, x.raised),
        ("Acquisition among concluded searches", x.acquired, x.concluded),
    ]
    if any(n == 0 for _, _, n in rows):
        raise ValueError("Zero denominator")
    out = pd.DataFrame(rows, columns=["measure", "numerator", "denominator"])
    return out.assign(
        percent=out.numerator * 100 / out.denominator, cutoff=x.cutoff, source=x.source
    )


def member(d):
    """Replay published rates on the current application size, with no reinvestment."""
    if (
        d.distribution_year.tolist() != [2022, 2023, 2024, 2025]
        or not d.dividend_percent.between(0, 100).all()
    ):
        raise ValueError("Unexpected dividend history")
    basis, fee = 20, 3
    payment = basis * d.dividend_percent / 100
    return d.assign(
        assumed_sgd=basis,
        scenario_dividend_sgd=payment,
        cumulative_after_entry_before_dues_sgd=payment.cumsum() - fee,
    )


def boundaries():
    """Separate two examples with different units. No FX or aggregation."""
    rows = []
    for eligible, deduction_pct in product([0, 100], [0, 20]):
        share = eligible * (100 - deduction_pct) / 300
        rows.append(
            ["NTU contributor pool", "units", eligible, deduction_pct, 0, 0, share, "RT-NTU"]
        )
    # Hypothetical gross USD 100 monthly billings below the standard
    # platform threshold. Only the first period includes entry cost.
    for months, hours in product([1, 12], [0, 2, 5]):
        billed = months * 100
        labour = hours * months * 20
        rows.append(
            [
                f"Standard app over {months} month(s)",
                "USD",
                billed,
                2.9,
                19,
                labour,
                billed * 0.971 - 19 - labour,
                "RT-APP",
            ]
        )
    return pd.DataFrame(
        rows,
        columns=[
            "scenario",
            "unit",
            "base",
            "deduction_pct",
            "registration",
            "replacement",
            "conditional_balance",
            "source",
        ],
    )


def run():
    follow_up()

    def read(name):
        return pd.read_csv(INPUT / (name + ".csv"))

    plans = [awards(read(name)) for name in ["rights_awards", "viability_equity"]]
    for name, d in {
        "awards": pd.concat(plans),
        "search": searches(read("rights_search")),
        "member": member(read("rights_member")),
        "boundaries": boundaries(),
    }.items():
        d.to_csv(f"tables/rights_{name}.csv", index=False, float_format="%.6f")


if __name__ == "__main__":
    run()
