"""Generate a publication index and check headline outputs against source-based filters."""

from pathlib import Path
import json
import pandas as pd
from src.validation.registry import publish, records


def summary():
    ads = pd.read_csv("data/processed/hiring_ads.csv")
    sources = records(Path("references/sources.csv"))
    sample = pd.read_csv("tables/hiring_samples.csv").set_index("sample").loc["All"]
    n_ads = len(ads)
    n_pay = ads.salary_min.notna().sum()
    assert sample.ads == n_ads == 1017 and sample.salary == n_pay == 22
    assert ads.employer.nunique() == 85 and ads.sg_only.sum() == 719
    cohort = pd.read_csv("tables/sg_pairs.csv")
    assert len(cohort) == 84 and (cohort.change_pp < 0).sum() == 79
    markers = pd.read_csv("tables/sg_sensitivity.csv")
    assert markers.loc[markers["sample"] == "ignore footnote markers", "cells"].item() == 99
    reports = sorted(Path("reports").glob("[0-9][0-9]-*.md"))
    assert [r.name[:2] for r in reports] == [f"{n:02}" for n in range(60)]
    lines = [
        "# Research reports",
        "",
        "Release 0.4.0 · 22 December 2026 · [Claim index](../references/claims.csv)",
        "",
    ]
    for doc in reports:
        lines.append(f"- [{doc.read_text().splitlines()[0].lstrip('# ')}]({doc.name})")
    Path("reports/README.md").write_text("\n".join(lines) + "\n")
    series = pd.read_csv("tables/comparison_markets.csv")
    archive = pd.read_csv("data/processed/expansion_ads.csv")
    frames = pd.concat([ads, archive], ignore_index=True)
    assert frames.ad_id.is_unique and frames.url.is_unique
    assert len(archive) == 1707 and archive.sg_only.sum() == 1509
    assert archive.currency.eq("SGD").sum() == 51
    decisions = pd.read_csv("data/snapshots/opportunity_tenders.csv")
    current = pd.read_csv("tables/access_cases.csv")
    gate = pd.read_csv("tables/gates_samples.csv").set_index("sample").loc["Focused"]
    state = {
        "release": "0.4.0",
        "dataset": "2026.12.22-4",
        "cutoff": "2026-12-22",
        "repository": "https://github.com/CruiseCao13/future-of-work-research",
        "reports": [r.name for r in reports],
        "source_records": len(sources),
        "source_hashes": sum(bool(r["sha256"]) for r in sources),
        "board_sources": sum(r["category"] == "Employer job board" for r in sources),
        "claim_records": len(records(Path("references/claims.csv"))),
        "jobs": {
            "scope": "Two archived frames with different dates and location rules. Public HRP aggregates excluded.",
            "ads": len(frames),
            "employers": frames.employer.nunique(),
            "strict_location": int(frames.sg_only.sum()),
            "sgd_numeric": int(
                (
                    frames.currency.eq("SGD")
                    & frames[["salary_min", "salary_max"]].notna().any(axis=1)
                ).sum()
            ),
            "annual_base": int((frames.frequency.eq("annual") & frames.pay_basis.eq("base")).sum()),
            "workable": len(archive),
            "workable_dated_2026": int(archive.feed_date.fillna("").str.startswith("2026").sum()),
        },
        "opportunity": {
            "decisions": len(decisions),
            "award_status": int(decisions.won.sum()),
            "industries": len(pd.read_csv("tables/markets_pathways.csv")),
            "role_tests": len(pd.read_csv("tables/opportunity_routes.csv")),
            "service_hypotheses": len(pd.read_csv("data/metadata/opportunity_services.csv")),
            "illustrative_scenarios": len(pd.read_csv("tables/opportunity_simulation.csv")),
            "pilot_sales": "unobserved",
        },
        "validation": {
            "advert_pages": len(current),
            "poster_labels": current.employer.nunique(),
            "previous_ids": int(current.previous_cluster.notna().sum()),
            "target_groups": current.target_group.nunique(),
            "explicit_invitations": int(current.invitation.sum()),
            "entry_classes": {
                str(i): int(current.class_unknown_rights.eq(i).sum()) for i in range(1, 6)
            },
            "numeric_salary_pages": int(current.salary_max.notna().sum()),
            "case_segments": len(pd.read_csv("data/snapshots/atlas_cases.csv")),
            "evidence_edges": len(pd.read_csv("tables/atlas_network.csv")),
            "historical_pairs": len(pd.read_csv("tables/viability_pairs.csv")),
            "energy_records": int(pd.read_csv("data/snapshots/viability_energy_loss.csv").n.sum()),
            "cash_horizons": len(pd.read_csv("tables/viability_cash.csv")),
            "buyer_problems": len(pd.read_csv("tables/viability_problems.csv")),
            "sales_observed": None,
        },
        "decision_tests": {
            "executed": [f"EXP-{i:03}" for i in range(42, 48)],
            "advert_pages": len(pd.read_csv("tables/gates_cases.csv")),
            "focused": {
                k: int(gate[k])
                for k in (
                    "ads",
                    "groups",
                    "employers",
                    "P",
                    "E",
                    "T",
                    "I",
                    "U",
                    "pay",
                    "verified_technical",
                )
            },
            "degree_cases": len(pd.read_csv("tables/options_degree.csv")),
            "stock_parts": len(pd.read_csv("data/snapshots/stock_panel.csv.gz")),
            "policy_cases": len(pd.read_csv("tables/stock_results.csv")),
            "rights_mechanisms": len(pd.read_csv("data/metadata/rights_routes.csv")),
            "access_cases": len(pd.read_csv("data/snapshots/rights_buyers.csv")),
            "time_budgets": len(pd.read_csv("tables/options_time.csv")),
            "next_experiment": None,
            "research_mode": "Pause broad research. Maintain source checks and corrections.",
            "next_action": "One private decision exercise, then stop for evidence.",
            "external_outcomes": {
                k: None
                for k in [
                    "role",
                    "business_problem",
                    "recognition",
                    "capability",
                    "income",
                    "owned_asset",
                ]
            },
        },
        "legacy_jobs": {
            "ads": n_ads,
            "employers": ads.employer.nunique(),
            "strict_location": int(ads.sg_only.sum()),
            "sgd_numeric": int(n_pay),
            "annual_base": int(sample.annual_base),
            "title_families": ads.family.nunique() - 1,
            "unclassified": int(ads.family.eq("Unclassified").sum()),
        },
        "economies": sorted(set(series.iso) - {"WLD"}),
        "sg_wage_labels": len(pd.read_csv("tables/sg_wages.csv")),
        "role_proxies": len(pd.read_csv("tables/comparison_roles.csv")),
        "us_detailed": len(pd.read_csv("data/snapshots/comparison_bls.csv")) - 1,
        "figure_count": sum(p.suffix in {".png", ".svg"} for p in Path("figures").iterdir()),
        "table_count": len(list(Path("tables").glob("*.csv"))),
        "checkpoints": {
            "analysis": "executed",
            "salary_association": "blocked",
            "longitudinal_ads": "three HRP snapshots, private employer panel pending",
            "scheduled_execution": "manual dispatch passed, scheduled collection unverified",
            "causal_ai": "unresolved",
            "external_peer_review": "none",
        },
        "resume": "NEXT_STEPS.md",
        "version_control": "See updates/release-0.4.0.md for the analytical revision and the published release tag for the full package.",
    }
    Path("research_state.json").write_text(json.dumps(state, indent=2) + "\n")
    print(
        json.dumps(
            {k: v for k, v in state.items() if k not in ["economies", "reports", "checkpoints"]}
        )
    )


if __name__ == "__main__":
    publish()
    summary()
