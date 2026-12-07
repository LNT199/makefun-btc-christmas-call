import os

ENTRY = (
    "BTC $47,910 Dec 7, +18% off Dec 5 low $40,833 as the quantum/encryption "
    "scare faded. Short-covering bounce: $498M liquidated, 60% shorts, "
    "funding -0.010%/8h. ETFs bled $6.2B in Nov, but 2026 outflows to Nov "
    "total $5.79B, Jan-Oct netted +$410M; IBIT $5.24B (84%); -$423.5M Nov 30, "
    "-$314.4M Dec 1. Halving: 450 BTC/day; 8,100 BTC (~$388M) to Dec 25; Nov "
    "outflows ~287 days' supply. Deribit Dec 25 expiry: 202,618 BTC OI, 77% "
    "vol, half-sigma $43,500-$51,600; dealers long gamma pin it near $48-50k, "
    "rallies sold, dips bought, $51,833 realized price capping it. FOMC "
    "Dec 8-9: +25 bps 96.6% priced (Chair Warsh); Dec 10 CPI decides. "
    "In-line hike clears the risk. Wrong below $40,833 (+50 bps, hot CPI); "
    "wrong above $56,000. Call: $50,500 on Christmas Day 2026, range "
    "$44,000-$56,000, 57% confidence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
