"""SOL Tomorrow: The Sharpest Call Wins — entry program (revision).

Writes one price call for tomorrow (6 Dec 2026) to /output/entry.txt.

Market read, Kraken public API fetched 2026-12-05T04:39Z:
  - SOL/USD last $57.03. Dec 5 (UTC) so far: open $57.60, high $57.81,
    low $54.64. Last 24h: low $53.00, high $68.36, VWAP $61.13.
  - The prior call's $62.35 low BROKE: overnight cascade 62.28 -> 60.33 ->
    55.54 -> $53.00 capitulation wick (23:00 UTC Dec 4) on 187,343 SOL of
    hourly volume, close reclaimed $57.55. The perp wicked deeper, $51.64.
  - Dec 5 builds a base: hourly lows rise 54.64 -> 54.75 -> 55.72 -> 55.99
    while completed-hour volume fades 96,213 -> 79,846 -> 50,965 -> 41,213.
  - SOL perp funding -0.033%, predicted -0.102% (Kraken PF_SOLUSD): shorts
    crowded and paying longs. Open interest 227,359 SOL; 24h change -15.87%.
  - BTC $44,590.60 bouncing off its $43,000 Dec 5 low (24h low $42,500):
    the beta bleed has stabilized.

Call: the capitulation exhausted sellers and the Dec 5 base grinds into a
short squeeze on thin Sunday liquidity. First step is the $57.81 Dec 5
high; the magnet is the breakdown retest at $60-$61, where the $60 round
number, the $60.33-$61.36 breakdown shelf and the $61.13 24h VWAP cap the
move. Invalidation: a break and hold below $54.40, under the Dec 5 base
low $54.64 (buffer $0.24); below that the higher-low base fails and
$53.00 reopens. This revision replaces the prior $67-$69 call, whose
$62.30 invalidation already triggered when the $62.35 low broke.
"""

import os

# Levels from the Dec 4-5 Kraken tape (see module docstring).
LAST_PRICE = 57.03         # SOL/USD last at fetch, 2026-12-05T04:39Z
CAPITULATION_LOW = 53.00   # Dec 4 23:00 UTC flush wick on climax volume
CLIMAX_VOLUME_K = 187      # hourly SOL volume (thousands) on that wick
BASE_LOW_FIRST = 54.64     # Dec 5 first hourly low of the base
BASE_LOW_LATEST = 55.72    # latest completed-hour low (higher lows)
VOLUME_FADE_FROM_K = 96    # Dec 5 00:00 UTC hourly volume (thousands)
VOLUME_FADE_TO_K = 41      # Dec 5 03:00 UTC hourly volume (thousands)
FUNDING_PRED_PCT = 0.10    # predicted perp funding, shorts paying longs
INVALIDATION = 54.40       # a hold below the Dec 5 base kills the call
TARGET_LO = 60             # squeeze target: $60 round number / breakdown
TARGET_HI = 61             # capped by 24h VWAP $61.13 and the $61.36 shelf

CALL = (
    f"SOL bounces tomorrow to ${TARGET_LO}-${TARGET_HI}: overnight's "
    f"${CAPITULATION_LOW:.2f} capitulation on {CLIMAX_VOLUME_K}K volume "
    f"exhausted sellers, Dec 5 higher lows (${BASE_LOW_FIRST:.2f} to "
    f"${BASE_LOW_LATEST:.2f}) on fading volume {VOLUME_FADE_FROM_K}K to "
    f"{VOLUME_FADE_TO_K}K, and perp funding sliding to "
    f"-{FUNDING_PRED_PCT:.2f}% with shorts paying longs into Sunday's thin "
    f"book. A break and hold below ${INVALIDATION:.2f} invalidates it."
)


def check_gate(text: str) -> None:
    """Fail loudly if the text ever drifts outside the sealed gate."""
    assert text.strip(), "entry text must not be only white space"
    assert 1 <= len(text) <= 300, f"entry text is {len(text)} chars, gate is 1-300"
    assert text.count(". ") == 1 and text.endswith("."), "call must be two sentences"
    assert TARGET_LO > LAST_PRICE, "bounce target must sit above spot"
    assert INVALIDATION < BASE_LOW_FIRST, "invalidation must sit under the base low"
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    check_gate(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
