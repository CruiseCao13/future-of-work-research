"""Acquire a fresh World Development Indicators vintage without replacing source files."""

import argparse
import hashlib
import json
import logging
from pathlib import Path
import time
import requests

ISO = "SGP USA GBR DEU CHE AUS CAN JPN KOR CHN HKG NLD ARE MYS IND IDN VNM DNK SWE FIN NOR ISL BRA MEX ZAF WLD".split()
SERIES = {
    "SL.UEM.TOTL.ZS": "unemployment_pct",
    "NY.GDP.MKTP.KD.ZG": "gdp_growth_pct",
    "SL.TLF.TOTL.IN": "labour_force",
    "SP.POP.65UP.TO.ZS": "age65plus_pct",
    "PA.NUS.PRVT.PP": "consumption_ppp",
    "PA.NUS.FCRF": "fx_lcu_per_usd",
    "SL.EMP.TOTL.SP.ZS": "employment_ratio_pct",
    "NV.IND.MANF.ZS": "manufacturing_pct_gdp",
}
BASE = "https://api.worldbank.org/v2/country/" + ";".join(ISO) + "/indicator/"
PARAMS = "?format=json&date=2016:2025&per_page=500"


def collect(directory: Path):
    directory.mkdir(parents=True, exist_ok=True)
    failed = []
    for indicator in SERIES:
        path = directory / (indicator + ".json")
        if path.is_file():
            continue
        for attempt in range(3):
            try:
                time.sleep(1 + 2**attempt)
                response = requests.get(BASE + indicator + PARAMS, timeout=70)
                response.raise_for_status()
                meta, rows = response.json()
                if (
                    meta["pages"] != 1
                    or len(rows) != len(ISO) * 10
                    or any(r["indicator"]["id"] != indicator for r in rows)
                ):
                    raise ValueError("unexpected coverage")
                with path.open("xb") as f:
                    f.write(response.content)
                logging.info(
                    json.dumps(
                        {
                            "series": indicator,
                            "sha256": hashlib.sha256(response.content).hexdigest(),
                            "vintage": meta["lastupdated"],
                        }
                    )
                )
                break
            except (ValueError, TypeError, KeyError, requests.RequestException) as exc:
                logging.warning(
                    json.dumps({"series": indicator, "attempt": attempt + 1, "error": str(exc)})
                )
                if isinstance(exc, requests.HTTPError) and 400 <= exc.response.status_code < 500:
                    break
        if not path.is_file():
            failed.append(indicator)
    if failed:
        raise RuntimeError(f"Missing series {failed}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    logging.basicConfig(level=logging.INFO)
    collect(parser.parse_args().directory)
