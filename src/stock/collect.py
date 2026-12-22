"""Rebuild the CC BY 4.0 derivatives from the six reviewed B2B-Parts-Rec files."""

import gzip
from hashlib import sha256
from pathlib import Path
from time import sleep

import pandas as pd
import requests

RAW = Path("data/raw/stock")
OUT = Path("data/snapshots")
ORIGIN = pd.Timestamp("2024-01-01")  # Fixed-shift label in the deposit.


def files():
    RAW.mkdir(exist_ok=True, parents=True)
    sources = pd.read_csv("data/metadata/stock_sources.csv")
    downloaded = False
    for row in sources[sources.id.str.fullmatch(r"STK-[1-6]")].itertuples():
        path = RAW / row.url.split("/")[-1].split("?")[0]
        if path.exists():
            body = path.read_bytes()
        else:
            if downloaded:
                sleep(11)
            result = requests.get(row.url, timeout=120)
            result.raise_for_status()
            body = result.content
            downloaded = True
        if sha256(body).hexdigest() != row.sha256:
            raise ValueError(f"Inspect a new vintage for {row.id}. No replacement allowed.")
        if not path.exists():
            path.write_bytes(body)
        yield pd.read_csv(
            path,
            sep=";",
            dtype=str,
            usecols=["ORDER_ID", "ITEM_ID", "CUSTOMER_ID", "PRICE_EXACT", "REQUEST_DATE"],
        )


def panel(d):
    """Select the part universe and price proxy using only weeks 1–156."""
    train = d[d.week < 156]
    stats = train.groupby("ITEM_ID").agg(total=("ORDER_ID", "size"), weeks=("week", "nunique"))
    ids = stats.query("total >= 8 and weeks >= 4").sort_index().index
    price = train[train.price > 0].groupby("ITEM_ID").price.median().reindex(ids)
    counts = d[d.ITEM_ID.isin(ids)].groupby(["ITEM_ID", "week"]).size().unstack()
    a = counts.reindex(index=ids, columns=range(312)).fillna(0).astype(int)
    a.columns = [f"w{j:03d}" for j in range(1, 313)]
    a.insert(0, "median_positive", price)
    return a.reset_index(drop=True)


def accounts(orders, end):
    """Right-censor repeat tests and suppress the original account identifiers."""
    first = orders.groupby("CUSTOMER_ID").day.min()
    gap = orders.day - orders.CUSTOMER_ID.map(first)
    next_day = gap[gap > 0].groupby(orders.CUSTOMER_ID).min()
    located = orders.assign(first=orders.CUSTOMER_ID.map(first))
    cohorts = []
    for start in range(0, 312, 52):
        days = first[first.between(7 * start, 7 * (start + 52) - 1)]
        eligible = days[days + 364 <= end].index
        repeat = next_day.reindex(eligible)
        cohort = located[located.CUSTOMER_ID.isin(days.index)]
        later = cohort[cohort.day >= 7 * 208]
        cohorts.append(
            dict(
                first_block=start // 52 + 1,
                accounts=len(days),
                followed=len(eligible),
                repeat_4w=(repeat <= 28).sum(),
                repeat_52w=(repeat <= 364).sum(),
                orders=len(cohort),
                test_orders=len(later),
                test_accounts=later.CUSTOMER_ID.nunique(),
            )
        )
    return pd.DataFrame(cohorts)


def run():
    data = pd.concat(files(), ignore_index=True)
    if data.isna().any().any() or len(data) != 285941:
        raise ValueError("Unexpected records in deposit")
    data["day"] = (pd.to_datetime(data.REQUEST_DATE) - ORIGIN).dt.days
    data["week"] = data.day // 7
    assert data.week.between(0, 311).all()
    orders = data[["ORDER_ID", "CUSTOMER_ID", "day", "week"]].drop_duplicates()
    assert len(orders) == orders.ORDER_ID.nunique() == 24532
    assert orders.CUSTOMER_ID.nunique() == 238
    data["price"] = pd.to_numeric(data.PRICE_EXACT)
    assert (data.price >= 0).all()
    requests_by_item = data.groupby(["ORDER_ID", "ITEM_ID", "week"], as_index=False).price.median()
    a = panel(requests_by_item)
    payload = a.to_csv(index=False, lineterminator="\n").encode()
    (OUT / "stock_panel.csv.gz").write_bytes(gzip.compress(payload, mtime=0))
    counts = (
        pd.DataFrame(
            {
                "lines": data.groupby("week").size(),
                "orders": orders.groupby("week").size(),
                "requests": requests_by_item.groupby("week").size(),
            }
        )
        .reindex(range(312), fill_value=0)
        .fillna(0)
        .astype(int)
    )
    counts.insert(0, "period", range(1, 313))
    counts.to_csv(OUT / "stock_frame.csv", index=False)
    accounts(orders, data.day.max()).to_csv(OUT / "stock_accounts.csv", index=False)


if __name__ == "__main__":
    run()
