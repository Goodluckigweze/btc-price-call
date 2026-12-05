#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case - v2 replacement entry.

Writes one forecast (1-280 chars) to /output/entry.txt.
Forecast for BTC/USD at 21:00 WIB (14:00 UTC) on 5 December 2026.
"""
import os

FORECAST = (
    "Bitcoin: $45,500 at 14:00 UTC on 5 Dec 2026. The quantum-headline crash "
    "bottomed twice near $42,000 (Dec 4 and Dec 5), flushing $3.8B in "
    "liquidations; with the low defended, the bounce grinds back to the Dec 4 "
    "close of $45,500. A break below $41,500 voids the call."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
