#!/usr/bin/env python3
"""Cold brew concentrate formula card.

Writes the 177-character recipe to entry.txt in $MAKEFUN_OUTPUT_DIR,
falling back to /output. Stdlib only, deterministic.
"""

import os
from pathlib import Path

CARD = (
    "100g coarse coffee (sea-salt grind), 800g cold water in jar; stir 10s. "
    "Cover, steep 16h room temp. Paper-strain; never squeeze grounds"
    "—bitterness hides there. Dilute 1:1 on ice."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
