#!/usr/bin/env python3
"""Cold brew concentrate formula, written to /output/entry.txt."""

import os
from pathlib import Path

COFFEE = "100g coarse coffee (sea-salt grind)"
WATER = "800g cold water in jar; stir 10s."
STEEP = "Cover, steep 16h room temp."
SECRET = "Paper-strain; never squeeze grounds—bitterness hides there."
SERVE = "Dilute 1:1 on ice."
CARD = " ".join([COFFEE + ",", WATER, STEEP, SECRET, SERVE])


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    if not 1 <= len(CARD) <= 180:
        raise ValueError(len(CARD))
    output_path().write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
