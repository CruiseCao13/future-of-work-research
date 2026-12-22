"""Require every released observation file to match its reviewed, versioned digest."""

from pathlib import Path
from hashlib import sha256
import json
from argparse import ArgumentParser

DEST = Path("data/metadata/frozen_inputs.json")


def inventory():
    paths = [
        p
        for folder in ("snapshots", "processed")
        for p in Path("data", folder).rglob("*")
        if p.is_file() and not p.name.startswith(".")
    ]
    return {p.as_posix(): sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def check():
    expected = json.loads(DEST.read_text())
    actual = inventory()
    if expected != actual:
        raise ValueError(
            "Review frozen file changes: "
            + str(
                [k for k in sorted(set(actual) | set(expected)) if actual.get(k) != expected.get(k)]
            )
        )
    print(f"{len(actual)} released inputs match the digest manifest")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--record-reviewed",
        action="store_true",
        help="Use only on an explicitly reviewed release candidate",
    )
    if parser.parse_args().record_reviewed:
        DEST.write_text(json.dumps(inventory(), indent=2) + "\n")
    check()
