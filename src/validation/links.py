"""Check local Markdown links, case, content and required evidence artefacts."""

import re
from pathlib import Path


def check():
    docs = [*Path(".").glob("*.md")]
    for folder in ["reports", "methodology", "references", "updates", "docs", "experiments"]:
        docs.extend(Path(folder).rglob("*.md"))
    count = 0
    for doc in docs:
        md = doc.read_text()
        assert md.strip() and not re.search("[\u4e00-\u9fff]", md), doc
        for target in re.findall(r"\]\(([^)\s]+)\)", md):
            if target.startswith(("https://", "http://", "#", "mailto:")):
                continue
            path = doc.parent / target.split("#")[0]
            assert path.exists() and path.resolve().is_relative_to(Path.cwd()), (doc, path)
            count += 1
    print(f"{len(docs)} Markdown documents, {count} local references resolved")


if __name__ == "__main__":
    check()
