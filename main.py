#!/usr/bin/env python3
"""Bitcoin Christmas Day 2026 price-call forecast.

Writes the forecast text to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "BTC $47,910 Dec 7, +18% off Dec 5 low $40,833; AI firms downplayed quantum "
    "scare. Bounce is short-covering: $498M liquidated 24h, 60% shorts, funding "
    "-0.010%/8h. ETFs bled a record $6.2B in Nov, but 2026 outflows $5.79B, Jan-Oct netted "
    "+$410M; IBIT $5.24B, 84% of Nov - concentration, not one seller. Exits eased: -$423.5M Nov 30, "
    "-$314.4M Dec 1. Halving: 450 BTC/day; 8,100 BTC (~$388M) by Dec 25; Nov "
    "outflows ~287 days of supply. Deribit Dec 25 expiry: 202,618 BTC OI, 77% IV, "
    "half-sigma $43,500-$51,600; $51,833 caps rally. FOMC Dec 8-9: 96.6% for +25 "
    "bps (Warsh); Dec 10 CPI decides. In-line hike clears Dec 5 risk; relief runs "
    "part-way if CPI tame. Wrong below $40,833 on +50 bps/hot CPI; above $56,000 on "
    "inflows. Call: $50,500 Christmas Day 2026, $44,000-$56,000, 57% confidence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"[chars: {len(ENTRY)}]")


if __name__ == "__main__":
    main()
