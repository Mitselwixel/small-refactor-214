#!/usr/bin/env python3
"""Write the one-line entry for the Small Refactor, 214 Files bounty."""

import os
from pathlib import Path

ENTRY = (
    "refactor: small tidy-up, 214 files (+48,203/-51,977, billing now "
    "speaks YAML, auth is a haiku) \u2014 no behavior changed, tests "
    "pending, ship it!"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
