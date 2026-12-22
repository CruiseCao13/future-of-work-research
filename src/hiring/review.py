"""Reconstruct the deterministic token screen from local cached descriptions."""

from hashlib import sha256
import json
import re
from .extract import DATA, META, ROOT, read, write
from .rules import PATTERNS, valid_short


def run():
    docs = json.loads((ROOT / "audit.json").read_text())
    ads = read(DATA)
    labels = read(META / "hiring_labels.csv")
    measured = []
    for token in ("R", "C", "Go", "AI", "ML", "Python", "SQL"):
        screen = re.compile(r"(?<!\w)" + token + r"(?!\w)")
        candidates = [a["ad_id"] for a in ads if screen.search(docs[a["ad_id"]]["body"])]
        for key in sorted(candidates, key=lambda k: sha256((k + token).encode()).hexdigest())[:14]:
            source = docs[key]["body"]
            hits = [m for m in PATTERNS[token].finditer(source) if m.group() == token]
            prediction = int(any(valid_short(token, m, source) for m in hits))
            row = labels[len(measured)]
            assert (row["ad_id"], row["token"]) == (key, token), "Fresh manual review required"
            measured.append({**row, "revised_rule": prediction})
    assert len(measured) == len(labels)
    write(META / "hiring_labels.csv", measured)


if __name__ == "__main__":
    run()
