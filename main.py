#!/usr/bin/env python3
"""One-Liner Laughs entry: writes a single funny line to /output/entry.txt.

The joke: a GPS with a grudge. Setup promises a scenic route; the payoff
reroutes the driver straight past an ex's house, twice, with a smug
"you're welcome". One line, one twist, no padding.

The program self-checks the house gate before writing: the line must be
UTF-8 text, a single line, 1 to 200 characters, and not only whitespace.
"""

import os
import sys

JOKE = (
    "I told my GPS I wanted the scenic route — "
    "it drove me past my ex's house twice and said, \"you're welcome.\""
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Fail loudly instead of emitting a line the gate would refuse."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
