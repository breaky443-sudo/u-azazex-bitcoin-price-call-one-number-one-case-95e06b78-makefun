#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character-max forecast to /output/entry.txt:
one specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning behind that number.

The call: $51,850.

Why that number (evidence as of 4 December 2026, built from public
market data at authoring time):
  * BTC crashed ~10% on Thursday 4 Dec, from a 3 Dec close of $52,853
    to an intraday low of about $50,100, on quantum-encryption fears
    and an AI-stock selloff, with roughly $2.64B of liquidations.
  * The $50,000 psychological level held: the low printed just above
    it and buyers stepped in, so the flush cleared weak leveraged
    longs instead of breaking the level.
  * A relief bounce toward the $52,853 Dec 3 close is the base case.
    $51,850 sits about 64% of the way back from the $50,100 low to
    that close: 50,100 + 0.64 * (52,853 - 50,100) = 51,862, rounded
    to a clean $51,850. Relief after a liquidation flush typically
    recovers roughly half to two-thirds of the drop within a day, so
    ~64% is the central case; the quantum-fear overhang caps a full
    retracement back to the close.
  * Risk: if $50,000 breaks on the daily close, the call is wrong
    and the next stop is the August-2024 lows.

Pure Python 3.13 standard library, no network, no input files.
Deterministic: the same bytes are written on every run.
"""

import os
import sys

FORECAST = (
    "BTC/USD $51,850 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "Thursday's -10% flush to $50,100 held $50,000 and cleared "
    "$2.64B of leveraged longs, so a relief bounce toward the "
    "$52,853 Dec 3 close begins, with $51,850 ~64% of the way back. "
    "Wrong if $50,000 breaks on the daily close."
)

MAX_CHARS = 280


def main() -> int:
    text = FORECAST
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"error: forecast is {len(text)} chars, must be 1-280",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("error: forecast is blank", file=sys.stderr)
        return 1
    if "$51,850" not in text:
        print("error: forecast is missing the call $51,850",
              file=sys.stderr)
        return 1

    # The harness runs with /output mounted; fall back to a local
    # output/ directory only so the program can be smoke-tested
    # outside the sandbox.
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(text)

    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
