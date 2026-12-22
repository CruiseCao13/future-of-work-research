"""Conditional value of a decision-changing test. No transition probabilities."""

from itertools import product

import pandas as pd
from src.options.education import online, evaluate


def frontiers():
    # Hours already net of protected time. Total study load spread over 104 weeks.
    for weekly, study, work in product([6, 10, 18, 20, 24], [0, 960, 1800], [0, 1]):
        # An optional 2 h public task and 2 h for corrections, not standing weekly costs.
        used = 4 * study / 104
        spare = weekly * 4 - used
        for route, language, relations, research, practice in [
            ("protect", 0, 0, 0, 0),
            ("single decision", 1, 0, 1, 2),
            ("add review", 2, 1, 1, 4),
            ("extended research", 2, 1, 9, 4),
        ]:
            # A supervised project during protected employment could replace two
            # practice hours only where time is genuinely released.
            released = min(2 * work, practice)
            left = spare - language - relations - research - practice + released
            yield dict(
                weekly_free=weekly,
                study_total=study,
                paid_release=work,
                route=route,
                study_hours=used,
                language=language,
                relationships=relations,
                research=research,
                practice=practice,
                released_hours=released,
                remaining=left,
                feasible=int(left >= 0),
            )


def regrets():
    # Keep the option to work without study. An information exercise can be wrong.
    for years, hours_price, signal in product([5, 10], [0, 20], ["none", "perfect", "reversed"]):
        rows = []
        for name, gain, alt in [
            ("no gain", 0, 0),
            ("early move without degree", 500, 500),
            ("credential opens role", 1000, 0),
            ("small gain", 500, 0),
        ]:
            plan = online(hours=1800, time_value=hours_price, other_gain=alt)
            value = evaluate(plan, years, 25, gain)["economic_npv"]
            # A signal before an irreversible bill. It may be unavailable.
            take = {"none": False, "perfect": value > 0, "reversed": value <= 0}[signal]
            for action, payoff in [
                ("work", 0),
                ("enrol", value),
                ("test then choose", (value if take else 0) - 4 * hours_price),
            ]:
                rows.append(
                    dict(
                        years=years,
                        hour_value=hours_price,
                        signal=signal,
                        state=name,
                        action=action,
                        increment=payoff,
                        regret=max(0, value) - payoff,
                    )
                )
        yield from rows


def main():
    for key, rows in [("time", frontiers()), ("regret", regrets())]:
        pd.DataFrame(rows).to_csv(f"tables/options_{key}.csv", index=False, float_format="%.6f")


if __name__ == "__main__":
    main()
