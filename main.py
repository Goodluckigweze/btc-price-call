#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes the forecast text to /output/entry.txt. The sealed scorer reads
/output, not stdout, so this program's only job is to emit the entry file.
"""

import os
import sys

FORECAST = (
    "BTC $53,500 at Dec 5 14:00 UTC. Dec 3 fell $58,935 to $50,900 on NSA "
    "quantum headlines, $2.64B liquidations flushed leverage, low held; "
    "Dec 4 high $53,244. Panic fades; retests $53,500, the Dec 3 bounce high. "
    "67,848 BTC inflows cap it. Wrong if close under $50,900, then $50,000."
)

MAX_BYTES = 280


def check(text):
    raw = text.encode("ascii")  # raises if any non-ASCII slips in
    if len(raw) > MAX_BYTES:
        raise ValueError(f"forecast is {len(raw)} bytes, over the {MAX_BYTES} cap")
    return raw


def main():
    raw = check(FORECAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(raw)
    sys.stdout.write(f"wrote /output/entry.txt ({len(raw)} bytes)\n")


if __name__ == "__main__":
    main()
