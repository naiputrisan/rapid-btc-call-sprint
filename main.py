#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line Bitcoin price call.

The call is computed from a fresh market snapshot taken at build time
(2026-12-05 03:45 UTC) and embedded here as constants, because the
grading sandbox runs with no network. The program is deterministic:
every run writes the exact same line to /output/entry.txt.

Model (documented in full in MODEL.md):
  * Reference price: $43,995 (CoinGecko, 2026-12-05 03:45 UTC).
  * 24h change: -16.0%; 7-day fall from ~$59,600 to ~$44,000 (-26%).
  * 24h volume: $99.1B — an extreme, capitulation-grade print.
  * $46,000 was the level just broken; broken support becomes the
    first resistance a relief bounce retests (+4.6% from $43,995).
  * Timeframe: by Monday 2026-12-07, the first full trading session
    after the weekend washout.

Call: a relief bounce retests the broken $46,000 level by Monday,
because a -16% day on $99B of volume reads as capitulation, not
orderly distribution.
"""

import os
import sys

# The call: one line, checked against the 1-160 character gate.
CALL = (
    "From $44k, BTC bounces to retest $46,000 by Monday — a 16% drop "
    "on $99B volume is capitulation, and broken support is the first "
    "magnet on any relief rally."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = CALL.strip()
    if not 1 <= len(text) <= 160:
        print(f"error: call is {len(text)} chars, gate needs 1-160",
              file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("error: call must be a single clean line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Read back what we wrote: the gate reads the file, not stdout,
    # so verify the artifact itself is exactly the call.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print("error: entry.txt does not match the call", file=sys.stderr)
        return 1
    print(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
