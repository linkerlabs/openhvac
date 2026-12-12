"""Check docs/compatibility.json: python tools/check.py. Standard library only."""

import json
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"


def problems(data):
    seen = {}
    for brand in data["brands"]:
        name = brand["id"]
        if brand.get("board") not in ("uart", "rs485"):
            yield f"{name}: board must be uart or rs485"
        if not (DOCS / "logos" / f"{name}.svg").is_file():
            yield f"{name}: logos/{name}.svg is missing"
        codes = {m["code"] for m in brand["modules"]}
        for family in brand["families"]:
            where = f"{name} / {family['series']}"
            for model in family["models"]:
                if not re.search(family["pattern"], model, re.IGNORECASE):
                    yield f"{where}: pattern does not match {model}"
                if model in seen:
                    yield f"{where}: {model} is also in {seen[model]}"
                seen[model] = where
            for model in family["tested"]:
                if model not in family["models"]:
                    yield f"{where}: tested model {model} is not in models"
            for code in family.get("modules", []):
                if code not in codes:
                    yield f"{where}: dongle {code} is not in the brand's modules"


def main():
    data = json.loads((DOCS / "compatibility.json").read_text(encoding="utf-8"))
    found = list(problems(data))
    for line in found:
        print(line)
    families = [f for b in data["brands"] for f in b["families"]]
    print(f"{len(families)} series, {sum(len(f['models']) for f in families)} models, "
          f"{sum(len(f['tested']) for f in families)} tested, {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
