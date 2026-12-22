"""Link a problem hypothesis to one illustrative decision and its purchasing boundary."""

import pandas as pd


def run():
    d = pd.read_csv("data/snapshots/opportunity_tenders.csv")
    q = pd.read_csv("data/metadata/viability_problems.csv")
    x = q.merge(
        d[["tender", "buyer", "date", "won", "lines", "amount"]],
        on="tender",
        how="left",
        validate="1:1",
    )
    assert x.problem.is_unique and x.loc[x.tender.notna(), "won"].eq(1).all()
    x = x.rename(columns={"amount": "reported_award_field_not_loss_sgd"})
    x.to_csv("tables/viability_problems.csv", index=False, float_format="%.2f")
    edges = pd.read_csv("data/metadata/viability_edges.csv")
    for _, g in edges.groupby("chain"):
        assert g.depth.tolist() == list(range(1, len(g) + 1))
        assert g.from_node.tolist()[1:] == g.to_node.tolist()[:-1]
    pd.crosstab(edges.chain, edges.evidence).to_csv("tables/viability_chains.csv")


if __name__ == "__main__":
    run()
