"""One-line excuse for the last Christmas cookie."""

import os
from pathlib import Path

EXCUSE = (
    "Santa gets a cookie at every house; I have one kitchen. "
    "I was balancing the plate."
)


def deliver():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    deliver()
