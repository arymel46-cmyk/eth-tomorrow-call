#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one single-sentence ETH call for the next trading day to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call commits to a direction (down), names one specific, checkable
catalyst (November core CPI printing above the +0.2% m/m consensus on
Thu 10 Dec 2026, 8:30 ET), and pins invalidation to one exact price
(a daily close above $1,530, the top of the $1,507-$1,530 resistance
zone ETH was rejected from on 9 Dec 2026).
"""

import os
import sys

CALL = (
    "ETH falls tomorrow as November core CPI beats 0.2% and extends "
    "the Fed's hawkish squeeze; a daily close above $1,530 proves me wrong."
)


def _check(text: str) -> None:
    assert isinstance(text, str) and text.strip(), "call must be non-empty"
    assert 1 <= len(text) <= 240, f"gate is 1-240 chars, got {len(text)}"
    assert "\n" not in text, "call must be a single line"
    assert text.count("$") >= 1, "invalidation level must name a price"
    assert "1,530" in text, "invalidation level must be the exact $1,530 price"
    assert "CPI" in text, "call must name its catalyst"
    # One sentence only: the only full stop is the final one (the "0.2%"
    # decimal is not a sentence break, so strip it before counting).
    body = text.replace("0.2%", "").rstrip()
    assert body.endswith("."), "call must end with a full stop"
    assert body.count(".") == 1, "call must be exactly one sentence"


def main() -> int:
    _check(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {len(CALL)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
