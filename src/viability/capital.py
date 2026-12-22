"""Deterministic monthly cash and funding tests. No probabilities or market prices."""

import pandas as pd
from itertools import product

YEARS = [1, 3, 5, 10, 20]
STRATEGIES = "ABCDEFGH"
FEES = (
    pd.read_csv("data/snapshots/mobility_fees.csv")
    .query('programme=="Statistics" and study=="PT"')
    .set_index("group")
)
CASES = pd.read_csv("data/metadata/viability_cases.csv").set_index("case")
FIELDS = dict(
    zip(STRATEGIES, [None, "study", "job", "project", "trade", "service", "enterprise", "project"])
)
PLAN = {
    "A": (0, 0, 0),
    "B": (24, 0, 960),
    "C": (6, 200, 80),
    "D": (6, 100, 60),
    "E": (9, 300, 120),
    "F": (6, 100, 60),
    "G": (15, 5000, 240),
    "H": (6, 100, 60),
}


def schedule(tier):
    f = FEES.loc[tier]
    cash = {
        1: f.acceptance_sgd + f.semester1_sgd,
        7: f.semester2_sgd,
        13: f.semester3_sgd,
        19: f.semester4_sgd,
    }
    assert sum(cash.values()) == f.fee_sgd
    return cash


def run_path(
    code,
    case,
    *,
    start=5000,
    pay=4000,
    expenses=3200,
    tier="Local eligible",
    permission=True,
    override=None,
):
    """Return real liquid balances. Report deficits without treating them as credit."""
    if code in "FG" and not permission:
        raise PermissionError("Independent income excluded")
    s = CASES.loc[case]
    field = FIELDS[code]
    gain = 0 if field is None else (s[field] if override is None else override)
    wait, cash, hours = PLAN[code]
    charges = schedule(tier) if code == "B" else {13 if code == "G" else 1: cash}
    # H is a staged internal project followed by an applied course only on a positive signal.
    if code == "H" and s.fund_course:
        charges[7] = 1500
        hours += 240
        wait = 18
    if code == "H" and not s.fund_course:
        gain = 0
    wait += int(s.delay)
    rate = (1 + s.real_return) ** (1 / 12) - 1
    balance = low = float(start)
    months_out = paid = 0
    first_gap = None
    for m in range(1, 241):
        balance += max(balance, 0) * rate
        fee = charges.get(m, 0)
        if code == "G" and m == wait + 1:
            fee += s.founder_loss
        balance -= fee
        paid += fee
        low = min(low, balance)
        if balance < 0 and first_gap is None:
            first_gap = m
        startup = code == "G" and 13 <= m <= wait
        displaced = 13 <= m < 13 + s.jobless
        if startup or displaced:
            income = 0
        else:
            extra = gain if m > wait and (m <= s.window or gain < 0) else 0
            if code == "G" and case == "F" and m > wait + 6:
                # Close after six weak months, then spend three months returning to work.
                extra = -pay if m <= wait + 9 else 0
            if (
                code in "FG"
                and m > wait
                and s.volatility
                and not (code == "G" and case == "F" and m > wait + 6)
            ):
                # Odd/even alternating collections, keeping two-month income totals intact.
                extra += (-1 if (m - wait) % 2 else 1) * (1000 if code == "G" else abs(extra))
            income = pay + extra
        months_out += int(income == 0)
        balance += income - expenses
        low = min(low, balance)
        if balance < 0 and first_gap is None:
            first_gap = m
        if m in [12 * k for k in YEARS]:
            yield dict(
                strategy=code,
                case=case,
                start=start,
                expenses=expenses,
                year=m // 12,
                paid=paid,
                months_zero=months_out,
                first_gap=first_gap,
                lowest=low,
                funded=int(first_gap is None),
                liquid=balance,
                nominal=balance * (1 + s.inflation) ** (m / 12),
                hours_committed=hours,
            )


def hurdle(tier, years, training, overlap, hour, loss, alternative=0):
    wait = training + 6 - overlap
    active = max(0, years * 12 - wait)
    tuition = FEES.loc[tier, "fee_sgd"]
    cost = tuition + loss
    return dict(
        tier=tier,
        years=years,
        training=training,
        parallel=overlap,
        shadow=hour,
        lost=loss,
        alternative=alternative,
        earning=active,
        cash=cost / active if active else None,
        economic=(cost + hour * 960 + alternative) / active if active else None,
    )


def run():
    rows = []
    for strategy, case, start, expenses in product(
        STRATEGIES, CASES.index, [5000, 15000, 30000], [3200, 3800]
    ):
        rows.extend(run_path(strategy, case, start=start, expenses=expenses))
    a = pd.DataFrame(rows)
    keys = ["case", "year", "start", "expenses"]
    a["vs_stay"] = a.liquid - a.groupby(keys).liquid.transform("first")
    a["regret"] = (
        a.liquid.where(a.funded == 1).groupby([a[k] for k in keys]).transform("max") - a.liquid
    )
    a.loc[a.funded == 0, "regret"] = float("nan")
    a.to_csv("tables/viability_cash.csv", index=False, float_format="%.2f")
    base = a[(a["case"] != "Z") & a.expenses.eq(3200)]
    robust = (
        base.groupby(["start", "year", "strategy"])
        .agg(
            cases_funded=("funded", "sum"),
            worst_gap=("lowest", "min"),
            worst_regret=("regret", "max"),
            worst_change=("vs_stay", "min"),
        )
        .reset_index()
    )
    # Suppress incomplete choices and regret if no strategy survives every case.
    robust.loc[robust.cases_funded < 7, "worst_regret"] = float("nan")
    robust.to_csv("tables/viability_regret.csv", index=False, float_format="%.2f")
    # Remove commercial income where restricted. Also equalise gains to check dependence
    # on the narrative settings.
    variants = []
    for label, strategies, gain in [
        ("restricted", "ABCDEH", None),
        ("equal", STRATEGIES, 250),
        ("zero", STRATEGIES, 0),
        ("no_service", STRATEGIES, None),
    ]:
        for case in CASES.index.drop("Z"):
            subset = []
            for code in strategies:
                scenario_gain = 0 if label == "no_service" and code in "FG" else gain
                obs = list(run_path(code, case, override=scenario_gain))[3]
                if obs["funded"]:
                    subset.append(obs)
            # Use the 10-year interval and the S$5,000 initial balance.
            best = max(x["liquid"] for x in subset)
            for obs in subset:
                variants.append(
                    dict(
                        variant=label,
                        case=case,
                        strategy=obs["strategy"],
                        regret=best - obs["liquid"],
                    )
                )
    z = pd.DataFrame(variants).groupby(["variant", "strategy"]).regret.agg(["count", "max"])
    z.loc[z["count"] < 7, "max"] = float("nan")
    z.to_csv("tables/viability_switch.csv", float_format="%.2f")
    grid = []
    for t, y, m, o, h, lost in product(
        ["Local eligible", "International list"],
        YEARS,
        [24, 48],
        [0, 6],
        [0, 10, 20, 40],
        [0, 4000],
    ):
        for alt in [0, 250, 500]:
            # Non-negative surplus of the best of staying and completing a work sample.
            benefit = max(0, (12 * y - 6) * alt - 100 - 60 * h)
            grid.append(dict(project_gain=alt, **hurdle(t, y, m, o, h, lost, benefit)))
    pd.DataFrame(grid).to_csv("tables/viability_hurdles.csv", index=False, float_format="%.4f")


if __name__ == "__main__":
    run()
