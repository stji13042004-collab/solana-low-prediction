"""Write the one-line SOL lowest-price prediction to /output/entry.txt.

Reference price checked while building (not at runtime): SOL/USDT
60.25 on Binance via Finnhub at 2026-12-08 20:13:22 UTC, with that
day's range 58.58-61.16 after a week of lower lows. A typical daily
range of roughly 4% puts a bold, checkable 24-hour low near 57.84,
just under the 58.58 intraday support.
"""

import os

LINE = (
    "$57.84 \u2014 SOL's 24h low: the $61.16 rejection and lower lows "
    "leave $58.58 support exposed; one more 4% flush tags $57.84 "
    "before buyers defend it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    assert LINE.startswith("$57.84")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
