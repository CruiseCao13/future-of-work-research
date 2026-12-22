"""EXP-034. Report empirical edges without pooling incompatible denominators."""

from pathlib import Path
from csv import DictReader, DictWriter

import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt


def read(stem):
    with Path(f"data/snapshots/atlas_{stem}.csv").open(encoding="utf-8") as f:
        return list(DictReader(f))


def write(stem, rows):
    with Path(f"tables/atlas_{stem}.csv").open("w", encoding="utf-8") as f:
        writer = DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def edges():
    """Retain distinct scale, market and design on each directed edge."""
    for row in read("links"):
        if row["denominator"]:
            row["share_pct"] = str(round(100 * int(row["numerator"]) / int(row["denominator"]), 4))
            row["precision"] = "calculated"
        yield {**row, "bridge": "", "status": "reported"}
    for row in read("industries"):
        if row["changed_industry"] == "0" or row["origin"] == "Other":
            continue
        yield dict(
            source_id="AT-24",
            market="SG",
            period="2024",
            origin=row["origin"] + " productivity group",
            destination=row["destination"] + " productivity group",
            evidence="survey",
            numerator="",
            denominator="",
            share_pct=row["share_switchers_pct"],
            precision="rounded",
            population="Industry switchers among full-time resident employees aged 25-64",
            bridge="",
            status="reported",
        )
    for row in read("displacement"):
        for col, state in [
            ("employed_pct", "Employed"),
            ("unemployed_pct", "Unemployed"),
            ("outside_labour_force_pct", "Outside labour force"),
        ]:
            if not row[col]:
                continue
            yield dict(
                source_id="AT-US",
                market="US",
                period="2023-25 to January 2026",
                origin=row["origin"],
                destination=state,
                evidence="survey",
                numerator="",
                denominator="",
                share_pct=row[col],
                precision="rounded",
                population="Displaced workers aged 20+ with at least three years in prior job by origin",
                bridge="",
                status="reported",
            )
    for row in read("cases"):
        yield dict(
            source_id=row["source_id"],
            market="SG",
            period="By cutoff",
            origin=row["origin"],
            destination=row["destination"],
            evidence="account",
            numerator="",
            denominator="",
            share_pct="",
            precision="",
            population="Selected published account",
            bridge=row["bridge"],
            status=row["status"],
        )
    for row in read("status"):
        if row["age"] != "All":
            continue
        endpoints = ["Employee", "Own-account worker or employer"]
        for label in ("from_employee", "to_employee"):
            yield dict(
                source_id="AT-STATUS",
                market="SG",
                period=row["year"],
                origin=endpoints[0],
                destination=endpoints[1],
                evidence="survey",
                numerator=round(float(row[label + "_thousands"]) * 1000),
                denominator="",
                share_pct=row[label + "_pct"],
                precision="rounded",
                population="All employed residents excluding full-time National Servicemen",
                bridge="",
                status="reported",
            )
            endpoints.reverse()


def identified_bounds(gain, pmet):
    """Fréchet bounds on both outcomes, conditional on a common population."""
    if not (0 <= gain <= 100 and 0 <= pmet <= 100):
        raise ValueError("Invalid percentage")
    return round(max(0, gain + pmet - 100), 1), min(gain, pmet)


def stress(network):
    p = {x["origin"]: float(x["share_pct"]) for x in network if x["source_id"] == "AT-RESET"}
    yield {
        "contrast": "Both changed industry and lost pay among re-employed PMETs",
        "unit": "percent",
        "value": round(p["Re-employed displaced PMETs"] * p["New industry"] / 100, 4),
    }
    sector = read("industries")
    for origin in ("Lower", "Higher"):
        cells = {
            r["destination"]: r
            for r in sector
            if r["origin"] == origin and r["changed_industry"] == "1"
        }
        for metric in ("gain_pct", "loss_pct", "median_real_change_pct"):
            diff = float(cells["Higher"][metric]) - float(cells["Lower"][metric])
            yield dict(
                contrast=f"{origin} origin to higher vs lower productivity sector {metric}",
                unit="percentage points",
                value=round(diff, 1),
            )
    years = {
        r["year"]: float(r["from_employee_thousands"]) for r in read("status") if r["age"] == "All"
    }
    yield dict(
        contrast="Employee to own-account or employer count change 2021-25",
        unit="percent",
        value=round((years["2025"] / years["2021"] - 1) * 100, 2),
    )


def check_population():
    """Stress-test mixing the Chart 41 and Chart 43 universes, including rounding."""
    row = next(r for r in read("movers") if r["age"] == "25-64" and r["year"] == "2025")
    profile = read("pmet_profile")
    for direction in [-1, 0, 1]:
        # Allow each term to round independently. This overstates the possible range.
        eps = 0.05 * direction
        implied = sum(
            (float(row[r["income_group"] + "_pct"]) + eps)
            * (float(r["pmet_within_group_pct"]) + eps)
            / 100
            for r in profile
        )
        observed = float(row["ending_pmet_pct"]) - eps
        yield dict(
            rounding_case=direction,
            implied_pmet_pct=round(implied, 6),
            observed_pmet_pct=round(observed, 6),
            gap_pp=round(implied - observed, 6),
        )


def chart():
    d = [r for r in read("industries") if r["changed_industry"] == "1" and r["gain_pct"]]
    fig, ax = plt.subplots(figsize=(9.2, 4.7))
    fig.subplots_adjust(left=0.26, bottom=0.27, right=0.91, top=0.77)
    fig.text(
        0.05,
        0.91,
        "A higher-productivity destination still carries pay risk",
        weight="bold",
        fontsize=15,
    )
    fig.text(
        0.05,
        0.84,
        "Singapore, 2024   |   Share of industry switchers within each route (%)",
        fontsize=11,
    )
    for field, colour, label, offset in [
        ("gain_pct", "#005872", "Real gain of 5% or more", -0.17),
        ("loss_pct", "#b04319", "Real loss of 5% or more", 0.17),
    ]:
        bars = ax.barh(
            [i + offset for i in range(len(d))],
            [float(r[field]) for r in d],
            height=0.28,
            color=colour,
            label=label,
        )
        ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_yticks(range(len(d)), [r["origin"] + " to " + r["destination"].lower() for r in d])
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    ax.spines[["right", "top", "left"]].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.35, -0.13), ncol=2, frameon=False)
    fig.text(
        0.05,
        0.065,
        "MOM, Labour Force in Singapore 2024, Chart A5. Full-time resident employees aged 25–64.",
        fontsize=9,
    )
    fig.text(
        0.05,
        0.025,
        "Higher and lower refer to industry value added per worker. Changes within ±5% omitted.",
        fontsize=9,
    )
    fig.savefig("figures/atlas_moves.png", dpi=160)
    plt.close(fig)


def main():
    network = list(edges())
    write("network", network)
    write("contrasts", list(stress(network)))
    bounds = []
    for r in read("movers"):
        lo, hi = identified_bounds(float(r["gain_pct"]), float(r["ending_pmet_pct"]))
        bounds.append(dict(year=r["year"], age=r["age"], lower_pct=lo, upper_pct=hi))
    write("bounds", bounds)
    write("coverage", list(check_population()))
    chart()


if __name__ == "__main__":
    main()
