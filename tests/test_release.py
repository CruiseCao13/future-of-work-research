import json
import shutil
import pandas as pd
from src.monitor import compare, run
from src.collectors.singapore import FROZEN, META
from src.validation.registry import validate
from src.validation.links import check


def test_catalogue():
    sources, claims = validate()
    assert len({x["url"] for x in sources}) == len(sources)
    assert len(claims) == 191 and len(sources) == 308


def test_links():
    check()


def test_directions_and_policy():
    d = pd.read_csv("tables/scenario_directions.csv")
    assert len(d) == 12 and d.survives_one_positive_removed.sum() == 3
    x = pd.read_csv("tables/sg_thresholds.csv")
    assert len(x) == 12 and (x.change_sgd == 0).sum() == 1
    assert (x.iloc[:, 5] == x.iloc[:, 6]).all()
    assert (x.iloc[:, 5] - x.iloc[:, 4]).equals(x.change_sgd)


def test_geography():
    x = pd.read_csv("tables/sg_ad_contrasts.csv")
    assert x.query("sample=='strict' and cohort=='Finance'").python_or_sql.item() == 95


def test_review_gate(tmp_path):
    cache = tmp_path / "sg-2026-12-22"
    shutil.copytree(FROZEN, cache)
    spec = json.loads((META / "sg_vintage.json").read_text())
    for k, v in spec.items():
        (cache / f"{k}.json").write_text(json.dumps(v))
    assert not compare(cache)[1]
    before = (FROZEN / "rates.csv").read_bytes()
    for field in ("updated", "methodology"):
        spec["rates"][field] = "test-change"
        (cache / "rates.json").write_text(json.dumps(spec["rates"]))
        run(cache, output=tmp_path / field)
        dest = tmp_path / field / "2026-12-22"
        assert (dest / "README.md").exists()
        assert (dest / "vacancies.png").exists() == (field == "updated")
    assert (FROZEN / "rates.csv").read_bytes() == before
