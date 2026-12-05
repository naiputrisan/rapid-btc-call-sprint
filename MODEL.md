# Model — how the call was made

## No practice set

The kit ships no practice set and no reference data: the scorer and its
reference data are sealed server-side, and the grading sandbox runs with
no network. There is therefore no practice-fit error to report — the
call below is derived from the freshest live market data available at
build time, fetched minutes before the entry was written.

## Fresh market snapshot (2026-12-05 03:45 UTC / 10:45 WIB)

Source: CoinGecko public API, no key required.

| Fact | Value |
| --- | --- |
| BTC price | $43,995 |
| 24h change | -16.0% |
| 24h volume | $99.1B |
| Daily closes | Nov 29 $59,331 · Nov 30 $59,963 · Dec 1 $59,552 · Dec 2 $59,633 · Dec 3 $58,890 · Dec 4 $52,886 · Dec 5 $45,365 |
| 7-day move | ~$59,600 peak to ~$44,000, about -26% |

The task brief itself frames the moment as "after the drop below
$46,000" — $46,000 is the level just broken.

## Reasoning

1. **Capitulation, not distribution.** A -16% day on $99B of volume
   is a panic print: sellers exhaust themselves in one session rather
   than distributing over weeks. Capitulation days are followed by
   relief bounces far more often than by straight continuation.
2. **Broken support becomes resistance.** $46,000 held as support
   through the slide and then gave way. The first thing a bounce
   retests is the level that just broke — it sits only ~4.6% above
   the $43,995 reference price, a normal relief-bounce distance.
3. **Timeframe.** "By Monday" (2026-12-07) is the first full trading
   session after the weekend washout: specific enough to check, near
   enough to be believable.
4. **What the call does NOT do.** It does not call a new all-time
   high, a return to $59k, or a further crash to $30k — all of those
   would be fantasy numbers against a -16% day. It commits to one
   direction (up), one level ($46,000) and one timeframe (Monday).

## The call (155 characters)

> From $44k, BTC bounces to retest $46,000 by Monday — a 16% drop on $99B volume is capitulation, and broken support is the first magnet on any relief rally.

## How to check it later

If BTC trades at or above $46,000 at any point up to Monday
2026-12-07, the level half of the call is right; if it never gets
there and keeps falling, the call is wrong. Either way the verdict is
unambiguous.

## Reproducibility

`main.py` embeds the call as a constant and writes it verbatim to
`/output/entry.txt`. It fetches nothing, reads no file outside the
repository, and takes no environment input, so the two grading runs
produce byte-identical output.
