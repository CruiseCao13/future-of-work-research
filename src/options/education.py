"""Incremental education cash flow. All inputs are public benchmarks or scenarios."""

import csv
from dataclasses import dataclass
from itertools import product
from math import isfinite
from pathlib import Path


@dataclass(frozen=True)
class Plan:
    # (one-based payment month, amount in SGD at assumed FX)
    bills: tuple[tuple[int, float], ...]
    months: int = 24
    hours: float = 960
    time_value: float = 0
    real_rate: float = 0.03
    gap_months: int = 0
    lost_pay: float = 4000
    other_gain: float = 0
    other_month: int = 7


def online(gbp=15000, fx=1.70, count=12, **kwargs):
    months = kwargs.get("months", 24)
    if not 1 <= count <= months or fx <= 0:
        raise ValueError("Check instalments and exchange rate")
    return Plan(tuple((1 + i * months // count, gbp * fx / count) for i in range(count)), **kwargs)


def evaluate(p, years, first, gain):
    """Bill before income. Cash and time are separately discounted. No financing assumed."""
    horizon = 12 * years
    if not (
        horizon >= p.months > 0
        and p.bills
        and first > p.gap_months >= 0
        and p.other_month > 0
        and 0 <= p.real_rate <= 1
    ):
        raise ValueError("Invalid timing or discount rate")
    fees = [0.0] * horizon
    for m, amount in p.bills:
        if not 1 <= m <= p.months or amount < 0 or not isfinite(amount):
            raise ValueError("Invalid bill")
        fees[m - 1] += amount
    if not all(
        isfinite(x) and x >= 0 for x in [gain, p.time_value, p.hours, p.lost_pay, p.other_gain]
    ):
        raise ValueError("Negative or non-finite value")
    cost = time = factor = net = buffer = lost = 0.0
    last_negative = 0
    for m, fee in enumerate(fees, 1):
        df = (1 + p.real_rate) ** (-m / 12)
        net -= fee
        buffer = max(buffer, -net)
        interruption = p.lost_pay if first - p.gap_months <= m < first else 0
        alt = p.other_gain if m >= p.other_month else 0
        lost += interruption
        net += (gain if m >= first else 0) - interruption
        buffer = max(buffer, -net)
        cost += fee * (1 + p.real_rate) ** (-(m - 1) / 12) + (interruption + alt) * df
        if m <= p.months:
            time += p.time_value * p.hours / p.months * df
        if m >= first:
            factor += df
        if factor * gain - cost < -1e-8:
            last_negative = m
    return dict(
        tuition=sum(fees),
        lost=lost,
        reserve=buffer,
        time_pv=time,
        cash_npv=gain * factor - cost,
        economic_npv=gain * factor - cost - time,
        threshold=cost / factor if factor else None,
        economic_threshold=(cost + time) / factor if factor else None,
        payback=max(first, last_negative + 1) if last_negative < horizon and factor else None,
    )


def cases():
    for f in (1.5, 1.7, 1.9):
        yield f"Online {f:.2f}", online(fx=f)
    yield "Online upfront", online(count=1)
    yield "Online slower", online(months=36)
    yield "Online work gap", online(gap_months=2)
    yield "Online time", online(time_value=20)
    yield "Online credits", online(hours=1800, time_value=20)
    yield "Online zero rate", online(real_rate=0)
    yield "Online high rate", online(real_rate=0.06)
    yield "Online alternative", online(other_gain=500)
    # Compare published part-time fee tiers on their own instalment schedules.
    with open("data/snapshots/mobility_fees.csv") as src:
        for x in csv.DictReader(src):
            if (
                x["study"] == "PT"
                and x["programme"] == "Statistics"
                and x["group"] in ("Local eligible", "International list")
            ):
                bills = tuple((6 * i + 1, int(x[f"semester{i + 1}_sgd"])) for i in range(4))
                yield x["group"], Plan(((1, int(x["acceptance_sgd"])),) + bills)


def main():
    results = []
    for (case, plan), years, first, gain in product(
        cases(), [3, 5, 10, 20], [7, 25, 55], [0, 250, 500, 750, 1000, 1500, 2000, 3000]
    ):
        v = evaluate(plan, years, first, gain)
        row = dict(case=case, years=years, first=first, gain=gain)
        row.update({k: round(vv, 5) if isinstance(vv, float) else vv for k, vv in v.items()})
        results.append(row)
    with Path("tables/options_degree.csv").open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=results[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
    print(len(results), "conditional comparisons")


if __name__ == "__main__":
    main()
