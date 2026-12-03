#!/usr/bin/env python3
"""Bitcoin Prediction: Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of 6 December 2026
(the day after entries close, 5 Dec 2026 21:20 WIB) to /output/entry.txt.

The bounty gate requires UTF-8 text of 1-280 characters, not only
whitespace. This program self-checks that gate before writing, then reads
the file back and confirms it matches byte for byte. Deterministic: every
run writes the same text. No network, no secrets, stdlib only.

Run: python3 main.py  (writes to /output/entry.txt; set OUTPUT_DIR to
override the output directory for local testing)
"""

import os
import sys

# The forecast. Grounded 3 Dec 2026 ~21:30 WIB: BTC ~$53,000 after an 11%
# crash from a $59,647 previous close, intraday low $50,855 held above the
# $50,000 round number, on cryptography-security fears and Fed uncertainty.
FORECAST = (
    "Bitcoin closes 6 December 2026 at $54,500. After an 11% crash to about "
    "$53,000 on cryptography-security fears, buyers defended the $50,855 "
    "intraday low, so an oversold bounce retraces 40% of the $59,600-$50,900 "
    "slide. Wrong if BTC breaks below $50,855 - then $48,000 follows."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    text = FORECAST
    if not text or not text.strip():
        print("error: forecast is empty or whitespace-only", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: forecast is {len(text)} chars, gate needs "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars, gate 1-280 OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
