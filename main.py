"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes one price call for tomorrow (6 Dec 2026) to /output/entry.txt.

Market read, Kraken public API fetched 2026-12-04T17:57Z:
  - SOL/USD last $63.81 after a two-day slide.
  - Dec 3: capitulation flush to $62.35 on ~5x normal volume (1.255M SOL),
    violent bounce to $70.77, close $68.65.
  - Dec 4: grind down to a retest of that low ($63.74 intraday) on fading
    hourly sell volume (83K -> 35K).
  - SOL perp funding -0.067% (Kraken PF_SOLUSD): shorts crowded, paying longs.
  - BTC holding the $50K round number ($50,097).

Call: the retest of the Dec 3 capitulation low holds, and crowded shorts into
thin weekend liquidity squeeze SOL back to the breakdown zone, $67-$69.
Invalidation: a break and hold below $62.30, under the Dec 3 low.
"""

import os

# Levels from the Dec 3-4 Kraken tape (see module docstring).
CAPITULATION_LOW = 62.35   # Dec 3 flush low on ~5x volume
INVALIDATION = 62.30       # a hold below the flush low kills the call
TARGET_LO = 67             # squeeze target: breakdown retest zone
TARGET_HI = 69             # old range floor / Dec 3 close area

CALL = (
    f"SOL bounces tomorrow to ${TARGET_LO}-${TARGET_HI}: Dec 3's 5x-volume "
    f"flush to ${CAPITULATION_LOW:.2f} exhausted sellers, today's retest "
    "holds that low on fading volume, and negative perp funding leaves "
    f"shorts crowded for a weekend squeeze into the old ${TARGET_HI} range "
    f"floor. A break and hold below ${INVALIDATION:.2f} invalidates it."
)


def check_gate(text: str) -> None:
    """Fail loudly if the text ever drifts outside the sealed gate."""
    assert text.strip(), "entry text must not be only white space"
    assert 1 <= len(text) <= 300, f"entry text is {len(text)} chars, gate is 1-300"
    assert text.count(". ") == 1 and text.endswith("."), "call must be two sentences"
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    check_gate(CALL)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
